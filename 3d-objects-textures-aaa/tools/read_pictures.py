"""Reads pictures with the newest Astra model through the Codex CLI: writes the
inventory of a concept picture, or lists how a render differs from the concept
and from the plan.

    python3 tools/read_pictures.py --check
    python3 tools/read_pictures.py inventory --grid inventory/grid.json \
        --out inventory/planner-inventory.json --jobs 3 --effort high
    python3 tools/read_pictures.py compare --grid inventory/grid.json \
        --concept concepts/main.png --render renders/main.png \
        --rows builder.json --out reviews/main-view.json
    python3 tools/read_pictures.py --selftest

Requires Pillow, and the `codex` command signed in. Before any run it checks
that codex is installed, that it is signed in, and that it lists an Astra model
that reads pictures, then takes the newest one listed. When a check fails it
stops, names the check and changes nothing: ask the author how to proceed.
--model runs another listed model, and only when the author chose it. Every
output names the model that read the pictures. It never overwrites --out, which
may hold edits: give each review round its own file.

Each crop is one separate run, which sees only its pictures and its question.
Finished answers stay in a folder beside --out, so a repeated command reads only
the crops that are missing, failed or changed. --cells r1c1,r2c3 reads only
those cells. When a crop fails or runs past --timeout, the tool keeps the good
answers, names the failed crops and writes no output.

inventory reads every crop that inventory_grid.py cut. It writes the shape that
compare_inventory.py reads, with more fields on each object:
{"model": "...", "cells": [{"picture": "a.png", "cell": "r1c1", "empty": false,
  "note": "", "objects": [{"name": "suitcase", "count": 1, "support": "shelf",
    "kind": "object", "detail": "red leather, brass corners", "pose": "lies flat",
    "parts": ["1 handle"], "connects": "", "box": [412, 300, 518, 371],
    "visibility": "full", "confidence": "high"}],
  "unclear": ["a dark shape behind the suitcase at [380, 290, 430, 360]"]}]}
"kind" is "object" or "structure", "connects" says what each end of a structural
member meets, and "box" is left, top, right, bottom in pixels of the whole
picture. It gives no tier: the planner decides that after the inventory is
complete. A thing cut by the edge of a crop comes back as a fragment, so read it
from the neighbouring cell that shows it whole.

compare takes a render from the same camera as the concept, brings it to the
concept's size and asks two questions about every cell of that picture. First it
shows the two crops, with both whole pictures for context, and asks for every
difference. Then, in a separate run, it adds the plan rows and asks which rows
the render does not meet and which pictured things have no row. The first run
never sees the plan, so it cannot repeat the plan's own mistakes. --rows takes a
text file, or a JSON list of rows, alone or under "pieces", "rows", "items" or
"models", so it reads the builder.json that scene_record.py writes. A row that
gives its place, as "box" with an optional "picture" or the same pair under
"source", goes only to the cells it touches; a row with no place goes to every
cell. Rows that no crop showed are listed at the end. --stage final also judges surface texture and wear, which a
mock-up does not have yet.

compare writes the findings as JSON, and as a markdown table beside it. It exits
1 when it has a finding, and 2 when a check or a crop failed. A model can be
wrong: open the two saved crops of a finding before you act on it.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

ASK_AUTHOR = ('Stop here and ask the author how to proceed. '
              'Do not switch to another model on your own.')
SEVERITIES = ('blocker', 'major', 'minor')
ROW_LISTS = ('pieces', 'rows', 'items', 'models')
DIFFERENCES = ('missing', 'extra', 'moved', 'wrong count', 'wrong size',
               'wrong shape or parts', 'wrong pose or contact',
               'wrong material or colour', 'wrong light')
# How far the shape of the render's frame may differ from the concept's.
FRAME_TOLERANCE = 0.01


class Stop(Exception):
    """A reason to end the run, in words for the author."""


# --- the model ---------------------------------------------------------------

def codex(*args):
    return subprocess.run(['codex', *args], capture_output=True, text=True)


def version(slug):
    """The numbers of a model name, so that 6.10 counts as newer than 6.9."""
    found = re.search(r'\d+(?:\.\d+)*', slug)
    return tuple(int(n) for n in found[0].split('.')) if found else ()


def choose_model(wanted=None):
    """The model to run, once every check on Codex has passed."""
    if not shutil.which('codex'):
        raise Stop(f'the codex command is not installed. {ASK_AUTHOR}')
    if codex('login', 'status').returncode:
        raise Stop(f'codex is not signed in (codex login status fails). {ASK_AUTHOR}')
    listing = codex('debug', 'models')
    try:
        models = json.loads(listing.stdout)['models']
    except (ValueError, KeyError, TypeError):
        raise Stop(f'codex does not list its models (codex debug models fails). {ASK_AUTHOR}')
    readers = {m['slug']: m for m in models if 'image' in (m.get('input_modalities') or [])}
    if wanted:
        if wanted not in readers:
            raise Stop(f'codex lists no model "{wanted}" that reads pictures. It lists: '
                       f'{", ".join(readers) or "none"}. {ASK_AUTHOR}')
        return wanted
    astra = [slug for slug, m in readers.items()
             if 'astra' in slug.lower() and m.get('visibility') != 'hide']
    if not astra:
        raise Stop(f'codex lists no Astra model that reads pictures. {ASK_AUTHOR}')
    return max(astra, key=version)


# --- one question to the model -----------------------------------------------

RUNNING = set()
RUNNING_LOCK = threading.Lock()


def stop_process(process):
    """Ends a run with every process it started."""
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass


def ask(model, effort, prompt, schema, images, timeout):
    """One separate Codex run: its answer, and the tokens it reports."""
    with tempfile.TemporaryDirectory() as folder:
        empty = os.path.join(folder, 'empty')
        os.mkdir(empty)
        schema_path = os.path.join(folder, 'schema.json')
        answer_path = os.path.join(folder, 'answer.json')
        with open(schema_path, 'w') as f:
            json.dump(schema, f)
        command = ['codex', 'exec', '-m', model, '-c', f'model_reasoning_effort={effort}',
                   '--sandbox', 'read-only', '--skip-git-repo-check', '--ephemeral',
                   '-C', empty, '--output-schema', schema_path, '-o', answer_path]
        for image in images:
            command += ['-i', os.path.abspath(image)]
        process = subprocess.Popen(command + ['-'], stdin=subprocess.PIPE, text=True,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   start_new_session=True)
        with RUNNING_LOCK:
            RUNNING.add(process)
        try:
            log, _ = process.communicate(prompt, timeout=timeout)
        except subprocess.TimeoutExpired:
            stop_process(process)
            process.communicate()
            raise Stop(f'no answer after {timeout:g} seconds')
        finally:
            with RUNNING_LOCK:
                RUNNING.discard(process)
        if process.returncode:
            said = [line.strip() for line in log.splitlines() if line.strip()]
            raise Stop(f'codex exit {process.returncode}: {" / ".join(said[-3:])[:400]}')
        try:
            with open(answer_path) as f:
                answer = json.load(f)
        except (OSError, ValueError):
            raise Stop('codex gave no answer in the asked form')
        tokens = re.findall(r'tokens used\s+([\d,]+)', log)
        return answer, int(tokens[-1].replace(',', '')) if tokens else None


def fingerprint(model, effort, question):
    """Changes when anything that shapes the answer changes."""
    digest = hashlib.sha256()
    for part in (model, effort, question['prompt'], json.dumps(question['schema'], sort_keys=True)):
        digest.update(part.encode() + b'\0')
    for image in question['images']:
        with open(image, 'rb') as f:
            digest.update(hashlib.sha256(f.read()).digest())
    return digest.hexdigest()


def kept_answer(path, key):
    try:
        with open(path) as f:
            kept = json.load(f)
    except (OSError, ValueError):
        return None
    return kept['answer'] if kept.get('key') == key else None


def ask_all(questions, folder, model, args):
    """Answers every question, from the kept answers where they still hold.

    Returns the answers by name, and the reasons of those that failed.
    """
    os.makedirs(folder, exist_ok=True)
    answers, failed, waiting = {}, {}, []
    for question in questions:
        question['key'] = fingerprint(model, args.effort, question)
        question['path'] = os.path.join(folder, question['name'] + '.json')
        kept = kept_answer(question['path'], question['key'])
        if kept is None:
            waiting.append(question)
        else:
            answers[question['name']] = kept
    print(f'{model}: {len(waiting)} to read, {len(answers)} already answered', flush=True)

    def run(question):
        start = time.time()
        answer, tokens = ask(model, args.effort, question['prompt'], question['schema'],
                             question['images'], args.timeout)
        question['check'](answer)
        seconds = round(time.time() - start)
        with open(question['path'], 'w') as f:
            json.dump({'key': question['key'], 'model': model, 'seconds': seconds,
                       'tokens': tokens, 'answer': answer}, f, indent=1)
        return answer, seconds, tokens

    pool = ThreadPoolExecutor(max_workers=args.jobs)
    runs = {pool.submit(run, question): question['name'] for question in waiting}
    try:
        for result in as_completed(runs):
            name = runs[result]
            try:
                answers[name], seconds, tokens = result.result()
                print(f'  {name}: {seconds} s, {tokens} tokens', flush=True)
            except Stop as reason:
                failed[name] = str(reason)
                print(f'  {name}: FAILED, {reason}', flush=True)
    except KeyboardInterrupt:
        for result in runs:
            result.cancel()
        with RUNNING_LOCK:
            for process in RUNNING:
                stop_process(process)
        raise
    finally:
        pool.shutdown()
    return answers, failed


# --- the form of an answer ---------------------------------------------------

TEXT = {'type': 'string'}
NUMBER = {'type': 'integer'}


def several(item):
    return {'type': 'array', 'items': item}


def one_of(values):
    return {'type': 'string', 'enum': list(values)}


def record(**fields):
    return {'type': 'object', 'properties': fields, 'required': list(fields),
            'additionalProperties': False}


BOX = several(NUMBER)
UNCLEAR = several(record(what=TEXT, box=BOX))


def check_box(box, what, may_be_empty=False):
    if may_be_empty and not box:
        return
    if len(box) != 4 or min(box) < 0 or max(box) > 1000:
        raise Stop(f'the answer gives no usable box for "{what}": {box}')


def check_unclear(answer):
    for entry in answer['unclear']:
        check_box(entry['box'], entry['what'])


def whole_picture(box, cell):
    """A box in thousandths of a crop, as pixels of the whole picture."""
    if not box:
        return None
    left, top, right, bottom = cell['box']
    xs = sorted(left + box[i] * (right - left) / 1000 for i in (0, 2))
    ys = sorted(top + box[i] * (bottom - top) / 1000 for i in (1, 3))
    x, y = int(xs[0]), int(ys[0])
    return [x, y, max(x + 1, round(xs[1])), max(y + 1, round(ys[1]))]


def unclear_text(answer, cell):
    return [f'{entry["what"]} at {whole_picture(entry["box"], cell)}' for entry in answer['unclear']]


# --- inventory ---------------------------------------------------------------

ITEM = record(name=TEXT, count=NUMBER, support=TEXT, detail=TEXT, pose=TEXT,
              parts=several(TEXT), connects=TEXT, box=BOX,
              visibility=one_of(('full', 'partly hidden', 'cut by the edge')),
              confidence=one_of(('high', 'medium', 'low')))
INVENTORY_SCHEMA = record(objects=several(ITEM), structure=several(ITEM),
                          unclear=UNCLEAR, empty_reason=TEXT)
INVENTORY_PROMPT = """\
The attached picture is one crop of a larger scene picture. List everything visible in it.
Work through the crop region by region, including the corners, the edges, the dark areas and \
the space behind other things.

objects: every separate thing that is not part of the building or the ground. Give one entry \
for each separate thing; use a count above 1 only for identical things side by side on one support.
structure: every member and fitting of a building, vehicle, terrain or other fixed frame: posts, \
beams, rafters, braces, boards, walls, floors, openings, straps, plates, bolts.

For every entry:
name: what it is, as a short singular common noun with at most one describing word, such as \
"suitcase", "tie beam" or "oil lantern". Put colour, place and order in detail, never in the name.
count: the number you can count. Never write several, some or a few.
support: what holds it, as a short singular common noun, such as "shelf", "floor" or "post".
detail: its material, colour, shape, marks and wear, and where it is among others of its kind.
pose: how it stands, lies, hangs or leans, which way it faces, and the lean in degrees if it leans.
parts: the parts you can see, each with its count.
connects: for structure, what each end meets and by which joint or fitting; for objects, leave it empty.
box: [left, top, right, bottom] in thousandths of the crop's width and height.

Do not invent what you cannot see. Put anything you cannot identify in unclear, with its box.
Give positions only in the boxes, never as numbers in the words.
empty_reason: only if the crop shows nothing to list, say what it shows; otherwise leave it empty.
Use only the attached picture. Do not run commands or open files.
"""


def check_inventory(answer):
    entries = answer['objects'] + answer['structure']
    for entry in entries:
        if not entry['name'].strip() or entry['count'] < 1:
            raise Stop(f'the answer gives no name or no count: {entry["name"]!r}, {entry["count"]}')
        check_box(entry['box'], entry['name'])
    check_unclear(answer)
    if not entries and not answer['empty_reason'].strip():
        raise Stop('the answer lists nothing and gives no reason')


def wanted_cells(text):
    return {c.strip() for c in text.split(',') if c.strip()} if text else None


def picture_stem(picture):
    return os.path.splitext(picture['file'])[0]


def inventory(args, model):
    with open(args.grid) as f:
        grid = json.load(f)
    home = os.path.dirname(os.path.abspath(args.grid))
    folder = os.path.splitext(args.out)[0] + '-answers'
    cells = [(picture, cell) for picture in grid['pictures'] for cell in picture['cells']]
    only = wanted_cells(args.cells)
    questions = [{'name': f'{picture_stem(p)}-{c["cell"]}', 'prompt': INVENTORY_PROMPT,
                  'schema': INVENTORY_SCHEMA, 'images': [os.path.join(home, c['crop'])],
                  'check': check_inventory} for p, c in cells]
    chosen = [q for q, (_, c) in zip(questions, cells) if only is None or c['cell'] in only]
    if not chosen:
        raise Stop(f'the grid has no cell named {args.cells}')
    answers, failed = ask_all(chosen, folder, model, args)
    for question in questions:
        if question not in chosen:
            key = fingerprint(model, args.effort, question)
            kept = kept_answer(os.path.join(folder, question['name'] + '.json'), key)
            if kept is not None:
                answers[question['name']] = kept
    report_failed(failed)
    unread = [q['name'] for q in questions if q['name'] not in answers]
    if unread:
        raise Stop(f'{len(unread)} cells have no answer yet, so no inventory was written: '
                   f'{", ".join(unread)}')

    out = []
    for question, (picture, cell) in zip(questions, cells):
        answer = answers[question['name']]
        objects = [dict(entry, kind=kind, box=whole_picture(entry['box'], cell))
                   for kind, entries in (('object', answer['objects']),
                                         ('structure', answer['structure']))
                   for entry in entries]
        out.append({'picture': picture['file'], 'cell': cell['cell'], 'empty': not objects,
                    'note': answer['empty_reason'].strip() if not objects else '',
                    'objects': objects, 'unclear': unclear_text(answer, cell)})
    save(args.out, {'model': model, 'cells': out})
    print(f'{args.out}: {sum(len(c["objects"]) for c in out)} entries in {len(out)} cells, '
          f'{sum(len(c["unclear"]) for c in out)} things left unclear')
    return 0


def report_failed(failed):
    if failed:
        reasons = '\n'.join(f'  {name}: {reason}' for name, reason in failed.items())
        raise Stop(f'{len(failed)} crops failed, so nothing was written. Run the same command '
                   f'again to read only these:\n{reasons}')


def save(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w') as f:
        json.dump(data, f, indent=1)
        f.write('\n')


# --- compare -----------------------------------------------------------------

FINDING = dict(item=TEXT, severity=one_of(SEVERITIES), concept_shows=TEXT, render_shows=TEXT,
               concept_box=BOX, render_box=BOX, fix=TEXT, pass_test=TEXT)
PICTURE_SCHEMA = record(checked=several(TEXT),
                        differences=several(record(kind=one_of(DIFFERENCES), **FINDING)),
                        unclear=UNCLEAR)
PLAN_SCHEMA = record(rows_checked=several(TEXT),
                     rows_not_met=several(record(row=TEXT, plan_says=TEXT,
                                                 kind=one_of(DIFFERENCES), **FINDING)),
                     not_in_plan=several(record(item=TEXT, severity=one_of(SEVERITIES),
                                                concept_shows=TEXT, concept_box=BOX)),
                     unclear=UNCLEAR)
PICTURES = """\
Four pictures are attached. The first is a crop of the concept: the target. The second is the same \
crop of a render of a 3D scene built to match it. The third and fourth are the whole concept and \
the whole render, for context. Judge only what the two crops show. Before you call a thing missing \
or extra, look for it in the whole pictures: when it stands elsewhere, its kind is moved, and you \
say where it stands now.
"""
MOCK_UP = """\
The render is a low-fidelity mock-up in flat colours. Do not report missing surface texture, \
grain or fine wear. Do report a wrong colour or class of material.
"""
HOW_TO_REPORT = """\
When a group moved together, report the group once, and a member only if its place in the group \
is wrong too. Report a cause that touches the whole crop, such as the level of the light, once.
severity: blocker when a thing is missing, or so wrong that the view no longer reads as the \
concept there; major when its count, size, place, outline, parts, pose, support or light \
changes how the thing reads; minor only when the thing still reads the same.
concept_shows and render_shows: what each picture shows, with counts, angles in degrees, and \
sizes as a ratio to a named thing that both pictures show, so the builder can correct it \
from these words. Give positions only in the boxes, never as numbers in the words.
concept_box and render_box: [left, top, right, bottom] in thousandths of the crop's width and \
height. Leave a box empty when that crop does not show the thing.
fix: the one change to the 3D scene that corrects it.
pass_test: what to count or measure in the next render, with the value and the tolerance that \
close it. For a place or a size, name the concept_box and give the tolerance in percent of it.
unclear: anything you cannot judge, with its box.
Report only what you can see. Use only what is given here. Do not run commands or open files.
"""
PICTURE_PROMPT = PICTURES + """\
Find every way the render differs from the concept.

Work region by region, including the corners, the edges, the dark areas and the space behind \
other things. First go through the concept: for each thing and each structural member it shows, \
find the same one in the render and compare its count, size, place, outline, parts, pose, what it \
touches, its colour and class of material, and the light and shadow on it. Then go through the \
render and look for things that the concept does not show.

checked: the name of everything you compared, whether it matched or not.
differences: one entry for each thing and kind of difference, with all the wrong parts of that \
thing together in it; never join two things in one entry.
"""
PLAN_PROMPT = PICTURES + """\
Below them is the plan that the scene was built from. The concept decides what is right: where \
the plan and the concept disagree, say so in plan_says and concept_shows.

rows_checked: the id of every plan row whose thing this crop should show, met or not.
rows_not_met: each plan row that the render does not meet here, with its id in row. A row for \
something outside this crop is not a failure.
not_in_plan: each thing or structural member that the concept shows here and that no plan row \
describes, whether the render shows it or not.
"""


def check_findings(*lists):
    def check(answer):
        for name in lists:
            for entry in answer[name]:
                for box in ('concept_box', 'render_box'):
                    check_box(entry.get(box, []), entry['item'], may_be_empty=True)
        check_unclear(answer)
    return check


def read_rows(path):
    """The plan rows: one text, or a list of records."""
    if not path:
        return None
    with open(path) as f:
        text = f.read()
    if not path.lower().endswith('.json'):
        return text
    data = json.loads(text)
    if isinstance(data, dict):
        held = next((k for k in ROW_LISTS if k in data), None)
        data = data[held] + (data.get('lights', []) if held == 'pieces' else []) if held else None
    if not isinstance(data, list) or not all(isinstance(row, dict) for row in data):
        raise Stop(f'{path} holds no list of rows, alone or under "{", ".join(ROW_LISTS)}"')
    return [row for row in data if row.get('kind') != 'group']


def row_id(row):
    return str(row.get('id') or row.get('name') or '')


def in_cell(row, picture, cell):
    """True unless the row says that it shows elsewhere: in another cell or picture."""
    sources = row.get('source', row)
    sources = sources if isinstance(sources, list) else [sources]
    placed = [s for s in sources if isinstance(s, dict) and s.get('box')]
    boxes = [s['box'] for s in placed if os.path.basename(s.get('picture') or picture) == picture]
    left, top, right, bottom = cell['box']
    return not placed or any(b[0] < right and b[2] > left and b[1] < bottom and b[3] > top
                             for b in boxes)


def plan_text(rows, picture, cell):
    if isinstance(rows, str):
        return rows
    return '\n'.join(json.dumps(row) for row in rows if in_cell(row, picture, cell))


def cut_pictures(args, picture, folder):
    """Saves what each cell's questions show: both crops at one size, then both whole pictures."""
    from PIL import Image
    from inventory_grid import enlarge
    concept = Image.open(args.concept).convert('RGB')
    render = Image.open(args.render).convert('RGB')
    if concept.size != (picture['width'], picture['height']):
        raise Stop(f'{args.concept} is not the size the grid was cut from')
    if abs(render.width / render.height * concept.height / concept.width - 1) > FRAME_TOLERANCE:
        raise Stop(f'the render is {render.width} x {render.height} and the concept is '
                   f'{concept.width} x {concept.height}: render the same view in the same shape')
    render = render.resize(concept.size, Image.LANCZOS)
    os.makedirs(folder, exist_ok=True)
    roles = (('concept', concept), ('render', render))
    whole = []
    for role, image in roles:
        whole.append(os.path.join(folder, f'whole-{role}.png'))
        small = image.copy()
        small.thumbnail((args.long_side, args.long_side))
        small.save(whole[-1])
    shown = {}
    for cell in picture['cells']:
        crops = []
        for role, image in roles:
            crops.append(os.path.join(folder, f'{cell["cell"]}-{role}.png'))
            enlarge(image.crop(tuple(cell['box'])), args.long_side)[0].save(crops[-1])
        shown[cell['cell']] = crops + whole
    return shown


def compare(args, model):
    with open(args.grid) as f:
        grid = json.load(f)
    name = os.path.basename(args.concept)
    picture = next((p for p in grid['pictures'] if p['file'] == name), None)
    if picture is None:
        raise Stop(f'the grid has no picture named {name}')
    rows = read_rows(args.rows)
    only = wanted_cells(args.cells)
    cells = [c for c in picture['cells'] if only is None or c['cell'] in only]
    if not cells:
        raise Stop(f'{name} has no cell named {args.cells}')
    folder = os.path.splitext(args.out)[0] + '-answers'
    shown = cut_pictures(args, picture, folder)
    ending = (MOCK_UP if args.stage == 'mock-up' else '') + HOW_TO_REPORT

    questions = []
    for cell in cells:
        questions.append({'name': f'{cell["cell"]}-picture', 'prompt': PICTURE_PROMPT + ending,
                          'schema': PICTURE_SCHEMA, 'images': shown[cell['cell']],
                          'check': check_findings('differences')})
        if rows is not None:
            plan = plan_text(rows, name, cell) or 'The plan has no row for this crop.'
            questions.append({'name': f'{cell["cell"]}-plan', 'images': shown[cell['cell']],
                              'prompt': f'{PLAN_PROMPT}{ending}\nThe plan:\n{plan}\n',
                              'schema': PLAN_SCHEMA,
                              'check': check_findings('rows_not_met', 'not_in_plan')})
    answers, failed = ask_all(questions, folder, model, args)
    report_failed(failed)

    findings, seen, unclear = [], set(), []
    for cell in cells:
        for step, keys in (('picture', ('differences',)), ('plan', ('rows_not_met', 'not_in_plan'))):
            answer = answers.get(f'{cell["cell"]}-{step}')
            if answer is None:
                continue
            seen.update(answer.get('rows_checked', []))
            unclear += unclear_text(answer, cell)
            for key in keys:
                for entry in answer[key]:
                    finding = {'step': step, 'cell': cell['cell'], **entry}
                    if key == 'not_in_plan':
                        finding['kind'] = 'not in the plan'
                    for box in ('concept_box', 'render_box'):
                        finding[box] = whole_picture(entry.get(box), cell)
                    findings.append(finding)
    findings.sort(key=lambda f: SEVERITIES.index(f['severity']))
    findings = [{'id': f'F{i:02d}', **finding} for i, finding in enumerate(findings, 1)]
    all_read = len(cells) == len(picture['cells']) and isinstance(rows, list)
    unseen = sorted({row_id(row) for row in rows} - seen - {''}) if all_read else None
    result = {'model': model, 'concept': name, 'render': os.path.basename(args.render),
              'rows': os.path.basename(args.rows) if args.rows else None, 'stage': args.stage,
              'cells': [c['cell'] for c in cells], 'cells_in_picture': len(picture['cells']),
              'findings': findings, 'rows_in_no_crop': unseen, 'unclear': unclear}
    save(args.out, result)
    report = os.path.splitext(args.out)[0] + '.md'
    with open(report, 'w') as f:
        f.write(markdown(result, folder))
    totals = ', '.join(f'{sum(f["severity"] == s for f in findings)} {s}' for s in SEVERITIES)
    print(f'{report}: {len(findings)} findings in {len(cells)} cells ({totals})')
    return 1 if findings else 0


def markdown(result, folder):
    lines = ['# Render against concept and plan', '',
             f'- concept: {result["concept"]}', f'- render: {result["render"]}',
             f'- plan rows: {result["rows"] or "not given, so the plan was not checked"}',
             f'- read by: {result["model"]}',
             f'- cells read: {len(result["cells"])} of {result["cells_in_picture"]}',
             f'- crops: {os.path.basename(folder)}/<cell>-concept.png and <cell>-render.png',
             f'- findings: {len(result["findings"])}', '',
             'Boxes are left, top, right, bottom in pixels of the whole concept picture.', '']
    for severity in SEVERITIES:
        group = [f for f in result['findings'] if f['severity'] == severity]
        lines += [f'## {severity.capitalize()}: {len(group)}', '']
        for f in group:
            row = f' (plan row {f["row"]})' if f.get('row') else ''
            lines.append(f'- **{f["id"]} {f["item"]}**: {f["kind"]}{row}, cell {f["cell"]}, '
                         f'found against the {"concept" if f["step"] == "picture" else "plan"}')
            for label, key, box in (('concept', 'concept_shows', 'concept_box'),
                                    ('render', 'render_shows', 'render_box'),
                                    ('plan', 'plan_says', None), ('fix', 'fix', None),
                                    ('passes when', 'pass_test', None)):
                if f.get(key):
                    place = f' at {f[box]}' if box and f.get(box) else ''
                    lines.append(f'  - {label}{place}: {" ".join(f[key].split())}')
        lines.append('' if group else 'None.\n')
    for title, key in (('Plan rows that no crop showed', 'rows_in_no_crop'),
                       ('Left unclear', 'unclear')):
        if result[key]:
            lines += [f'## {title}', ''] + [f'- {text}' for text in result[key]] + ['']
    return '\n'.join(lines)


# --- self-test ---------------------------------------------------------------

FAKE_CODEX = r'''
import json, os, sys, time
home = os.environ['FAKE_CODEX']
with open(os.path.join(home, 'state.json')) as f:
    state = json.load(f)
args = sys.argv[1:]
if args == ['login', 'status']:
    sys.exit(0 if state['signed_in'] else 1)
if args == ['debug', 'models']:
    print(json.dumps({'models': state['models']}) if state['models'] is not None else 'no such command')
    sys.exit(0)
prompt = sys.stdin.read()
image = args[args.index('-i') + 1]
with open(image, 'rb') as f:
    size = len(f.read())
with open(os.path.join(home, f'run-{os.getpid()}.json'), 'w') as f:
    json.dump({'model': args[args.index('-m') + 1], 'prompt': prompt, 'image': image,
               'images': args.count('-i'), 'folder': os.listdir(args[args.index('-C') + 1])}, f)
for name, act in state['acts'].items():
    if name in image:
        if act == 'fail':
            sys.exit('usage limit reached')
        if act == 'hang':
            time.sleep(60)
        if act == 'silent':
            sys.exit(0)
kind = 'plan' if 'The plan:' in prompt else 'picture' if 'Four pictures' in prompt else 'inventory'
with open(args[args.index('-o') + 1], 'w') as f:
    json.dump(state['answers'][kind], f)
print('tokens used\n12,345')
'''


def selftest():
    from contextlib import redirect_stdout
    from io import StringIO
    from PIL import Image
    import inventory_grid

    folder = tempfile.mkdtemp()
    path, environment = os.environ['PATH'], dict(os.environ)
    at = lambda *parts: os.path.join(folder, *parts)
    os.mkdir(at('bin'))
    with open(at('fake.py'), 'w') as f:
        f.write(FAKE_CODEX)
    with open(at('bin', 'codex'), 'w') as f:
        f.write(f'#!/bin/sh\nexec "{sys.executable}" "{at("fake.py")}" "$@"\n')
    os.chmod(at('bin', 'codex'), 0o755)

    reader = {'input_modalities': ['text', 'image']}
    models = [{'slug': 'gpt-6.9-astra', **reader}, {'slug': 'gpt-6.10-astra', **reader},
              {'slug': 'gpt-7-astra', 'input_modalities': ['text']},
              {'slug': 'gpt-8-astra', 'visibility': 'hide', **reader}, {'slug': 'gpt-9-sol', **reader}]
    thing = {'name': 'crate', 'count': 2, 'support': 'floor', 'detail': '', 'pose': '', 'parts': [],
             'connects': '', 'box': [500, 0, 1000, 500], 'visibility': 'full', 'confidence': 'high'}
    difference = {'item': 'crate', 'kind': 'missing', 'severity': 'major', 'concept_shows': '2 crates',
                  'render_shows': 'none', 'concept_box': [0, 0, 500, 1000], 'render_box': [],
                  'fix': 'add 2 crates', 'pass_test': '2 crates'}
    state = {'signed_in': True, 'models': models, 'acts': {}, 'answers': {
        'inventory': {'objects': [thing], 'structure': [dict(thing, name='post', count=1)],
                      'unclear': [{'what': 'a dark shape', 'box': [0, 500, 500, 1000]}],
                      'empty_reason': ''},
        'picture': {'checked': ['crate'], 'differences': [dict(difference, severity='minor'), difference],
                    'unclear': []},
        'plan': {'rows_checked': ['crate-1'], 'unclear': [],
                 'rows_not_met': [dict(difference, row='crate-1', plan_says='2', severity='blocker')],
                 'not_in_plan': [{'item': 'lamp', 'severity': 'major', 'concept_shows': 'a lamp',
                                  'concept_box': [0, 0, 10, 10]}]}}}

    def put(**changes):
        with open(at('state.json'), 'w') as f:
            json.dump({**state, **changes}, f)

    def call(*args):
        """The exit code, the words printed, and what each model run received."""
        for name in os.listdir(folder):
            if name.startswith('run-'):
                os.remove(at(name))
        said = StringIO()
        with redirect_stdout(said):
            code = main([str(a) for a in args])
        runs = [json.load(open(at(n))) for n in os.listdir(folder) if n.startswith('run-')]
        return code, said.getvalue(), runs

    def stopped(words, *args, **changes):
        put(**changes)
        code, said, runs = call(*(args or ['--check']))
        assert code == 2 and words in said and 'ask the author' in said, (words, code, said)
        assert not runs, 'a model ran after a failed check'

    try:
        os.environ['FAKE_CODEX'] = folder
        os.environ['PATH'] = at('none')
        stopped('not installed')
        os.environ['PATH'] = at('bin') + os.pathsep + path
        stopped('not signed in', signed_in=False)
        stopped('does not list its models', models=None)
        stopped('no Astra model', models=models[2:])
        stopped('no model "gpt-1"', '--check', '--model', 'gpt-1')
        put()
        assert 'gpt-6.10-astra' in call('--check')[1], 'the newest listed Astra was not chosen'
        assert 'gpt-9-sol' in call('--check', '--model', 'gpt-9-sol')[1], 'the chosen model was ignored'

        Image.new('RGB', (400, 200), (90, 80, 70)).save(at('pic.png'))
        Image.new('RGB', (200, 100), (70, 80, 90)).save(at('render.png'))
        with redirect_stdout(StringIO()):
            inventory_grid.build([at('pic.png')], at('grid'), 2, 1, 0, 300)
        grid, out = at('grid', 'grid.json'), at('inv', 'planner.json')
        read = ['inventory', '--grid', grid, '--out', out]

        for act, words in (('fail', 'usage limit reached'), ('silent', 'no answer in the asked form'),
                           ('hang', 'no answer after')):
            put(acts={'r1c2': act})
            start = time.time()
            code, said, runs = call(*read, '--timeout', 5 if act == 'hang' else 60)
            assert code == 2 and 'pic-r1c2' in said and words in said, (act, code, said)
            assert not os.path.exists(out), f'an inventory with a failed crop was written ({act})'
            assert time.time() - start < 40, 'a hung run was not stopped'
        assert len(runs) == 1 and 'r1c2' in runs[0]['image'], 'a finished crop was read again'

        put()
        code, said, runs = call(*read)
        assert code == 0 and len(runs) == 1, (code, said, len(runs))
        assert runs[0]['model'] == 'gpt-6.10-astra' and runs[0]['folder'] == [], runs[0]
        data = json.load(open(out))
        assert data['model'] == 'gpt-6.10-astra' and len(data['cells']) == 2
        assert [o['kind'] for o in data['cells'][1]['objects']] == ['object', 'structure']
        assert data['cells'][1]['objects'][0]['box'] == [300, 0, 400, 100], data['cells'][1]
        assert 'tier' not in data['cells'][1]['objects'][0]
        assert data['cells'][1]['unclear'] == ['a dark shape at [200, 100, 300, 200]'], data['cells'][1]
        code, said, runs = call(*read)
        assert code == 2 and 'may hold edits' in said and not runs, 'an inventory was overwritten'

        def again(*more):
            os.remove(out)
            return call(*read, *more)

        assert len(again()[2]) == 0, 'finished crops were read again'
        assert len(again('--model', 'gpt-9-sol')[2]) == 2, 'another model reused old answers'
        again()
        assert len(again('--effort', 'low')[2]) == 2, 'another effort reused old answers'
        again()
        Image.new('RGB', (300, 300), (1, 2, 3)).save(at('grid', 'pic', 'r1c1.png'))
        code, said, runs = again('--cells', 'r1c2')
        assert code == 2 and not os.path.exists(out) and 'pic-r1c1' in said, \
            'a partly read inventory was written'
        assert len(call(*read)[2]) == 1, 'a changed crop reused its old answer'

        for broken, words in ((dict(thing, count=0), 'no count'),
                              (dict(thing, box=[1, 2]), 'no usable box')):
            put(answers={**state['answers'], 'inventory': {
                'objects': [broken], 'structure': [], 'unclear': [], 'empty_reason': ''}})
            code, said, _ = call('inventory', '--grid', grid, '--out', at(words[:4], 'x.json'))
            assert code == 2 and words in said, (words, code, said)

        # One row lies in the first cell, one in the second, and one gives no place.
        rows = [{'id': 'crate-1', 'box': [0, 0, 100, 100]},
                {'id': 'lamp-1', 'source': [{'picture': 'pic.png', 'box': [300, 0, 390, 90]}]},
                {'id': 'rug-1'}, {'id': 'pile-1', 'kind': 'group'},
                {'id': 'bell-1', 'source': {'picture': 'other.png', 'box': [0, 0, 400, 200]}}]
        with open(at('rows.json'), 'w') as f:
            json.dump({'pieces': rows, 'lights': [{'id': 'sun-1', 'box': [0, 0, 10, 10]}]}, f)
        put()
        review = at('review', 'view.json')
        match = ['compare', '--grid', grid, '--concept', at('pic.png'), '--render', at('render.png'),
                 '--rows', at('rows.json'), '--out', review]
        code, said, runs = call(*match)
        assert code == 1 and len(runs) == 4 and all(r['images'] == 4 for r in runs), (code, said)
        alone = [r for r in runs if 'The plan:' not in r['prompt']]
        assert len(alone) == 2, 'the two questions were not asked apart'
        assert not any(re.search('crate-1|rug-1|plan', r['prompt']) for r in alone), \
            'the first question shows the plan'
        sent = {os.path.basename(r['image'])[:4]: re.findall(r'\w+-1\b', r['prompt'])
                for r in runs if r not in alone}
        assert sent == {'r1c1': ['crate-1', 'rug-1', 'sun-1'], 'r1c2': ['lamp-1', 'rug-1']}, sent
        data = json.load(open(review))
        assert [f['severity'] for f in data['findings']] == \
            ['blocker'] * 2 + ['major'] * 4 + ['minor'] * 2, data['findings']
        second = [f for f in data['findings'] if f['cell'] == 'r1c2' and f['step'] == 'picture']
        assert second[0]['concept_box'] == [200, 0, 300, 200] and second[0]['render_box'] is None, second
        assert data['rows_in_no_crop'] == ['bell-1', 'lamp-1', 'rug-1', 'sun-1'], data['rows_in_no_crop']
        with open(at('review', 'view.md')) as f:
            text = f.read()
        assert 'F01' in text and 'plan row crate-1' in text and 'lamp-1' in text, text
        with Image.open(at('review', 'view-answers', 'r1c1-render.png')) as a, \
                Image.open(at('review', 'view-answers', 'r1c1-concept.png')) as b:
            assert a.size == b.size and max(a.size) == 1536, (a.size, b.size)

        clean = {'picture': {'checked': ['crate'], 'differences': [], 'unclear': []}}
        put(answers=clean)
        code, said, _ = call(*match[:7], '--cells', 'r1c2', '--out', at('clean', 'x.json'))
        assert code == 0 and '0 findings in 1 cells' in said, (code, said)
        assert 'not checked' in open(at('clean', 'x.md')).read(), 'a skipped plan check was not stated'
        assert 'flat colours' in alone[0]['prompt'], 'the mock-up was judged on its textures'
        put()
        os.remove(review)
        runs = call(*match, '--stage', 'final')[2]
        assert len(runs) == 4 and not any('flat colours' in r['prompt'] for r in runs), \
            'a finished render was judged as a mock-up'
        os.remove(review)
        put(acts={'r1c2': 'fail'})
        code, said, _ = call(*match, '--effort', 'low')
        assert code == 2 and 'r1c2-picture' in said and 'r1c2-plan' in said, (code, said)
        assert not os.path.exists(review), 'a review with a failed crop was written'
        put()
        code, said, _ = call(*match, '--cells', 'r1c2')
        assert json.load(open(review))['rows_in_no_crop'] is None, 'unread cells count as missing rows'
        os.remove(review)
        Image.new('RGB', (200, 180)).save(at('render.png'))
        code, said, runs = call(*match)
        assert code == 2 and 'same shape' in said and not runs, (code, said)
        print('read_pictures selftest OK: checks, newest model, boxes, kept answers, failures and both questions')
    finally:
        os.environ.clear()
        os.environ.update(environment)
        shutil.rmtree(folder, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(prog='read_pictures.py')
    ap.add_argument('mode', nargs='?', choices=('inventory', 'compare'))
    ap.add_argument('--check', action='store_true', help='only check Codex and name the model')
    ap.add_argument('--model', help='a listed model the author chose instead of the newest Astra')
    ap.add_argument('--grid', help='grid.json written by inventory_grid.py')
    ap.add_argument('--out', help='the JSON to write')
    ap.add_argument('--cells', help='read only these cells, as r1c1,r2c3')
    ap.add_argument('--concept', help='compare: the concept picture, as named in the grid')
    ap.add_argument('--render', help='compare: the render of the same view')
    ap.add_argument('--rows', '--registry', help='compare: the plan rows, as text or JSON')
    ap.add_argument('--stage', choices=('mock-up', 'final'), default='mock-up')
    ap.add_argument('--long-side', type=int, default=1536,
                    help='compare: enlarge each crop until its longer side has this many pixels')
    ap.add_argument('--jobs', type=int, default=3, help='crops read at the same time')
    ap.add_argument('--effort', default='high', help='the reasoning effort of the model')
    ap.add_argument('--timeout', type=float, default=900, help='seconds allowed for one crop')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args(argv)
    if args.selftest:
        selftest()
        return 0
    if not args.check:
        needed = {'inventory': ('grid', 'out'),
                  'compare': ('grid', 'out', 'concept', 'render')}.get(args.mode)
        if needed is None:
            ap.error('give inventory, compare, --check or --selftest')
        absent = [f'--{n}' for n in needed if not getattr(args, n)]
        if absent:
            ap.error(f'{args.mode} also needs {", ".join(absent)}')
    try:
        if args.mode and os.path.exists(args.out):
            raise Stop(f'{args.out} exists and may hold edits. Move it aside, or give this review '
                       'its own --out; the kept answers stay')
        model = choose_model(args.model)
        if args.check:
            print(f'codex is ready: {model}')
            return 0
        return {'inventory': inventory, 'compare': compare}[args.mode](args, model)
    except (Stop, OSError, ValueError) as reason:
        print(f'read_pictures stopped: {reason}')
        return 2


if __name__ == '__main__':
    sys.exit(main())
