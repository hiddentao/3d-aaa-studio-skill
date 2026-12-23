"""Keeps every number of a scene in one file, and generates from it the plan's
tables, the placement registry that audit_scene.py reads, and the builder's
input. A copy that is generated cannot disagree with the other copies.

    python3 tools/scene_record.py check scene-record.json [--ready]
        [--inventory planner-inventory.json --grid grid.json --aliases names.json]
    python3 tools/scene_record.py build scene-record.json --plan scene-plan.md
        [--out folder] [--check]
    python3 tools/scene_record.py --selftest

Needs Python 3.9 or later and nothing else. "check" lists each fault with the
row and field it is in. "build" checks first, then writes registry.json,
builder.json and the camera files beside the record (or in --out) and fills the
plan's marked blocks. It never writes over a file that it did not generate.
"build --check" writes nothing and fails when a generated copy differs from the
record, which catches a number edited by hand in a copy. Questions that wait for
the author are listed apart from the faults; "check --ready" fails while one is
open. Exit code 1 means a fault.

scene-record.json, in metres and degrees, with z up:
{
  "pictures": "concepts",
  "scene_file": "mockup.glb",
  "frame": {"floor": 0, "tolerance": 0.001, "by": "survey"},
  "states": ["day", "night"],
  "cameras": {"main": {
    "picture": "main.png", "width": 1280, "height": 720, "sensor_width": 36,
    "pos": [0, -9, 1.6], "target": [0, 2, 1.4], "lens": 28, "roll": 0,
    "landmarks": [{"name": "crate top", "concept_px": [415, 420],
                   "xyz": ["=crate-a.top.x", "=crate-a.top.y", "=crate-a.top.z"]}],
    "by": "survey"}},
  "measured": "measured.json",
  "anchors": {"cliff": "the rock face is not part of this scene"},
  "evidence": {
    "main-view": {"measured": "the source box projected through the main camera"},
    "survey": {"measured": "door height", "picture": "main.png",
               "box": [40, 60, 110, 400]},
    "kept": {"author's decision": "keep the third crate"}},
  "questions": {"q1": {"ask": "How deep is the closed cupboard?", "answer": ""}},
  "values": {"pitch": {"is": 0.6, "by": "survey"}},
  "materials": {"oak": {"look": "dark aged oak", "colour": [0.2, 0.12, 0.07],
                        "by": "survey"}},
  "pieces": [
    {"id": "crate-a", "name": "crate", "tier": "standard", "material": "oak",
     "at": [1.2, 3.0, "=frame.floor"], "turn": 12, "size": [0.8, 0.5, 0.45],
     "parts": {"batten": 6, "nail": {"total": 24, "of": {"front": 12, "back": 12}}},
     "connections": [["bottom", "rests on", "floor"]],
     "source": {"main.png": {"box": [310, 420, 520, 610], "measured": 3}},
     "by": "main-view"},
    {"id": "crate-b", "name": "crate", "tier": "standard", "material": "oak",
     "at": ["=crate-a.at.x", "=crate-a.at.y + 0.05", "=crate-a.top.z"],
     "turn": -8, "size": [0.7, 0.5, 0.4],
     "connections": [["bottom", "rests on", "crate-a"]],
     "source": {"main.png": [320, 250, 500, 420]},
     "by": {"*": "main-view", "turn": "kept"}},
    {"id": "post-{n}", "each": {"n": 2}, "name": "post", "kind": "structure",
     "material": "oak", "at": ["=values.pitch * {n}", 5, "=frame.floor"],
     "turn": 0, "size": [0.1, 0.1, 1.2],
     "connections": [["bottom", "rests on", "floor"]],
     "source": {"main.png": [600, 200, 900, 620]}, "by": "main-view"},
    {"id": "rail", "name": "rail", "kind": "structure", "material": "oak",
     "from": ["=post-1.x1.x - self.extra.tenon", "=post-1.at.y", 1],
     "to": ["=post-2.x0.x + self.extra.tenon", "=post-2.at.y", 1],
     "section": [0.06, 0.08], "extra": {"tenon": 0.03},
     "connections": [["from", "inserted into", "post-1", "=self.extra.tenon"],
                     ["to", "inserted into", "post-2", "=self.extra.tenon"]],
     "source": {"main.png": [600, 240, 900, 270]}, "by": "main-view"}],
  "lights": [
    {"id": "sun", "state": "day", "kind": "sun", "direction": [-0.8, 0.1, -0.6],
     "power": 3, "kelvin": 5600, "shadows": true,
     "detail": "bright window shapes on the floor",
     "source": {"main.png": [0, 0, 900, 200]}, "by": "main-view"}]
}

Labels. A plain number is "measured" or an "author's decision": "by" names its
entry in "evidence" or "questions", once for the whole row or per field, with
"*" for the remaining fields. A measured number needs a crop: the evidence
names its "picture" and "box", or a probe's output "file", or the row has a
"source". An answered question is the author's ruling. A value that starts
with "=" is "derived": a formula over other values in this file, which the tool
computes, so its result is never typed. Formulas use + - * / ( ), min, max,
sqrt, and sin, cos and atan in degrees. A number typed inside a formula needs a
label too, except 0, 1 and 2. Put spaces around a minus sign, because names may
hold hyphens.

References. "row.field.axis" reads a value: at, size, turn, from, to, section,
"extra.name", or a point that moves and turns with the row: middle, top,
bottom, the faces x0 x1 y0 y1 at the low and high end of the row's own x and y,
the corners lo and hi of its box in the world, and every entry of "points".
"self" is the row itself. "values.name" and "frame.floor" read the shared ones.

Pieces. One row is one piece, so "count" is refused. "each" writes a row for
every number of a run, with {n}, {n-1} or {n+1} filled in, and "each": {"n":
[2, 15]} starts at 2. "kind" is object (the default), structure, or group,
which only gathers rows that name it as "parent". A piece gives "at", "turn"
(about z, or [x, y, z] applied in that order) and "size", with "origin" at its
bottom (the default), middle or top; or it runs "from" one end "to" the other
with a "section" of width and height. "points" names places in the piece's own
frame, measured from its origin. A connection is [point, how, target], with the
depth last for "inserted into", or [point, "free", reason]; its point is a name
or a place in the world, and the words are those of audit_scene.py. A piece
that nothing holds gives "free" with the reason. "source" gives its box in each
picture that shows it; a piece no picture shows names the author's ruling in
"invented". One box may carry "measured", the index of its outline in the
"measured" file that measure_picture.py wrote; the two boxes must agree.
"extra" holds any further number or word the builder needs, such as a clearance
derived from two faces. "tier" is hero, standard, background, card or baked.

Text holds no bare numbers, because nothing would keep them true: "detail"
quotes a live value as {crate-a.top.z}. A number that is painted on a thing
goes in quotes.

Cameras. Each one is checked against its landmarks by project_landmarks.py. The
first is written to camera.json, and any other to camera-<name>.json. "roll" is
0 when it is absent, and one value of "concept_px" may be null.

Files. The registry takes each piece by name out of "scene_file", the placed
export of the scene, where the object of a piece has its id as name; a piece
with its own "file" is placed by its "at". Paths are read from the folder of
the file that holds them. builder.json also serves as the plan rows of
read_pictures.py, which asks about each row in the crops that show it.
The plan needs a pair of marker lines for each table it holds:
    <!-- scene-record:items -->
    <!-- /scene-record:items -->
The blocks are frame, structure, items, contacts, lights, materials, questions
and provenance. Text outside them is never changed.
"""
import argparse
import ast
import itertools
import json
import math
import os
import re
import shutil
import sys
import tempfile

import compare_inventory
import project_landmarks

KINDS = ('object', 'structure', 'group')
TIERS = ('hero', 'standard', 'background', 'card', 'baked')
ORIGINS = {'bottom': 0.0, 'middle': 0.5, 'top': 1.0}
# The words audit_scene.py measures a connection by.
HOW = ('rests on', 'hangs from', 'leans against', 'fixed to', 'inserted into')
LIGHTS = ('sun', 'sky', 'spot', 'point', 'area', 'emissive')
AXES = {'x': 0, 'y': 1, 'z': 2}
# Points of a box, as shares of its size along its own axes.
FACES = {'middle': (0.5, 0.5, 0.5), 'bottom': (0.5, 0.5, 0.0), 'top': (0.5, 0.5, 1.0),
         'x0': (0.0, 0.5, 0.5), 'x1': (1.0, 0.5, 0.5),
         'y0': (0.5, 0.0, 0.5), 'y1': (0.5, 1.0, 0.5)}
RESERVED = {'floor', 'frame', 'values', 'self'}

PIECE_KEYS = {'id', 'name', 'kind', 'tier', 'parent', 'material', 'at', 'turn', 'size', 'origin',
              'from', 'to', 'section', 'points', 'parts', 'connections', 'free', 'source',
              'invented', 'detail', 'extra', 'file', 'by'}
GROUP_KEYS = {'id', 'name', 'kind', 'parent', 'detail'}
LIGHT_KEYS = {'id', 'state', 'kind', 'fixture', 'at', 'aim', 'direction', 'power', 'cone',
              'radius', 'colour', 'kelvin', 'shadows', 'source', 'invented', 'detail', 'by'}
CAMERA_KEYS = {'picture', 'width', 'height', 'sensor_width', 'pos', 'target', 'lens', 'roll',
               'landmarks', 'tolerance_px', 'by'}
VECTORS = {'at': 3, 'turn': 3, 'size': 3, 'from': 3, 'to': 3, 'section': 2, 'aim': 3,
           'direction': 3, 'colour': 3, 'pos': 3, 'target': 3}
SCALARS = {'power', 'cone', 'radius', 'kelvin', 'floor', 'tolerance', 'width', 'height',
           'sensor_width', 'lens', 'roll', 'tolerance_px'}

# The type of every section, of what a section holds, and of every field that
# holds no number. Fields of one name have one type in every kind of row.
SECTIONS = {'pictures': (str, None), 'scene_file': (str, None), 'measured': (str, None),
            'frame': (dict, None), 'states': (list, str), 'cameras': (dict, dict),
            'anchors': (dict, str), 'touch': (list, list), 'evidence': (dict, dict),
            'questions': (dict, dict), 'values': (dict, dict), 'materials': (dict, dict),
            'pieces': (list, dict), 'lights': (list, dict)}
FIELDS = {**dict.fromkeys(('id', 'name', 'kind', 'tier', 'parent', 'origin', 'invented', 'detail', 'free',
                           'file', 'fixture', 'picture', 'look', 'ask', 'measured', "author's decision"),
                          (str, None)),
          **dict.fromkeys(('parts', 'points', 'extra', 'each'), (dict, None)),
          'source': (dict, (list, dict)), 'connections': (list, list), 'landmarks': (list, dict),
          'by': ((str, dict), str), 'material': ((str, list), str), 'state': ((str, list), str),
          'answer': ((str, type(None)), None)}
TYPE_NAMES = {str: 'a text', dict: 'an object', list: 'a list', type(None): 'null'}

NAME = re.compile(r'[A-Za-z][A-Za-z0-9_-]*$')
REFERENCE = re.compile(r'[A-Za-z][\w-]*(?:\.[A-Za-z][\w-]*)+')
NUMERAL = re.compile(r'(?<![\w.])(?<!\w-)\d+(?:\.\d+)?')
LITERAL = re.compile(r'\d+\.?\d*|\.\d+')
QUOTED = re.compile(r'"[^"]*"|\{[^{}]*\}')
VAGUE = re.compile(r'~|\+/-|±|\b(?:about|approx|approximately|roughly|circa|several|some|few|many|'
                   r'various|etc)\b', re.I)
FUNCTIONS = {'min': min, 'max': max, 'sqrt': math.sqrt,
             'sin': lambda a: math.sin(math.radians(a)),
             'cos': lambda a: math.cos(math.radians(a)),
             'atan': lambda a: math.degrees(math.atan(a))}
OPERATORS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b,
             ast.Mult: lambda a, b: a * b, ast.Div: lambda a, b: a / b}
NOTE = 'generated by tools/scene_record.py; edit the scene record, never this file'


class Fault(Exception):
    """A value that cannot be read, reported where it is written."""


class Blocked(Fault):
    """A value that waits on another one, whose own fault is reported."""


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def is_formula(value):
    return isinstance(value, str) and value.startswith('=')


def holds_typed(value):
    """Whether a value is a typed number, or a formula with one inside it."""
    if not is_formula(value):
        return is_number(value)
    return any(float(n) not in (0, 1, 2) for n in LITERAL.findall(REFERENCE.sub(' ', value)))


def show(value):
    """A value as a person writes it, with no trailing zeros on its numbers."""
    if isinstance(value, list):
        return '(' + ', '.join(map(show, value)) + ')'
    if isinstance(value, dict):
        return ', '.join(f'{show(v)} {k}' for k, v in value.items())
    if not is_number(value):
        return str(value)
    text = f'{value:.4f}'.rstrip('0').rstrip('.')
    return '0' if text == '-0' else text


def boxes(row):
    """The box of a row in each picture that shows it."""
    return {picture: entry.get('box') if isinstance(entry, dict) else entry
            for picture, entry in (row.get('source') or {}).items()}


def outline(row):
    """The index of the row's measured outline, or None."""
    return next((entry['measured'] for entry in (row.get('source') or {}).values()
                 if isinstance(entry, dict) and 'measured' in entry), None)


def agree(a, b):
    """Whether two boxes share at least half of the area they cover together."""
    wide = min(a[2], b[2]) - max(a[0], b[0])
    tall = min(a[3], b[3]) - max(a[1], b[1])
    shared = max(0, wide) * max(0, tall)
    area = sum((box[2] - box[0]) * (box[3] - box[1]) for box in (a, b))
    return 2 * shared >= area - shared


def rotate(turn, vector):
    """Turns a vector about x, then y, then z, as Blender's XYZ order does."""
    (sx, cx), (sy, cy), (sz, cz) = ((math.sin(math.radians(a)), math.cos(math.radians(a)))
                                    for a in turn)
    x, y, z = vector
    y, z = y * cx - z * sx, y * sx + z * cx
    x, z = x * cy + z * sy, z * cy - x * sy
    return (x * cz - y * sz, x * sz + y * cz, z)


def fill(value, numbers):
    """Writes the run numbers of "each" into every text of a row."""
    if isinstance(value, str):
        def put(match):
            return str(numbers[match[1]] + int(match[2] or 0))
        return re.sub(r'\{(' + '|'.join(map(re.escape, numbers)) + r')([+-]\d+)?\}', put, value)
    if isinstance(value, list):
        return [fill(v, numbers) for v in value]
    if isinstance(value, dict):
        return {fill(k, numbers): fill(v, numbers) for k, v in value.items()}
    return value


def unique_keys(pairs):
    """Refuses a repeated key, which JSON would otherwise drop in silence."""
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f'the key "{key}" appears twice in one entry')
        out[key] = value
    return out


def read_text(path):
    try:
        with open(path, encoding='utf-8') as f:
            return f.read()
    except OSError as error:
        raise SystemExit(f'cannot read {path}: {error.strerror}')


def read_json(path):
    try:
        data = json.loads(read_text(path), object_pairs_hook=unique_keys)
        if not isinstance(data, dict):
            raise ValueError('it is not an object')
        return data
    except ValueError as error:
        raise SystemExit(f'{path} is not a valid record: {error}')


class Record:
    """One scene record, with its faults and its computed numbers."""

    def __init__(self, data, folder='.'):
        self.data = data
        self.folder = folder
        self.faults = []
        self.known = {}
        self.stack = []
        self.evidence = data.get('evidence', {})
        self.questions = data.get('questions', {})
        self.values = data.get('values', {})
        self.cameras = data.get('cameras', {})
        self.rows, self.pieces, self.lights = {}, [], []
        self.check_types()
        if self.faults:
            return
        self.outlines = self.read_outlines()
        self.pieces = self.expand('pieces')
        self.lights = self.expand('lights')
        self.piece_ids = {row['id'] for row in self.pieces}
        self.check()

    # Reading rows

    def fail(self, where, what):
        line = f'{where}: {what}'
        if line not in self.faults:
            self.faults.append(line)

    def check_types(self):
        """Checks the type of every section and field before anything is computed."""
        def typed(where, value, wanted):
            outer, inner = wanted
            for kind, item in [(outer, value)] + [(inner, v) for v in (
                    value.values() if isinstance(value, dict) else value if isinstance(value, list) else ())]:
                if kind and not isinstance(item, kind):
                    names = ' or '.join(TYPE_NAMES[k] for k in (kind if isinstance(kind, tuple) else (kind,)))
                    self.fail(where, f'holds {json.dumps(item)} where {names} belongs')
                    return

        def fields(where, row):
            for field, value in row.items():
                if field in FIELDS:
                    typed(f'{where}.{field}', value, FIELDS[field])

        self.keys('the record', self.data, set(SECTIONS))
        for section in set(SECTIONS) & set(self.data):
            typed(section, self.data[section], SECTIONS[section])
        if self.faults:
            return
        fields('frame', self.data.get('frame', {}))
        for section in ('cameras', 'evidence', 'questions', 'values', 'materials'):
            for name, entry in self.data.get(section, {}).items():
                fields(f'{section}.{name}', entry)
        for row in self.data.get('pieces', []) + self.data.get('lights', []):
            fields(row.get('id', 'a row with no id'), row)
            for link in row.get('connections', []) if isinstance(row.get('connections'), list) else ():
                if isinstance(link, list) and not all(isinstance(v, str) for v in link[1:3]):
                    self.fail(f'{row.get("id")}.connections', f'{json.dumps(link)} needs words for how and '
                                                              'for the target')

    def read_outlines(self):
        """The measured outlines that a source may point to."""
        name = self.data.get('measured')
        if name is None:
            return None
        path = os.path.join(self.folder, str(name))
        if not os.path.isfile(path):
            self.fail('measured', f'names the file "{name}", which does not exist')
            return None
        return read_json(path)

    def expand(self, section):
        """Writes out every "each" row, and files all rows by their id."""
        rows = []
        for row in self.data.get(section, []):
            where = str(row.get('id', f'a row in "{section}" with no id'))
            runs = row.get('each')
            if runs is None:
                rows.append(row)
                continue
            plain = {k: v for k, v in row.items() if k != 'each'}
            spans = []
            for name, run in runs.items():
                first, last = run if isinstance(run, list) and len(run) == 2 else (1, run)
                try:
                    first, last = (self.evaluate(where, v) for v in (first, last))
                except Fault as fault:
                    self.fail(f'{where}.each.{name}', fault)
                    break
                if first % 1 or last % 1 or last < first:
                    self.fail(f'{where}.each.{name}', f'runs from {show(first)} to {show(last)}: '
                                                      'give whole numbers in rising order')
                    break
                if any(map(holds_typed, run if isinstance(run, list) else [run])):
                    self.label(where, row, 'each')
                spans.append(range(int(first), int(last) + 1))
            else:
                by = plain.get('by')
                if isinstance(by, dict):
                    plain['by'] = {k: v for k, v in by.items() if k != 'each'}
                rows += [fill(plain, dict(zip(runs, numbers)))
                         for numbers in itertools.product(*spans)]
        for row in rows:
            name = row.get('id')
            if not NAME.match(name or ''):
                self.fail(name or f'a row in "{section}"', 'needs an id of letters, digits, - and _')
            elif name in RESERVED:
                self.fail(name, 'is a word the record keeps for itself: choose another id')
            elif name in self.rows:
                self.fail(name, 'is the id of two rows')
            else:
                self.rows[name] = row
        return [row for row in rows if self.rows.get(row.get('id')) is row]

    # Computing numbers

    def evaluate(self, where, value):
        """The number a typed value or a formula stands for."""
        if is_number(value):
            return float(value)
        if not is_formula(value):
            raise Fault(f'{json.dumps(value)} is not an exact number: give one number, or a '
                        'formula that starts with "="')
        text = value[1:].strip()
        names = []

        def keep(match):
            names.append(match[0])
            return f' _{len(names) - 1} '

        shape = REFERENCE.sub(keep, text)
        if not names:
            raise Fault(f'"{value}" uses no other value: type one exact number and name its '
                        'evidence')
        try:
            tree = ast.parse(shape.strip(), mode='eval').body
        except SyntaxError:
            raise Fault(f'"{value}" is not a formula')

        def work(node):
            if isinstance(node, ast.Constant) and is_number(node.value):
                return float(node.value)
            if isinstance(node, ast.Name) and re.fullmatch(r'_\d+', node.id):
                return self.read(where, names[int(node.id[1:])])
            if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
                return OPERATORS[type(node.op)](work(node.left), work(node.right))
            if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
                return work(node.operand) * (-1 if isinstance(node.op, ast.USub) else 1)
            if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                    and node.func.id in FUNCTIONS and node.args and not node.keywords):
                return float(FUNCTIONS[node.func.id](*(work(a) for a in node.args)))
            raise Fault(f'"{value}" holds something a formula cannot use: use + - * / ( ) '
                        + ', '.join(FUNCTIONS))

        try:
            return work(tree)
        except ZeroDivisionError:
            raise Fault(f'"{value}" divides by zero')
        except (ValueError, TypeError):
            raise Fault(f'"{value}" has no result')

    def read(self, where, reference):
        """The number behind a reference such as crate-a.top.z."""
        owner, *path = reference.split('.')
        owner = where if owner == 'self' else owner
        key = (owner, *path)
        if key in self.stack:
            loop = ['.'.join(k) for k in self.stack[self.stack.index(key):] + [key]]
            self.fail(loop[0], 'depends on itself: ' + ' -> '.join(loop))
            raise Blocked('a loop')
        if key not in self.known:
            self.stack.append(key)
            try:
                self.known[key] = self.find(owner, path, reference)
            except Fault as fault:
                self.known[key] = fault
            finally:
                self.stack.pop()
        if isinstance(self.known[key], Fault):
            raise self.known[key]
        return self.known[key]

    def find(self, owner, path, reference):
        def stored(work, *arguments):
            """Reads what another place holds; that place reports its own faults."""
            try:
                return work(*arguments)
            except Fault as fault:
                raise Blocked(str(fault))

        def typed(value, rest):
            """Evaluates a stored value, taking one axis of a vector."""
            if isinstance(value, list):
                axis = self.axis(rest, reference)
                if axis >= len(value):
                    whole = len(value) == VECTORS.get(path[0], len(value))
                    raise (Fault if whole else Blocked)(f'"{reference}" has no such axis')
                value, rest = value[axis], []
            if rest:
                raise Fault(f'"{reference}" reads past a single number')
            return stored(self.evaluate, owner, value)

        if owner in ('values', 'frame'):
            shared = self.values if owner == 'values' else self.data.get('frame', {})
            if path[0] not in shared:
                raise Fault(f'"{reference}" is not in the record{self.hint(reference)}')
            value = shared[path[0]]
            return typed(value.get('is') if owner == 'values' else value, path[1:])
        row = self.rows.get(owner)
        if row is None:
            raise Fault(f'"{reference}" names no row of the record{self.hint(reference)}')
        field, rest = path[0], path[1:]
        if field == 'extra' and rest and rest[0] in row.get('extra', {}):
            return typed(row['extra'][rest[0]], rest[1:])
        if 'from' in row and field in ('at', 'size', 'turn'):
            return stored(self.along, owner, field, self.axis(rest, reference))
        if field in FACES or field in ('lo', 'hi') or field in row.get('points', {}):
            return stored(self.point, owner, field, self.axis(rest, reference))
        if field == 'turn' and not isinstance(row.get('turn'), list) and 'turn' in row:
            return typed([0, 0, row['turn']], rest)
        if field not in row or field not in VECTORS and field not in SCALARS:
            raise Fault(f'"{reference}" asks for "{field}", which {owner} does not have'
                        f'{self.hint(reference)}')
        return typed(row[field], rest)

    @staticmethod
    def hint(reference):
        return ' (put spaces around a minus sign)' if '-' in reference else ''

    def axis(self, rest, reference):
        if len(rest) != 1 or rest[0] not in AXES:
            raise Fault(f'"{reference}" needs one axis: x, y or z{self.hint(reference)}')
        return AXES[rest[0]]

    def along(self, owner, field, axis):
        """The place, length or turn of a piece that runs between two ends."""
        row = self.rows[owner]

        def end(name, letter):
            return self.read(owner, f'{owner}.{name}.{letter}')

        if field == 'at':
            return (end('from', 'xyz'[axis]) + end('to', 'xyz'[axis])) / 2
        if field == 'size' and axis:
            if not isinstance(row.get('section'), list) or len(row['section']) != 2:
                raise Blocked(f'{owner} has no "section"')
            return self.read(owner, f'{owner}.section.{"xy"[axis - 1]}')
        run = [end('to', a) - end('from', a) for a in AXES]
        length = math.hypot(*run)
        if field == 'size':
            return length
        if axis == 0:
            return 0.0
        if axis == 1:
            return -math.degrees(math.atan2(run[2], math.hypot(run[0], run[1])))
        return math.degrees(math.atan2(run[1], run[0])) if math.hypot(run[0], run[1]) > 1e-9 else 0.0

    def point(self, owner, name, axis):
        """One axis of a named point, turned with its piece and set in the world."""
        row = self.rows[owner]
        turn = [self.read(owner, f'{owner}.turn.{a}') for a in AXES]
        if name in row.get('points', {}) and name not in FACES:
            own = row['points'][name]
            if not isinstance(own, list) or len(own) != 3:
                raise Blocked(f'{owner}.points.{name} is not a place')
            offsets = [[self.evaluate(owner, v) for v in own]]
        else:
            size = [self.read(owner, f'{owner}.size.{a}') for a in AXES]
            rise = 0.5 if 'from' in row else ORIGINS.get(row.get('origin', 'bottom'), 0.0)
            base = (0.5, 0.5, rise)
            shares = [FACES[name]] if name in FACES else itertools.product((0.0, 1.0), repeat=3)
            offsets = [[(s - b) * n for s, b, n in zip(share, base, size)] for share in shares]
        turned = [rotate(turn, offset)[axis] for offset in offsets]
        chosen = min(turned) if name == 'lo' else max(turned)
        return self.read(owner, f'{owner}.at.{"xyz"[axis]}') + chosen

    # Checking

    def label(self, where, row, field):
        """The label and evidence name behind the typed numbers of a field."""
        by = row.get('by')
        name = by.get(field, by.get('*')) if isinstance(by, dict) else by
        spot = f'{where}.{field}'
        if not name:
            self.fail(spot, 'has a number with no label: name its evidence in "by"')
            return None
        if name in self.questions:
            return "author's decision", name
        entry = self.evidence.get(name)
        if not isinstance(entry, dict):
            self.fail(spot, f'names the evidence "{name}", which is not in the record')
            return None
        if 'measured' in entry:
            if not (entry.get('picture') or entry.get('file') or row.get('source')
                    or row.get('landmarks')):
                self.fail(spot, f'is measured by "{name}", but neither that evidence nor the row '
                                'names a crop or a probe file')
            return 'measured', name
        return "author's decision", name

    def number(self, where, row, field, value, spot=None):
        """Checks one value: it computes, and a typed one has its label."""
        spot = spot or f'{where}.{field}'
        try:
            result = self.evaluate(where, value)
        except Blocked:
            return None
        except Fault as fault:
            self.fail(spot, fault)
            return None
        if holds_typed(value):
            self.label(where, row, field)
        return result

    def vector(self, where, row, field, value, length, spot=None):
        spot = spot or f'{where}.{field}'
        if not isinstance(value, list) or len(value) != length:
            self.fail(spot, f'needs {length} numbers')
            return None
        numbers = [self.number(where, row, field, v, f'{spot}.{"xyz"[i]}')
                   for i, v in enumerate(value)]
        return None if None in numbers else numbers

    def text(self, where, value):
        """Checks a text, and returns it with its live values filled in."""
        if not isinstance(value, str) or not value.strip():
            self.fail(where, 'is empty')
            return ''
        if is_formula(value):
            self.fail(where, 'is a formula where a text belongs')
            return value
        bare = QUOTED.sub(' ', value)
        loose = NUMERAL.search(bare)
        if loose:
            self.fail(where, f'holds the bare number {loose[0]}, which nothing keeps true: give it '
                             'a field and quote it as {row.field.axis}')
        vague = VAGUE.search(bare)
        if vague:
            self.fail(where, f'says "{vague[0]}": give the exact value')
        for inner in re.findall(r'\{([^{}]*)\}', value):
            if holds_typed(f'={inner}'):
                self.fail(where, f'quotes {{{inner}}}, which holds a typed number: give it a field')
        return self.quote(where, value)

    def quote(self, where, value):
        """Fills in the live values that a text quotes."""
        def live(match):
            try:
                return show(self.evaluate(where.split('.')[0], '=' + match[1]))
            except Blocked:
                return match[0]
            except Fault as fault:
                self.fail(where, fault)
                return match[0]
        return re.sub(r'\{([^{}]*)\}', live, value)

    def keys(self, where, row, allowed):
        for key in row:
            if key == 'count':
                self.fail(where, 'has a "count": write one row per piece, with "each" for a run')
            elif key not in allowed:
                self.fail(where, f'has an unknown field "{key}": put a builder value in "extra"')
        by = row.get('by')
        if isinstance(by, dict):
            for key in by:
                if key != '*' and key not in row:
                    self.fail(where, f'"by" labels "{key}", which the row does not have')

    def box(self, where, picture, box):
        root = os.path.join(self.folder, self.data.get('pictures', ''))
        if not os.path.isfile(os.path.join(root, str(picture))):
            self.fail(where, f'names the picture "{picture}", which is not in {root}')
        if not self.sound_box(box):
            self.fail(where, f'needs a box in "{picture}" as [left, top, right, bottom]')

    @staticmethod
    def sound_box(box):
        return (isinstance(box, list) and len(box) == 4 and all(is_number(v) and v >= 0 for v in box)
                and box[0] < box[2] and box[1] < box[3])

    def shown(self, where, row):
        """Checks that a picture shows the row, or that the author ruled on it."""
        source, invented = row.get('source'), row.get('invented')
        if source and isinstance(source, dict):
            for picture, box in boxes(row).items():
                self.box(f'{where}.source', picture, box)
            self.check_outline(where, source)
        elif not invented:
            self.fail(where, 'has no source: give its box in a picture, or name the author\'s '
                             'ruling in "invented"')
        if invented and invented not in self.questions and \
                "author's decision" not in self.evidence.get(invented, {}):
            self.fail(f'{where}.invented', f'names "{invented}", which is not an author\'s ruling')

    def check_outline(self, where, source):
        """Checks that the outline a source points to is of the same thing."""
        pointed = [(p, e) for p, e in source.items() if isinstance(e, dict)]
        for picture, entry in pointed:
            self.keys(f'{where}.source', entry, {'box', 'measured'})
        pointed = [(p, e) for p, e in pointed if 'measured' in e]
        if len(pointed) > 1:
            self.fail(f'{where}.source', 'points to two measured outlines: keep the clearest one')
        if not pointed:
            return
        (picture, entry), spot = pointed[0], f'{where}.source.measured'
        if self.outlines is None:
            if 'measured' not in self.data:
                self.fail(spot, 'points to an outline, but the record names no "measured" file')
            return
        index, items = entry['measured'], self.outlines.get('items', [])
        if not isinstance(index, int) or isinstance(index, bool) or not 0 <= index < len(items):
            self.fail(spot, f'is {json.dumps(index)}, but the file holds outlines 0 to {len(items) - 1}')
        elif os.path.basename(self.outlines['picture']) != os.path.basename(picture):
            self.fail(spot, f'is an outline in "{self.outlines["picture"]}", not in "{picture}"')
        elif self.sound_box(entry.get('box')) and not agree(entry['box'], items[index]['box']):
            self.fail(spot, f'points to "{items[index]["name"]}" at {items[index]["box"]}, which is '
                            'not where this row has its box')

    def check(self):
        self.check_evidence()
        frame = self.data.get('frame', {})
        self.keys('frame', frame, {'floor', 'tolerance', 'by'})
        self.numbers('frame', frame)
        for name, entry in self.values.items():
            self.keys(f'values.{name}', entry, {'is', 'by', 'note'})
            value = entry.get('is')
            if isinstance(value, list):
                self.vector(f'values.{name}', entry, 'is', value, 3)
            else:
                self.number(f'values.{name}', entry, 'is', value)
        for name, entry in self.data.get('materials', {}).items():
            where = f'materials.{name}'
            self.text(f'{where}.look', entry.get('look', ''))
            for field, value in entry.items():
                if field not in ('look', 'by'):
                    self.loose(where, entry, field, value, f'{where}.{field}')
        for name, reason in self.data.get('anchors', {}).items():
            if name in self.rows or name in RESERVED:
                self.fail(f'anchors.{name}', 'is also the id of a row')
            if not reason.strip():
                self.fail(f'anchors.{name}', 'gives no reason')
        for pair in self.data.get('touch', []):
            if not (len(pair) == 3 and all(isinstance(v, str) and v for v in pair)
                    and pair[0] in self.rows and pair[1] in self.rows):
                self.fail('touch', f'{json.dumps(pair)} needs two piece ids and a reason')
        for name, camera in self.cameras.items():
            self.check_camera(f'cameras.{name}', camera)
        for row in self.pieces:
            self.check_piece(row['id'], row)
        for row in self.lights:
            self.check_light(row['id'], row)

    def check_camera(self, where, camera):
        self.keys(where, camera, CAMERA_KEYS)
        for field in sorted(CAMERA_KEYS - {'roll', 'landmarks', 'tolerance_px', 'by'} - set(camera)):
            self.fail(where, f'has no "{field}"')
        if 'picture' in camera:
            self.box(where, camera['picture'], [0, 0, 1, 1])
        self.numbers(where, camera)
        for number, mark in enumerate(camera.get('landmarks', []), 1):
            spot = f'{where}.landmarks[{number}]'
            self.keys(spot, mark, {'name', 'xyz', 'concept_px'})
            self.text(f'{spot}.name', mark.get('name'))
            self.vector(where, camera, 'landmarks', mark.get('xyz'), 3, f'{spot}.xyz')
            pixel = mark.get('concept_px')
            if not (isinstance(pixel, list) and len(pixel) == 2 and any(v is not None for v in pixel)
                    and all(v is None or is_number(v) for v in pixel)):
                self.fail(f'{spot}.concept_px', 'needs [x, y] in the picture; one may be null')

    def numbers(self, where, row):
        """Checks every number field of a light, a camera or a frame."""
        for field, value in row.items():
            if field in VECTORS:
                self.vector(where, row, field, value, VECTORS[field])
            elif field in SCALARS:
                self.number(where, row, field, value)

    def check_evidence(self):
        for name, entry in self.evidence.items():
            where = f'evidence.{name}'
            labels = [k for k in ('measured', "author's decision") if k in entry]
            if len(labels) != 1:
                self.fail(where, 'is either "measured" or an "author\'s decision"')
            elif not entry[labels[0]].strip():
                self.fail(where, f'says "{labels[0]}" and nothing more: say how, or what was ruled')
            self.keys(where, entry, {'measured', "author's decision", 'picture', 'box', 'file'})
            if name in self.questions:
                self.fail(where, 'is also the name of a question')
            if 'picture' in entry:
                self.box(where, entry['picture'], entry.get('box'))
            if 'file' in entry and not os.path.isfile(os.path.join(self.folder, entry['file'])):
                self.fail(where, f'names the file "{entry["file"]}", which does not exist')
        for name, entry in self.questions.items():
            self.keys(f'questions.{name}', entry, {'ask', 'answer'})
            if not entry.get('ask', '').strip():
                self.fail(f'questions.{name}', 'asks nothing')

    def loose(self, where, row, field, value, spot):
        """Checks a free field: numbers and formulas as numbers, the rest as text."""
        if isinstance(value, dict):
            for key, inner in value.items():
                self.loose(where, row, field, inner, f'{spot}.{key}')
        elif isinstance(value, list):
            for i, inner in enumerate(value):
                self.loose(where, row, field, inner, f'{spot}[{i}]')
        elif is_number(value) or is_formula(value):
            self.number(where, row, field, value, spot)
        elif not isinstance(value, bool):
            self.text(spot, value)

    def check_piece(self, where, row):
        kind = row.get('kind', 'object')
        if kind not in KINDS:
            self.fail(where, f'is of kind "{kind}": use one of {", ".join(KINDS)}')
        self.text(f'{where}.name', row.get('name', ''))
        if 'detail' in row:
            self.text(f'{where}.detail', row['detail'])
        parent, seen = row.get('parent'), {where}
        while parent:
            if parent not in self.rows:
                self.fail(where, f'has the parent "{parent}", which is not in the record')
                break
            if parent in seen:
                self.fail(where, 'is its own parent')
                break
            seen.add(parent)
            parent = self.rows[parent].get('parent')
        if kind == 'group':
            self.keys(where, row, GROUP_KEYS)
            if not any(r.get('parent') == where for r in self.pieces):
                self.fail(where, 'is a group with no piece in it')
            return
        self.keys(where, row, PIECE_KEYS)
        if row.get('tier') not in TIERS and (kind == 'object' or 'tier' in row):
            self.fail(where, f'needs a tier: {", ".join(TIERS)}')
        materials = row.get('material')
        for name in materials if isinstance(materials, list) else [materials]:
            if name not in self.data.get('materials', {}):
                self.fail(f'{where}.material', f'"{name}" is not in "materials"')
        self.shown(where, row)
        self.check_shape(where, row)
        for name, count in row.get('parts', {}).items():
            self.check_count(where, row, name, count)
        for name, point in row.get('points', {}).items():
            if name in FACES or name in VECTORS or name in ('lo', 'hi', 'extra') or not NAME.match(name):
                self.fail(f'{where}.points.{name}', 'needs another name')
            self.vector(where, row, 'points', point, 3, f'{where}.points.{name}')
        self.loose(where, row, 'extra', row.get('extra', {}), f'{where}.extra')
        self.check_connections(where, row)
        if row.get('tier') != 'baked' and not (row.get('file') or self.data.get('scene_file')):
            self.fail(where, 'has no model: give the record a "scene_file", or the row a "file"')
        if row.get('file') and any(self.solved(where, 'turn') or ()):
            self.fail(f'{where}.file', 'is turned, which the audit cannot do to a file of its own: '
                                       'take the piece from the placed "scene_file"')

    def check_shape(self, where, row):
        ends = [f for f in ('from', 'to', 'section') if f in row]
        box = [f for f in ('at', 'turn', 'size') if f in row]
        if ends and box:
            self.fail(where, f'gives both {ends[0]} and {box[0]}: use at, turn and size, or from, '
                             'to and section')
        for field in ('from', 'to', 'section') if ends else ('at', 'turn', 'size'):
            if field not in row:
                self.fail(where, f'has no "{field}"')
            elif field == 'turn' and not isinstance(row['turn'], list):
                self.number(where, row, 'turn', row['turn'])
            else:
                found = self.vector(where, row, field, row[field], VECTORS[field])
                if field in ('size', 'section') and found and min(found) <= 0:
                    self.fail(f'{where}.{field}', 'must be larger than zero')
        if ends and self.solved(where, 'from') and self.solved(where, 'from') == self.solved(where, 'to'):
            self.fail(where, 'starts and ends at one place')
        if row.get('origin', 'bottom') not in ORIGINS or ('origin' in row and ends):
            self.fail(f'{where}.origin', f'must be {", ".join(ORIGINS)}, on a piece with "at"')

    def check_count(self, where, row, name, count):
        spot = f'{where}.parts.{name}'

        def whole(value, at):
            found = self.number(where, row, 'parts', value, at)
            if found is not None and (found % 1 or found < 1):
                self.fail(at, f'is {show(found)}: a count is a whole number from 1')
            return found

        if not isinstance(count, dict):
            whole(count, spot)
            return
        if set(count) != {'total', 'of'} or not isinstance(count['of'], dict) or not count['of']:
            self.fail(spot, 'needs a number, or a "total" with the counts it is made "of"')
            return
        total = whole(count['total'], f'{spot}.total')
        pieces = [whole(v, f'{spot}.of.{k}') for k, v in count['of'].items()]
        if total is not None and None not in pieces and total != sum(pieces):
            self.fail(spot, f'has a total of {show(total)}, but its counts add up to '
                            f'{show(sum(pieces))}')

    def check_connections(self, where, row):
        links = row.get('connections', [])
        if 'free' in row:
            self.text(f'{where}.free', row['free'])
        elif not links:
            self.fail(where, 'has no connection: say what holds it, or give "free" with the reason')
        for number, link in enumerate(links, 1):
            spot = f'{where}.connections[{number}]'
            if len(link) not in (3, 4):
                self.fail(spot, 'must be [point, how, target], or [point, "free", reason]')
                continue
            point, how, target = link[:3]
            if isinstance(point, list):
                self.vector(where, row, 'connections', point, 3, f'{spot}.point')
            elif point not in self.point_names(row):
                self.fail(spot, f'names the point "{point}": use one of '
                                f'{", ".join(self.point_names(row))}, or a place')
            if how == 'free':
                self.text(f'{spot}.free', target)
                continue
            if how not in HOW:
                self.fail(spot, f'says "{how}": use one of {", ".join(HOW)}, free')
            if target == where:
                self.fail(spot, 'connects the piece to itself')
            elif target == 'floor':
                if 'floor' not in self.data.get('frame', {}):
                    self.fail(spot, 'stands on the floor, but "frame" gives no floor')
            elif target not in self.data.get('anchors', {}):
                other = self.rows.get(target, {})
                if target not in self.piece_ids:
                    self.fail(spot, f'connects to "{target}", which is not a piece or an anchor')
                elif other.get('kind') == 'group' or other.get('tier') == 'baked':
                    self.fail(spot, f'connects to "{target}", which has no model: name the piece')
            if (how == 'inserted into') != (len(link) == 4):
                self.fail(spot, 'gives a depth only, and always, for "inserted into"')
            elif len(link) == 4:
                depth = self.number(where, row, 'connections', link[3], f'{spot}.depth')
                if depth is not None and depth < 0:
                    self.fail(spot, 'has a depth below zero')

    @staticmethod
    def point_names(row):
        ends = ('from', 'to') if 'from' in row else ()
        return (*ends, *FACES, *row.get('points', {}))

    def check_light(self, where, row):
        self.keys(where, row, LIGHT_KEYS)
        states = self.states(row)
        for state in states or [None]:
            if state not in self.data.get('states', []):
                self.fail(where, f'burns in the state "{state}", which is not in "states"')
        kind = row.get('kind')
        if kind not in LIGHTS:
            self.fail(where, f'is of kind "{kind}": use one of {", ".join(LIGHTS)}')
        needed = {'power', 'shadows', 'detail'}
        needed |= {'at'} if kind in set(LIGHTS) - {'sun', 'sky'} else set()
        needed |= {'cone'} if kind == 'spot' else set()
        for field in sorted(needed - set(row)):
            self.fail(where, f'has no "{field}"')
        if kind in ('sun', 'spot') and not {'aim', 'direction'} & set(row):
            self.fail(where, 'has no "aim" or "direction"')
        if not {'colour', 'kelvin'} & set(row):
            self.fail(where, 'has no "colour" or "kelvin"')
        if 'shadows' in row and not isinstance(row['shadows'], bool):
            self.fail(f'{where}.shadows', 'is true or false')
        if 'fixture' in row and row['fixture'] not in self.piece_ids:
            self.fail(f'{where}.fixture', f'"{row["fixture"]}" is not a piece')
        if 'detail' in row:
            self.text(f'{where}.detail', row['detail'])
        self.numbers(where, row)
        self.shown(where, row)

    # Reading the results

    @staticmethod
    def states(row):
        state = row.get('state')
        return state if isinstance(state, list) else [state] if state else []

    def solved(self, where, field):
        """A whole vector of a row, or None while a fault stands in its way."""
        try:
            return [self.read(where, f'{where}.{field}.{a}') for a in AXES]
        except Fault:
            return None

    def solve(self, where, value):
        """Every formula inside a value replaced by its number."""
        if isinstance(value, dict):
            return {k: self.solve(where, v) for k, v in value.items()}
        if isinstance(value, list):
            return [self.solve(where, v) for v in value]
        if is_number(value) or is_formula(value):
            return round(self.evaluate(where, value), 6)
        return self.quote(where, value) if isinstance(value, str) else value

    def links(self, row):
        """The connections of a piece, with their points set in the world."""
        out = []
        for point, how, target, *depth in row.get('connections', []):
            named = isinstance(point, str)
            at = self.solved(row['id'], point) if named else self.solve(row['id'], point)
            link = {'part': point if named else 'point', 'at': [round(v, 6) for v in at]}
            if how == 'free':
                link['free'] = self.quote(row['id'], target)
            else:
                link.update(how=how, to=target)
                if depth:
                    link['depth'] = self.solve(row['id'], depth[0])
            out.append(link)
        return out

    def open_questions(self):
        return [n for n, q in self.questions.items() if not str(q.get('answer') or '').strip()]

    def ruling(self, name):
        if name in self.questions:
            return self.questions[name].get('answer') or f'open question {name}'
        return self.evidence[name]["author's decision"]

    def waiting(self, row):
        """The open questions that a row's numbers or presence depend on."""
        by = row.get('by')
        names = set(by.values() if isinstance(by, dict) else [by]) | {row.get('invented')}
        return [n for n in self.open_questions() if n in names]

    def label_text(self, where, row, parts):
        """What stands behind the numbers of some parts of a row.

        "parts" holds the field, the value and the shown name of each part."""
        typed, formulas = {}, []

        def sort(field, inner, spot):
            if isinstance(inner, dict):
                for key, v in inner.items():
                    sort(field, v, f'{spot}.{key}')
            elif isinstance(inner, list) and all(is_number(v) for v in inner):
                typed.setdefault(self.label(where, row, field), []).append(spot)
            elif isinstance(inner, list):
                for i, v in enumerate(inner):
                    sort(field, v, f'{spot}.{"xyz"[i]}' if len(inner) <= 3 else f'{spot}[{i}]')
            elif is_number(inner):
                typed.setdefault(self.label(where, row, field), []).append(spot)
            elif is_formula(inner):
                given = ' with {} ({})'.format(*self.label(where, row, field)) if holds_typed(inner) else ''
                formulas.append(f'{spot} {inner}{given}')

        for part in parts:
            sort(*part)
        out = [f'{label} ({name}): {", ".join(spots)}' for (label, name), spots in typed.items()]
        return '; '.join(out + ([f'derived: {", ".join(formulas)}'] if formulas else []))

    def labels(self, row, where=None):
        """What stands behind each number of a row."""
        return self.label_text(where or row['id'], row, [
            (f, v, f) for f, v in row.items()
            if f in VECTORS or f in SCALARS or f in ('parts', 'points', 'extra')])


# Generated files

def registry(record, out_dir):
    """The scene file that audit_scene.py reads, with paths from its own folder."""
    def model_path(path):
        return os.path.relpath(os.path.join(record.folder, path), out_dir)

    frame = record.data.get('frame', {})
    out = {'generated': NOTE}
    if 'floor' in frame:
        out['floor'] = record.solve('frame', frame['floor'])
    if 'tolerance' in frame:
        out['connection_tolerance'] = record.solve('frame', frame['tolerance'])
    out.update(require_connections=True, require_concept=True,
               anchors=record.data.get('anchors', {}),
               touch=[{'models': pair[:2], 'reason': pair[2]} for pair in record.data.get('touch', [])],
               invented={}, models=[])
    for row in record.pieces:
        if row.get('kind') == 'group' or row.get('tier') == 'baked':
            continue
        model = {'name': row['id']}
        if row.get('file'):
            model.update(file=model_path(row['file']), at=[round(v, 6) for v in record.solved(row['id'], 'at')])
        else:
            model.update(file=model_path(record.data['scene_file']), node=row['id'])
        if row.get('source'):
            model['concept'] = sources(row)
            if outline(row) is not None:
                model['measured'] = outline(row)
        else:
            out['invented'][row['id']] = record.ruling(row['invented'])
        if row.get('tier') == 'card':
            model['allowed_card'] = 'the plan gives this piece the card tier'
        if 'free' in row:
            model['free'] = record.quote(row['id'], row['free'])
        links = [{k: v for k, v in link.items() if k != 'part'} for link in record.links(row)]
        if links:
            model['connections'] = links
        out['models'].append(model)
    return out


def camera_file(record, name):
    """One camera in the format of project_landmarks.py."""
    solved = record.solve(f'cameras.{name}', {k: v for k, v in record.cameras[name].items() if k != 'by'})
    out = {'generated': NOTE}
    out.update((k, solved[k]) for k in ('picture', 'width', 'height', 'sensor_width', 'tolerance_px')
               if k in solved)
    out['camera'] = {'roll': 0, **{k: solved[k] for k in ('pos', 'target', 'lens', 'roll') if k in solved}}
    out['landmarks'] = solved.get('landmarks', [])
    return out


def builder(record):
    """Plain numbers for the script that builds the scene."""
    data = record.data
    out = {'generated': NOTE, 'units': 'metres and degrees; turn is about x, then y, then z',
           'floor': record.solve('frame', data.get('frame', {}).get('floor')),
           'states': data.get('states', []), 'open_questions': record.open_questions(),
           'cameras': {name: camera_file(record, name) for name in record.cameras},
           'values': {name: record.solve('values', v['is']) for name, v in record.values.items()},
           'materials': {name: record.solve(name, {k: v for k, v in entry.items() if k != 'by'})
                         for name, entry in data.get('materials', {}).items()},
           'pieces': [], 'lights': []}
    for row in record.pieces:
        piece = {'id': row['id'], 'name': row['name'], 'kind': row.get('kind', 'object')}
        for field in ('tier', 'parent', 'material'):
            if field in row:
                piece[field] = row[field]
        if piece['kind'] != 'group':
            for field in ('at', 'turn', 'size', *(('from', 'to') if 'from' in row else ())):
                piece[field] = [round(v, 6) for v in record.solved(row['id'], field)]
            piece['origin'] = 'middle' if 'from' in row else row.get('origin', 'bottom')
            for field in ('points', 'parts', 'extra'):
                if field in row:
                    piece[field] = record.solve(row['id'], row[field])
            piece['connections'] = record.links(row)
        for field in ('free', 'detail'):
            if field in row:
                piece[field] = record.quote(row['id'], row[field])
        if record.waiting(row):
            piece['waiting'] = record.waiting(row)
        out['pieces'].append({**piece, **seen_in(row)})
    for row in record.lights:
        light = record.solve(row['id'], {k: v for k, v in row.items()
                                         if k not in ('by', 'source', 'invented', 'state')})
        out['lights'].append({**light, 'states': record.states(row), **seen_in(row),
                              **({'waiting': record.waiting(row)} if record.waiting(row) else {})})
    return out


def seen_in(row):
    """Where the pictures show a row, so a review can ask about it there."""
    places = [{'picture': picture, 'box': box} for picture, box in boxes(row).items()]
    return {'source': places} if places else {}


def dump(data):
    """JSON with one line per row, so a change shows as the rows it touches."""
    lines = []
    for key, value in data.items():
        if isinstance(value, list) and value and isinstance(value[0], dict):
            inner = ',\n'.join('  ' + json.dumps(v, ensure_ascii=False) for v in value)
            text = f'[\n{inner}\n ]'
        else:
            text = json.dumps(value, ensure_ascii=False)
        lines.append(f' {json.dumps(key)}: {text}')
    return '{\n' + ',\n'.join(lines) + '\n}\n'


# Plan tables

def sources(row):
    return '; '.join(f'{picture}: {", ".join(show(v) for v in box)}'
                     for picture, box in boxes(row).items())


def table(columns, rows):
    lines = ['| ' + ' | '.join(columns) + ' |', '| ' + ' | '.join('---' for _ in columns) + ' |']
    for row in rows:
        cells = (str(c).replace('|', '\\|').replace('\n', ' ') or '-' for c in row)
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def tables(*parts):
    """Several tables of one block, without the empty ones."""
    return '\n\n'.join(table(columns, rows) for columns, rows in parts if rows)


def link_text(link):
    if 'free' in link:
        return f'{link["part"]} free: {link["free"]}'
    depth = f', {show(link["depth"])} deep' if 'depth' in link else ''
    return f'{link["part"]} {link["how"]} {link["to"]}{depth}'


def holders(links):
    """What carries a piece. A joint counts only where nothing rests or hangs."""
    for words in (('rests on', 'hangs from'), ('fixed to', 'inserted into')):
        names = dict.fromkeys(link['to'] for link in links if link.get('how') in words)
        if names:
            return ', '.join(names)
    return ''


def parts_text(record, row):
    out = []
    for name, count in record.solve(row['id'], row.get('parts', {})).items():
        if isinstance(count, dict):
            made = ' + '.join(f'{show(v)} {k}' for k, v in count['of'].items())
            out.append(f'{show(count["total"])} {name} ({made})')
        else:
            out.append(f'{show(count)} {name}')
    return '; '.join(out)


def detail_text(record, row):
    """The display detail, with every further number the builder gets."""
    name = row['id']
    out = [f'part of {row["parent"]}'] if 'parent' in row else []
    out += [record.quote(name, row['detail'])] if 'detail' in row else []
    out += [f'{k} {show(v)}' for k, v in record.solve(name, row.get('extra', {})).items()]
    out += [f'{k} at {show(record.solved(name, k))}' for k in row.get('points', {})]
    return '; '.join(out)


def material_text(row):
    materials = row['material']
    return ', '.join(materials) if isinstance(materials, list) else materials


def frame_table(record):
    frame = record.data.get('frame', {})
    given = [(f'frame.{k}', frame[k], frame) for k in ('floor', 'tolerance') if k in frame]
    given += [(f'values.{name}', entry['is'], entry) for name, entry in record.values.items()]
    rows = []
    for name, value, row in given:
        solved = record.solve('values', value)
        field = name.split('.')[1] if name.startswith('frame') else 'is'
        rows.append([name, show(solved),
                     record.label_text(name, row, [(field, value, 'value')])])
    cameras = []
    for name, row in record.cameras.items():
        made = camera_file(record, name)
        view = made['camera']
        cameras.append([name, made['picture'], show(view['pos']), show(view['target']),
                        show(view['lens']), show(view['roll']), show(made['sensor_width']),
                        f'{show(made["width"])} x {show(made["height"])}',
                        record.labels(row, f'cameras.{name}')])
    return tables((['value', 'is', 'value label'], rows),
                  (['camera', 'picture', 'position', 'target', 'lens', 'roll', 'sensor width',
                    'frame in pixels', 'value labels'], cameras))


def structure_table(record):
    rows = []
    for row in record.pieces:
        if row.get('kind') != 'structure':
            continue
        name, links = row['id'], record.links(row)
        size, turn = record.solved(name, 'size'), record.solved(name, 'turn')
        longest = 0 if 'from' in row else max(range(3), key=lambda i: size[i])
        names = ('from', 'to') if 'from' in row else (('x0', 'x1'), ('y0', 'y1'), ('bottom', 'top'))[longest]
        ends = [record.solved(name, end) for end in names]
        run = [b - a for a, b in zip(*ends)]
        slope = math.degrees(math.atan2(abs(run[2]), math.hypot(run[0], run[1])))
        across = [size[i] for i in range(3) if i != longest]
        along = ' '.join(f'{"+" if v > 0 else "-"}{a}' for a, v in zip('xyz', run)
                         if abs(v) > 0.01 * size[longest])
        rows.append([name, record.quote(name, row['name']), ' x '.join(map(show, across)),
                     material_text(row), f'{show(size[longest])}, {show(ends[0])} to {show(ends[1])}',
                     '; '.join(map(link_text, links)), f'slope {show(slope)}, turn {show(turn)}',
                     holders(links), along, parts_text(record, row),
                     detail_text(record, row), record.labels(row)])
    return tables((['id', 'member', 'section', 'material', 'span', 'ends/connections', 'angle',
                    'bears on', 'spans along', 'parts', 'display detail', 'value labels'], rows))


def items_table(record):
    rows = []
    for row in record.pieces:
        if row.get('kind', 'object') != 'object':
            continue
        name, links = row['id'], record.links(row)
        turn = record.solved(name, 'turn')
        rows.append([name, record.quote(name, row['name']), 1, row['tier'],
                     sources(row) or f'ruled by {row["invented"]}', show(record.solved(name, 'at')),
                     f'{show(turn[2])}/{show(turn[0])}/{show(turn[1])}',
                     holders(links) or row.get('free', ''), '; '.join(map(link_text, links)),
                     parts_text(record, row), material_text(row),
                     detail_text(record, row),
                     ' x '.join(map(show, record.solved(name, 'size'))), record.labels(row)])
    groups = [[r['id'], r['name'], ', '.join(p['id'] for p in record.pieces if p.get('parent') == r['id']),
               detail_text(record, r)] for r in record.pieces if r.get('kind') == 'group']
    return tables((['id', 'item', 'count', 'tier', 'source', 'position', 'yaw/pitch/roll', 'support/mount',
                    'contacts (part -> part)', 'parts', 'materials', 'display detail', 'size',
                    'value labels'], rows), (['group', 'name', 'pieces', 'display detail'], groups))


def contacts_table(record):
    rows = []
    for row in record.pieces:
        if 'free' in row:
            rows.append([row['id'], 'whole piece', '', 'free', '', record.quote(row['id'], row['free']), ''])
        for (point, _, _, *depth), link in zip(row.get('connections', []), record.links(row)):
            last = link.get('free') or (show(link['depth']) if depth else '')
            labels = record.label_text(row['id'], row, [
                ('connections', point if isinstance(point, list) else None, 'point'),
                ('connections', depth[0] if depth else None, 'depth')])
            rows.append([row['id'], link['part'], show(link['at']), link.get('how', 'free'),
                         link.get('to', ''), last, labels])
    reasons = list(record.data.get('anchors', {}).items())
    reasons += [[f'{a} touches {b}', reason] for a, b, reason in record.data.get('touch', [])]
    return tables((['id', 'end or part', 'point', 'how', 'target', 'depth, or free + reason',
                    'value labels'], rows), (['anchor or touching pair', 'reason'], reasons))


def lights_table(record):
    parts = []
    for state in record.data.get('states', []):
        rows = []
        for row in record.lights:
            if state not in record.states(row):
                continue
            light = record.solve(row['id'], {k: v for k, v in row.items() if k != 'by'})
            aim = [show(light['at'])] if 'at' in light else []
            aim += [f'{word} {show(light[word])}' for word in ('aim', 'direction') if word in light]
            power = [f'{word} {show(light[word])}' for word in ('cone', 'radius', 'power') if word in light]
            colour = [show(light['colour'])] if 'colour' in light else []
            colour += [f'{show(light["kelvin"])} K'] if 'kelvin' in light else []
            rows.append([row['id'], row.get('fixture', row['kind']), row['kind'], ' '.join(aim),
                         ', '.join(power), ' '.join(colour), 'yes' if row['shadows'] else 'no',
                         f'{light["detail"]} [{sources(row) or "ruled by " + row["invented"]}]',
                         record.labels(row)])
        if rows:
            parts.append(f'State: {state}\n\n' + table(
                ['id', 'source', 'kind', 'place/aim', 'cone/power', 'colour', 'shadows',
                 'pools and evidence', 'value labels'], rows))
    return '\n\n'.join(parts)


def materials_table(record):
    rows = []
    for name, entry in record.data.get('materials', {}).items():
        solved = record.solve(name, {k: v for k, v in entry.items() if k != 'by'})
        rest = '; '.join(f'{k} {show(v)}' for k, v in solved.items() if k != 'look')
        used = [r['id'] for r in record.pieces if name in (r.get('material') or [])
                and (isinstance(r['material'], list) or r['material'] == name)]
        rows.append([name, solved['look'], rest, ', '.join(used)])
    return tables((['material', 'look', 'values', 'used by'], rows))


def questions_table(record):
    rows = [[n, q['ask'], q.get('answer') or 'OPEN',
             ', '.join(r['id'] for r in record.pieces + record.lights
                       if n in (r.get('by').values() if isinstance(r.get('by'), dict) else [r.get('by')])
                       or r.get('invented') == n)]
            for n, q in record.questions.items()]
    return tables((['question', 'ask', 'answer', 'rows that use it'], rows))


def provenance_table(record):
    rows = [[r['id'], sources(r) or f'none: ruled by {r["invented"]}',
             '-' if r.get('tier') == 'baked' else r['id'],
             '-' if r.get('tier') == 'baked' else r.get('file', record.data.get('scene_file'))]
            for r in record.pieces if r.get('kind') != 'group']
    evidence = [[n, next(k for k in e if k in ('measured', "author's decision")),
                 e.get('measured') or e.get("author's decision"),
                 f'{e["picture"]}: {", ".join(map(show, e["box"]))}' if 'picture' in e else e.get('file', '')]
                for n, e in record.evidence.items()]
    return tables((['plan id', 'picture and region', 'registry id', 'model'], rows),
                  (['evidence', 'label', 'method or ruling', 'crop or file'], evidence))


TABLES = {'frame': frame_table, 'structure': structure_table, 'items': items_table,
          'contacts': contacts_table, 'lights': lights_table, 'materials': materials_table,
          'questions': questions_table, 'provenance': provenance_table}


def fill_plan(record, text, path):
    """The plan with every marked block regenerated, and no other text changed."""
    for name, make in TABLES.items():
        start, end = f'<!-- scene-record:{name} -->', f'<!-- /scene-record:{name} -->'
        body = make(record)
        if text.count(start) != 1 or text.count(end) != 1 or text.index(end) < text.index(start):
            if not body and start not in text and end not in text:
                continue
            raise SystemExit(f'{path} needs one block for the {name} table. Put these two lines where '
                             f'it belongs:\n{start}\n{end}')
        head, rest = text.split(start)
        tail = rest.split(end)[1]
        text = f'{head}{start}\n<!-- {NOTE} -->\n\n{body or "None."}\n\n{end}{tail}'
    return text


def outputs(record, out_dir, plan_path):
    """Every generated file as its path and text."""
    files = {os.path.join(out_dir, 'registry.json'): dump(registry(record, out_dir)),
             os.path.join(out_dir, 'builder.json'): dump(builder(record))}
    for number, name in enumerate(record.cameras):
        file = f'camera-{name}.json' if number else 'camera.json'
        files[os.path.join(out_dir, file)] = dump(camera_file(record, name))
    if plan_path:
        files[plan_path] = fill_plan(record, read_text(plan_path), plan_path)
    return files


def write(files, plan_path):
    """Writes the generated files, but never over a file made by someone else."""
    for path in files:
        if path != plan_path and os.path.isfile(path) and NOTE not in read_text(path):
            raise SystemExit(f'{path} was not generated by this tool. Move it, or give another folder '
                             'with --out')
    for path, text in files.items():
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)


def stale(files):
    """Each generated file that differs from the record, with the first place."""
    found = []
    for path, wanted in files.items():
        if not os.path.isfile(path):
            found.append(f'{path}: is missing')
            continue
        have = read_text(path)
        if have != wanted:
            pairs = itertools.zip_longest(have.split('\n'), wanted.split('\n'), fillvalue='the end')
            line, (old, new) = next((i, p) for i, p in enumerate(pairs, 1) if p[0] != p[1])
            spot = next((i for i, (a, b) in enumerate(zip(old, new)) if a != b), min(len(old), len(new)))
            cut = slice(max(0, spot - 30), spot + 40)
            found.append(f'{path}:{line}: holds "{old[cut]}", but the record gives "{new[cut]}"')
    return found


# Inventory

def uncovered(record, inventory_path, grid_path, aliases_path):
    """Each inventoried thing that no row of the record covers in its cell."""
    aliases = compare_inventory.load_aliases(aliases_path)
    seen = compare_inventory.load(inventory_path, aliases)
    grid = read_json(grid_path)
    cells = {(p['file'], c['cell']): c['box'] for p in grid['pictures'] for c in p['cells']}
    found = []
    for key, cell in seen.items():
        if key not in cells:
            found.append(f'{key[0]} {key[1]}: is in the inventory, but not in the grid')
            continue
        left, top, right, bottom = cells[key]
        rows = []
        for row in record.pieces:
            box = boxes(row).get(key[0])
            if not box or box[0] >= right or box[2] <= left or box[1] >= bottom or box[3] <= top:
                continue
            rows.append({'count': 1, 'thing': compare_inventory.phrase(row['name'], aliases),
                         'holder': compare_inventory.phrase('', aliases)})
        _, _, missing = compare_inventory.pair_up(rows, cell['objects'])
        for thing, count in zip(cell['objects'], missing):
            if count:
                found.append(f'{key[0]} {key[1]}: no row covers {count} of {thing["count"]} '
                             f'"{thing["name"]}" on "{thing["support"]}"')
    return found


# Self-test

def example():
    """A small sound record that uses every part of the format."""
    return {
        'scene_file': 'scene.glb',
        'frame': {'floor': 0, 'tolerance': 0.001, 'by': 'survey'},
        'states': ['day', 'night'],
        'cameras': {
            'main': {'picture': 'main.png', 'width': 100, 'height': 80, 'sensor_width': 36,
                     'pos': [0, -9, 1.6], 'target': [0, 2, '=lamp.flame.z'], 'lens': 28, 'roll': 2,
                     'landmarks': [{'name': 'lamp top', 'concept_px': [60, None],
                                    'xyz': ['=lamp.top.x', '=lamp.top.y', '=lamp.top.z']}],
                     'by': 'fit'},
            'side': {'picture': 'main.png', 'width': 100, 'height': 80, 'sensor_width': 36,
                     'pos': [5, 0, 1.6], 'target': [0, 0, 1], 'lens': 35, 'by': 'survey'}},
        'measured': 'measured.json',
        'anchors': {'cliff': 'the rock face is not part of this scene'},
        'touch': [['crate-a', 'crate-b', 'the lid sits in a groove']],
        'evidence': {
            'view': {'measured': 'the source box projected through the main camera'},
            'fit': {'measured': 'fitted to the landmarks'},
            'survey': {'measured': 'the door height', 'picture': 'main.png', 'box': [4, 6, 11, 40]},
            'kept': {"author's decision": 'keep the second crate'}},
        'questions': {'q1': {'ask': 'How tall is the hidden box?', 'answer': '0.2 m'}},
        'values': {'pitch': {'is': 1.5, 'by': 'survey'}, 'half': {'is': '=values.pitch / 2'},
                   'corner': {'is': [1, 2, 3], 'by': 'survey'}},
        'materials': {'oak': {'look': 'dark aged oak', 'colour': [0.2, 0.12, 0.07], 'by': 'survey'},
                      'iron': {'look': 'black iron'}},
        'pieces': [
            {'id': 'stack', 'name': 'crate stack', 'kind': 'group'},
            {'id': 'crate-a', 'name': 'crate', 'tier': 'standard', 'material': 'oak', 'parent': 'stack',
             'at': [1.2, 3, '=frame.floor'], 'turn': 90, 'size': [0.8, 0.5, 0.4],
             'parts': {'batten': 6, 'nail': {'total': 24, 'of': {'front': 16, 'back': 8}}},
             'detail': 'lid at {crate-a.top.z}, stencilled "42"',
             'extra': {'lid': 0.02, 'shape': 'box'},
             'connections': [['bottom', 'rests on', 'floor']],
             'source': {'main.png': {'box': [10, 50, 30, 70], 'measured': 1}}, 'by': 'view'},
            {'id': 'crate-b', 'name': 'wooden crate', 'tier': 'standard', 'material': ['oak', 'iron'],
             'parent': 'stack', 'at': ['=crate-a.at.x', '=crate-a.at.y', '=crate-a.top.z'],
             'turn': [0, 0, '=crate-a.turn.z + 10'], 'size': [0.6, 0.4, '=crate-a.size.z / 2'],
             'connections': [['bottom', 'rests on', 'crate-a']],
             'source': {'main.png': [12, 40, 28, 50]}, 'by': {'*': 'view', 'size': 'q1'}},
            {'id': 'post-{n}', 'each': {'n': 2}, 'name': 'post', 'kind': 'structure', 'material': 'oak',
             'at': ['=values.pitch * {n}', 0, 0], 'turn': 0, 'size': [0.2, 0.2, 2],
             'connections': [['bottom', 'rests on', 'floor'], ['top', 'fixed to', 'beam']],
             'source': {'main.png': [40, 0, 60, 80]}, 'by': {'*': 'view', 'each': 'survey'}},
            {'id': 'beam', 'name': 'beam', 'kind': 'structure', 'material': 'oak',
             'from': ['=post-1.lo.x', 0, '=post-1.top.z + self.section.y / 2'],
             'to': ['=post-2.hi.x', 0, '=post-2.top.z + self.section.y / 2'], 'section': [0.2, 0.3],
             'connections': [[['=post-1.at.x', 0, '=post-1.top.z'], 'rests on', 'post-1'],
                             [['=post-2.at.x', 0, '=post-2.top.z'], 'rests on', 'post-2']],
             'source': {'main.png': [40, 0, 90, 10]}, 'by': 'view'},
            {'id': 'brace', 'name': 'brace', 'kind': 'structure', 'material': 'oak', 'section': [0.1, 0.1],
             'from': ['=post-1.x1.x - 0.04', 0, 1.4], 'to': ['=post-1.x1.x + 0.5', 0, '=beam.lo.z + 0.04'],
             'connections': [['from', 'inserted into', 'post-1', '=0.04 / cos(self.turn.y)'],
                             ['to', 'inserted into', 'beam', 0.05]],
             'source': {'main.png': [42, 10, 50, 30]}, 'by': 'view'},
            {'id': 'lamp', 'name': 'lamp', 'tier': 'hero', 'material': 'iron', 'origin': 'top',
             'at': [2.5, 0, '=beam.lo.z'], 'turn': 0, 'size': [0.2, 0.2, 0.3],
             'points': {'flame': [0, 0, -0.2]}, 'connections': [['top', 'hangs from', 'beam']],
             'source': {'main.png': [60, 10, 70, 20]}, 'by': 'view'},
            {'id': 'hidden-box', 'name': 'box', 'tier': 'background', 'material': 'oak',
             'at': [4, 4, 0], 'turn': 0, 'size': [0.2, 0.2, 0.2], 'invented': 'q1',
             'connections': [['bottom', 'rests on', 'floor']], 'by': 'kept'},
            {'id': 'bird', 'name': 'bird', 'tier': 'card', 'material': 'iron', 'at': [0, 0, 5], 'turn': 0,
             'size': [0.2, 0.2, 0.01], 'free': 'in flight', 'source': {'main.png': [0, 0, 5, 5]},
             'by': 'view'}],
        'lights': [
            {'id': 'sun', 'state': 'day', 'kind': 'sun', 'direction': [-0.8, 0.1, -0.6], 'power': 3,
             'kelvin': 5600, 'shadows': True, 'detail': 'bright shapes on the floor',
             'source': {'main.png': [0, 0, 90, 20]}, 'by': 'view'},
            {'id': 'flame', 'state': ['day', 'night'], 'kind': 'point', 'fixture': 'lamp',
             'at': ['=lamp.flame.x', '=lamp.flame.y', '=lamp.flame.z'], 'power': 15,
             'colour': [1, 0.6, 0.3], 'shadows': True, 'detail': 'warm pool below',
             'source': {'main.png': [60, 10, 70, 20]}, 'by': 'view'}]}


def selftest():
    folder = tempfile.mkdtemp()
    outlines = {'picture': 'concepts/main.png', 'items': [{'name': 'lamp', 'box': [60, 10, 70, 20]},
                                                          {'name': 'crate', 'box': [11, 50, 30, 69]}]}
    for name, text in (('main.png', 'picture'), ('side.png', 'picture'),
                       ('measured.json', json.dumps(outlines))):
        with open(os.path.join(folder, name), 'w') as f:
            f.write(text)

    def row(data, name):
        return next(r for r in data['pieces'] + data['lights'] if r['id'] == name)

    def faults(change=None):
        data = example()
        if change:
            change(data)
        return Record(data, folder).faults

    def put(where, **fields):
        return lambda data: row(data, where).update(fields)

    def drop(name, field):
        return lambda data: row(data, name).pop(field)

    def breaks(change, words, only=True):
        found = faults(change)
        assert any(words in f for f in found), f'no "{words}" in {found}'
        assert not only or len(found) == 1, f'one fault was reported as {found}'

    def near(a, b):
        return all(abs(x - y) < 1e-6 for x, y in zip(a, b))

    try:
        assert not faults(), faults()
        record = Record(example(), folder)

        # Geometry: turns, ends, points and runs.
        assert near(record.solved('crate-a', 'hi'), [1.45, 3.4, 0.4]), record.solved('crate-a', 'hi')
        assert near(record.solved('crate-a', 'x1'), [1.2, 3.4, 0.2]), record.solved('crate-a', 'x1')
        assert near(record.solved('crate-b', 'at'), [1.2, 3, 0.4])
        assert near(record.solved('crate-b', 'turn'), [0, 0, 100])
        assert near(record.solved('post-2', 'at'), [3, 0, 0]), 'a run lost its number'
        assert near(record.solved('beam', 'size'), [1.7, 0.2, 0.3])
        assert near(record.solved('beam', 'lo'), [1.4, -0.1, 2])
        assert near(record.solved('lamp', 'bottom'), [2.5, 0, 1.7]), 'a hung piece rose'
        assert near(record.solved('lamp', 'flame'), [2.5, 0, 1.8])
        assert near(rotate((30, 40, 50), (1, 2, 3)), (1.801281, 2.50769, 2.113499)), \
            'a turn differs from the one Blender gives'
        for ends in (((0, 0, 0), (1, 2, 3)), ((1, 1, 1), (1, 1, 4)), ((2, 0, 1), (-1, 1, 0))):
            data = example()
            row(data, 'brace').update({'from': list(ends[0]), 'to': list(ends[1])})
            leaning = Record(data, folder)
            assert near(leaning.solved('brace', 'x0'), ends[0]) and \
                near(leaning.solved('brace', 'x1'), ends[1]), f'a member misses its ends {ends}'

        # One change moves everything that depends on it, in every copy.
        data = example()
        row(data, 'crate-a').update(at=[5, 6, 0.1], size=[0.8, 0.5, 1])
        moved = Record(data, folder)
        assert near(moved.solved('crate-b', 'at'), [5, 6, 1.1]) and \
            near(moved.solved('crate-b', 'size'), [0.6, 0.4, 0.5])
        link = next(m for m in registry(moved, folder)['models'] if m['name'] == 'crate-b')['connections'][0]
        assert near(link['at'], [5, 6, 1.1]), 'a contact point stayed behind'
        assert '(5, 6, 1.1)' in contacts_table(moved) and 'lid at 1.1' in items_table(moved)
        assert 'stencilled "42"' in items_table(moved), 'a quoted number was lost'

        # Labels and evidence.
        breaks(drop('lamp', 'by'), 'no label', only=False)
        breaks(put('crate-a', by={'*': 'view', 'size': 'guess'}), 'not in the record')
        breaks(put('crate-a', by={'*': 'view', 'sizes': 'view'}), 'does not have')
        breaks(lambda d: d['evidence']['kept'].update({"author's decision": ' '}), 'nothing more')
        breaks(lambda d: d['evidence']['view'].update({"author's decision": 'x'}), 'is either')
        breaks(lambda d: d['evidence']['survey'].update(picture='lost.png'), 'is not in')
        breaks(lambda d: d['evidence']['view'].update(file='lost.json'), 'does not exist')
        breaks(lambda d: d['evidence'].update(q1={'measured': 'x'}), 'name of a question')
        breaks(lambda d: d['questions']['q1'].update(ask=''), 'asks nothing')
        breaks(put('hidden-box', by='view'), 'names a crop', only=False)
        breaks(lambda d: d['values']['pitch'].pop('by'), 'no label')
        breaks(lambda d: d['frame'].pop('by'), 'no label', only=False)
        breaks(lambda d: d['materials']['oak'].pop('by'), 'no label')
        breaks(put('post-{n}', by={'at': 'view', 'size': 'view', 'turn': 'view'}), 'each')

        breaks(lambda d: d['values'].update(gap={'is': '=values.pitch + 0.3'}), 'no label')
        assert not faults(lambda d: d['values'].update(gap={'is': '=(1 - values.pitch) / 2'})), \
            'halving needed a label'

        # Wrong types are reported before anything is computed.
        for change, words in ((lambda d: d.update(pieces={}), 'pieces: holds'),
                              (lambda d: d['pieces'].append('crate'), 'pieces: holds "crate"'),
                              (lambda d: d['frame'].update(by=[1]), 'frame.by: holds'),
                              (put('lamp', material=[['oak']]), 'lamp.material: holds'),
                              (put('lamp', connections=[['top', ['hangs'], 'beam']]), 'needs words'),
                              (lambda d: d['values'].update(pitch=2), 'values: holds 2')):
            breaks(change, words)

        # Numbers and formulas.
        for wrong in ('about 0.5', '0.5-0.6', '~2', None, True, '0.5', float('nan')):
            breaks(put('lamp', size=[0.2, wrong, 0.3]), 'not an exact number')
        breaks(put('lamp', size=[0.2, '=0.5-0.6', 0.3]), 'uses no other value')
        breaks(put('lamp', size=[0.2, '=beam.size.x +', 0.3]), 'not a formula')
        breaks(put('lamp', size=[0.2, '=beam.size.x ** 2', 0.3]), 'cannot use')
        breaks(put('lamp', size=[0.2, '=open(beam.size.x)', 0.3]), 'cannot use')
        breaks(put('lamp', size=[0.2, '=beam.size.x / (beam.size.x - beam.size.x)', 0.3]), 'by zero')
        breaks(put('lamp', size=[0.2, '=sqrt(0 - beam.size.x)', 0.3]), 'no result')
        breaks(put('lamp', size=[0.2, '=joist.size.x', 0.3]), 'names no row')
        breaks(put('lamp', size=[0.2, '=beam.size.x-beam.size.y', 0.3]), 'spaces around')
        breaks(put('lamp', size=[0.2, '=beam.width.x', 0.3]), 'does not have')
        breaks(put('lamp', size=[0.2, '=beam.size', 0.3]), 'needs one axis')
        breaks(put('lamp', size=[0.2, '=values.depth', 0.3]), 'not in the record')
        breaks(put('lamp', size=[0.2, '=beam.section.z', 0.3]), 'no such axis')
        breaks(put('lamp', size=[0.2, 0.3]), 'needs 3 numbers')
        breaks(put('lamp', size=[0.2, 0, 0.3]), 'larger than zero')
        maths = example()
        maths['values']['sum'] = {'by': 'survey', 'is': '=min(values.pitch, 9) * sin(30) + max(1, values.half) + '
                                        'sqrt(values.pitch * 6) - cos(60) + atan(values.pitch / 1.5) '
                                        '+ values.corner.z'}
        maths['values']['minus'] = {'is': '=-values.pitch + 1'}
        maths = Record(maths, folder)
        assert not maths.faults, maths.faults
        assert near([maths.read('', 'values.sum'), maths.read('', 'values.minus')], [52.25, -0.5])

        # A loop is named once, and a fault is reported only where it is.
        breaks(put('crate-a', at=['=crate-b.at.x', 3, 0]), 'depends on itself: ')
        breaks(put('crate-a', size=[0.8, 0.5, 'tall']), 'crate-a.size.z')
        breaks(put('beam', section=[0.2, 'thick']), 'beam.section.y')

        # Text.
        breaks(put('crate-a', detail='lid 0.4 high'), 'bare number 0.4')
        breaks(put('crate-a', detail='several nails'), 'says "several"')
        assert not faults(put('crate-a', detail='beside post-2')), 'an id was read as a number'
        breaks(put('crate-a', detail='lid at {crate-z.top.z}'), 'names no row')
        breaks(put('crate-a', detail='lid at {crate-a.top.z + 0.1}'), 'holds a typed number')
        breaks(put('crate-a', detail='=crate-a.top.z'), 'where a text belongs')
        breaks(put('crate-a', extra={'lid': 0.02, 'shape': '3 planks'}), 'bare number 3')

        # Rows.
        breaks(lambda d: d['pieces'].append(dict(row(d, 'lamp'))), 'id of two rows')
        breaks(put('lamp', id='lamp 1'), 'needs an id', only=False)
        breaks(put('lamp', id='floor'), 'keeps for itself', only=False)
        breaks(put('bird', count=3), 'one row per piece')
        breaks(put('bird', colour='red'), 'unknown field "colour"')
        breaks(lambda d: d.update(props=[]), 'unknown field "props"')
        breaks(put('bird', kind='prop'), 'is of kind')
        breaks(put('bird', tier='main'), 'needs a tier')
        breaks(put('bird', name=''), 'bird.name: is empty')
        breaks(put('bird', material='tin'), 'not in "materials"')
        breaks(put('bird', parent='flock'), 'parent "flock"')
        breaks(put('stack', parent='crate-a'), 'its own parent', only=False)
        breaks(lambda d: d['pieces'].append({'id': 'pile', 'name': 'pile', 'kind': 'group'}),
               'no piece in it')
        breaks(put('post-{n}', each={'n': 1.5}), 'whole numbers', only=False)
        breaks(put('post-{n}', each={'n': '=values.bays'}), 'post-{n}.each.n', only=False)
        assert fill({'a-{n-1}': ['{n+10} {m} {x.y}']}, {'n': 2, 'm': 7}) == {'a-1': ['12 7 {x.y}']}
        assert not faults(put('post-{n}', each={'n': [1, '=values.pitch * 2 - 1']})), 'a counted run failed'
        baked = put('hidden-box', tier='baked')
        assert not faults(baked)
        breaks(lambda d: (baked(d), put('crate-a', connections=[['bottom', 'rests on', 'hidden-box']])(d)),
               'has no model')
        breaks(put('bird', source={'lost.png': [0, 0, 5, 5]}), 'is not in')
        breaks(put('bird', source={'main.png': [5, 0, 5, 5]}), 'needs a box')
        breaks(drop('bird', 'source'), 'has no source', only=False)
        breaks(put('hidden-box', invented='survey'), 'not an author\'s ruling')
        breaks(put('lamp', file='lamp.glb', turn=5), 'cannot do')
        breaks(lambda d: d.pop('scene_file'), 'has no model', only=False)
        breaks(drop('lamp', 'turn'), 'has no "turn"')
        breaks(put('lamp', origin='side'), 'lamp.origin')
        breaks(put('brace', size=[1, 1, 1]), 'gives both')
        breaks(put('brace', **{'from': [1, 1, 1], 'to': [1, 1, 1]}), 'one place')
        breaks(put('bird', points={'top': [0, 0, 0]}), 'another name')
        # Cameras and measured outlines.
        def camera(**fields):
            return lambda d: d['cameras']['main'].update(fields)

        breaks(camera(picture='lost.png'), 'is not in')
        breaks(camera(lens='wide'), 'cameras.main.lens')
        breaks(camera(fov=40), 'unknown field "fov"')
        breaks(camera(pos=[0, 1]), 'cameras.main.pos: needs 3')
        breaks(lambda d: d['cameras']['main'].pop('lens'), 'has no "lens"')
        breaks(lambda d: d['cameras']['side'].pop('by'), 'no label', only=False)
        breaks(lambda d: d['cameras']['side'].update(by='fit'), 'names a crop', only=False)
        breaks(camera(landmarks=[{'name': 'a', 'xyz': [1, 2], 'concept_px': [1, 2]}]), 'needs 3')
        breaks(camera(landmarks=[{'name': 'a', 'xyz': [1, 2, 3], 'concept_px': [None, None]}]),
               'may be null')

        def seen(box, index, picture='main.png'):
            return put('crate-a', source={picture: {'box': box, 'measured': index}})

        breaks(seen([10, 50, 30, 70], 0), 'points to "lamp"')
        breaks(seen([10, 50, 30, 70], 2), 'holds outlines 0 to 1')
        breaks(seen([10, 50, 30, 70], '1'), 'holds outlines')
        breaks(seen([10, 50, 30, 70], 1, 'side.png'), 'is an outline in')
        breaks(put('crate-a', source={p: {'box': [10, 50, 30, 70], 'measured': 1}
                                      for p in ('main.png', 'side.png')}), 'two measured outlines')
        breaks(lambda d: d.pop('measured'), 'names no "measured" file')
        breaks(lambda d: d.update(measured='lost.json'), 'does not exist')
        breaks(lambda d: d['anchors'].update(cliff=''), 'gives no reason')
        breaks(lambda d: d['anchors'].update(lamp='x'), 'id of a row')
        breaks(lambda d: d['touch'].append(['lamp', 'beam', '']), 'and a reason')

        # Part counts.
        breaks(put('crate-a', parts={'nail': {'total': 25, 'of': {'front': 16, 'back': 8}}}),
               'add up to 24')
        breaks(put('crate-a', parts={'nail': 2.5}), 'whole number')
        breaks(put('crate-a', parts={'nail': 0}), 'whole number')
        breaks(put('crate-a', parts={'nail': {'front': 16}}), 'needs a number')

        # Connections.
        def joined(*links):
            return put('lamp', connections=[list(link) for link in links])

        breaks(joined(), 'no connection')
        breaks(joined(('top', 'glued to', 'beam')), 'use one of')
        breaks(joined(('hook', 'hangs from', 'beam')), 'names the point "hook"')
        breaks(joined(('top', 'hangs from', 'rafter')), 'not a piece or an anchor')
        breaks(joined(('top', 'hangs from', 'sun')), 'not a piece or an anchor')
        breaks(joined(('top', 'hangs from', 'lamp')), 'to itself')
        breaks(joined(('top', 'hangs from', 'stack')), 'has no model')
        breaks(joined(('top', 'inserted into', 'beam')), 'always')
        breaks(joined(('top', 'hangs from', 'beam', 0.1)), 'always')
        breaks(joined(('top', 'inserted into', 'beam', -0.1)), 'below zero')
        breaks(joined(('top', 'hangs from')), 'must be')
        breaks(joined(('top', 'free', '')), 'is empty')
        breaks(lambda d: (d['frame'].pop('floor'), row(d, 'crate-a').update(at=[1, 1, 0])),
               'gives no floor', only=False)
        assert not faults(joined(('top', 'hangs from', 'cliff'), ('bottom', 'free', 'a loose end')))

        # Lights.
        breaks(put('sun', state='dawn'), 'not in "states"')
        breaks(put('sun', kind='glow'), 'is of kind')
        breaks(drop('sun', 'power'), 'has no "power"')
        breaks(drop('sun', 'direction'), '"aim" or "direction"')
        breaks(drop('sun', 'kelvin'), '"colour" or "kelvin"')
        breaks(drop('flame', 'at'), 'has no "at"')
        breaks(put('flame', kind='spot', aim=[0, 0, 0]), 'has no "cone"')
        breaks(put('flame', fixture='torch'), 'is not a piece')
        breaks(put('sun', shadows='yes'), 'true or false')
        breaks(drop('sun', 'by'), 'no label', only=False)

        # A file that cannot be read says why. JSON alone keeps the last of two
        # equal keys in silence.
        for text, words in (('{"frame": {"floor": 0, "floor": 1}}', 'appears twice'), ('[]', 'not an object'),
                            ('{"frame": ', 'not a valid record'), (None, 'cannot read')):
            path = os.path.join(folder, 'bad.json' if text else 'absent.json')
            if text:
                with open(path, 'w') as f:
                    f.write(text)
            try:
                read_json(path)
            except SystemExit as stop:
                assert words in str(stop), stop
            else:
                raise AssertionError(f'{text} was read')

        selftest_example(folder)
        selftest_files(folder, row)
        selftest_inventory(folder)
        print('scene_record selftest OK: labels, formulas, geometry, rows, generated copies '
              'and coverage')
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def selftest_example(folder):
    """Checks that the record shown at the top of this file is a sound one."""
    shown = __doc__[__doc__.index('{\n  "pictures"'):__doc__.index('\nLabels.')]
    data, home = json.loads(shown, object_pairs_hook=unique_keys), os.path.join(folder, 'shown')
    os.makedirs(os.path.join(home, data['pictures']))
    with open(os.path.join(home, data['pictures'], 'main.png'), 'w') as f:
        f.write('picture')
    with open(os.path.join(home, data['measured']), 'w') as f:
        json.dump({'picture': 'main.png', 'items': [{'name': 'crate', 'box': [310, 420, 520, 610]}] * 4}, f)
    record = Record(data, home)
    assert not record.faults, record.faults
    assert record.open_questions() == ['q1'] and registry(record, home)['models'][0]['measured'] == 3


def selftest_files(folder, row):
    """Builds the copies, then edits each one by hand and expects to be told."""
    record_path, plan = os.path.join(folder, 'scene-record.json'), os.path.join(folder, 'plan.md')

    def save(data):
        with open(record_path, 'w') as f:
            json.dump(data, f)

    def run(*arguments):
        """The exit code and the printed text of one command."""
        lines = []
        code = command([*arguments[:1], record_path, *arguments[1:]], lines.append)
        return code, '\n'.join(map(str, lines))

    def read(path):
        with open(path, encoding='utf-8') as f:
            return f.read()

    data = example()
    save(data)
    blocks = ''.join(f'## {n}\n\nKeep {n}.\n\n<!-- scene-record:{n} -->\n<!-- /scene-record:{n} -->\n\n'
                     for n in TABLES)
    with open(plan, 'w') as f:
        f.write('# Plan\n\n' + blocks + 'The end.\n')
    files = [plan, *(os.path.join(folder, n) for n in ('registry.json', 'builder.json', 'camera.json',
                                                       'camera-side.json'))]

    code, said = run('build', '--plan', plan, '--check')
    assert code == 1 and said.count('is missing') == len(files) - 1, said
    assert not os.path.exists(files[1]), '--check wrote a file'
    assert run('build', '--plan', plan)[0] == 0
    assert run('build', '--plan', plan, '--check')[0] == 0, 'a fresh build was called stale'
    first = {path: read(path) for path in files}
    assert run('build', '--plan', plan)[0] == 0 and first == {p: read(p) for p in files}, \
        'building twice changed a copy'
    text = first[plan]
    assert all(f'Keep {n}.' in text for n in TABLES) and text.endswith('The end.\n')
    assert text.startswith('# Plan\n') and text.count(NOTE) == len(TABLES)
    assert '| crate-a | crate | 1 | standard | main.png: 10, 50, 30, 70 | (1.2, 3, 0) | 90/0/0 |' in text
    assert "author's decision (q1): size.x, size.y; derived: at.x =crate-a.at.x" in text, text
    assert '24 nail (16 front + 8 back)' in text and 'State: night' in text
    assert '| post-2 | post | 0.2 x 0.2 | oak | 2, (3, 0, 0) to (3, 0, 2) |' in text, text
    assert '| brace | from | (1.56, 0, 1.4) | inserted into | post-1 | 0.062 |' in text
    assert '| brace | to | (2.1, 0, 2.04) | inserted into | beam | 0.05 | measured (view): depth |' in text
    assert 'lid 0.02; shape box' in text and 'flame at (2.5, 0, 1.8)' in text
    assert 'from.x =post-1.x1.x - 0.04 with measured (view)' in text
    assert '| stack | crate stack | crate-a, crate-b |' in text and '| cliff | the rock face' in text
    assert 'crate-a touches crate-b' in text and 'turn (0, 0, 0) | floor | +z |' in text
    assert '| iron | black iron | - | crate-b, lamp, bird |' in text

    made, built, view, side = (json.loads(first[p]) for p in files[1:])
    assert all(d['generated'] == NOTE for d in (made, built, view, side))
    assert view['camera'] == {'roll': 2, 'pos': [0, -9, 1.6], 'target': [0, 2, 1.8], 'lens': 28}, view
    assert side['camera']['roll'] == 0 and side['landmarks'] == []
    marks = project_landmarks.project(view)['landmarks']
    assert marks[0]['concept_px'] == [60, None] and marks[0]['dy'] is None, marks
    assert '| main | main.png | (0, -9, 1.6) | (0, 2, 1.8) | 28 | 2 | 36 | 100 x 80 |' in text
    assert '| values.half | 0.75 | derived: value =values.pitch / 2 |' in text
    assert "| frame.floor | 0 | measured (survey): value |" in text
    names = {m['name']: m for m in made['models']}
    assert set(names) == {'crate-a', 'crate-b', 'post-1', 'post-2', 'beam', 'brace', 'lamp',
                          'hidden-box', 'bird'}, names
    assert made['floor'] == 0 and made['connection_tolerance'] == 0.001 and made['require_connections']
    assert made['invented'] == {'hidden-box': '0.2 m'} and 'concept' not in names['hidden-box']
    assert names['bird']['free'] == 'in flight' and names['bird']['allowed_card']
    assert names['lamp'] == {'name': 'lamp', 'file': 'scene.glb', 'node': 'lamp',
                             'concept': 'main.png: 60, 10, 70, 20', 'connections': [
                                 {'at': [2.5, 0, 2], 'how': 'hangs from', 'to': 'beam'}]}, names['lamp']
    assert [m['name'] for m in made['models'] if 'measured' in m] == ['crate-a'] and \
        names['crate-a']['measured'] == 1
    assert made['touch'][0]['reason'] and made['anchors']['cliff']
    pieces = {p['id']: p for p in built['pieces']}
    assert pieces['crate-b']['at'] == [1.2, 3, 0.4] and pieces['crate-a']['extra']['lid'] == 0.02
    assert pieces['brace']['origin'] == 'middle' and built['cameras']['main'] == view
    assert built['lights'][1]['at'] == [2.5, 0, 1.8] and built['lights'][1]['states'] == ['day', 'night']
    assert '=' not in json.dumps(built['pieces']), 'a formula reached the builder'
    assert pieces['lamp']['source'] == [{'picture': 'main.png', 'box': [60, 10, 70, 20]}]

    # A number changed by hand in any copy is caught and named.
    for path, old, new in ((plan, '(1.2, 3, 0) | 90/0/0', '(1.25, 3, 0) | 90/0/0'),
                           (files[1], '"at": [2.5, 0.0, 2.0]', '"at": [2.5, 0.0, 2.1]'),
                           (files[2], '"size": [0.8, 0.5, 0.4]', '"size": [0.8, 0.5, 0.5]')):
        assert old in first[path], (path, old)
        with open(path, 'w') as f:
            f.write(first[path].replace(old, new))
        code, said = run('build', '--plan', plan, '--check')
        assert code == 1 and os.path.basename(path) in said and 'the record gives' in said, said
        assert run('build', '--plan', plan)[0] == 0 and read(path) == first[path], 'a build kept an edit'

    # A baked piece has its row in the plan, and no model to audit.
    baked = example()
    row(baked, 'hidden-box')['tier'] = 'baked'
    baked = Record(baked, folder)
    assert 'hidden-box' not in json.dumps(registry(baked, folder))
    assert '| hidden-box | none: ruled by q1 | - | - |' in provenance_table(baked)

    # In another folder, the registry still points to the same model.
    other = os.path.join(folder, 'out')
    os.makedirs(other)
    assert run('build', '--out', other)[0] == 0
    path = json.loads(read(os.path.join(other, 'registry.json')))['models'][0]['file']
    assert path == os.path.join('..', 'scene.glb'), path

    # A file that someone else made is never written over.
    with open(files[3], 'w') as f:
        f.write('{"camera": {}}')
    try:
        run('build', '--plan', plan)
    except SystemExit as stop:
        assert 'not generated' in str(stop)
    else:
        raise AssertionError('a build wrote over a file it did not make')
    assert read(files[3]) == '{"camera": {}}'
    with open(files[3], 'w') as f:
        f.write(first[files[3]] + '\n')
    assert run('build', '--plan', plan, '--check')[0] == 1, 'a line added at the end passed'
    assert run('build', '--plan', plan)[0] == 0 and first[files[3]] == read(files[3])

    # A change to the record makes every copy stale, and a fault stops the build.
    data['cameras']['side']['lens'] = 30
    row(data, 'lamp')['at'][0] = 2.1
    save(data)
    code, said = run('build', '--plan', plan, '--check')
    assert code == 1 and all(os.path.basename(p) in said for p in files), said
    row(data, 'lamp')['at'][0] = 'left'
    save(data)
    assert run('build', '--plan', plan)[0] == 1 and first == {p: read(p) for p in files}, \
        'a faulty record was built'
    assert run('check')[0] == 1

    # An open question blocks the ready state, and nothing else.
    data = example()
    data['questions']['q1']['answer'] = ''
    save(data)
    code, said = run('check')
    assert code == 0 and 'NOT READY' in said and 'How tall' in said, said
    assert run('check', '--ready')[0] == 1, 'an open question passed as ready'
    assert run('build')[0] == 0
    built = json.loads(read(files[2]))
    assert built['open_questions'] == ['q1'] and \
        [p['id'] for p in built['pieces'] if p.get('waiting')] == ['crate-b', 'hidden-box']
    save(example())
    code, said = run('check', '--ready')
    assert code == 0 and 'READY' in said and 'NOT READY' not in said, said

    # A plan with no block for a table says which lines to add.
    with open(plan, 'w') as f:
        f.write(first[plan].replace('<!-- /scene-record:items -->', ''))
    try:
        run('build', '--plan', plan)
    except SystemExit as stop:
        assert 'scene-record:items' in str(stop)
    else:
        raise AssertionError('a plan with a broken block was filled')


def selftest_inventory(folder):
    grid, seen, names = (os.path.join(folder, n) for n in ('grid.json', 'seen.json', 'names.json'))
    with open(grid, 'w') as f:
        json.dump({'pictures': [{'file': 'main.png', 'cells': [
            {'cell': 'r1c1', 'box': [0, 30, 35, 80]}, {'cell': 'r1c2', 'box': [36, 0, 100, 80]}]}]}, f)
    with open(names, 'w') as f:
        json.dump({'crate': ['tea chest']}, f)

    def missing(*objects, cell='r1c1', aliases=None):
        with open(seen, 'w') as f:
            json.dump({'cells': [{'picture': 'main.png', 'cell': cell, 'objects': [
                {'name': n, 'count': c, 'support': s} for n, c, s in objects]}]}, f)
        return uncovered(Record(example(), folder), seen, grid, aliases)

    assert not missing(('crate', 1, 'floor'), ('crate', 1, 'crate')), 'two covered crates were reported'
    assert '1 of 3' in missing(('crate', 3, 'floor'))[0], 'a third crate was not missed'
    assert '"ladder"' in missing(('crate', 1, 'floor'), ('ladder', 1, 'floor'))[0]
    assert missing(('crate', 1, 'floor'), cell='r1c2'), 'a crate in another cell was covered'
    assert missing(('tea chest', 1, 'floor')) and not missing(('tea chest', 1, 'floor'), aliases=names)
    missing(('crate', 1, 'floor'))
    record, said = os.path.join(folder, 'scene-record.json'), []
    with open(record, 'w') as f:
        json.dump(example(), f)
    assert command(['check', record, '--inventory', seen, '--grid', grid], said.append) == 0, said
    assert any(line.startswith('NO PICTURE hidden-box') for line in said), said
    missing(('ladder', 1, 'floor'))
    assert command(['check', record, '--inventory', seen, '--grid', grid], said.append) == 1, said
    assert 'not in the grid' in missing(('crate', 1, 'floor'), cell='r9c9')[0]


def command(arguments, say=print):
    ap = argparse.ArgumentParser(prog='scene_record.py')
    ap.add_argument('command', choices=['check', 'build'])
    ap.add_argument('record', help='scene-record.json')
    ap.add_argument('--ready', action='store_true', help='fail while a question is open')
    ap.add_argument('--inventory', help='inventory JSON whose things the record must cover')
    ap.add_argument('--grid', help='grid.json written by inventory_grid.py')
    ap.add_argument('--aliases', help='the names file given to compare_inventory.py')
    ap.add_argument('--plan', help='the plan whose marked blocks to fill')
    ap.add_argument('--out', help='folder for registry.json and builder.json')
    ap.add_argument('--check', action='store_true', help='write nothing; fail on a stale copy')
    args = ap.parse_args(arguments)
    if args.inventory and not args.grid:
        ap.error('--inventory needs --grid')

    folder = os.path.dirname(os.path.abspath(args.record))
    record = Record(read_json(args.record), folder)
    found = list(record.faults)
    if args.inventory:
        found += uncovered(record, args.inventory, args.grid, args.aliases)
        for row in record.pieces:
            if not row.get('source') and row.get('invented'):
                say(f'NO PICTURE {row["id"]}: ruled by {row["invented"]}')
    for fault in found:
        say(f'FAULT {fault}')
    waiting = record.open_questions()
    for name in waiting:
        say(f'OPEN {name}: {record.questions[name]["ask"]}')
    if found:
        say(f'NOT READY: {len(found)} faults, {len(waiting)} open questions')
        return 1

    if args.command == 'build':
        files = outputs(record, args.out or folder, args.plan)
        if args.check:
            old = stale(files)
            for line in old:
                say(f'STALE {line}')
            if old:
                return 1
        else:
            write(files, args.plan)
        say(f'{"current" if args.check else "wrote"}: {", ".join(files)}')
    pieces = sum(r.get('kind') != 'group' for r in record.pieces)
    say(f'{"NOT READY" if waiting else "READY"}: {pieces} pieces, {len(record.lights)} lights, '
        f'0 faults, {len(waiting)} open questions')
    return 1 if args.ready and waiting else 0


def main():
    # A long chain of rows, each placed on the last, is read link by link.
    sys.setrecursionlimit(20000)
    if '--selftest' in sys.argv[1:]:
        selftest()
    else:
        sys.exit(command(sys.argv[1:]))


if __name__ == '__main__':
    main()
