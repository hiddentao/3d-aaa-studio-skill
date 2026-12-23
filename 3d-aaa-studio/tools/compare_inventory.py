"""Compares the planner's inventory against the reviewer's independent
inventory, cell by cell, and fails on any coverage gap, missing or extra
object, count mismatch, support mismatch, or missing representation tier.

    python3 tools/compare_inventory.py --grid inventory/grid.json \
        --planner planner-inventory.json --reviewer reviewer-inventory.json \
        --aliases names.json --report inventory-diff.md
    python3 tools/compare_inventory.py --selftest

Inventory JSON:
{"cells":[{"picture":"a.png","cell":"r1c1",
           "objects":[{"name":"crate","count":2,"support":"floor","tier":"standard"}],
           "empty":false,"note":""}]}

Every cell in grid.json must appear in both files. A cell is complete when
it lists objects (each with a positive count, a support and for the planner a
tier) or sets "empty": true with a note. A name may repeat in a cell, once for
each support or group; every entry counts.

Names and supports are compared without case or plural. A name also matches a
fuller form of itself: "crate" matches "wooden crate", because both name a
crate, while "table" does not match "table lamp" and "iron strap" does not
match "leather strap". The report lists every match of this kind, so a wrong
one can be seen.

--aliases names.json joins words that share no part, and is written only after
both inventories are complete: {"chest": ["trunk", "coffer"]}. It applies to
names and supports, and the report lists it.

The reviewer inventory is written from the pictures before the reviewer reads
the plan rows; the diff must contain zero findings before a plan can be signed.
"""
import argparse
import json
import os
import shutil
import sys
import tempfile

# Words that end the naming part of a phrase: "crate with a lid" is a crate.
LINKS = {'of', 'with', 'on', 'in', 'under', 'against', 'from', 'for', 'and'}


def singular(word):
    if len(word) > 4 and word.endswith('ies'):
        return word[:-3] + 'y'
    if len(word) > 4 and word.endswith(('ches', 'shes', 'xes', 'sses')):
        return word[:-2]
    if len(word) > 3 and word.endswith('s') and not word.endswith(('ss', 'us', 'is')):
        return word[:-1]
    return word


def words(text):
    return tuple(singular(w) for w in str(text or '').lower().replace('-', ' ').split())


def load_aliases(path):
    """Maps each alias, as normalised words, to the words of its chosen name."""
    if not path:
        return {}
    with open(path) as f:
        data = json.load(f)
    return {words(alias): words(name) for name, aliases in data.items() for alias in aliases}


def phrase(text, aliases):
    """The thing a phrase names and the words that describe it."""
    parts = words(text)
    parts = aliases.get(parts, parts)
    cut = next((i for i, w in enumerate(parts) if i and w in LINKS), len(parts))
    if not parts:
        return '', frozenset()
    return parts[cut - 1], frozenset(parts) - {parts[cut - 1]}


def distance(a, b):
    """How many describing words separate two phrases, or None for two things."""
    if a[0] != b[0] or not (a[1] <= b[1] or b[1] <= a[1]):
        return None
    return len(a[1] ^ b[1])


def load(path, aliases):
    with open(path) as f:
        data = json.load(f)
    out = {}
    for entry in data.get('cells', []):
        key = (str(entry['picture']), str(entry['cell']))
        cell = out.setdefault(key, {'objects': [], 'empty': False, 'note': ''})
        for obj in entry.get('objects', []):
            name = ' '.join(str(obj.get('name', '')).split())
            if not name:
                raise ValueError(f'{path}: empty object name in {key}')
            try:
                count = int(obj.get('count', 0))
            except (TypeError, ValueError):
                raise ValueError(f'{path}: count for {name!r} in {key} is not a number')
            if count <= 0:
                raise ValueError(f'{path}: count for {name!r} in {key} must be positive')
            support = ' '.join(str(obj.get('support') or '').split())
            cell['objects'].append({
                'name': name, 'count': count, 'tier': obj.get('tier'), 'support': support,
                'thing': phrase(name, aliases), 'holder': phrase(support, aliases)})
        cell['empty'] = cell['empty'] or bool(entry.get('empty', False))
        cell['note'] = cell['note'] or str(entry.get('note', '')).strip()
    return out


def pair_up(planned, reviewed):
    """Pairs the two lists of one cell, nearest name first, then same support.

    Returns the pairs as (planner entry, reviewer entry, count, name distance)
    and what is left of each entry's count.
    """
    candidates = []
    for i, p in enumerate(planned):
        for j, r in enumerate(reviewed):
            apart = distance(p['thing'], r['thing'])
            if apart is not None:
                held_alike = distance(p['holder'], r['holder']) is not None
                candidates.append((apart, not held_alike, i, j))
    left_p = [p['count'] for p in planned]
    left_r = [r['count'] for r in reviewed]
    pairs = []
    for apart, _, i, j in sorted(candidates):
        count = min(left_p[i], left_r[j])
        if count:
            left_p[i] -= count
            left_r[j] -= count
            pairs.append((planned[i], reviewed[j], count, apart))
    return pairs, left_p, left_r


def compare_cell(key, planned, reviewed):
    """The findings of one cell, and the names it matched by a fuller form."""
    findings, loose = [], []

    def add(kind, name, **detail):
        findings.append({'kind': kind, 'cell': key, 'object': name, **detail})

    for p in planned:
        if not p['tier']:
            add('missing-tier', p['name'])
        if not p['support']:
            add('missing-support-planner', p['name'])
    for r in reviewed:
        if not r['support']:
            add('missing-support-reviewer', r['name'])

    pairs, left_p, left_r = pair_up(planned, reviewed)
    for p, r, count, apart in pairs:
        if apart:
            loose.append((p['name'], r['name']))
        if p['support'] and r['support'] and distance(p['holder'], r['holder']) is None:
            add('support-mismatch', p['name'], count=count,
                planner_support=p['support'], reviewer_support=r['support'])

    matched_p = {id(p) for p, _, _, _ in pairs}
    matched_r = {id(r) for _, r, _, _ in pairs}
    for p, left in zip(planned, left_p):
        if left:
            add('count-mismatch' if id(p) in matched_p else 'extra-in-planner', p['name'],
                planner_count=p['count'], unmatched=left, support=p['support'])
    for r, left in zip(reviewed, left_r):
        if left:
            add('count-mismatch' if id(r) in matched_r else 'missing-in-planner', r['name'],
                reviewer_count=r['count'], unmatched=left, support=r['support'])
    return findings, loose


def compare(grid_path, planner_path, reviewer_path, aliases_path=None):
    aliases = load_aliases(aliases_path)
    planner = load(planner_path, aliases)
    reviewer = load(reviewer_path, aliases)
    listed = set(planner) | set(reviewer)
    findings = []
    loose = {}
    if grid_path:
        with open(grid_path) as f:
            grid = json.load(f)
        keys = [(pic['file'], cell['cell']) for pic in grid['pictures'] for cell in pic['cells']]
        for key in sorted(listed - set(keys)):
            findings.append({'kind': 'cell-not-in-grid', 'cell': key})
    else:
        keys = sorted(listed)
    for key in keys:
        for role, side in (('planner', planner), ('reviewer', reviewer)):
            cell = side.get(key)
            if cell is None:
                findings.append({'kind': f'missing-cell-{role}', 'cell': key})
                continue
            if cell['empty'] and cell['objects']:
                findings.append({'kind': f'empty-cell-has-objects-{role}', 'cell': key})
            if not cell['empty'] and not cell['objects']:
                findings.append({'kind': f'unmarked-empty-{role}', 'cell': key})
            if cell['empty'] and not cell['note']:
                findings.append({'kind': f'empty-needs-note-{role}', 'cell': key})
        if key in planner and key in reviewer:
            found, matched = compare_cell(key, planner[key]['objects'], reviewer[key]['objects'])
            findings += found
            for names in matched:
                loose[names] = loose.get(names, 0) + 1
    return {'cells_checked': len(keys), 'planner_cells': len(planner),
            'reviewer_cells': len(reviewer), 'findings': findings, 'loose': loose,
            'aliases': {' '.join(a): ' '.join(n) for a, n in aliases.items()}}


def report(result, out_path=None):
    lines = ['# Inventory diff', '',
             f"- cells checked: {result['cells_checked']}",
             f"- planner cells: {result['planner_cells']}",
             f"- reviewer cells: {result['reviewer_cells']}",
             f"- findings: {len(result['findings'])}", '']
    if result['findings']:
        kinds = {}
        for f in result['findings']:
            kinds[f['kind']] = kinds.get(f['kind'], 0) + 1
        lines += ['| kind | findings |', '| --- | --- |']
        lines += [f'| {kind} | {n} |' for kind, n in sorted(kinds.items(), key=lambda k: -k[1])]
        lines += ['', '| kind | picture/cell | object | detail |',
                  '| --- | --- | --- | --- |']
        for f in result['findings']:
            pic, cell = f['cell']
            detail = ', '.join(f'{k}={v}' for k, v in f.items()
                               if k not in ('kind', 'cell', 'object'))
            lines.append(f"| {f['kind']} | {pic} / {cell} | {f.get('object', '')} | {detail} |")
    else:
        lines.append('No missing, extra or mismatched objects; coverage complete.')
    if result['loose']:
        lines += ['', '## Names matched by a fuller form', '',
                  '| planner | reviewer | cells |', '| --- | --- | --- |']
        lines += [f'| {p} | {r} | {n} |' for (p, r), n in sorted(result['loose'].items())]
    if result['aliases']:
        lines += ['', '## Aliases used', '', '| word | read as |', '| --- | --- |']
        lines += [f'| {a} | {n} |' for a, n in sorted(result['aliases'].items())]
    text = '\n'.join(lines) + '\n'
    if out_path:
        with open(out_path, 'w') as fh:
            fh.write(text)
    return text


def selftest():
    tmp = tempfile.mkdtemp()

    def save(name, data):
        path = os.path.join(tmp, name)
        with open(path, 'w') as f:
            json.dump(data, f)
        return path

    def thing(name, count=1, support='floor'):
        return {'name': name, 'count': count, 'support': support, 'tier': 'standard'}

    grid = save('grid.json', {'pictures': [{'file': 'p.png', 'cells': [{'cell': 'r1c1'}]}]})

    def kinds(planned, reviewed, aliases=None):
        paths = [save(f'{role}.json', {'cells': [{'picture': 'p.png', 'cell': 'r1c1', 'objects': o}]})
                 for role, o in (('p', planned), ('r', reviewed))]
        result = compare(grid, *paths, save('a.json', aliases) if aliases else None)
        report(result)
        return sorted(f['kind'] for f in result['findings'])

    try:
        crate = thing('Crate', 2)
        assert kinds([crate], [crate]) == [], 'identical inventories failed'
        assert kinds([crate], [thing('crate', 3), thing('ladle')]) == \
            ['count-mismatch', 'missing-in-planner'], 'a wrong count or a missing item passed'

        split = [thing('crate', 5), thing('crate', 1, 'shelf')]
        assert kinds(split, split) == [], 'a repeated name failed against itself'
        assert kinds(split, [thing('crate', 1, 'shelf')]) == ['extra-in-planner'], \
            'a repeated name hid five items'
        assert kinds([thing('crate', 6)], split) == ['support-mismatch'], \
            'one item on another support passed'

        assert kinds([thing('lantern', 1, 'tie beam')], [thing('lantern')]) == \
            ['support-mismatch'], 'a lantern on the wrong support passed'
        assert kinds([thing('lantern', 1, '')], [thing('lantern')]) == \
            ['missing-support-planner'], 'a missing support passed'

        assert kinds([thing('wooden crates', 2)], [thing('crate', 2)]) == [], \
            'a fuller name did not match'
        assert kinds([thing('crate with a lid')], [thing('crate')]) == [], \
            'a described name did not match'
        for a, b in (('table', 'table lamp'), ('iron strap', 'leather strap')):
            assert kinds([thing(a)], [thing(b)]) == ['extra-in-planner', 'missing-in-planner'], \
                f'{a} matched {b}'
        assert kinds([thing('strap'), thing('iron strap')],
                     [thing('old iron strap'), thing('leather strap')]) == [], \
            'the nearest names were not paired first'

        assert kinds([thing('trunk')], [thing('chest')]) == \
            ['extra-in-planner', 'missing-in-planner'], 'two words matched with no alias'
        assert kinds([thing('trunk')], [thing('chest')], {'chest': ['trunk']}) == [], \
            'an alias did not match'

        twice = save('twice.json', {'cells': [
            {'picture': 'p.png', 'cell': 'r1c1', 'objects': [crate]},
            {'picture': 'p.png', 'cell': 'r1c1', 'objects': [thing('ladle')]},
            {'picture': 'p.png', 'cell': 'r9c9', 'objects': [crate]}]})
        once = save('once.json', {'cells': [
            {'picture': 'p.png', 'cell': 'r1c1', 'objects': [thing('ladle')]}]})
        found = sorted(f['kind'] for f in compare(grid, twice, once)['findings'])
        assert found == ['cell-not-in-grid', 'extra-in-planner'], \
            f'a cell listed twice or outside the grid was hidden: {found}'

        empty = save('empty.json', {'cells': [
            {'picture': 'p.png', 'cell': 'r1c1', 'empty': True, 'note': 'plain wall'}]})
        assert not compare(grid, empty, empty)['findings'], 'a noted empty cell failed'
        print('compare_inventory selftest OK: counts, supports, repeated names and aliases')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(prog='compare_inventory.py')
    ap.add_argument('--grid', help='grid.json written by inventory_grid.py')
    ap.add_argument('--planner', help='planner inventory JSON')
    ap.add_argument('--reviewer', help='reviewer independent inventory JSON')
    ap.add_argument('--aliases', help='JSON of names to the other words used for them')
    ap.add_argument('--report', help='markdown report output')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if not (args.planner and args.reviewer):
        ap.error('give --planner and --reviewer, or --selftest')
    result = compare(args.grid, args.planner, args.reviewer, args.aliases)
    print(report(result, args.report))
    if result['findings']:
        sys.exit(1)


if __name__ == '__main__':
    main()
