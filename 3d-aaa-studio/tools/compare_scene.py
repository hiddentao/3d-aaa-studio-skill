"""Compares a built scene with the concept picture, part by part, through the
camera that measure_picture.py solved, so a missing, moved or wrongly sized part
is found by measurement before anyone looks.

    blender -b --factory-startup --python tools/compare_scene.py -- scene.json \\
        --measured measure/ --picture concept.png --out compare/
    blender -b --factory-startup --python tools/compare_scene.py -- --selftest

scene.json is the scene that audit_scene.py reads. Each model names the entries
of measured.json that show it: "measured": 12, or a list when several outlines
show one part. Parts that share an entry are compared as one group.

The tool finds which part shows at each pixel and how far away it is, then
compares that with the outlines and the depth measured in the picture:
  - a part whose outline in the picture is empty in the built view
  - an outline with an edge out of place by more than --edge of the picture's
    width, with the move (right and up as the picture shows them) and the size
    change that correct it at the part's present distance
  - a part nearer or further than in the picture by more than --depth when its
    floor contact gave the distance, or by more than --map-depth when only the
    depth map did
  - a measured item that no model names
  - an area nearer or further than the depth map by more than --map-depth:
    something there is missing, extra or out of place

Writes compare.json, with each finding and its box in picture pixels, and
overlay.png: the picture's outlines in green, the built ones in red and the
unexplained areas in yellow. Prints the findings and exits 1 when any is found.

The picture's outlines and depth are estimates. Before you change the build,
look at the outline that a finding names: correct a wrong outline box in the
inventory and measure again.
"""
import argparse
import json
import math
import os
import sys
import tempfile

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_scene
import project_landmarks

# An unexplained area smaller than this share of the picture is depth noise.
SMALLEST_AREA = 0.002
# Depth changes too fast to compare this close to a step in either depth map.
STEP = 0.1
# A part seen on fewer pixels than this is too small or hidden to compare.
FEWEST_PIXELS = 12


def parse():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(prog='compare_scene.py')
    ap.add_argument('scene', nargs='?', help='the scene JSON that audit_scene.py reads')
    ap.add_argument('--measured', help='the folder measure_picture.py wrote')
    ap.add_argument('--picture', help='the concept picture that was measured')
    ap.add_argument('--out', help='output folder')
    ap.add_argument('--width', type=int, default=1280, help='pixels across the compared view')
    ap.add_argument('--edge', type=float, default=0.01, help='allowed outline error, share of the width')
    ap.add_argument('--depth', type=float, default=0.12,
                    help='allowed distance error of a part with a floor contact')
    ap.add_argument('--map-depth', type=float, default=0.3,
                    help='allowed distance error where only the depth map gives it')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args(argv)
    if not args.selftest and not (args.scene and args.measured and args.picture and args.out):
        ap.error('give a scene with --measured, --picture and --out, or --selftest')
    return args


def look(parts, spec, width):
    """The part index and the depth at each pixel of the built view."""
    points, triangles, owner, count = [], [], [], 0
    for index, (_, mesh) in enumerate(parts):
        points.append(mesh.points)
        triangles.append(mesh.triangles + count)
        owner.append(np.full(len(mesh.triangles), index))
        count += len(mesh.points)
    tree = BVHTree.FromPolygons(np.concatenate(points).tolist(), np.concatenate(triangles).tolist())
    owner = np.concatenate(owner).tolist()
    height = round(width * spec['height'] / spec['width'])
    camera = spec['camera']
    right, up, ahead = (Vector(v) for v in project_landmarks.view(camera))
    start = Vector(camera['pos'])
    unit = spec.get('sensor_width', 36.0) / camera['lens'] / width
    seen = np.full((height, width), -1, dtype=int)
    depth = np.full((height, width), np.nan)
    for y in range(height):
        row = ahead - up * ((y + 0.5 - height / 2) * unit)
        for x in range(width):
            ray = row + right * ((x + 0.5 - width / 2) * unit)
            _, _, face, distance = tree.ray_cast(start, ray)
            if face is not None:
                seen[y, x] = owner[face]
                depth[y, x] = distance / ray.length
    return seen, depth


def sample(grid, shape):
    """The values of a picture-sized grid at the pixel centres of another size."""
    rows = ((np.arange(shape[0]) + 0.5) / shape[0] * grid.shape[0]).astype(int)
    columns = ((np.arange(shape[1]) + 0.5) / shape[1] * grid.shape[1]).astype(int)
    return grid[rows][:, columns]


def read_image(path, shape):
    image = bpy.data.images.load(os.path.abspath(path), check_existing=False)
    width, height = image.size
    if not width:
        raise SystemExit(f'{path} is not a picture')
    values = np.empty(width * height * image.channels, dtype=np.float32)
    image.pixels.foreach_get(values)
    bpy.data.images.remove(image)
    return sample(values.reshape(height, width, -1)[::-1], shape)


def write_image(path, picture):
    height, width = picture.shape[:2]
    image = bpy.data.images.new('out', width, height)
    image.colorspace_settings.name = 'Non-Color'
    values = np.ones((height, width, 4), dtype=np.float32)
    values[..., :3] = picture[..., :3]
    image.pixels.foreach_set(values[::-1].ravel())
    image.filepath_raw, image.file_format = os.path.abspath(path), 'PNG'
    image.save()
    bpy.data.images.remove(image)


def grow(mask, steps=1):
    for _ in range(steps):
        wide = mask.copy()
        wide[1:] |= mask[:-1]
        wide[:-1] |= mask[1:]
        wide[:, 1:] |= mask[:, :-1]
        wide[:, :-1] |= mask[:, 1:]
        mask = wide
    return mask


def rim(mask):
    return mask & grow(~mask)


def edges(mask):
    """The left, top, right and bottom of a mask, without its stray pixels."""
    ys, xs = np.nonzero(mask)
    left, right = np.percentile(xs, [1, 99])
    top, bottom = np.percentile(ys, [1, 99])
    return np.array([left, top, right + 1, bottom + 1])


def areas(mask):
    """The connected areas of a mask, largest first."""
    left = set(zip(*(axis.tolist() for axis in np.nonzero(mask))))
    found = []
    while left:
        queue = [left.pop()]
        for y, x in queue:
            for spot in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if spot in left:
                    left.remove(spot)
                    queue.append(spot)
        found.append(np.array(queue))
    return sorted(found, key=len, reverse=True)


def steps_in(depth):
    """True beside a jump in a depth map, where a small shift changes the depth."""
    known = np.where(np.isfinite(depth) & (depth > 0), depth, 1e6)
    jump = np.zeros(depth.shape, dtype=bool)
    across = np.abs(np.diff(np.log(known), axis=1)) > STEP
    down = np.abs(np.diff(np.log(known), axis=0)) > STEP
    jump[:, 1:] |= across
    jump[:, :-1] |= across
    jump[1:] |= down
    jump[:-1] |= down
    return jump


def group(models):
    """Joins the parts and the measured entries that name each other."""
    groups = []
    for index, model in enumerate(models):
        entries = model.get('measured')
        if entries is None:
            continue
        joined = [{index}, set(entries if isinstance(entries, list) else [entries])]
        apart = []
        for other in groups:
            if other[1] & joined[1]:
                joined = [joined[0] | other[0], joined[1] | other[1]]
            else:
                apart.append(other)
        groups = apart + [joined]
    return [(sorted(parts), sorted(entries)) for parts, entries in groups]


def compare(models, names, seen, depth, items, masks, wanted, spec, limits):
    """Judges the built view against the picture. All maps share one size."""
    scale_up = spec['width'] / seen.shape[1]
    focal = spec['camera']['lens'] / spec.get('sensor_width', 36.0) * seen.shape[1]
    findings, judged, shown = [], [], []
    both = np.isfinite(depth) & (wanted > 0)
    if not both.any():
        raise SystemExit('the camera sees nothing of the scene: the scene and the measured camera '
                         'must share one set of axes (see --camera-at and --facing)')
    overall = float(np.median(depth[both] / wanted[both]))
    wanted = wanted * overall

    def pixels(box):
        return [round(float(v) * scale_up) for v in box]

    claimed = set()
    for parts, entries in group(models):
        name = ' + '.join(names[p] for p in parts)
        unknown = [e for e in entries if not (isinstance(e, int) and 0 <= e < len(items))]
        if unknown:
            findings.append({'model': name, 'fault': f'names measured entry {unknown[0]}, '
                                                     'which is not in measured.json'})
            continue
        claimed.update(entries)
        target = np.any([masks[e] for e in entries], axis=0)
        built = np.isin(seen, parts)
        outlines = ', '.join(items[e]['mask'] for e in entries)
        if target.sum() < FEWEST_PIXELS:
            judged.append({'model': name, 'outline': outlines, 'result': 'too small to compare'})
            continue
        box = edges(target)
        shown.append((target, built))
        if built.sum() < FEWEST_PIXELS:
            there = seen[target]
            index, count = np.unique(there[there >= 0], return_counts=True)
            instead = f'; {names[index[count.argmax()]]} shows there' if len(index) else ''
            findings.append({'model': name, 'box': pixels(box), 'outline': outlines,
                             'fault': f'does not show in the built view{instead}'})
            continue
        now = edges(built)
        off = now - box
        near = float(np.nanmedian(depth[built]))
        exact = [items[e]['distance'] for e in entries
                 if items[e].get('distance_from') == 'floor contact']
        far = float(np.median(exact)) if exact else float(np.median(wanted[target]))
        apart = near / far - 1
        metre = near / focal
        move = [float((box[0] + box[2]) - (now[0] + now[2])) / 2 * metre,
                float((now[1] + now[3]) - (box[1] + box[3])) / 2 * metre]
        grow_by = [float((box[i + 2] - box[i]) / (now[i + 2] - now[i])) for i in (0, 1)]
        row = {'model': name, 'outline': outlines, 'box': pixels(box), 'built_box': pixels(now),
               'edge_error_px': pixels(off), 'move_m': [round(m, 3) for m in move],
               'resize': [round(g, 3) for g in grow_by], 'depth_error': round(apart, 3),
               'depth_from': 'floor contact' if exact else 'depth map',
               'overlap': round(float((target & built).sum() / (target | built).sum()), 3)}
        judged.append(row)
        if np.abs(off).max() > limits['edge'] * seen.shape[1]:
            findings.append({**row, 'fault': (
                f'its outline is out of place: move it {say(move[0], "right", "left")} and '
                f'{say(move[1], "up", "down")}, width x {grow_by[0]:.2f}, height x {grow_by[1]:.2f}')})
        if abs(apart) > limits['depth' if exact else 'map_depth']:
            findings.append({**row, 'fault': f'is {abs(apart):.0%} too '
                                             f'{"far" if apart > 0 else "near"} from the camera'})
    for index, item in enumerate(items):
        if index not in claimed:
            findings.append({'item': item['name'], 'entry': index, 'box': item['box'],
                             'fault': 'is measured in the picture, but no model names it'})

    error = np.log(np.where(np.isfinite(depth), depth, 1e6) / np.maximum(wanted, 1e-6))
    steady = (wanted > 0) & ~grow(steps_in(depth) | steps_in(wanted), 2)
    limit = math.log(1 + limits['map_depth'])
    shared = np.zeros(seen.shape, dtype=bool)
    for sign, words in ((1, 'further than the picture: a part is missing or too far back'),
                        (-1, 'nearer than the picture: a part is extra or too near')):
        for spots in areas(steady & (error * sign > limit)):
            if len(spots) < SMALLEST_AREA * seen.size:
                break
            area = np.zeros(seen.shape, dtype=bool)
            area[spots[:, 0], spots[:, 1]] = True
            shared |= area
            index, count = np.unique(seen[area], return_counts=True)
            order = index[np.argsort(-count)][:3]
            findings.append({
                'area': pixels(edges(area)), 'share': round(len(spots) / seen.size, 4),
                'built': [names[i] if i >= 0 else 'nothing' for i in order],
                'pictured': [items[e]['name'] for e in range(len(items))
                             if (masks[e] & area).sum() > 0.3 * min(masks[e].sum(), len(spots))],
                'fault': f'the built scene is {words}'})
    return findings, judged, overall, shown, shared


def say(metres, positive, negative):
    return f'{abs(metres):.2f} m {positive if metres >= 0 else negative}'


def draw(path, picture, shown, shared):
    out = picture[..., :3] * 0.6
    out[rim(shared)] = (1.0, 0.9, 0.0)
    for target, built in shown:
        out[rim(built)] = (1.0, 0.1, 0.1)
        out[rim(target)] = (0.1, 1.0, 0.2)
    write_image(path, out)


def run(args):
    with open(args.scene, encoding='utf-8') as handle:
        listed = json.load(handle).get('models', [])
    with open(os.path.join(args.measured, 'camera.json'), encoding='utf-8') as handle:
        spec = json.load(handle)
    with open(os.path.join(args.measured, 'measured.json'), encoding='utf-8') as handle:
        items = json.load(handle)['items']
    models, names, parts, findings = [], [], [], []
    for model, name, mesh in audit_scene.load_models(listed, os.path.dirname(args.scene)):
        if mesh is None:
            findings.append({'model': name, 'fault': 'has no mesh'})
            continue
        models.append(model)
        names.append(name)
        parts.append((name, mesh))
    if not parts:
        raise SystemExit(f'{args.scene} places no mesh')
    seen, depth = look(parts, spec, args.width)
    masks = [read_image(os.path.join(args.measured, item['mask']), seen.shape)[..., 0] > 0.5
             for item in items]
    with np.load(os.path.join(args.measured, 'depth.npz')) as stored:
        wanted = sample(stored['depth'].astype(float), seen.shape)
    more, judged, overall, shown, shared = compare(
        models, names, seen, depth, items, masks, wanted, spec,
        {'edge': args.edge, 'depth': args.depth, 'map_depth': args.map_depth})
    findings += more
    if not any('measured' in model for model in models):
        findings.append({'fault': 'no model names a "measured" entry, so no part was compared'})
    os.makedirs(args.out, exist_ok=True)
    result = {
        'depth_scale': round(overall, 3), 'compared': judged,
        'not_linked': [n for n, m in zip(names, models) if 'measured' not in m],
        'findings': findings}
    with open(os.path.join(args.out, 'compare.json'), 'w', encoding='utf-8') as handle:
        json.dump(result, handle, indent=1)
        handle.write('\n')
    draw(os.path.join(args.out, 'overlay.png'), read_image(args.picture, seen.shape), shown, shared)
    return result


def report(result, out):
    print(f'COMPARE {len(result["compared"])} parts or groups compared, '
          f'{len(result["not_linked"])} parts with no measured entry, '
          f'{len(result["findings"])} findings')
    if abs(result['depth_scale'] - 1) > 0.1:
        print(f'COMPARE the built scene is {result["depth_scale"]} times as deep as the measured '
              'picture: check the length that gave the picture its scale')
    for finding in result['findings']:
        where = finding.get('model') or finding.get('item') or finding.get('area') or 'scene'
        print(f'COMPARE {where}: {finding["fault"]}')
    print(f'COMPARE written: {os.path.join(out, "compare.json")} and overlay.png')


def selftest():
    """Compares a small room with itself, then with one change at a time."""
    spec = {'width': 960, 'height': 540, 'sensor_width': 36.0,
            'camera': {'pos': [0, -6, 1.7], 'target': [0.6, 4, 1.3], 'lens': 26, 'roll': 2.0}}
    solids = {'floor': ([-4, -7, -0.1], [4, 6, 0]), 'wall': ([-4, 6, 0], [4, 6.1, 4]),
              'crate': ([-1.6, 1, 0], [-0.8, 1.8, 0.8]), 'lamp': ([0.8, 2, 1.6], [1.1, 2.3, 2.2]),
              'post': ([2.2, 3, 0], [2.5, 3.3, 3.5])}
    links = {'crate': 0, 'lamp': 1, 'post': 2}
    limits = {'edge': 0.01, 'depth': 0.12, 'map_depth': 0.3}

    def view(changes=None, width=240):
        named = {**solids, **(changes or {})}
        named = {n: box for n, box in named.items() if box}
        seen, depth = look([(n, audit_scene.box_mesh(*box)) for n, box in named.items()], spec, width)
        return list(named), seen, depth

    names, seen, depth = view()
    masks = [seen == names.index(n) for n in links]
    items = [{'name': n, 'box': [0, 0, 1, 1], 'mask': f'masks/{i}.png', 'distance': 0,
              'distance_from': 'depth map'} for n, i in links.items()]
    items[0].update(distance=float(np.median(depth[masks[0]])), distance_from='floor contact')

    def judge(changes=None, links=links, flat=None):
        names, seen, built = view(changes)
        models = [{'measured': links[n]} if n in links else {} for n in names]
        return compare(models, names, seen, built, items, masks, depth / 3 if flat is None else flat,
                       spec, limits)

    findings, judged, overall, _, _ = judge()
    assert not findings, f'a true build failed: {findings}'
    assert len(judged) == 3 and abs(overall - 3) < 1e-6, (judged, overall)
    assert min(row['overlap'] for row in judged) > 0.99, judged

    def broken(changes, words, about=None, **more):
        faults = judge(changes, **more)[0]
        assert any(words in f['fault'] and about in (None, f.get('model'), f.get('item'))
                   for f in faults), f'no "{words}" about {about} in {faults}'
        return faults

    moved = broken({'lamp': ([0.6, 2, 1.6], [0.9, 2.3, 2.2])}, 'm right', 'lamp')
    assert len(moved) == 1 and abs(moved[0]['move_m'][0] - 0.2) < 0.03, f'one moved lamp gave {moved}'
    raised = broken({'lamp': ([0.8, 2, 1.8], [1.1, 2.3, 2.4])}, 'm down', 'lamp')
    assert abs(raised[0]['move_m'][1] + 0.2) < 0.03, raised
    grown = broken({'lamp': ([0.8, 2, 1.6], [1.1, 2.3, 2.5])}, 'out of place', 'lamp')
    assert abs(grown[0]['resize'][1] - 2 / 3) < 0.05, grown
    broken({'lamp': None}, 'no model names it', 'lamp')
    broken({'lamp': ([0.8, 2, -3], [1.1, 2.3, -2])}, 'does not show', 'lamp')
    broken({'screen': ([0.3, 1, 0], [0.9, 1.1, 3]), 'strip': ([0.9, 1, 0], [1.6, 1.1, 3])},
           'screen shows there', 'lamp')
    # A floor contact outranks a depth map that is wrong at that part.
    wrong = depth / 3 * np.where(masks[0], 1.2, 1.0)
    assert not judge(flat=wrong)[0], 'the depth map was believed over the floor contact'
    # Depth is measured along the view, so a wall square to it has one depth.
    level = {**spec, 'camera': {'pos': [0, -6, 1.7], 'target': [0, 4, 1.7], 'lens': 26}}
    _, flat = look([('wall', audit_scene.box_mesh(*solids['wall']))], level, 120)
    assert abs(np.nanmin(flat) - 12) < 1e-4 and abs(np.nanmax(flat) - 12) < 1e-4, np.nanmax(flat)
    # The same outline from further away is a larger part at the wrong distance.
    eye = np.array(spec['camera']['pos'], dtype=float)
    behind = {'crate': [(eye + 1.3 * (np.array(p) - eye)).tolist() for p in solids['crate']]}
    broken(behind, 'too far from the camera', 'crate')
    broken({'wall': None}, 'missing or too far back')
    broken({'block': ([-3.5, 2, 0], [-2, 4, 3])}, 'extra or too near')
    broken(None, 'not in measured.json', 'crate', links={**links, 'crate': 9})
    both = judge(links={**links, 'wall': 2})[0]
    assert any(f.get('model') == 'wall + post' for f in both), f'a shared entry was not joined: {both}'

    selftest_files(spec, solids, links, items, masks, depth)
    print('SELFTEST compare_scene ok')


def selftest_files(spec, solids, links, items, masks, depth):
    """Reads a real scene, picture and outlines, and writes the results."""
    folder = tempfile.mkdtemp()
    at = lambda *parts: os.path.join(folder, *parts)
    os.makedirs(at('measure', 'masks'))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for name, (lo, hi) in solids.items():
        size = np.subtract(hi, lo)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(np.add(lo, hi) / 2).tolist())
        bpy.context.object.name, bpy.context.object.scale = name, size.tolist()
    bpy.ops.export_scene.gltf(filepath=at('scene.glb'))
    models = [{'name': n, 'file': 'scene.glb', 'node': n,
               **({'measured': links[n]} if n in links else {})} for n in solids]
    for name, data in (('scene.json', {'models': models}), ('measure/camera.json', spec),
                       ('measure/measured.json', {'items': items})):
        with open(at(name), 'w', encoding='utf-8') as handle:
            json.dump(data, handle)
    np.savez(at('measure', 'depth.npz'), depth=np.where(np.isfinite(depth), depth, 0))
    for item, mask in zip(items, masks):
        write_image(at('measure', item['mask']), np.repeat(mask[..., None], 3, axis=2))
    write_image(at('concept.png'), np.full((*depth.shape, 3), 0.5))
    assert np.allclose(read_image(at('concept.png'), depth.shape)[..., :3], 0.5, atol=0.01)
    args = argparse.Namespace(scene=at('scene.json'), measured=at('measure'), out=at('out'),
                              picture=at('concept.png'), width=240, edge=0.01, depth=0.12,
                              map_depth=0.3)
    result = run(args)
    assert not result['findings'] and len(result['compared']) == 3, result
    assert result['not_linked'] == ['floor', 'wall'], result
    drawn = read_image(at('out', 'overlay.png'), depth.shape)
    green = (drawn[..., 1] > 0.9) & (drawn[..., 0] < 0.3)
    assert (green & masks[0]).any(), 'the overlay does not show the outline of the crate'
    for model in models:
        model.pop('measured', None)
    with open(at('scene.json'), 'w', encoding='utf-8') as handle:
        json.dump({'models': models}, handle)
    assert any('no part was compared' in f['fault'] for f in run(args)['findings'])


def main():
    args = parse()
    if args.selftest:
        selftest()
        return
    result = run(args)
    report(result, args.out)
    if result['findings']:
        sys.exit(1)


if __name__ == '__main__':
    main()
