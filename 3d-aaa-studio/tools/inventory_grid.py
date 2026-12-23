"""Crops every accepted concept picture into overlapping grid cells and writes
an inventory checklist, so no region of a picture goes unexamined.

    python3 tools/inventory_grid.py --images concepts/*.png --out inventory/ \
        --cols 4 --rows 3 --overlap 0.15 --long-side 1536
    python3 tools/inventory_grid.py --selftest

Requires Pillow. Writes:
  <out>/grid.json               picture size and every cell's box, crop path
                                and enlargement
  <out>/<stem>/r<row>c<col>.png the crop for each cell, enlarged until its
                                longer side reaches --long-side; a crop that
                                is already larger keeps its size
  <out>/inventory-template.md   one checklist row per cell for planner and
                                reviewer, with columns for object, count,
                                support or zone, tier and notes
Every cell needs an entry: list each visible object with its count, even
small or distant ones, or mark the cell empty with a note. Divide a pixel
position in a crop by the cell's scale and add the box corner to get its place
in the picture. The same grid is
copied for the planner article inventory and the reviewer's independent
inventory; tools/compare_inventory.py diffs them before a plan can pass.
"""
import argparse
import json
import os
import shutil
import tempfile


def grid_cells(width, height, cols, rows, overlap):
    cells = []
    cw = width / cols
    ch = height / rows
    ox = cw * overlap
    oy = ch * overlap
    for r in range(rows):
        for c in range(cols):
            x0 = max(0, int(round(c * cw - ox)))
            y0 = max(0, int(round(r * ch - oy)))
            x1 = min(width, int(round((c + 1) * cw + ox)))
            y1 = min(height, int(round((r + 1) * ch + oy)))
            cells.append({
                'cell': f'r{r + 1}c{c + 1}',
                'row': r + 1,
                'col': c + 1,
                'box': [x0, y0, x1, y1],
            })
    return cells


def enlarge(crop, long_side):
    """Returns the crop scaled up to the wanted longer side, and its scale."""
    from PIL import Image
    scale = long_side / max(crop.size)
    if scale <= 1:
        return crop, 1.0
    size = tuple(round(side * scale) for side in crop.size)
    return crop.resize(size, Image.LANCZOS), round(scale, 4)


def build(image_paths, out_dir, cols, rows, overlap, long_side):
    from PIL import Image
    stems = [os.path.splitext(os.path.basename(path))[0] for path in image_paths]
    repeated = sorted({stem for stem in stems if stems.count(stem) > 1})
    if repeated:
        raise SystemExit(f'two pictures share a name, so their crops would '
                         f'overwrite each other: {", ".join(repeated)}')
    os.makedirs(out_dir, exist_ok=True)
    grid = {'columns': cols, 'rows': rows, 'overlap': overlap, 'pictures': []}
    md = ['# Inventory grid checklist', '',
          'Fill every cell below. List every visible object with its count,',
          'even small or distant props. A cell with nothing visible must say',
          'empty with a short reason. Do not write "clutter" or "dressing" as',
          'an object: name each thing and its count.', '']
    for path, stem in zip(image_paths, stems):
        im = Image.open(path).convert('RGB')
        w, h = im.size
        pdir = os.path.join(out_dir, stem)
        os.makedirs(pdir, exist_ok=True)
        cells = grid_cells(w, h, cols, rows, overlap)
        for cell in cells:
            crop, cell['scale'] = enlarge(im.crop(tuple(cell['box'])), long_side)
            rel = os.path.join(stem, cell['cell'] + '.png')
            cell['crop'] = rel
            crop.save(os.path.join(out_dir, rel))
        grid['pictures'].append({'file': os.path.basename(path), 'width': w, 'height': h, 'cells': cells})
        md += [f'## {os.path.basename(path)}', '',
               '| picture | cell | object | count | support or zone | tier | notes |',
               '| --- | --- | --- | --- | --- | --- | --- |']
        for cell in cells:
            md.append(f"| {os.path.basename(path)} | {cell['cell']} |  |  |  |  |  |")
        md.append('')
    with open(os.path.join(out_dir, 'grid.json'), 'w') as f:
        json.dump(grid, f, indent=2)
    with open(os.path.join(out_dir, 'inventory-template.md'), 'w') as f:
        f.write('\n'.join(md) + '\n')
    return grid


def selftest():
    from PIL import Image
    tmp = tempfile.mkdtemp()
    try:
        src = os.path.join(tmp, 'pic.png')
        im = Image.new('RGB', (400, 300), (80, 90, 100))
        for x in range(0, 400, 20):
            im.putpixel((x, 10), (255, 255, 255))
        im.save(src)
        out = os.path.join(tmp, 'out')
        grid = build([src], out, 4, 3, 0.15, 640)
        assert len(grid['pictures']) == 1
        assert len(grid['pictures'][0]['cells']) == 12
        for cell in grid['pictures'][0]['cells']:
            assert os.path.exists(os.path.join(out, cell['crop'])), cell['crop']
            x0, y0, x1, y1 = cell['box']
            assert 0 <= x0 < x1 <= 400 and 0 <= y0 < y1 <= 300
            with Image.open(os.path.join(out, cell['crop'])) as crop:
                assert max(crop.size) == 640, f'crop not enlarged: {crop.size}'
                assert abs(crop.size[0] / cell['scale'] - (x1 - x0)) < 1, 'wrong scale'
        cells = grid['pictures'][0]['cells']
        assert cells[0]['box'][2] > cells[1]['box'][0], 'adjacent cells must overlap'
        assert os.path.exists(os.path.join(out, 'inventory-template.md'))
        large = build([src], os.path.join(tmp, 'large'), 1, 1, 0, 100)
        assert large['pictures'][0]['cells'][0]['scale'] == 1.0, 'a large crop was reduced'
        try:
            build([src, os.path.join(tmp, 'other', 'pic.png')], out, 1, 1, 0, 100)
        except SystemExit:
            pass
        else:
            raise AssertionError('two pictures with one name passed')
        print('inventory_grid selftest OK: 12 overlapping cells with enlarged crops and checklist')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(prog='inventory_grid.py')
    ap.add_argument('--images', nargs='*', help='accepted concept pictures')
    ap.add_argument('--out', help='inventory output folder')
    ap.add_argument('--cols', type=int, default=4)
    ap.add_argument('--rows', type=int, default=3)
    ap.add_argument('--overlap', type=float, default=0.15)
    ap.add_argument('--long-side', type=int, default=1536,
                    help='enlarge each crop until its longer side has this many pixels')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if not args.images or not args.out:
        ap.error('give --images and --out, or --selftest')
    grid = build(args.images, args.out, args.cols, args.rows, args.overlap,
                 args.long_side)
    print(f"grid: {len(grid['pictures'])} pictures, "
          f"{sum(len(p['cells']) for p in grid['pictures'])} cells -> {args.out}")


if __name__ == '__main__':
    main()
