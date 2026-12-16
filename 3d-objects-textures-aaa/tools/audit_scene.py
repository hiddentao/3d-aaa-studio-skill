"""Audits a scene's placed meshes for the faults that make a final frame read
as a mock-up: a card standing in for a solid object, a mesh too thin to have
volume, two props whose boxes interpenetrate, an item that nothing holds, and
a support declaration its geometry contradicts.

    blender -b --factory-startup --python tools/audit_scene.py -- scene.json
    blender -b --factory-startup --python tools/audit_scene.py -- --dir models/
    blender -b --factory-startup --python tools/audit_scene.py -- --selftest

scene.json:
{
  "allow_cards": {"chart": "a printed paper chart"},
  "touch": [{"models": ["crate-a", "crate-b"],
             "reason": "the lid rests on the crate"}],
  "floor": 0.0,
  "allow_air": ["dinghy"],
  "require_concept": true,
  "invented": {"stool": "the author asked for a repair stool not in the concept"},
  "models": [
    {"name": "bench", "file": "bench.glb", "at": [1.2, -2.0, 0.0],
     "support": "floor", "concept": "concept-main.png: bench under the window"},
    {"name": "boot", "file": "boot.glb", "at": [1.3, -2.1, 0.45],
     "support": "bench"},
    {"name": "lantern", "file": "lantern.glb", "at": [4.0, 2.8, 2.2],
     "support": "suspended"},
    {"name": "chart", "file": "chart.glb", "at": [4.0, 2.8, 1.8],
     "support": "wall", "allowed_card": "a printed paper chart"}
  ]
}

A model under eight triangles, or thinner than 1% of its longest side, is a
card unless it names its reason. Two boxes that share more than 0.1% of the
smaller volume fail unless their pair is declared in "touch" with a reason; a
bare pair is a declaration without one, and the fault says so. Each model names
its support: "floor", "wall", "suspended", or the name of another model. A
floor support must meet the floor within 3 cm and not sink more than 1 cm into
it; a named support must share that model's footprint and meet its top within
the same 3 cm, and sink no more than 1 cm; a wall or suspended model must not
rest on the floor or on another model; a wall has no box in the scene, so its
declaration is checked only against the floor and the other models. A model
with no "support" gets one derived from the geometry, which the report lists
under "derived"; a model that no support claims fails. "allow_air" names an
item exempted from the support check when it gives no declaration of its own,
the older way a scene declared a suspended fixture or a shelf prop. "at" is
the model's placement in world metres; without it the model is audited at the
origin. With "require_concept": true, each model must also name its "concept"
source (the picture and the region that show the item in place) or appear in
"invented" with the author's recorded reason. --dir checks the models only for
cards, since it places every one at the origin. Prints the findings as JSON
and exits 1 when any is found.
"""
import argparse
import glob
import json
import os
import sys

import bpy
from mathutils import Vector

# An item rests when its lowest point is this close to its support's surface.
CONTACT_TOLERANCE = 0.03
# A hard item sunk into a surface by more than this is a fault.
SINK_TOLERANCE = 0.01
# Two boxes may share this share of the smaller volume before the audit calls
# it an overlap; beyond it, the pair needs a declared reason.
OVERLAP_SHARE = 0.001


def parse():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(prog='audit_scene.py')
    ap.add_argument('scene', nargs='?', help='scene JSON described in the docstring')
    ap.add_argument('--dir', help='a folder of .glb models, each one model')
    ap.add_argument('--selftest', action='store_true', help='check the rules on synthetic boxes')
    return ap.parse_args(argv)


def measure(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    meshes = [o for o in bpy.data.objects if o.type == 'MESH']
    triangles = 0
    for o in meshes:
        o.data.calc_loop_triangles()
        triangles += len(o.data.loop_triangles)
    points = [o.matrix_world @ Vector(corner) for o in meshes for corner in o.bound_box]
    if not points:
        return None
    lo = [min(p[i] for p in points) for i in range(3)]
    hi = [max(p[i] for p in points) for i in range(3)]
    return triangles, lo, hi


def volume(lo, hi):
    return max(0.0, hi[0] - lo[0]) * max(0.0, hi[1] - lo[1]) * max(0.0, hi[2] - lo[2])


def intersection(a_lo, a_hi, b_lo, b_hi):
    return (
        max(0.0, min(a_hi[0], b_hi[0]) - max(a_lo[0], b_lo[0]))
        * max(0.0, min(a_hi[1], b_hi[1]) - max(a_lo[1], b_lo[1]))
        * max(0.0, min(a_hi[2], b_hi[2]) - max(a_lo[2], b_lo[2]))
    )


def shares_footprint(a_lo, a_hi, b_lo, b_hi):
    """True when the two boxes overlap on both floor axes."""
    return (min(a_hi[0], b_hi[0]) > max(a_lo[0], b_lo[0])
            and min(a_hi[1], b_hi[1]) > max(a_lo[1], b_lo[1]))


def holder_under(entry, placed):
    """The item whose top surface meets the entry's lowest point."""
    holder = None
    for other in placed:
        if other is entry:
            continue
        gap = entry['lo'][2] - other['hi'][2]
        if not (-SINK_TOLERANCE <= gap <= CONTACT_TOLERANCE):
            continue
        if not shares_footprint(entry['lo'], entry['hi'], other['lo'], other['hi']):
            continue
        if holder is None or other['hi'][2] > holder['hi'][2]:
            holder = other
    return holder


def derive_support(entry, placed, floor):
    """The support the geometry proves, or None when nothing holds the item."""
    if floor is not None and entry['lo'][2] <= floor + CONTACT_TOLERANCE:
        return 'floor'
    holder = holder_under(entry, placed)
    return holder['name'] if holder else None


def check_support(entry, placed, floor):
    """The fault its declared support contradicts, or None when it holds."""
    support = entry['support']
    bottom = entry['lo'][2]
    if support == 'floor':
        if floor is None:
            return 'names the floor as support, but the scene gives no floor'
        gap = bottom - floor
        if gap > CONTACT_TOLERANCE:
            return f'names the floor as support, but floats {round(gap * 1000)} mm above it'
        if gap < -SINK_TOLERANCE:
            return f'names the floor as support, but sinks {round(-gap * 1000)} mm into it'
        return None
    if support in ('wall', 'suspended'):
        if floor is not None and bottom <= floor + CONTACT_TOLERANCE:
            return f'names {support} as support, but rests on the floor'
        holder = holder_under(entry, placed)
        if holder is not None:
            return f'names {support} as support, but rests on {holder["name"]}'
        return None
    if support == entry['name']:
        return 'names itself as support'
    holders = [o for o in placed if o['name'] == support]
    if not holders:
        return f'names a support "{support}", which is not a placed model'
    holder = holders[0]
    if not shares_footprint(entry['lo'], entry['hi'], holder['lo'], holder['hi']):
        return f'names a support "{support}", but shares no footprint with it'
    gap = bottom - holder['hi'][2]
    if gap > CONTACT_TOLERANCE:
        return f'names a support "{support}", but floats {round(gap * 1000)} mm above it'
    if gap < -SINK_TOLERANCE:
        return f'names a support "{support}", but sinks {round(-gap * 1000)} mm into it'
    return None


def audit(entries, touch, floor):
    """Judges the placement rules over measured boxes.

    Each entry carries its name, its world bounds, whether it is audited as a
    solid, its declared support and whether the scene exempts it. Returns the
    findings and the supports the geometry supplied for undeclared models.
    """
    findings = []
    derived = {}
    placed = [e for e in entries if e['audited']]

    for entry in placed:
        if entry['support'] is None and not entry['exempt']:
            guess = derive_support(entry, placed, floor)
            derived[entry['name']] = guess or 'none'
            if guess is None:
                findings.append({
                    'model': entry['name'],
                    'fault': 'nothing holds it: name its support as floor, wall, '
                             'suspended or the model it rests on'})
                continue
            entry['support'] = guess
            entry['support_derived'] = True
        if entry['support'] is None:
            continue
        fault = check_support(entry, placed, floor)
        if fault:
            findings.append({'model': entry['name'], 'fault': fault,
                             'derived': entry.get('support_derived', False)})

    for i in range(len(placed)):
        for j in range(i + 1, len(placed)):
            left, right = placed[i], placed[j]
            overlap = intersection(left['lo'], left['hi'], right['lo'], right['hi'])
            smaller = min(volume(left['lo'], left['hi']), volume(right['lo'], right['hi']))
            if smaller <= 0 or overlap / smaller <= OVERLAP_SHARE:
                continue
            key = tuple(sorted((left['name'], right['name'])))
            if key in touch and touch[key]:
                continue
            fault = f'interpenetrate ({round(overlap / smaller * 100, 3)}% of the smaller box)'
            if key in touch:
                fault += '; the touch pair needs a reason'
            findings.append({'models': list(key), 'fault': fault})

    return findings, derived


def check_concept_sources(models, invented):
    """Fails each model with no concept source and no authored invented reason."""
    findings = []
    for model in models:
        name = model.get('name', os.path.basename(model.get('file', '')))
        concept = model.get('concept')
        if isinstance(concept, str) and concept.strip():
            continue
        if name in invented:
            reason = invented[name]
            if isinstance(reason, str) and reason.strip():
                continue
            findings.append({'model': name,
                             'fault': 'is listed as invented, but the entry gives no reason'})
            continue
        findings.append({'model': name,
                         'fault': 'has no concept source and no invented reason'})
    return findings


def parse_touch(entries):
    """Maps a sorted model pair to its reason, or to None when it gives none."""
    touch = {}
    for entry in entries:
        reason = None
        if isinstance(entry, dict):
            pair = entry.get('models') or entry.get('pair')
            reason = entry.get('reason')
        else:
            pair = entry[:2]
            reason = entry[2] if len(entry) > 2 else None
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise SystemExit(f'touch entry {entry!r} needs two model names')
        touch[tuple(sorted(pair))] = reason
    return touch


def selftest():
    """Exercises the overlap and support rules on boxes with known answers."""

    def model(name, lo, hi, support=None, exempt=False, audited=True):
        return {'name': name, 'lo': list(lo), 'hi': list(hi), 'support': support,
                'exempt': exempt, 'audited': audited}

    def run(entries, touch=None, floor=0.0):
        copies = [dict(e, lo=list(e['lo']), hi=list(e['hi'])) for e in entries]
        return audit(copies, touch or {}, floor)

    solid = model('solid', [0, 0, 0], [1, 1, 1], support='floor')
    nudged = model('nudged', [0.95, 0, 0], [1.95, 1, 1], support='floor')
    findings, _ = run([solid, nudged])
    assert any('interpenetrate' in f['fault'] for f in findings), 'a 5% overlap passed'
    findings, _ = run([solid, nudged], {('nudged', 'solid'): 'the lid rests on it'})
    assert not findings, 'a reasoned touch failed'
    findings, _ = run([solid, nudged], {('nudged', 'solid'): None})
    assert any('needs a reason' in f['fault'] for f in findings), 'a bare touch passed'

    edge = model('edge', [0.9995, 0, 0], [1.9995, 1, 1], support='floor')
    findings, _ = run([solid, edge])
    assert not findings, 'an overlap inside the tolerance failed'

    findings, _ = run([model('air', [0, 0, 0.2], [1, 1, 1], support='floor')])
    assert any('floats' in f['fault'] for f in findings), 'a floating floor item passed'
    findings, _ = run([model('sunk', [0, 0, -0.02], [1, 1, 1], support='floor')])
    assert any('sinks' in f['fault'] for f in findings), 'a sunk floor item passed'

    bench = model('bench', [0, 0, 0], [2, 1, 0.5], support='floor')
    boot = model('boot', [0.5, 0.2, 0.5], [1, 0.6, 0.8], support='bench')
    findings, _ = run([bench, boot])
    assert not findings, 'a boot on its bench failed'
    findings, _ = run([bench, model('boot', [0.5, 0.2, 0.6], [1, 0.6, 0.9],
                                    support='bench')])
    assert any('floats' in f['fault'] for f in findings), 'a boot above its bench passed'
    findings, _ = run([bench, model('boot', [0.5, 0.2, 0.5], [1, 0.6, 0.8],
                                    support='nope')])
    assert any('not a placed model' in f['fault'] for f in findings), 'a missing holder passed'

    findings, _ = run([model('lamp', [0, 0, 1], [0.2, 0.2, 1.2], support='suspended')])
    assert not findings, 'a suspended lamp failed'
    findings, _ = run([model('lamp', [0, 0, 0], [0.2, 0.2, 0.2], support='suspended')])
    assert any('rests on the floor' in f['fault'] for f in findings), 'a floor lamp passed as suspended'
    findings, _ = run([model('frame', [0, 0, 1], [0.5, 0.05, 1.4], support='wall')])
    assert not findings, 'a wall item failed'

    findings, derived = run([model('crate', [0, 0, 0.5], [1, 1, 1.5])])
    assert derived['crate'] == 'none' and any('nothing holds it' in f['fault'] for f in findings), \
        'an undeclared floating item passed'
    findings, derived = run([model('crate', [0, 0, 0], [1, 1, 1])])
    assert derived['crate'] == 'floor' and not findings, 'an undeclared floor item did not derive'
    findings, derived = run([bench, model('boot', [0.5, 0.2, 0.5], [1, 0.6, 0.8])])
    assert derived['boot'] == 'bench' and not findings, 'an undeclared stack did not derive'
    findings, derived = run([model('dinghy', [0, 0, 1], [1, 1, 1.2], exempt=True)])
    assert not findings and not derived, 'an allow_air item was not exempt'

    sourced = [{'name': 'bench', 'concept': 'concept-main.png: under the window'}]
    assert not check_concept_sources(sourced, {}), 'a sourced model failed'
    findings = check_concept_sources([{'name': 'stool'}], {})
    assert findings and 'no concept source' in findings[0]['fault'], 'an unsourced model passed'
    findings = check_concept_sources([{'name': 'stool'}], {'stool': 'the author asked for it'})
    assert not findings, 'a reasoned invented model failed'
    findings = check_concept_sources([{'name': 'stool'}], {'stool': ''})
    assert findings and 'no reason' in findings[0]['fault'], 'a bare invented entry passed'

    print('SELFTEST audit_scene ok')


def main():
    args = parse()
    if args.selftest:
        selftest()
        return
    allow_cards = {}
    touch = {}
    models = []
    floor = None
    allow_air = set()
    require_concept = False
    invented = {}
    if args.dir:
        for path in sorted(glob.glob(os.path.join(args.dir, '*.glb'))):
            models.append({'name': os.path.basename(path), 'file': path})
    else:
        if not args.scene:
            raise SystemExit('give a scene JSON or --dir')
        with open(args.scene, encoding='utf-8') as handle:
            scene = json.load(handle)
        allow_cards = scene.get('allow_cards', {})
        touch = parse_touch(scene.get('touch', []))
        floor = scene.get('floor')
        allow_air = set(scene.get('allow_air', []))
        require_concept = bool(scene.get('require_concept', False))
        invented = scene.get('invented', {})
        models = scene.get('models', [])

    findings = []
    entries = []
    for model in models:
        name = model.get('name', os.path.basename(model['file']))
        reason = model.get('allowed_card') or allow_cards.get(name)
        measured = measure(model['file'])
        if measured is None:
            findings.append({'model': name, 'fault': 'no mesh'})
            continue
        triangles, lo, hi = measured
        at = model.get('at', [0.0, 0.0, 0.0])
        lo = [lo[i] + at[i] for i in range(3)]
        hi = [hi[i] + at[i] for i in range(3)]
        allowed = reason is not None
        if triangles < 8 and not allowed:
            findings.append({'model': name, 'fault': f'{triangles} triangles is a card',
                             'reason': reason})
        extent = [hi[i] - lo[i] for i in range(3)]
        longest = max(extent)
        thinnest = min(extent)
        if not allowed and longest > 0 and thinnest / longest < 0.01:
            findings.append({'model': name,
                             'fault': f'a flat card {round(thinnest * 1000)} mm thick for {round(longest * 1000)} mm',
                             'reason': reason})
        support = model.get('support')
        if support is not None and not isinstance(support, str):
            findings.append({'model': name,
                             'fault': 'support must be "floor", "wall", "suspended" or a model name'})
            support = None
        entries.append({'name': name, 'lo': lo, 'hi': hi,
                        'audited': not allowed and not args.dir,
                        'support': support, 'exempt': name in allow_air})

    if require_concept and not args.dir:
        findings.extend(check_concept_sources(models, invented))
    placed_findings, derived = audit(entries, touch, floor)
    report = {'models': len(models), 'findings': findings + placed_findings}
    if derived:
        report['derived'] = derived
    print('AUDIT ' + json.dumps(report))
    if report['findings']:
        sys.exit(1)


if __name__ == '__main__':
    main()
