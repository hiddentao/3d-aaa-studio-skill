"""
Measures concept pictures, targets and engine frames by the skill's metric contract, with no
window. It is the reference implementation of that contract: the golden pictures in golden/
and their expected values in golden/golden.json define it, and any implementation in any
language must reproduce them.

  blender --background --factory-startup --python measure_frame.py -- \
      reference.png capture.png [capture.png ...] [--mode display | linear] \
      [--regions boxes.json] [--emissive-masks masks.json] [--newer-than build_file ...] \
      [--json report.json]
  blender --background --factory-startup --python measure_frame.py -- --check report.json
  blender --background --factory-startup --python measure_frame.py -- --selftest

The first picture is the reference (a concept, a key or a final target). Every later picture is
a capture measured against it. One picture alone is measured and not compared.

Capture modes. A display picture is the frame as the player sees it: 8-bit sRGB, tone mapped,
with its post effects. A linear picture is a capture with tone mapping and post effects off,
either a float file (EXR) in linear light or 8-bit sRGB; use it for light ratios. Every report
names its mode, and two pictures of different modes are never compared.

Stops here are display stops: powers of two in the displayed luminance, after the tone curve,
grade and vignette. They are not scene light ratios; for those, measure a linear capture.

Each picture is resized with a Lanczos-3 filter to the working width with its own aspect. An
8-bit picture is rounded back to 8 bits and decoded from sRGB to linear light; a float picture
is kept in linear light. Y is linear luminance (Rec. 709 weights). L*, a* and b* are CIELAB
with the D65 white, C* is chroma and h the hue angle in degrees.

  tone     L* at the 5th, 25th, 50th, 75th and 95th percentiles, the mean L*, the share of
           pixels below L* 10 (near-black) and above L* 90 (near-white), and the median L* of
           the band from 20% to 80% down the frame.
  light    Y blurred by a Gaussian of sigma 2% and 5% of the width, so surface texture is gone.
           Key-to-median ratio: the 95th over the 50th percentile of the 2% blur, in display
           stops; it is reported, never gated, because it ignores where the light is. Shadow
           depth: the 50th over the 5th. Spread: the 90th over the 10th, at 2% and at 5%.
  texture  the standard deviation of log2(Y / Y blurred at 2%), over the pixels whose blurred
           L* is 10 or more: surface detail with the light taken out. The robust spread, 1.4826
           times the median absolute deviation, is reported beside it for dark or noisy frames.
  edges    the share of pixels whose central-difference L* gradient is above 5 L* a pixel.
  warm     light-source warm: L* above 70, C* above 15, h 30 to 90 degrees. Warm surface: L*
           20 to 70, the same chroma and hue. The two are never added together. In a render the
           colour test also catches lit warm surfaces, so give the engine's emissive mask
           (--emissive-masks): the light-source share is then the share of mask pixels above
           half, and the report says which way it was read.
  regions  for each named box (fractions x0, x1, y0, y1 of the frame): its median L*, C* and
           hue; its median Y in stops against the median Y of the box named "focal-surface",
           when the picture has one, and against the frame's median Y; and its share of the
           frame.

A comparison reports the capture minus the reference: L* and percentage-point differences,
differences in stops, and ratios for texture, edges and the warm shares. The whole-frame
comparison is withheld, with the reason, unless both pictures carry a box named "focal-object"
whose shares of the frame agree within 25%. Region comparisons are reported either way.

Refusals end with exit code 2 and lines that start with REFUSED: a float picture in display
mode; a picture upscaled by more than 5% to reach the working width; a capture whose aspect
differs from the reference's by more than 1%; a capture older than any --newer-than file; and,
in --check, a picture or build input whose bytes changed, or a report made by another version
or formula set. A --check whose numbers moved by more than 1% ends with exit code 1. The report
records the tool, its version, the capture mode, every picture's size and hash, and the hash
of every build input. The last line of a run is MEASURED {...}.

--selftest measures the golden pictures against golden.json, then proves that each refusal
fires. --make-golden DIR writes the golden pictures and their values; run it only with a new
version, because the golden set is the contract.
"""
import argparse
import datetime
import functools
import hashlib
import json
import os
import shutil
import sys
import tempfile

import bpy
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prepare_views import write_png  # noqa: E402

TOOL = 'measure_frame'
VERSION = '2.1.0'
FORMULAS = 'tone light texture edges warm regions, 3'
GOLDEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'golden')
WORK_WIDTH = 1280
MODES = ('display', 'linear')
UPSCALE_LIMIT = 1.05        # a resize above this factor is an upscale
ASPECT_LIMIT = 0.01         # relative aspect difference allowed between a pair
FOCAL_SHARE_LIMIT = 0.25    # relative difference in the focal object's share of the frame
TOLERANCE = 0.01            # relative change allowed on a re-measure, with the same absolute floor
EPS = 0.5 / 255 / 12.92     # half the smallest non-zero 8-bit step, in linear light
D65 = np.array([0.95047, 1.0, 1.08883])
RGB_TO_XYZ = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722],
                       [0.0193, 0.1192, 0.9505]])


class Refused(Exception):
    def __init__(self, reasons):
        super().__init__('; '.join(reasons))
        self.reasons = reasons


def parse():
    argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
    p = argparse.ArgumentParser(prog='measure_frame.py')
    p.add_argument('pictures', nargs='*', help='the reference first, then the captures')
    p.add_argument('--mode', choices=MODES, default='display', help='the capture mode of every picture')
    p.add_argument('--regions', help='JSON: {picture file name: {box name: [x0, x1, y0, y1]}}')
    p.add_argument('--emissive-masks', help='JSON: {picture file name: emissive mask picture}')
    p.add_argument('--newer-than', action='append', default=[], metavar='FILE',
                   help='refuse a capture older than this file; give it once per build input')
    p.add_argument('--json', help='also write the report here')
    p.add_argument('--check', metavar='REPORT', help='re-measure a stored report')
    p.add_argument('--selftest', action='store_true', help='the golden set and the refusals')
    p.add_argument('--make-golden', metavar='DIR', help='write the golden pictures and values')
    a = p.parse_args(argv)
    special = [x for x in (a.selftest, a.check, a.make_golden) if x]
    if len(special) > 1 or (special and a.pictures):
        p.error('--check, --selftest and --make-golden take no pictures and no other mode')
    if not special and not a.pictures:
        p.error('give at least one picture')
    return a


# --- reading -----------------------------------------------------------------------------------

def read_picture(path, mode):
    """The picture as RGB rows from the top down, and whether it is float (linear light)."""
    if not os.path.isfile(path):
        raise Refused([f'{path}: no such file'])
    image = bpy.data.images.load(path, check_existing=False)
    try:
        is_float = image.is_float
        if is_float and mode != 'linear':
            raise Refused([f'{path}: a float picture; measure it with --mode linear'])
        w, h = image.size
        px = np.empty(len(image.pixels), dtype=np.float32)
        image.pixels.foreach_get(px)
    finally:
        bpy.data.images.remove(image)
    rgb = px.reshape(h, w, px.size // (w * h))[::-1, :, :3]
    return (rgb if is_float else np.round(rgb * 255.0)), is_float, (w, h)


@functools.lru_cache(maxsize=None)
def lanczos(n_in, n_out):
    """The matrix that resamples n_in samples to n_out with a Lanczos-3 filter."""
    scale = n_in / n_out
    stretch = max(scale, 1.0)
    centres = (np.arange(n_out) + 0.5) * scale
    taps = int(np.ceil(6 * stretch)) + 2
    idx = np.floor(centres - 3 * stretch).astype(int)[:, None] + np.arange(taps)[None, :]
    x = (idx + 0.5 - centres[:, None]) / stretch
    w = np.where((np.abs(x) < 3) & (idx >= 0) & (idx < n_in), np.sinc(x) * np.sinc(x / 3), 0.0)
    w /= w.sum(axis=1, keepdims=True)
    m = np.zeros((n_out, n_in), dtype=np.float32)
    rows = np.repeat(np.arange(n_out), taps)
    keep = w.ravel() != 0
    np.add.at(m, (rows[keep], idx.ravel()[keep]), w.ravel()[keep])
    return m


@functools.lru_cache(maxsize=None)
def gaussian(n, sigma):
    """The matrix of a Gaussian blur over n samples, reflected at both ends."""
    radius = int(4 * sigma + 0.5)
    offsets = np.arange(-radius, radius + 1)
    weights = np.exp(-0.5 * (offsets / sigma) ** 2)
    weights /= weights.sum()
    i = np.arange(n)
    m = np.zeros((n, n))
    for off, wt in zip(offsets, weights):
        j = (i + off) % (2 * n)
        np.add.at(m, (i, np.where(j >= n, 2 * n - 1 - j, j)), wt)
    return m


def at_working_width(rgb):
    h, w = rgb.shape[:2]
    rows, cols = lanczos(h, round(h * WORK_WIDTH / w)), lanczos(w, WORK_WIDTH)
    return np.stack([rows @ rgb[..., c].astype(np.float32) @ cols.T for c in range(3)], axis=-1)


def linear_light(rgb, is_float):
    """Linear light at the working width: float stays linear, 8-bit is rounded and decoded."""
    out = at_working_width(rgb)
    if is_float:
        return np.maximum(out, 0.0).astype(np.float64)
    s = np.clip(np.round(out), 0, 255) / 255.0
    return np.where(s <= 0.04045, s / 12.92, ((s + 0.055) / 1.055) ** 2.4)


def blur(y, fraction):
    sigma = fraction * y.shape[1]
    return gaussian(y.shape[0], sigma) @ y @ gaussian(y.shape[1], sigma).T


def lab_f(t):
    return np.where(t > 0.008856, np.cbrt(t), 7.787 * t + 16 / 116)


def stops(hi, lo):
    return float(np.log2(max(hi, EPS) / max(lo, EPS)))


# --- measuring ---------------------------------------------------------------------------------

def file_facts(path):
    with open(path, 'rb') as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    modified = datetime.datetime.fromtimestamp(os.path.getmtime(path), datetime.timezone.utc)
    return dict(path=os.path.abspath(path), sha256=digest, modified=modified.isoformat())


def check_box(name, box):
    if (not isinstance(box, list) or len(box) != 4
            or not (0 <= box[0] < box[1] <= 1 and 0 <= box[2] < box[3] <= 1)):
        raise Refused([f'box "{name}" must be [x0, x1, y0, y1] as fractions of the frame'])


def box_slices(box, H, W):
    y0, x0 = int(box[2] * H), int(box[0] * W)
    return slice(y0, max(y0 + 1, int(box[3] * H))), slice(x0, max(x0 + 1, int(box[1] * W)))


def mask_share(mask_path, size, mode):
    """The share of an emissive mask's pixels above half, in percent, at the working width."""
    rgb, _, mask_size = read_picture(mask_path, 'linear' if mode == 'linear' else 'display')
    if mask_size != size:
        raise Refused([f'{mask_path}: mask is {mask_size[0]}x{mask_size[1]}, picture is {size[0]}x{size[1]}'])
    y = at_working_width(rgb / (255.0 if rgb.max() > 1.0 else 1.0)) @ np.array([0.2126, 0.7152, 0.0722])
    return float((y > 0.5).mean() * 100)


def measure(path, boxes, mode, emissive=None):
    rgb, is_float, (w, h) = read_picture(path, mode)
    resize = WORK_WIDTH / w
    if resize > UPSCALE_LIMIT:
        raise Refused([f'{path}: {w} px wide, upscaled x{resize:.2f} to reach {WORK_WIDTH}'])
    lin = linear_light(rgb, is_float)
    f = lab_f((lin @ RGB_TO_XYZ.T) / D65)
    L, a, b = 116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])
    Y = lin @ np.array([0.2126, 0.7152, 0.0722])
    C, hue = np.hypot(a, b), np.degrees(np.arctan2(b, a)) % 360
    H, W = L.shape

    p = np.percentile(L, [5, 25, 50, 75, 95])
    tone = dict(p5=p[0], p25=p[1], p50=p[2], p75=p[3], p95=p[4], meanL=L.mean(),
                nearBlackPct=(L < 10).mean() * 100, nearWhitePct=(L > 90).mean() * 100,
                midBandL=np.median(L[int(H * 0.2):int(H * 0.8)]))

    b2, b5 = np.maximum(blur(Y, 0.02), EPS), np.maximum(blur(Y, 0.05), EPS)
    q2, q5 = np.percentile(b2, [5, 10, 50, 90, 95]), np.percentile(b5, [10, 90])
    light = dict(keyToMedian=stops(q2[4], q2[2]), shadowDepth=stops(q2[2], q2[0]),
                 spread2=stops(q2[3], q2[1]), spread5=stops(q5[1], q5[0]))

    mask = (116 * lab_f(b2) - 16) >= 10
    detail = np.log2(np.maximum(Y, EPS) / b2)[mask]
    robust = float(1.4826 * np.median(np.abs(detail - np.median(detail)))) if detail.size else None
    texture = dict(sd=float(detail.std()) if detail.size else None, robustSd=robust,
                   maskedPct=mask.mean() * 100)

    gx, gy = L[1:-1, 2:] - L[1:-1, :-2], L[2:, 1:-1] - L[:-2, 1:-1]
    edges = dict(over5Pct=(np.hypot(gx, gy) / 2 > 5).mean() * 100)

    warm_hue = (hue >= 30) & (hue <= 90) & (C > 15)
    warm = dict(lightSourcePct=((L > 70) & warm_hue).mean() * 100,
                surfacePct=((L >= 20) & (L <= 70) & warm_hue).mean() * 100,
                lightSourceFrom='colour thresholds')
    if emissive:
        warm.update(lightSourcePct=mask_share(emissive, (w, h), mode), lightSourceFrom='emissive mask')

    for name, box in boxes.items():
        check_box(name, box)
    medians = {n: float(np.median(Y[box_slices(bx, H, W)])) for n, bx in boxes.items()}
    frame_y, focal_y = float(np.median(Y)), medians.get('focal-surface')
    regions = {}
    for name, box in boxes.items():
        ys, xs = box_slices(box, H, W)
        ma, mb = float(np.median(a[ys, xs])), float(np.median(b[ys, xs]))
        regions[name] = dict(medianL=np.median(L[ys, xs]), medianC=np.hypot(ma, mb),
                             hue=np.degrees(np.arctan2(mb, ma)) % 360,
                             stopsToFrame=stops(medians[name], frame_y),
                             stopsToFocalSurface=None if focal_y is None else stops(medians[name], focal_y),
                             sharePct=(box[1] - box[0]) * (box[3] - box[2]) * 100)

    return dict(width=w, height=h, aspect=w / h, resize=resize, float=is_float, tone=tone,
                light=light, texture=texture, edges=edges, warm=warm, regions=regions)


def ratio(cap, ref):
    return None if cap is None or ref is None or ref == 0 else cap / ref


def difference(cap, ref):
    return None if cap is None or ref is None else cap - ref


def compare(ref, cap):
    """The capture against the reference: differences, stops and ratios."""
    out = dict(regions={})
    rf, cf = ref['regions'].get('focal-object'), cap['regions'].get('focal-object')
    if rf is None or cf is None:
        out['withheld'] = 'no "focal-object" box on both pictures, so the framing is not checked'
    elif abs(cf['sharePct'] / rf['sharePct'] - 1) > FOCAL_SHARE_LIMIT:
        out['withheld'] = (f'the focal object covers {cf["sharePct"]:.1f}% of the capture and '
                           f'{rf["sharePct"]:.1f}% of the reference; compare regions instead')
    else:
        out['wholeFrame'] = dict(
            tone={k: cap['tone'][k] - ref['tone'][k] for k in ref['tone']},
            light={k: cap['light'][k] - ref['light'][k] for k in ref['light']},
            textureRatio=ratio(cap['texture']['sd'], ref['texture']['sd']),
            edgesRatio=ratio(cap['edges']['over5Pct'], ref['edges']['over5Pct']),
            warmRatio={k: ratio(cap['warm'][k], ref['warm'][k]) for k in ('lightSourcePct', 'surfacePct')})
    for name in sorted(set(ref['regions']) & set(cap['regions'])):
        r, c = ref['regions'][name], cap['regions'][name]
        out['regions'][name] = dict(
            dL=c['medianL'] - r['medianL'], dStopsToFrame=c['stopsToFrame'] - r['stopsToFrame'],
            dStopsToFocalSurface=difference(c['stopsToFocalSurface'], r['stopsToFocalSurface']))
    return out


def rounded(o):
    if isinstance(o, dict):
        return {k: rounded(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [rounded(v) for v in o]
    if isinstance(o, (bool, np.bool_)):
        return bool(o)
    if isinstance(o, (float, np.floating)):
        return round(float(o), 4)
    if isinstance(o, np.integer):
        return int(o)
    return o


def run(pictures, regions=None, newer_than=(), mode='display', masks=None):
    """Measures the pictures and compares each capture with the first. Raises Refused."""
    reasons = [f'--newer-than {p}: no such file' for p in newer_than if not os.path.exists(p)]
    build = [file_facts(p) for p in newer_than if os.path.exists(p)]
    newest = max((os.path.getmtime(p) for p in newer_than if os.path.exists(p)), default=None)
    entries = []
    for i, path in enumerate(pictures):
        try:
            boxes = (regions or {}).get(os.path.basename(path), {})
            mask = (masks or {}).get(os.path.basename(path))
            entry = dict(role='reference' if i == 0 else 'capture', boxes=boxes,
                         emissiveMask=file_facts(mask) if mask and os.path.isfile(mask) else None,
                         **file_facts(path), **measure(path, boxes, mode, mask))
            if i > 0 and not mask:
                entry['notes'] = ['light-source share from colour thresholds, which in a render also '
                                  'counts lit warm surfaces; give the emissive mask']
        except Refused as e:
            reasons += e.reasons
            continue
        if i > 0 and newest is not None and os.path.getmtime(path) < newest:
            reasons.append(f'{path}: older than the newest --newer-than file, so it is stale')
        entries.append(entry)
    if entries and entries[0]['role'] == 'reference':
        ref = entries[0]
        for cap in entries[1:]:
            if abs(cap['aspect'] / ref['aspect'] - 1) > ASPECT_LIMIT:
                reasons.append(f'{cap["path"]}: aspect {cap["aspect"]:.4f} against the '
                               f'reference\'s {ref["aspect"]:.4f}; crop or render to the same frame')
    if reasons:
        raise Refused(reasons)
    report = dict(tool=TOOL, version=VERSION, formulas=FORMULAS, workWidth=WORK_WIDTH, mode=mode,
                  measuredAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  buildInputs=build, pictures=entries, comparisons=[])
    for cap in entries[1:]:
        report['comparisons'].append(dict(capture=cap['path'], reference=entries[0]['path'],
                                          **compare(entries[0], cap)))
    return rounded(report)


def numbers(o, prefix=''):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from numbers(v, f'{prefix}.{k}' if prefix else k)
    elif isinstance(o, (int, float)) and not isinstance(o, bool):
        yield prefix, o


def moved(old, new, label):
    """The numbers of new that differ from old by more than the tolerance."""
    now = dict(numbers(new))
    return [f'{label} {key}: {value} expected, {now.get(key)} measured' for key, value in numbers(old)
            if key in now and abs(now[key] - value) > max(abs(value) * TOLERANCE, TOLERANCE)]


def same_contract(stored, where):
    if (stored.get('tool'), stored.get('version'), stored.get('formulas')) != (TOOL, VERSION, FORMULAS):
        raise Refused([f'{where}: made by {stored.get("tool")} {stored.get("version")} '
                       f'({stored.get("formulas")}), not {TOOL} {VERSION} ({FORMULAS})'])


def check(report_path):
    """Re-measures a stored report. Returns the list of numbers that moved."""
    with open(report_path) as f:
        stored = json.load(f)
    same_contract(stored, report_path)
    inputs = stored['pictures'] + stored['buildInputs'] + [p['emissiveMask'] for p in stored['pictures']
                                                           if p.get('emissiveMask')]
    changed = [p['path'] for p in inputs
               if not os.path.exists(p['path']) or file_facts(p['path'])['sha256'] != p['sha256']]
    if changed:
        raise Refused([f'{p}: changed since the report' for p in changed])
    fresh = run([p['path'] for p in stored['pictures']],
                {os.path.basename(p['path']): p['boxes'] for p in stored['pictures']},
                mode=stored['mode'],
                masks={os.path.basename(p['path']): p['emissiveMask']['path']
                       for p in stored['pictures'] if p.get('emissiveMask')})
    out = []
    for old, new in zip(stored['pictures'], fresh['pictures']):
        keep = {k: v for k, v in old.items() if k not in ('modified', 'path', 'sha256', 'emissiveMask')}
        out += moved(keep, new, old['path'])
    return out


# --- the golden set and the refusals -----------------------------------------------------------

def golden_pictures():
    """The golden pictures: name, 8-bit sRGB pixels from 0 to 1, and the boxes measured on it."""
    def make(h, w):
        yy, xx = np.mgrid[0:h, 0:w]
        return yy, xx, ((yy // 4 + xx // 4) % 2) * 2 - 1.0, \
            np.exp(-((xx - w / 2) ** 2 + (yy - h / 2) ** 2) / (2 * (0.12 * w) ** 2))

    def srgb(y):
        y = np.clip(y, 0, 1)
        return np.repeat(np.where(y <= 0.0031308, 12.92 * y, 1.055 * y ** (1 / 2.4) - 0.055)[..., None], 3, 2)

    def flat(rgb8, h=720, w=WORK_WIDTH):
        return np.broadcast_to(np.array(rgb8) / 255.0, (h, w, 3))

    yy, xx, checker, pool = make(720, WORK_WIDTH)
    _, _, _, pool_wide = make(1080, 1920)
    focal = {'focal-object': [0.35, 0.65, 0.35, 0.65], 'focal-surface': [0.45, 0.55, 0.45, 0.55]}
    halves = np.where(xx < WORK_WIDTH // 2, 118, 60)
    return [
        ('grey.png', flat((118, 118, 118)), {}),
        ('near-black.png', flat((20, 20, 20)), {}),
        ('even-texture.png', srgb(0.18 * 2.0 ** (0.5 * checker)), {}),
        ('pool.png', srgb(0.01 * 2.0 ** (5 * pool)), focal),
        ('pool-texture.png', srgb(0.01 * 2.0 ** (5 * pool + 0.5 * checker)), focal),
        ('pool-1920.png', srgb(0.01 * 2.0 ** (5 * pool_wide)), focal),
        ('lamp.png', flat((255, 190, 90)), {}),
        ('wood.png', flat((150, 95, 55)), {}),
        ('edges.png', np.repeat((np.where(((yy // 8 + xx // 8) % 2) == 1, 150, 90) / 255.0)[..., None], 3, 2), {}),
        ('two-stops.png', np.repeat((halves / 255.0)[..., None], 3, 2),
         {'focal-surface': [0.1, 0.4, 0.2, 0.8], 'dark-half': [0.6, 0.9, 0.2, 0.8]}),
    ]


def make_golden(folder):
    os.makedirs(folder, exist_ok=True)
    entries = []
    for name, px, boxes in golden_pictures():
        path = os.path.join(folder, name)
        write_png(path, np.asarray(px, dtype=np.float64))
        m = run([path], {name: boxes})['pictures'][0]
        keep = {k: m[k] for k in ('width', 'height', 'tone', 'light', 'texture', 'edges', 'warm', 'regions')}
        entries.append(dict(file=name, mode='display', boxes=boxes, expected=keep))
    with open(os.path.join(folder, 'golden.json'), 'w') as f:
        json.dump(dict(tool=TOOL, version=VERSION, formulas=FORMULAS, workWidth=WORK_WIDTH,
                       tolerance='within 1%, or 0.01 where the value is under 1', pictures=entries), f, indent=1)
        f.write('\n')
    print(f'GOLDEN wrote {len(entries)} pictures to {folder}')


def selftest():
    """The golden values must reproduce, each control must read right, each refusal must fire."""
    results = []

    def expect(name, ok, detail=''):
        results.append((name, bool(ok), detail))

    with open(os.path.join(GOLDEN, 'golden.json')) as f:
        golden = json.load(f)
    same_contract(golden, 'golden/golden.json')
    m = {}
    for entry in golden['pictures']:
        path = os.path.join(GOLDEN, entry['file'])
        m[entry['file']] = run([path], {entry['file']: entry['boxes']}, mode=entry['mode'])['pictures'][0]
        drift = moved(entry['expected'], m[entry['file']], entry['file'])
        expect(f'golden {entry["file"]} reproduces', not drift, drift[:3])

    def g(name, *keys):
        v = m[name]
        for k in keys:
            v = v[k]
        return v

    expect('mid grey reads L* 49.5', abs(g('grey.png', 'tone', 'p50') - 49.5) < 0.5)
    expect('near-black: a dark frame counts', g('near-black.png', 'tone', 'nearBlackPct') > 99)
    expect('near-black: a grey frame does not', g('grey.png', 'tone', 'nearBlackPct') == 0)
    expect('light: an even frame has no pool', g('even-texture.png', 'light', 'keyToMedian') < 0.1)
    expect('light: a pooled frame has a pool', g('pool.png', 'light', 'keyToMedian') > 1.5)
    expect('light: texture does not move it',
           abs(g('pool-texture.png', 'light', 'keyToMedian') - g('pool.png', 'light', 'keyToMedian')) < 0.15)
    expect('light: the resize does not move it',
           abs(g('pool-1920.png', 'light', 'keyToMedian') - g('pool.png', 'light', 'keyToMedian')) < 0.05)
    expect('texture: a smooth pool is not texture', g('pool.png', 'texture', 'sd') < 0.1)
    expect('texture: a half-stop checker reads 0.5', abs(g('even-texture.png', 'texture', 'sd') - 0.5) < 0.075)
    expect('texture: light does not move it',
           abs(g('pool-texture.png', 'texture', 'sd') - g('even-texture.png', 'texture', 'sd')) < 0.075)
    expect('warm: a lamp colour is a light source, not a surface',
           g('lamp.png', 'warm', 'lightSourcePct') > 99 and g('lamp.png', 'warm', 'surfacePct') == 0)
    expect('warm: a wood colour is a surface, not a light source',
           g('wood.png', 'warm', 'surfacePct') > 99 and g('wood.png', 'warm', 'lightSourcePct') == 0)
    expect('warm: grey is neither',
           g('grey.png', 'warm', 'lightSourcePct') == 0 and g('grey.png', 'warm', 'surfacePct') == 0)
    expect('edges: a flat frame has none', g('grey.png', 'edges', 'over5Pct') == 0)
    expect('edges: a checker of L* steps has many', g('edges.png', 'edges', 'over5Pct') > 10)
    expect('regions: a half at a quarter of the light reads 2 stops under the focal surface',
           abs(g('two-stops.png', 'regions', 'dark-half', 'stopsToFocalSurface') + 2) < 0.02)

    work = tempfile.mkdtemp(prefix='measure_frame_')
    try:
        def flat_file(name, rgb8, size):
            path = os.path.join(work, name)
            write_png(path, np.broadcast_to(np.array(rgb8) / 255.0, (*size, 3)).astype(np.float64))
            return path

        def refused(pictures, **kw):
            try:
                run(pictures, **kw)
            except Refused as e:
                return e.reasons
            return []

        grey = os.path.join(GOLDEN, 'grey.png')
        capture = shutil.copy(os.path.join(GOLDEN, 'pool.png'), os.path.join(work, 'pool.png'))
        expect('refuses a capture of another aspect',
               refused([grey, flat_file('tall.png', (118, 118, 118), (800, WORK_WIDTH))]))
        expect('refuses an upscaled picture', refused([flat_file('small.png', (118, 118, 118), (338, 600))]))
        build = os.path.join(work, 'build-input.txt')
        with open(build, 'w') as f:
            f.write('a build input newer than the capture')
        os.utime(capture, (os.path.getmtime(build) - 60,) * 2)
        expect('refuses a stale capture', refused([grey, capture], newer_than=[build]))
        expect('refuses a missing build input', refused([grey], newer_than=[build + '.gone']))

        image = bpy.data.images.new('linear', 64, 64, float_buffer=True)
        px = np.ones((64, 64, 4), dtype=np.float32)
        px[:, 32:, :3] = 0.25
        image.pixels.foreach_set(px[::-1].ravel())
        image.filepath_raw = os.path.join(work, 'linear.exr')
        image.file_format = 'OPEN_EXR'
        image.save()
        bpy.data.images.remove(image)
        exr = os.path.join(work, 'linear.exr')
        big = os.path.join(work, 'linear-1280.exr')
        image = bpy.data.images.new('linear', WORK_WIDTH, 64, float_buffer=True)
        px = np.ones((64, WORK_WIDTH, 4), dtype=np.float32)
        px[:, WORK_WIDTH // 2:, :3] = 0.25
        image.pixels.foreach_set(px[::-1].ravel())
        image.filepath_raw = big
        image.file_format = 'OPEN_EXR'
        image.save()
        bpy.data.images.remove(image)
        expect('refuses a float picture in display mode', refused([exr]))
        half = os.path.join(work, 'pool-mask.png')
        hx = np.zeros((720, WORK_WIDTH, 3))
        hx[:, :WORK_WIDTH // 2] = 1.0
        write_png(half, hx)
        masked = run([capture], masks={'pool.png': half})['pictures'][0]['warm']
        expect('an emissive mask sets the light-source share',
               abs(masked['lightSourcePct'] - 50) < 0.5 and masked['lightSourceFrom'] == 'emissive mask', masked)
        expect('refuses an emissive mask of another size',
               refused([capture], masks={'pool.png': flat_file('small-mask.png', (255, 255, 255), (64, 64))}))
        boxes = {'linear-1280.exr': {'focal-surface': [0.1, 0.4, 0.2, 0.8], 'dark-half': [0.6, 0.9, 0.2, 0.8]}}
        lin = run([big], boxes, mode='linear')['pictures'][0]['regions']['dark-half']['stopsToFocalSurface']
        expect('linear mode reads a quarter of the light as 2 stops', abs(lin + 2) < 0.01, lin)

        focal_same = {'grey.png': {'focal-object': [0.4, 0.6, 0.4, 0.6]},
                      'pool.png': {'focal-object': [0.4, 0.62, 0.4, 0.6]}}
        focal_far = {'grey.png': {'focal-object': [0.4, 0.6, 0.4, 0.6]},
                     'pool.png': {'focal-object': [0.3, 0.7, 0.3, 0.7]}}
        plain = run([grey, capture])['comparisons'][0]
        kept = run([grey, capture], focal_same)['comparisons'][0]
        split = run([grey, capture], focal_far)['comparisons'][0]
        expect('withholds the whole frame without focal-object boxes', 'withheld' in plain)
        expect('compares the whole frame when the focal shares agree', 'wholeFrame' in kept)
        expect('withholds the whole frame when the focal shares differ',
               'withheld' in split and 'focal-object' in split['regions'])

        stored = os.path.join(work, 'report.json')
        os.utime(capture, (os.path.getmtime(build) + 60,) * 2)
        with open(stored, 'w') as f:
            json.dump(run([grey, capture], focal_same, newer_than=[build]), f)
        expect('a stored report re-measures within 1%', check(stored) == [])
        with open(build, 'a') as f:
            f.write(', changed')
        try:
            check(stored)
            expect('refuses a report whose build changed', False, 'no refusal')
        except Refused:
            expect('refuses a report whose build changed', True)
    finally:
        shutil.rmtree(work)

    for name, ok, detail in results:
        print(f'SELFTEST {"pass" if ok else "FAIL"}: {name}' + ('' if ok else f' ({detail})'))
    failed = [n for n, ok, _ in results if not ok]
    if failed:
        raise SystemExit(f'measure_frame self-test: {len(failed)} of {len(results)} checks failed')
    print(f'SELFTEST measure_frame: all {len(results)} checks behave')


def main():
    args = parse()
    try:
        if args.make_golden:
            make_golden(args.make_golden)
            return 0
        if args.selftest:
            selftest()
            return 0
        if args.check:
            out = check(args.check)
            for line in out:
                print(f'MOVED {line}')
            print(f'CHECKED {json.dumps(dict(report=args.check, moved=len(out)))}')
            return 1 if out else 0
        regions = None
        if args.regions:
            with open(args.regions) as f:
                regions = json.load(f)
        masks = None
        if args.emissive_masks:
            with open(args.emissive_masks) as f:
                masks = json.load(f)
        report = run(args.pictures, regions, args.newer_than, args.mode, masks)
    except Refused as e:
        for reason in e.reasons:
            print(f'REFUSED {reason}')
        return 2
    if args.json:
        with open(args.json, 'w') as f:
            json.dump(report, f, indent=1)
    for c in report['comparisons']:
        if 'withheld' in c:
            print(f'WITHHELD whole-frame comparison of {c["capture"]}: {c["withheld"]}')
    print('MEASURED ' + json.dumps(report, separators=(',', ':')))
    return 0


if __name__ == '__main__':
    sys.exit(main())
