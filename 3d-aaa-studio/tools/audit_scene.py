"""Audits a scene's placed meshes for the faults that make a final frame read
as a mock-up: a card standing in for a solid object, a mesh too thin to have
volume, two props whose meshes interpenetrate, an item that nothing holds, a
support declaration its geometry contradicts, and a part whose connections are
missing, loose or never reach the ground.

    blender -b --factory-startup --python tools/audit_scene.py -- scene.json
    blender -b --factory-startup --python tools/audit_scene.py -- --dir models/
    blender -b --factory-startup --python tools/audit_scene.py -- --selftest

scene.json:
{
  "allow_cards": {"chart": "a printed paper chart"},
  "touch": [{"models": ["crate-a", "crate-b"],
             "reason": "the lid rests on the crate"}],
  "floor": 0.0,
  "require_connections": true,
  "connection_tolerance": 0.001,
  "anchors": {"north wall": "the room shell is not in this file"},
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
     "support": "wall", "allowed_card": "a printed paper chart"},
    {"name": "rail", "file": "scene.glb", "node": "rail-1",
     "connections": [
       {"at": [0.0, 1.0, 0.9], "how": "inserted into", "to": "post-1",
        "depth": 0.04},
       {"at": [2.0, 1.0, 0.9], "free": "the broken end in the concept"}]}
  ]
}

A model under eight triangles, or a sheet thinner than 1% of its length and 2%
of its width, is a card unless it names its reason. "node" takes one named object, with its
children, out of a file that holds several, so a whole exported scene is
audited part by part. Two models whose boxes share more than 0.1% of the
smaller volume, and whose meshes cross or sit one inside the other, fail unless
they are connected or their pair is declared in "touch" with a reason; a bare
pair is a declaration without one, and the fault says so. Each model names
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
origin. A "file" path counts from the current folder or from the scene file. With "require_concept": true, each model must also name its "concept"
source (the picture and the region that show the item in place) or appear in
"invented" with the author's recorded reason. --dir checks the models only for
cards, since it places every one at the origin. Prints the findings as JSON
and exits 1 when any is found.

Connections work for any part of any scene: a beam, pipe, cable, shelf, chair
leg, branch or held object. Each one gives the world point "at" on the part,
what it connects "to" (a model, "floor" or an anchor) and "how":
  rests on       the point is not above the part's middle
  hangs from     the point is not below the part's middle
  leans against  steadies the part, which needs another connection to hold it
  fixed to       flush at any side: nailed, glued, bolted, tied, held
  inserted into  the end sits "depth" metres inside the target, measured from
                 the point back toward the part's middle; with "depth": 0 the
                 end sits in an opening of the target, touching its side
                 without cutting into it
An end meant to touch nothing gives "free" with its reason. A part that nothing
holds, such as a bird in flight, gives "free" on the model itself. A model with
connections is judged by them on its real mesh, and its "support" is not read.
The check fails a missing target, a point that is not on the part, a gap or an
overlap past "connection_tolerance", a wrong insertion depth, and a long part
with an end that is neither connected nor free. Every part must also reach the
floor or an anchor through the parts that hold it, so a group that floats
together fails. "anchors" names what holds the scene up, with the reason; an
anchor with no model in the scene cannot be measured, and the report lists its
connections under "unmeasured". An overlap is measured between closed meshes;
leaf cards and open cloth are not solids. With "require_connections": true, a part that
declares no connection fails.
"""
import argparse
import glob
import json
import os
import sys
import tempfile
import time

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

# An item rests when its lowest point is this close to its support's surface.
CONTACT_TOLERANCE = 0.03
# A hard item sunk into a surface by more than this is a fault.
SINK_TOLERANCE = 0.01
# A sheet thinner than this share of its length has no volume of its own.
CARD_SHARE = 0.01
# A triangle side this long needs more precision than the search tree has.
LONG_SIDE = 1.0
# Two boxes may share this share of the smaller volume before the audit calls
# it an overlap; beyond it, the pair needs a declared reason.
OVERLAP_SHARE = 0.001

HOW = ('rests on', 'hangs from', 'leans against', 'fixed to', 'inserted into')
# The gap, overlap or depth error a connection may show, unless the scene says
# otherwise.
CONNECTION_TOLERANCE = 0.001
# A declared point further than this from its part describes another place.
POINT_REACH = 0.03
# A part this many times longer than it is wide has two ends to account for.
LONG_PART = 5
# A connection covers an end when it lies within this share of the length.
END_SHARE = 0.15
# Surface points tested when two meshes cross, enough to find the deepest one.
OVERLAP_SAMPLES = 3000
# Directions that line up with no common edge or face, so a ray rarely grazes.
RAYS = [Vector(d).normalized() for d in
        ((0.31, 0.17, 0.94), (-0.83, 0.41, 0.37), (0.23, -0.91, -0.35))]


def parse():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
    ap = argparse.ArgumentParser(prog='audit_scene.py')
    ap.add_argument('scene', nargs='?', help='scene JSON described in the docstring')
    ap.add_argument('--dir', help='a folder of .glb models, each one model')
    ap.add_argument('--selftest', action='store_true', help='check the rules on synthetic boxes')
    return ap.parse_args(argv)


class Mesh:
    """World-space triangles of one placed model, with the queries on them."""

    def __init__(self, points, triangles):
        self.points = np.asarray(points, dtype=float).reshape(-1, 3)
        self.triangles = np.asarray(triangles, dtype=int).reshape(-1, 3)
        self.lo = self.points.min(axis=0).tolist()
        self.hi = self.points.max(axis=0).tolist()
        self.middle = Vector((self.points.min(axis=0) + self.points.max(axis=0)) / 2)
        # A step past a surface that single-precision coordinates still resolve.
        self.step = max(1e-6, float(np.abs(self.points).max()) * 2e-6)
        corners = self.points[self.triangles]
        sides = np.linalg.norm(np.roll(corners, -1, axis=1) - corners, axis=2)
        self.long = corners[sides.max(axis=1) > LONG_SIDE]
        self._tree = None

    @property
    def tree(self):
        if self._tree is None:
            self._tree = BVHTree.FromPolygons(self.points.tolist(), self.triangles.tolist())
        return self._tree

    def nearest(self, point):
        """The closest surface point.

        The search tree works in single precision, which is millimetres out on
        a triangle many metres long, so the long ones nearby are measured again.
        """
        spot, _, _, distance = self.tree.find_nearest(point)
        if not len(self.long):
            return spot
        point = np.asarray(point, dtype=float)
        reach = distance + 0.01 * LONG_SIDE
        outside = np.maximum(self.long.min(axis=1) - point, point - self.long.max(axis=1))
        near = self.long[(outside <= reach).all(axis=1)]
        if not len(near):
            return spot
        exact = closest_on(near, point)
        return Vector(exact) if np.linalg.norm(exact - point) < distance else spot

    def crossings(self, origin, direction):
        """Every surface a ray meets, as distance and whether the ray leaves."""
        found, travelled, last = [], 0.0, None
        while True:
            hit, normal, index, distance = self.tree.ray_cast(origin, direction)
            if hit is None:
                return found
            travelled += distance
            if index != last:
                found.append((travelled, normal.dot(direction) > 0))
            last = index
            origin = hit + direction * self.step
            travelled += self.step

    def holds(self, point):
        """True when the point is inside the solid, overlapping shells included.

        The surface must close around the point both ways along most lines, so
        a leaf card or the open foot of a trunk does not count as a solid.
        """
        def leaves_solid(direction):
            return sum(1 if leaves else -1 for _, leaves in self.crossings(point, direction)) > 0

        return sum(leaves_solid(d) and leaves_solid(-d) for d in RAYS) >= 2

    def samples(self, lo, hi):
        """Points over the surface that lie inside the given box."""
        corners = self.points[self.triangles]
        near = ((corners.max(axis=1) >= lo) & (corners.min(axis=1) <= hi)).all(axis=1)
        corners = corners[near]
        if not len(corners):
            return corners.reshape(-1, 3)
        steps = max(2, int(np.sqrt(2 * OVERLAP_SAMPLES / len(corners))))
        weights = np.array([(i, j, steps - i - j) for i in range(steps + 1)
                            for j in range(steps + 1 - i)]) / steps
        points = np.einsum('wc,tcx->twx', weights, corners).reshape(-1, 3)
        return points[((points >= lo) & (points <= hi)).all(axis=1)]

    def ends(self):
        """The two end points and the length of a long part, or None."""
        centred = self.points - self.points.mean(axis=0)
        axes = np.linalg.eigh(centred.T @ centred)[1][:, ::-1]
        along = self.points @ axes
        extent = along.max(axis=0) - along.min(axis=0)
        if extent[0] < LONG_PART * extent[1:].max():
            return None
        reach = along[:, 0]
        slack = extent[0] * 0.02
        return extent[0], [Vector(self.points[mask].mean(axis=0)) for mask in
                           (reach <= reach.min() + slack, reach >= reach.max() - slack)]


def closest_on(corners, point):
    """The point on any of these triangles that lies closest to a point."""
    side = np.roll(corners, -1, axis=1) - corners
    away = point - corners
    length = np.maximum((side ** 2).sum(axis=2), 1e-30)
    along = np.clip((away * side).sum(axis=2) / length, 0, 1)
    on_sides = (corners + along[..., None] * side).reshape(-1, 3)
    normal = np.cross(side[:, 0], side[:, 1])
    size = (normal ** 2).sum(axis=1)
    over = (size > 0) & ((np.cross(side, away) * normal[:, None]).sum(axis=2) >= 0).all(axis=1)
    height = (away[over, 0] * normal[over]).sum(axis=1) / size[over]
    spots = np.concatenate([on_sides, point - height[:, None] * normal[over]])
    return spots[((spots - point) ** 2).sum(axis=1).argmin()]


def is_card(extent):
    """True when a box this size is a sheet: thin for its length and its width."""
    thin, wide, long = sorted(extent)
    return long > 0 and thin < CARD_SHARE * long and thin < 2 * CARD_SHARE * wide


def read_objects(path):
    """Every mesh in a file, with the names it can be picked by."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    # A skinned file would otherwise add the importer's own bone-shape mesh.
    bpy.ops.import_scene.gltf(filepath=path, disable_bone_shape=True)
    objects = []
    for o in bpy.data.objects:
        if o.type != 'MESH':
            continue
        o.data.calc_loop_triangles()
        names, parent = set(), o
        while parent:
            names.add(parent.name)
            parent = parent.parent
        points = np.empty(len(o.data.vertices) * 3)
        o.data.vertices.foreach_get('co', points)
        matrix = np.array(o.matrix_world)
        points = points.reshape(-1, 3) @ matrix[:3, :3].T + matrix[:3, 3]
        triangles = np.empty(len(o.data.loop_triangles) * 3, dtype=int)
        o.data.loop_triangles.foreach_get('vertices', triangles)
        objects.append((names, points, triangles.reshape(-1, 3)))
    return objects


def place(objects, node, at):
    """Joins the meshes of one model at its place, or None when it has none."""
    points, triangles, count = [], [], 0
    for names, own, faces in objects:
        if (node is None or node in names) and len(own):
            points.append(own + np.asarray(at, dtype=float))
            triangles.append(faces + count)
            count += len(own)
    return Mesh(np.concatenate(points), np.concatenate(triangles)) if points else None


def load_models(models, home=''):
    """Each listed model with its name and its placed mesh, or None for no mesh.

    A path is read from the current folder, then from the scene file's folder.
    """
    files = {}
    for model in models:
        path = model['file']
        if not os.path.exists(path):
            path = os.path.join(home, path)
        if path not in files:
            files[path] = read_objects(path)
        yield (model, model.get('name', os.path.basename(path)),
               place(files[path], model.get('node'), model.get('at', [0.0, 0.0, 0.0])))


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


def meshes_cross(left, right):
    """True when two solids share space: surfaces cross, or one holds the other."""
    if left.tree.overlap(right.tree):
        return True
    return any(outer.holds(Vector(point)) for outer, inner in ((left, right), (right, left))
               for point in inner.points[::max(1, len(inner.points) // 32)])


def deepest_overlap(left, right):
    """How far the surface of either solid reaches inside the other."""
    if not meshes_cross(left, right):
        return 0.0
    lo = np.maximum(left.lo, right.lo)
    hi = np.minimum(left.hi, right.hi)
    deepest = 0.0
    for outer, inner in ((left, right), (right, left)):
        for point in inner.samples(lo, hi):
            point = Vector(point)
            # The quick distance is never below the exact one, so a point it
            # puts no deeper than the last needs no more work.
            if outer.tree.find_nearest(point)[3] > deepest and outer.holds(point):
                deepest = max(deepest, (outer.nearest(point) - point).length)
    return deepest


def gap_near(part, target, point):
    """The smallest gap between two surfaces, walked to from a declared point."""
    on_part = part.nearest(point)
    gap = None
    for _ in range(24):
        on_target = target.nearest(on_part)
        closer = (on_target - on_part).length
        if gap is not None and gap - closer < 1e-6:
            break
        gap = closer
        step = part.nearest(on_target)
        if (step - point).length > POINT_REACH:
            break
        on_part = step
    return gap


def inserted_depth(part, target, point):
    """How far an end sits inside a solid, or None when it is not inside."""
    inward = part.middle - point
    if inward.length == 0 or not target.holds(point):
        return None
    out = [d for d, leaves in target.crossings(point, inward.normalized()) if leaves]
    return out[0] if out else None


def floor_mesh(floor, entries):
    """A slab whose top is the floor, wide and deep enough for every part."""
    lo = np.min([e['lo'] for e in entries], axis=0) - 1
    hi = np.max([e['hi'] for e in entries], axis=0) + 1
    return box_mesh([lo[0], lo[1], min(lo[2], floor - 1)], [hi[0], hi[1], floor])


def box_mesh(lo, hi):
    corners = [[(lo, hi)[(i >> axis) & 1][axis] for axis in range(3)] for i in range(8)]
    quads = ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5))
    return Mesh(corners, [t for a, b, c, d in quads for t in ((a, b, c), (a, c, d))])


def millimetres(metres):
    return f'{round(metres * 1000, 1):g} mm'


def check_connection(part, link, target, tolerance):
    """The fault of one measured connection, or None when it holds."""
    how, point = link['how'], Vector(link['at'])
    said = f'"{how} {link["to"]}"'
    away = (part.nearest(point) - point).length
    if away > POINT_REACH:
        return f'{said}: the point is {millimetres(away)} away from the part'
    if how == 'rests on' and point.z > part.middle.z + tolerance:
        return f'{said}: the point is above the middle of the part'
    if how == 'hangs from' and point.z < part.middle.z - tolerance:
        return f'{said}: the point is below the middle of the part'
    if how == 'inserted into' and link['depth']:
        depth = inserted_depth(part, target, point)
        if depth is None:
            gap = (target.nearest(point) - point).length
            return f'{said}: the end is outside it, {millimetres(gap)} from its surface'
        if abs(depth - link['depth']) > tolerance:
            return (f'{said}: the end is {millimetres(depth)} deep, '
                    f'not the {millimetres(link["depth"])} declared')
        return None
    gap = gap_near(part, target, point)
    if gap > tolerance:
        return f'{said}: a gap of {millimetres(gap)} separates them'
    return None


def read_link(link):
    """The fault in how a connection is written, or None."""
    at = link.get('at')
    if not (isinstance(at, (list, tuple)) and len(at) == 3):
        return 'has a connection with no "at" point'
    if 'free' in link:
        if not (isinstance(link['free'], str) and link['free'].strip()):
            return 'has a free end with no reason'
        return None
    if not link.get('to'):
        return 'has a connection that names no target and is not free'
    if link.get('how') not in HOW:
        return f'connects to {link["to"]} by "{link.get("how")}": use one of {", ".join(HOW)}'
    depth = link.get('depth')
    if link['how'] == 'inserted into' and (not isinstance(depth, (int, float)) or depth < 0):
        return f'is inserted into {link["to"]}, but gives no "depth"'
    return None


def loose_ends(entry, links):
    """The ends of a long part that no connection or free end accounts for."""
    ends = entry['mesh'].ends()
    if ends is None:
        return []
    length, points = ends
    marks = [Vector(link['at']) for link in links]
    return [p for p in points if all((p - m).length > length * END_SHARE for m in marks)]


def check_connections(entries, floor, anchors, tolerance, required):
    """Judges every declared connection, loose end and path to the ground."""
    findings, unmeasured, measured = [], [], 0
    solids = {e['name']: e['mesh'] for e in entries}
    if floor is not None and entries:
        solids['floor'] = floor_mesh(floor, entries)
    known = set(solids) | set(anchors)
    holders, inserted, joined = {}, set(), set()

    def fail(entry, fault, **detail):
        findings.append({'model': entry['name'], 'fault': fault, **detail})

    if required or any(e['connections'] for e in entries):
        names = [e['name'] for e in entries]
        for name in sorted({n for n in names if names.count(n) > 1}):
            findings.append({'model': name, 'fault': 'names two models, so a connection to it '
                                                     'is unclear'})
    for name, reason in anchors.items():
        if not (isinstance(reason, str) and reason.strip()):
            findings.append({'model': name, 'fault': 'is an anchor with no reason'})

    for entry in entries:
        name, links = entry['name'], entry['connections']
        if entry['free'] is not None:
            if not (isinstance(entry['free'], str) and entry['free'].strip()):
                fail(entry, 'is free, but gives no reason')
            holders[name] = {'floor'}
            continue
        if name in anchors:
            continue
        if not links:
            if required:
                fail(entry, 'declares no connection: say what holds it, or why it is free')
            continue
        held_by = holders.setdefault(name, set())
        sound = []
        for link in links:
            fault = read_link(link)
            if fault:
                fail(entry, fault)
                continue
            sound.append(link)
            if 'free' in link:
                continue
            to, how = link['to'], link['how']
            if to == name:
                fail(entry, 'connects to itself')
                continue
            if to not in known:
                fail(entry, f'connects to "{to}", which is not in the scene')
                continue
            if how != 'leans against':
                held_by.add(to)
            if to not in solids:
                unmeasured.append(f'{name} {how} {to}')
                continue
            measured += 1
            pair = tuple(sorted((name, to)))
            joined.add(pair)
            if link.get('depth'):
                inserted.add(pair)
            fault = check_connection(entry['mesh'], link, solids[to], tolerance)
            if fault:
                fail(entry, fault, at=list(link['at']))
        for end in loose_ends(entry, sound):
            fail(entry, 'has an end that is neither connected nor free',
                 at=[round(v, 3) for v in end])

    for left, right in sorted(joined - inserted):
        overlap = deepest_overlap(solids[left], solids[right])
        if overlap > tolerance:
            findings.append({'models': [left, right],
                             'fault': f'overlap by {millimetres(overlap)} where they connect'})

    # A part judged by its "support" already has its own finding when it floats.
    grounded = {'floor'} | set(anchors) | {e['name'] for e in entries if e['name'] not in holders}
    reached = True
    while reached:
        reached = {name for name, held in holders.items()
                   if name not in grounded and held & grounded}
        grounded |= reached
    for name in holders:
        if name not in grounded:
            findings.append({'model': name, 'fault': 'no chain of connections joins it to the '
                                                     'floor or an anchor'})
    return findings, {'measured': measured, 'unmeasured': unmeasured}, joined


def audit(entries, touch, floor, anchors=None, tolerance=CONNECTION_TOLERANCE, required=False):
    """Judges the placement rules over measured models.

    Each entry carries its name, its mesh and world bounds, whether it is
    audited as a solid, its declared support and connections, and whether the
    scene exempts it. Returns the findings, the supports the geometry supplied
    for undeclared models, and how many connections were measured.
    """
    derived = {}
    placed = [e for e in entries if e['audited']]
    anchors = anchors or {}
    findings, connections, joined = check_connections(entries, floor, anchors, tolerance, required)

    for entry in placed:
        if entry['connections'] or entry['free'] is not None or entry['name'] in anchors:
            continue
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
            if key in joined or touch.get(key) or not meshes_cross(left['mesh'], right['mesh']):
                continue
            fault = f'interpenetrate ({round(overlap / smaller * 100, 3)}% of the smaller box)'
            if key in touch:
                fault += '; the touch pair needs a reason'
            findings.append({'models': list(key), 'fault': fault})

    return findings, derived, connections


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


def selftest_connections(model):
    """Breaks a sound assembly one way at a time; each break must be named."""

    def link(at, how, to, **more):
        return {'at': at, 'how': how, 'to': to, **more}

    def run(entries, floor=0.0, anchors=None, required=True):
        findings, _, counts = audit([dict(e) for e in entries], {}, floor, anchors,
                                    required=required)
        return [f['fault'] for f in findings], counts

    def post(name, x, top=2.0, bottom=0.0):
        return model(name, [x, 0, bottom], [x + 0.2, 0.2, top],
                     connections=[link([x + 0.1, 0.1, bottom], 'rests on', 'floor'),
                                  link([x + 0.1, 0.1, top], 'fixed to', 'beam')])

    def beam(lo=2.0, right=None):
        return model('beam', [0, 0, lo], [3, 0.2, lo + 0.2], connections=[
            link([0.1, 0.1, lo], 'rests on', 'left'),
            right or link([2.9, 0.1, lo], 'rests on', 'right')])

    def lamp(top=2.0, how='hangs from', to='beam', x=1.5):
        return model('lamp', [x - 0.1, 0, top - 0.3], [x + 0.1, 0.2, top],
                     connections=[link([x, 0.1, top], how, to)])

    frame = [post('left', 0.0), post('right', 2.8), beam()]
    faults, counts = run(frame + [lamp()])
    assert not faults, f'a sound assembly failed: {faults}'
    assert counts['measured'] == 7 and not counts['unmeasured'], counts

    def broken(entries, words, **scene):
        faults, _ = run(entries, **scene)
        assert any(words in f for f in faults), f'no "{words}" in {faults}'

    broken(frame + [lamp(top=1.95)], 'a gap of 50 mm')
    broken(frame + [lamp(top=2.05)], 'overlap by 50 mm')
    broken(frame + [lamp(to='rafter')], 'not in the scene')
    broken(frame + [lamp(to='lamp')], 'connects to itself')
    broken(frame + [lamp(how='rests on')], 'above the middle')
    broken(frame + [model('cup', [1, 0, 2.2], [1.1, 0.1, 2.3],
                          connections=[link([1.05, 0.05, 2.2], 'hangs from', 'beam')])],
           'below the middle')
    broken(frame + [lamp(how='glued')], 'use one of')
    broken(frame + [model('lamp', [1, 0, 1], [1.2, 0.2, 1.2])], 'declares no connection')
    broken(frame + [model('lamp', [1, 0, 1.7], [1.2, 0.2, 2.0],
                          connections=[link([1.1, 0.1, 1.5], 'hangs from', 'beam')])],
           'away from the part')

    broken(frame + [lamp(), lamp(x=2)], 'names two models')
    sign = model('sign', [1, 0.2, 2], [1.4, 0.21, 2.2], audited=False,
                 connections=[link([1.2, 0.2, 2.1], 'fixed to', 'beam')])
    pin = model('pin', [1.2, 0.21, 2.1], [1.21, 0.22, 2.11],
                connections=[link([1.2, 0.21, 2.1], 'fixed to', 'sign')])
    assert not run(frame + [sign, pin])[0], 'a part fixed to a declared card failed'

    # One bearing leaves a long part with a loose end, unless it is free.
    single = model('beam', [0, 0, 2], [3, 0.2, 2.2],
                   connections=[link([0.1, 0.1, 2], 'rests on', 'left')])
    broken([post('left', 0.0), single], 'neither connected nor free')
    single['connections'].append({'at': [3, 0.1, 2.1], 'free': 'a broken end'})
    assert not run([post('left', 0.0), single])[0], 'a free end with a reason failed'
    single['connections'][1]['free'] = ''
    broken([post('left', 0.0), single], 'no reason')

    # Parts that hold only each other float, however well they fit.
    ring = [model('a', [0, 0, 1], [1, 1, 2], connections=[link([1, 0.5, 1.5], 'fixed to', 'b')]),
            model('b', [1, 0, 1], [2, 1, 2], connections=[link([1, 0.5, 1.5], 'fixed to', 'a')])]
    broken(ring, 'no chain of connections')
    assert not run(ring, anchors={'b': 'bolted to the hull'})[0], 'an anchored group failed'
    broken(ring, 'anchor with no reason', anchors={'b': ''})
    lean = model('plank', [0, 0, 0.5], [0.5, 0.1, 1.5],
                 connections=[link([0, 0.05, 1.4], 'leans against', 'wall')])
    broken([lean], 'no chain of connections', anchors={'wall': 'the shell is in another file'})
    lean['connections'].append(link([0.25, 0.05, 0.5], 'rests on', 'floor'))
    faults, counts = run([lean], floor=0.5, anchors={'wall': 'the shell is in another file'})
    assert not faults and counts['unmeasured'] == ['plank leans against wall'], (faults, counts)

    # An inserted end is measured along the part, not to the nearest face.
    def tenon(inside, **declared):
        end = 0.2 - inside
        return [model('left', [0, 0, 0], [0.2, 0.2, 2], connections=[
                    link([0.1, 0.1, 0], 'rests on', 'floor'),
                    {'at': [0.1, 0.1, 2], 'free': 'a post top'}]),
                model('beam', [end, 0.05, 1], [1.5, 0.15, 1.1], connections=[
                    link([end, 0.1, 1.05], 'inserted into', 'left', **declared),
                    {'at': [1.5, 0.1, 1.05], 'free': 'a cut end'}])]

    assert not run(tenon(0.06, depth=0.06))[0], 'a tenon at its declared depth failed'
    broken(tenon(0.06, depth=0.04), '60 mm deep')
    broken(tenon(-0.02, depth=0.04), 'outside it')
    broken(tenon(0.06), 'gives no "depth"')
    broken(tenon(0.06, depth=0), 'overlap by')

    # A sloping part is judged on its surface: its box covers the crate below
    # it, while the meshes stay apart.
    slope = model('brace', [0, 0, 0], [1, 1, 1], free='held by a moving hand')
    run_up = np.array([1.5, 0.0, 1.5])
    square = np.array([[0, 0, 0], [0.1, 0, -0.1], [0, 0.1, 0], [0.1, 0.1, -0.1]])
    points = np.concatenate([square + [0, 0, 0.5], square + run_up + [0, 0, 0.5]])
    slope['mesh'] = Mesh(points, box_mesh([0, 0, 0], [1, 1, 1]).triangles)
    slope['lo'], slope['hi'] = slope['mesh'].lo, slope['mesh'].hi
    crate = model('crate', [1, 0, 0], [1.4, 0.4, 0.6],
                  connections=[link([1.2, 0.2, 0], 'rests on', 'floor')])
    assert not run([slope, crate])[0], 'a crate clear of a sloping brace failed'
    crate = model('crate', [1, 0, 0], [1.4, 0.4, 1.6],
                  connections=[link([1.2, 0.2, 0], 'rests on', 'floor')])
    broken([slope, crate], 'interpenetrate')
    broken([crate, model('coin', [1.1, 0.1, 0.5], [1.2, 0.2, 0.6], free='a spinning coin')],
           'interpenetrate')
    broken([model('bird', [0, 0, 5], [0.2, 0.2, 5.1], free=' ')], 'gives no reason')

    # An open shell is not a solid: the crate stands under it, not in it.
    cover = model('cover', [0.9, -0.1, 0.3], [1.5, 0.5, 2], free='a sheet held up by the wind')
    cover['mesh'] = Mesh(cover['mesh'].points, cover['mesh'].triangles[2:])
    assert not run([cover, model('crate', [1, 0, 0], [1.4, 0.4, 0.28], connections=[
        link([1.2, 0.2, 0], 'rests on', 'floor')])])[0], 'an open shell counted as a solid'
    assert not cover['mesh'].holds(Vector((1.2, 0.2, 0.28))), 'the space below a shell was solid'

    # A solid far from the origin reads the same as one beside it, and as fast.
    start = time.perf_counter()
    for far in (0, 24, 200, 3000):
        block = box_mesh([far, far, 0], [far + 1, far + 1, 1])
        assert block.holds(Vector((far + 0.6, far + 0.4, 0.5))), f'lost a solid at {far} m'
        assert not block.holds(Vector((far + 1.2, far + 0.4, 0.5))), f'false solid at {far} m'
    assert time.perf_counter() - start < 1, 'a ray stalls on a surface far from the origin'

    # Long parts that only touch do not overlap, and a long beam is not a card.
    for length in (6, 28, 200):
        wall = box_mesh([5.46, -length / 2, 0], [5.85, length / 2, 2.46])
        plate = box_mesh([5.41, -length / 2, 2.46], [5.61, length / 2, 2.72])
        overlap = deepest_overlap(wall, plate)
        assert overlap < 1e-4, f'{length} m parts that touch overlap by {overlap}'
        assert abs((wall.nearest((5.5, 1.5, 2.5)) - Vector((5.5, 1.5, 2.46))).length) < 1e-5
    assert not is_card([0.2, 28, 0.26]) and not is_card([0.02, 12, 0.4]), 'a beam is a card'
    assert not is_card([0.015, 1, 1]), 'a board is a card'
    assert is_card([0.005, 1, 0.7]) and is_card([0, 1, 1]), 'a sheet is not a card'

    # The overlap is the depth inside the slope, not the distance to points
    # that only share its box.
    lo, hi = slope['mesh'].lo, slope['mesh'].hi
    wedge = box_mesh([lo[0], lo[1], lo[2]], [0.06, hi[1], hi[2]])
    assert 0.01 < deepest_overlap(slope['mesh'], wedge) < 0.08, 'the overlap was misread'


def selftest_file():
    """Reads one named object, with its child, back out of a real file."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for name, x in (('seat', 0.0), ('leg', 1.0), ('lamp', 5.0)):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, 0, 0.5))
        bpy.context.object.name = name
    leg, seat = bpy.data.objects['leg'], bpy.data.objects['seat']
    leg.parent = seat
    seat.location.z = 2.5
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, 'scene.glb')
        bpy.ops.export_scene.gltf(filepath=path)
        objects = read_objects(path)
    chair = place(objects, 'seat', [0, 10, 0])
    assert np.allclose(chair.lo + chair.hi, [-0.5, 9.5, 2, 1.5, 10.5, 3.5]), (chair.lo, chair.hi)
    assert len(place(objects, None, [0, 0, 0]).triangles) == 36, 'a whole file lost a part'
    assert place(objects, 'stool', [0, 0, 0]) is None, 'a missing node returned a mesh'


def selftest():
    """Exercises the overlap, support and connection rules on known shapes."""

    def model(name, lo, hi, support=None, exempt=False, audited=True, connections=(), free=None):
        return {'name': name, 'lo': list(lo), 'hi': list(hi), 'mesh': box_mesh(lo, hi),
                'support': support, 'exempt': exempt, 'audited': audited,
                'connections': list(connections), 'free': free}

    def run(entries, touch=None, floor=0.0):
        return audit([dict(e) for e in entries], touch or {}, floor)[:2]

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

    selftest_connections(model)
    selftest_file()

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
    anchors = {}
    tolerance = CONNECTION_TOLERANCE
    required = False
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
        anchors = scene.get('anchors', {})
        tolerance = float(scene.get('connection_tolerance', CONNECTION_TOLERANCE))
        required = bool(scene.get('require_connections', False))
        models = scene.get('models', [])

    findings = []
    entries = []
    home = os.path.dirname(args.scene or '')
    for model, name, mesh in load_models(models, home):
        reason = model.get('allowed_card') or allow_cards.get(name)
        if mesh is None:
            node = model.get('node')
            findings.append({'model': name, 'fault': f'no mesh in node "{node}"' if node else 'no mesh'})
            continue
        triangles, lo, hi = len(mesh.triangles), mesh.lo, mesh.hi
        allowed = reason is not None
        if triangles < 8 and not allowed:
            findings.append({'model': name, 'fault': f'{triangles} triangles is a card',
                             'reason': reason})
        extent = [hi[i] - lo[i] for i in range(3)]
        if not allowed and is_card(extent):
            findings.append({'model': name,
                             'fault': f'a flat card {round(min(extent) * 1000)} mm thick for '
                                      f'{round(max(extent) * 1000)} mm',
                             'reason': reason})
        support = model.get('support')
        if support is not None and not isinstance(support, str):
            findings.append({'model': name,
                             'fault': 'support must be "floor", "wall", "suspended" or a model name'})
            support = None
        entries.append({'name': name, 'lo': lo, 'hi': hi, 'mesh': mesh,
                        'audited': not allowed and not args.dir,
                        'support': support, 'exempt': name in allow_air,
                        'connections': model.get('connections', []), 'free': model.get('free')})

    if require_concept and not args.dir:
        findings.extend(check_concept_sources(models, invented))
    placed_findings, derived, connections = audit(entries, touch, floor, anchors, tolerance, required)
    report = {'models': len(models), 'findings': findings + placed_findings}
    if derived:
        report['derived'] = derived
    if connections['measured'] or connections['unmeasured']:
        report['connections'] = connections
    print('AUDIT ' + json.dumps(report))
    if report['findings']:
        sys.exit(1)


if __name__ == '__main__':
    main()
