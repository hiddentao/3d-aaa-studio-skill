"""Compares the planner's inventory against the reviewer's independent
inventory, cell by cell, and fails on any coverage gap, missing or extra
object, count mismatch, or missing representation tier.

    python3 tools/compare_inventory.py --grid inventory/grid.json \
        --planner planner-inventory.json --reviewer reviewer-inventory.json \
        --report inventory-diff.md
    python3 tools/compare_inventory.py --selftest

Inventory JSON:
{"cells":[{"picture":"a.png","cell":"r1c1",
           "objects":[{"name":"crate","count":2,"support":"floor","tier":"standard"}],
           "empty":false,"note":""}]}

Every cell in grid.json must appear in both files. A cell is complete when
it lists objects (each with a positive count and for the planner a tier) or
sets "empty": true with a note. Object names are compared lowercased with
runs of whitespace collapsed. The reviewer inventory is written from the
pictures before the reviewer reads the plan rows; the diff must contain zero
missing, extra and count-mismatch entries before a plan can be signed.
"""
import argparse
import json
import os
import sys


def norm(name):
    return ' '.join(str(name).lower().split())


def load(path):
    with open(path) as f:
        data = json.load(f)
    out = {}
    for entry in data.get('cells', []):
        key = (str(entry['picture']), str(entry['cell']))
        objs = {}
        for obj in entry.get('objects', []):
            key2 = norm(obj.get('name', ''))
            if not key2:
                raise ValueError(f'{path}: empty object name in {key}')
            try:
                count = int(obj.get('count', 0))
            except (TypeError, ValueError):
                raise ValueError(f'{path}: count for {key2!r} in {key} is not a number')
            if count <= 0:
                raise ValueError(f'{path}: count for {key2!r} in {key} must be positive')
            objs[key2] = {'count': count, 'tier': obj.get('tier'), 'support': obj.get('support')}
        out[key] = {'objects': objs, 'empty': bool(entry.get('empty', False)),
                    'note': str(entry.get('note', '')).strip()}
    return out


def compare(grid_path, planner_path, reviewer_path):
    planner = load(planner_path)
    reviewer = load(reviewer_path)
    keys = []
    if grid_path:
        with open(grid_path) as f:
            grid = json.load(f)
        for pic in grid['pictures']:
            for cell in pic['cells']:
                keys.append((pic['file'], cell['cell']))
    else:
        keys = sorted(set(planner) | set(reviewer))
    findings = []
    for key in keys:
        p = planner.get(key)
        r = reviewer.get(key)
        if p is None:
            findings.append({'kind': 'missing-cell-planner', 'cell': key})
            continue
        if r is None:
            findings.append({'kind': 'missing-cell-reviewer', 'cell': key})
            continue
        if p['empty'] and p['objects']:
            findings.append({'kind': 'empty-cell-has-objects', 'cell': key})
        if not p['empty'] and not p['objects']:
            findings.append({'kind': 'unmarked-empty-planner', 'cell': key})
        if not r['empty'] and not r['objects']:
            findings.append({'kind': 'unmarked-empty-reviewer', 'cell': key})
        if p['empty'] and not p['note']:
            findings.append({'kind': 'empty-needs-note-planner', 'cell': key})
        if r['empty'] and not r['note']:
            findings.append({'kind': 'empty-needs-note-reviewer', 'cell': key})
        for name, obj in p['objects'].items():
            if not obj['tier']:
                findings.append({'kind': 'missing-tier', 'cell': key, 'object': name})
        for name in sorted(set(r['objects']) - set(p['objects'])):
            findings.append({'kind': 'missing-in-planner', 'cell': key, 'object': name,
                             'reviewer_count': r['objects'][name]['count']})
        for name in sorted(set(p['objects']) - set(r['objects'])):
            findings.append({'kind': 'extra-in-planner', 'cell': key, 'object': name,
                             'planner_count': p['objects'][name]['count']})
        for name in sorted(set(p['objects']) & set(r['objects'])):
            pc = p['objects'][name]['count']
            rc = r['objects'][name]['count']
            if pc != rc:
                findings.append({'kind': 'count-mismatch', 'cell': key, 'object': name,
                                 'planner_count': pc, 'reviewer_count': rc})
    return {'cells_checked': len(keys), 'planner_cells': len(planner),
            'reviewer_cells': len(reviewer), 'findings': findings}


def report(result, out_path=None):
    lines = ['# Inventory diff', '',
             f"- cells checked: {result['cells_checked']}",
             f"- planner cells: {result['planner_cells']}",
             f"- reviewer cells: {result['reviewer_cells']}",
             f"- findings: {len(result['findings'])}", '']
    if result['findings']:
        lines += ['| kind | picture/cell | object | detail |',
                  '| --- | --- | --- | --- |']
        for f in result['findings']:
            pic, cell = f.get('cell', ('', ''))
            detail = ', '.join(f'{k}={v}' for k, v in f.items()
                               if k not in ('kind', 'cell', 'object'))
            lines.append(f"| {f['kind']} | {pic} / {cell} | {f.get('object', '')} | {detail} |")
    else:
        lines.append('No missing, extra or mismatched objects; coverage complete.')
    text = '\n'.join(lines) + '\n'
    if out_path:
        with open(out_path, 'w') as fh:
            fh.write(text)
    return text


def selftest():
    here = os.path.dirname(os.path.abspath(__file__))
    tmp = tempfile_dir()
    try:
        grid = {'pictures': [{'file': 'p.png', 'cells': [{'cell': 'r1c1'}, {'cell': 'r1c2'}]}]}
        gp = os.path.join(tmp, 'grid.json')
        json.dump(grid, open(gp, 'w'))
        plan = {'cells': [
            {'picture': 'p.png', 'cell': 'r1c1', 'objects': [
                {'name': 'Crate', 'count': 2, 'support': 'floor', 'tier': 'standard'}]},
            {'picture': 'p.png', 'cell': 'r1c2', 'empty': True, 'note': 'plain wall'}]}
        rev_ok = json.loads(json.dumps(plan))
        rev_bad = json.loads(json.dumps(plan))
        rev_bad['cells'][0]['objects'].append({'name': 'ladle', 'count': 1, 'support': 'post'})
        rev_bad['cells'][0]['objects'][0]['count'] = 3
        pp, rp, rb = (os.path.join(tmp, n) for n in ('p.json', 'r.json', 'b.json'))
        json.dump(plan, open(pp, 'w')); json.dump(rev_ok, open(rp, 'w'))
        json.dump(rev_bad, open(rb, 'w'))
        ok = compare(gp, pp, rp)
        assert not ok['findings'], ok
        bad = compare(gp, pp, rb)
        kinds = sorted(f['kind'] for f in bad['findings'])
        assert kinds == ['count-mismatch', 'missing-in-planner'], kinds
        print('compare_inventory selftest OK: passes identical, fails missing and count mismatch')
    finally:
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)


def tempfile_dir():
    import tempfile
    return tempfile.mkdtemp()


def main():
    ap = argparse.ArgumentParser(prog='compare_inventory.py')
    ap.add_argument('--grid', help='grid.json written by inventory_grid.py')
    ap.add_argument('--planner', help='planner inventory JSON')
    ap.add_argument('--reviewer', help='reviewer independent inventory JSON')
    ap.add_argument('--report', help='markdown report output')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if not (args.planner and args.reviewer):
        ap.error('give --planner and --reviewer, or --selftest')
    result = compare(args.grid, args.planner, args.reviewer)
    text = report(result, args.report)
    print(text)
    if result['findings']:
        sys.exit(1)


if __name__ == '__main__':
    main()
