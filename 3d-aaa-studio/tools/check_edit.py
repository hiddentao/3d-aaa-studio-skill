# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "opencv-python-headless", "pillow"]
# ///
"""Checks that an edited concept picture kept the master's structure in place, so
an edit can be used as a reference: a bare frame with the props taken out, or
the same place in another light.

    uv run --script tools/check_edit.py master.png bare-frame.png \
        --inventory inventory/planner-inventory.json --out bare-frame-check.png
    uv run --script tools/check_edit.py --selftest

An image model that removes the props also redraws what it was told to keep. The
check cuts the master into small tiles and looks for each one in the edit, by
its edges, so a change of light does not count. With --inventory it checks only
the tiles that show structure and no object, and reports by structure entry. An
entry that shows only behind objects is listed as not checked. Without it, every
tile counts: use that for an edit that should change nothing but the light.

A tile is kept when it matches within --tolerance (a share of the picture's
width), moved when it matches better elsewhere, and changed when it matches
nowhere near. An entry fails when more than --share of its tiles moved or
changed. Writes the picture with kept tiles in green, moved in red and changed
in yellow, prints the entries that failed, and exits 1 when any did.

What the edit shows behind a removed prop is a guess by the image model. It can
suggest how hidden structure runs. It never overrides the master, and a value
read from it is an author's decision, not a measurement.
"""
import argparse
import json
import os
import sys
import tempfile

import cv2
import numpy as np
from PIL import Image

# The width both pictures are compared at, and the tile size at that width.
WIDTH = 1600
TILE = 48
# How far a tile is looked for, as a share of the width.
SEARCH = 0.03
# Below this score a tile matches nothing.
MATCH = 0.45
# A tile that fits its own place nearly as well as the best place has not moved:
# along a plain beam every place fits.
NEARLY = 0.92
# A tile with fewer strong edges than this says nothing about its place.
PLAIN = 0.08


def edges(picture):
    """Edge strength, evened out so that bright and dark areas count alike."""
    grey = cv2.cvtColor(picture, cv2.COLOR_RGB2GRAY).astype(np.float32)
    grey = cv2.GaussianBlur(grey, (0, 0), 1.2)
    strength = np.hypot(cv2.Sobel(grey, cv2.CV_32F, 1, 0), cv2.Sobel(grey, cv2.CV_32F, 0, 1))
    around = cv2.GaussianBlur(strength, (0, 0), TILE / 2)
    return strength / (around + 4.0)


def touches(tile, box):
    return box[0] < tile[2] and box[2] > tile[0] and box[1] < tile[3] and box[3] > tile[1]


def check_tile(master, edit, tile, reach, allowed):
    """Whether one tile is kept, moved, changed or plain, and how far it moved."""
    left, top, right, bottom = tile
    piece = master[top:bottom, left:right]
    if (piece > 2.0).mean() < PLAIN:
        return 'plain', None
    x0, y0 = max(0, left - reach), max(0, top - reach)
    field = edit[y0:bottom + reach, x0:right + reach]
    score = cv2.matchTemplate(field, piece, cv2.TM_CCOEFF_NORMED)
    best = float(score.max())
    if best < MATCH:
        return 'changed', None
    y, x = np.mgrid[:score.shape[0], :score.shape[1]]
    away = np.hypot(x + x0 - left, y + y0 - top)
    if score[away <= allowed].max() >= NEARLY * best:
        return 'kept', None
    place = np.unravel_index(score.argmax(), score.shape)
    return 'moved', (int(place[1]) + x0 - left, int(place[0]) + y0 - top)


def check(master, edit, entries, objects, tolerance, share):
    """Judges every structure entry. Boxes are in pixels of the master."""
    height, width = master.shape[:2]
    if abs(edit.shape[1] / edit.shape[0] * height / width - 1) > 0.01:
        raise SystemExit('the two pictures have different shapes, so the edit changed the view')
    scale = WIDTH / width
    size = (WIDTH, round(height * scale))
    flat = [edges(cv2.resize(p, size, interpolation=cv2.INTER_AREA)) for p in (master, edit)]
    reach, allowed = round(SEARCH * WIDTH), max(1.0, tolerance * WIDTH)
    boxes = [[v * scale for v in box] for box in objects]
    tiles = []
    for top in range(0, size[1] - TILE + 1, TILE):
        for left in range(0, WIDTH - TILE + 1, TILE):
            tile = (left, top, left + TILE, top + TILE)
            if not any(touches(tile, box) for box in boxes):
                tiles.append((tile, *check_tile(*flat, tile, reach, allowed)))
    failed, unseen = [], []
    for entry in entries:
        own = [v * scale for v in entry['box']]
        mine = [(how, move) for tile, how, move in tiles if touches(tile, own) and how != 'plain']
        wrong = [(how, move) for how, move in mine if how != 'kept']
        if not mine:
            unseen.append(entry)
        elif len(wrong) > share * len(mine):
            moves = [move for how, move in wrong if how == 'moved']
            row = {**entry, 'tiles': len(mine), 'moved': len(moves), 'changed': len(wrong) - len(moves)}
            if moves:
                row['by_px'] = [round(float(v) / scale) for v in np.median(moves, axis=0)]
            failed.append(row)
    return tiles, failed, unseen


def draw(path, edit, tiles):
    height, width = edit.shape[:2]
    shown = cv2.resize(edit, (WIDTH, round(height * WIDTH / width)), interpolation=cv2.INTER_AREA)
    colours = {'kept': (40, 220, 60), 'moved': (255, 40, 40), 'changed': (255, 220, 0)}
    for (left, top, right, bottom), how, _ in tiles:
        if how in colours:
            cv2.rectangle(shown, (left + 1, top + 1), (right - 2, bottom - 2), colours[how], 2)
    Image.fromarray(shown).save(path)


def read_inventory(path, name):
    """The structure entries and the object boxes for one picture."""
    with open(path, encoding='utf-8') as handle:
        cells = [c for c in json.load(handle)['cells'] if c['picture'] == name]
    items = [{'cell': c['cell'], **item} for c in cells for item in c.get('objects', [])
             if item.get('box')]
    entries = [{'cell': i['cell'], 'name': i['name'], 'box': i['box']}
               for i in items if i.get('kind') == 'structure']
    if not entries:
        raise SystemExit(f'{path} lists no structure with a box in {name}')
    return entries, [i['box'] for i in items if i.get('kind') != 'structure']


def load(path):
    return np.asarray(Image.open(path).convert('RGB'))


def run(args):
    master, edit = load(args.master), load(args.edit)
    if args.inventory:
        entries, objects = read_inventory(args.inventory, os.path.basename(args.master))
    else:
        whole = [0, 0, master.shape[1], master.shape[0]]
        entries, objects = [{'cell': 'all', 'name': 'the whole picture', 'box': whole}], []
    tiles, failed, unseen = check(master, edit, entries, objects, args.tolerance, args.share)
    if args.out:
        draw(args.out, edit, tiles)
    count = {how: sum(h == how for _, h, _ in tiles) for how in ('kept', 'moved', 'changed', 'plain')}
    print('tiles: ' + ', '.join(f'{n} {how}' for how, n in count.items()))
    print(f'structure: {len(entries) - len(failed) - len(unseen)} kept, {len(failed)} failed, '
          f'{len(unseen)} not checked because objects cover them')
    for row in failed:
        move = f', by about {row["by_px"]} px' if 'by_px' in row else ''
        print(f'FAILED {row["name"]} in {row["cell"]} at {row["box"]}: {row["moved"]} of '
              f'{row["tiles"]} tiles moved{move}, {row["changed"]} changed')
    for entry in unseen:
        print(f'not checked: {entry["name"]} in {entry["cell"]}')
    return bool(failed)


def selftest():
    rng = np.random.default_rng(5)

    def scene(beam=0, crate=True, light=1.0, post=True):
        picture = np.full((900, 1600, 3), 90, np.uint8)
        for x in range(0, 1600, 100):
            cv2.line(picture, (x, 300), (x + 40, 900), (60, 50, 40), 3)
        cv2.rectangle(picture, (100, 100 + beam), (1500, 160 + beam), (150, 120, 80), -1)
        for x in range(150, 1500, 90):
            cv2.circle(picture, (x, 130 + beam), 12, (20, 20, 20), -1)
        if post:
            cv2.rectangle(picture, (300, 160), (360, 800), (140, 110, 70), -1)
            for y in range(200, 800, 70):
                cv2.line(picture, (300, y), (360, y + 25), (30, 30, 30), 4)
        if crate:
            cv2.rectangle(picture, (900, 500), (1200, 800), (200, 60, 40), -1)
            cv2.line(picture, (900, 500), (1200, 800), (10, 10, 10), 8)
        return np.clip(picture * light + rng.normal(0, 2, picture.shape), 0, 255).astype(np.uint8)

    entries = [{'cell': 'r1c1', 'name': 'tie beam', 'box': [100, 100, 1500, 160]},
               {'cell': 'r1c1', 'name': 'post', 'box': [300, 160, 360, 800]},
               {'cell': 'r1c1', 'name': 'wall plate', 'box': [950, 550, 1150, 750]}]
    crate = [[900, 500, 1200, 800]]

    def failures(edit, objects=crate, entries=entries):
        _, failed, unseen = check(scene(), edit, entries, objects, 0.004, 0.2)
        return {f['name']: f for f in failed}, [e['name'] for e in unseen]

    assert failures(scene(crate=False)) == ({}, ['wall plate']), failures(scene(crate=False))
    assert not failures(scene(crate=False, light=0.45))[0], 'a darker picture counted as moved'
    moved = failures(scene(crate=False, beam=24))[0]
    assert set(moved) == {'tie beam'} and abs(moved['tie beam']['by_px'][1] - 24) <= 3, moved
    gone = failures(scene(crate=False, post=False))[0]
    assert set(gone) == {'post'}, gone
    whole = [{'cell': 'all', 'name': 'all', 'box': [0, 0, 1600, 900]}]
    assert not failures(scene(light=0.6), [], whole)[0]
    # Boxes are in the master's own pixels, whatever its size.
    big = [cv2.resize(p, (3200, 1800)) for p in (scene(), scene(crate=False, beam=24))]
    double = lambda box: [v * 2 for v in box]
    _, failed, _ = check(*big, [{**e, 'box': double(e['box'])} for e in entries],
                         [double(b) for b in crate], 0.004, 0.2)
    assert [f['name'] for f in failed] == ['tie beam'] and abs(failed[0]['by_px'][1] - 48) <= 6, failed
    try:
        check(scene(), scene()[:, :1200], entries, crate, 0.004, 0.2)
        raise AssertionError('a cropped edit passed')
    except SystemExit as stop:
        assert 'different shapes' in str(stop)

    with tempfile.TemporaryDirectory() as folder:
        at = lambda name: os.path.join(folder, name)
        things = [{**e, 'kind': 'structure'} for e in entries] + [
            {'name': 'crate', 'kind': 'object', 'box': crate[0]}, {'name': 'jug', 'kind': 'object'}]
        with open(at('inventory.json'), 'w', encoding='utf-8') as handle:
            json.dump({'cells': [{'picture': 'a.png', 'cell': 'r1c1', 'objects': things}]}, handle)
        found, objects = read_inventory(at('inventory.json'), 'a.png')
        assert found == entries and objects == crate, (found, objects)
        for name, picture in (('a.png', scene()), ('good.png', scene(crate=False)),
                              ('bad.png', scene(crate=False, beam=24))):
            Image.fromarray(picture).save(at(name))
        for name, fails in (('good.png', False), ('bad.png', True)):
            args = parse([at('a.png'), at(name), '--inventory', at('inventory.json'), '--out', at('o.png')])
            assert run(args) is fails, name
        assert os.path.getsize(at('o.png')) > 1000
    print('SELFTEST check_edit ok')


def parse(argv=None):
    ap = argparse.ArgumentParser(prog='check_edit.py')
    ap.add_argument('master', nargs='?', help='the accepted concept picture')
    ap.add_argument('edit', nargs='?', help='the edited picture of the same view')
    ap.add_argument('--inventory', help='inventory JSON with boxes and structure entries')
    ap.add_argument('--out', help='picture that shows the kept, moved and changed tiles')
    ap.add_argument('--tolerance', type=float, default=0.004, help='allowed move, share of the width')
    ap.add_argument('--share', type=float, default=0.2, help='share of an entry that may differ')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args(argv)
    if not args.selftest and not (args.master and args.edit):
        ap.error('give the master and the edited picture, or --selftest')
    return args


def main():
    args = parse()
    if args.selftest:
        selftest()
    elif run(args):
        sys.exit(1)


if __name__ == '__main__':
    main()
