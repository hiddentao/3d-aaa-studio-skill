"""Projects plan landmarks through a candidate pinhole camera and compares them
with the pixel positions measured in the concept picture, so a camera or room
proportion claim is computed, never hand-entered.

    python3 tools/project_landmarks.py camera.json [--report landmarks.md]
    python3 tools/project_landmarks.py --selftest

camera.json:
{"width":1280,"height":720,"sensor_width":36,
 "camera":{"pos":[0,13.45,1.65],"target":[0,-9,2.5],"lens":28,"roll":0},
 "x_scale":0.78,
 "tolerance_px":25,
 "landmarks":[
   {"name":"left post top","xyz":[4.8,2.8,5.2],"concept_px":[255,150]},
   {"name":"stage curtain left","xyz":[3.56,-13.68,1.9],"concept_px":[510,null]}]}

z is up. "roll" turns the camera clockwise, in degrees, as seen from behind it;
leave it out for a level camera. measure_picture.py writes this file with the
camera it solved; add the landmarks. x is multiplied by x_scale before projection. Each landmark needs at least
one concept pixel coordinate (x or y); null skips that axis. Prints measured
and expected pixels and residuals, exits 1 when any residual exceeds
tolerance_px. Write the report into the plan's projection table.
"""
import argparse
import json
import math
import sys


def sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def norm(a):
    length = math.sqrt(dot(a, a))
    return [x / length for x in a]


def view(camera):
    """The directions the camera calls right, up and forward, in the world."""
    fwd = norm(sub([float(v) for v in camera['target']], [float(v) for v in camera['pos']]))
    level = norm(cross(fwd, [0.0, 0.0, 1.0]))
    over = cross(level, fwd)
    roll = math.radians(float(camera.get('roll', 0.0)))
    c, s = math.cos(roll), math.sin(roll)
    return ([c * level[i] - s * over[i] for i in range(3)],
            [c * over[i] + s * level[i] for i in range(3)], fwd)


def project(spec):
    w, h = spec['width'], spec['height']
    sw = spec.get('sensor_width', 36.0)
    cam = spec['camera']
    pos = [float(v) for v in cam['pos']]
    lens = float(cam['lens'])
    sx = float(spec.get('x_scale', 1.0))
    right, up, fwd = view(cam)
    f = w * lens / sw
    rows = []
    tol = float(spec.get('tolerance_px', 25.0))
    failed = False
    for lm in spec.get('landmarks', []):
        p = [float(lm['xyz'][0]) * sx, float(lm['xyz'][1]), float(lm['xyz'][2])]
        d = sub(p, pos)
        z = dot(d, fwd)
        if z <= 0:
            raise ValueError(f"landmark {lm['name']} is behind the camera")
        px = w / 2 + f * dot(d, right) / z
        py = h / 2 - f * dot(d, up) / z
        concept = lm.get('concept_px', [None, None])
        dx = None if concept[0] is None else px - concept[0]
        dy = None if concept[1] is None else py - concept[1]
        bad = any(v is not None and abs(v) > tol for v in (dx, dy))
        failed = failed or bad
        rows.append({'name': lm['name'], 'px': round(px, 1), 'py': round(py, 1),
                     'concept_px': concept, 'dx': None if dx is None else round(dx, 1),
                     'dy': None if dy is None else round(dy, 1),
                     'fraction_x': round(px / w, 4), 'fraction_y': round(py / h, 4),
                     'within_tolerance': not bad})
    return {'tolerance_px': tol, 'landmarks': rows, 'passed': not failed}


def report(result):
    lines = ['| landmark | projected px | concept px | residual px | frame fraction | within tolerance |',
             '| --- | --- | --- | --- | --- | --- |']
    for r in result['landmarks']:
        lines.append(f"| {r['name']} | ({r['px']}, {r['py']}) | ({r['concept_px'][0]}, {r['concept_px'][1]}) | "
                     f"({r['dx']}, {r['dy']}) | ({r['fraction_x']}, {r['fraction_y']}) | "
                     f"{'yes' if r['within_tolerance'] else 'NO'} |")
    return '\n'.join(lines) + '\n'


def selftest():
    spec = {'width': 1000, 'height': 500, 'sensor_width': 36,
            'camera': {'pos': [0, 10, 0], 'target': [0, 0, 0], 'lens': 36},
            'x_scale': 1.0, 'tolerance_px': 2,
            'landmarks': [
                {'name': 'centre', 'xyz': [0, 0, 0], 'concept_px': [500, 250]},
                {'name': 'left post', 'xyz': [2, 0, 0], 'concept_px': [300, 250]}]}
    res = project(spec)
    assert res['passed'], res
    row = res['landmarks'][1]
    assert abs(row['px'] - 300.0) < 0.2, row
    spec['landmarks'][1]['concept_px'][0] += 100
    assert not project(spec)['passed']
    # A clockwise quarter turn of the camera sends its right side to the bottom,
    # so a post on the right of the picture moves to the top and a bird above
    # the middle moves to the left.
    spec['camera']['roll'] = 90
    right_post = {'name': 'right post', 'xyz': [-2, 0, 0], 'concept_px': [500, None]}
    bird = {'name': 'bird', 'xyz': [0, 0, 2], 'concept_px': [300, None]}
    post, above = project({**spec, 'landmarks': [right_post, bird]})['landmarks']
    assert abs(post['px'] - 500) < 0.2 and abs(post['py'] - 50) < 0.2, post
    assert abs(above['px'] - 300) < 0.2 and abs(above['py'] - 250) < 0.2, above
    print('project_landmarks selftest OK: posts project to expected pixels, level and rolled; '
          'offset fails')


def main():
    ap = argparse.ArgumentParser(prog='project_landmarks.py')
    ap.add_argument('camera', nargs='?')
    ap.add_argument('--report')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        selftest()
        return
    if not args.camera:
        ap.error('give a camera JSON file or --selftest')
    with open(args.camera) as f:
        spec = json.load(f)
    res = project(spec)
    text = report(res)
    if args.report:
        with open(args.report, 'w') as fh:
            fh.write(text)
    print(text)
    if not res['passed']:
        sys.exit(1)


if __name__ == '__main__':
    main()
