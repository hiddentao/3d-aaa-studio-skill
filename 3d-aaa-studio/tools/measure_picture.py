# /// script
# requires-python = "==3.12.*"
# dependencies = [
#   "depth-anything-3==0.1.1", "numpy<2.3", "opencv-python-headless", "pillow",
#   "scipy", "torch==2.8.0", "torchvision==0.23.0", "transformers==4.57.1",
# ]
# [[tool.uv.dependency-metadata]]
# name = "depth-anything-3"
# version = "0.1.1"
# requires-dist = [
#   "addict", "e3nn", "einops", "huggingface-hub", "imageio", "numpy", "omegaconf",
#   "opencv-python-headless", "pillow", "requests", "safetensors", "torch",
#   "torchvision", "trimesh",
# ]
# ///
"""Measures a concept picture: its camera, its depth, and the place and size of
every item an inventory lists, so a plan starts from numbers.

    uv run --script tools/measure_picture.py concept.png --out measure/ \
        --camera-height 1.7 --inventory inventory/planner-inventory.json
    uv run --script tools/measure_picture.py concept.png --out measure/ \
        --known 812,540,812,911,2.1
    uv run --script tools/measure_picture.py --selftest

Needs uv, which fetches the packages. The first run downloads two open models
(about 1.3 GB): Depth Anything 3 Base for depth, and SAM 2.1 for outlines. Both
are under the Apache 2.0 licence. They run on this machine, so the picture is
not uploaded. --selftest needs only numpy, scipy, Pillow and OpenCV.

The straight edges in the picture fix the camera's tilt, roll and heading, and
the lens when they converge enough. A view straight along a room or street does
not fix the lens: camera.json gives the error, and --lens sets a lens the author
decided. A picture with few straight edges falls back on the surfaces in the
depth map, and camera.json says which was used.

A picture holds no scale, so give one real length: --camera-height, or --known
with two pixels on one object and the metres between them. Use a length the
author decided or a standard one, such as a door height, and record it.

World axes: z is up and the floor is z = 0. The main horizontal direction
nearest the view runs along --facing (default +y), and the camera stands at
--camera-at (default 0,0).

Writes to --out:
  camera.json     the camera for project_landmarks.py and compare_scene.py,
                  with the lens error the edges allow
  depth.npz       depth in metres along the view line, smaller than the picture
  measured.json   one entry for each inventoried item in the picture: box,
                  outline file, centre, size and distance in world metres.
                  The distance comes from the floor contact for an item that
                  stands on the floor in full view, and from the depth map for
                  every other item, which is less exact
  masks/<n>.png   the outline of each item
  check.png       the picture with the horizon, the main directions and the
                  item outlines drawn on it. Look at it before using a number.

A size covers only what the picture shows: the far side of an item is hidden,
so its size along the view is a minimum. Values are estimates from one
picture. Use them as the starting numbers, then derive exact ones from
contacts and standard sizes.
"""
import argparse
import json
import math
import os
import sys
import tempfile
import types

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

SENSOR = 36.0
DEPTH_MODEL = 'depth-anything/DA3-BASE'
OUTLINE_MODEL = 'facebook/sam2.1-hiera-large'
# The longer side of the depth map and of the picture used to find edges.
DEPTH_SIDE = 1008
EDGE_SIDE = 1600
# How far the depth model's own lens may be trusted, as a share of the lens.
LENS_TRUST = 0.08
# Fewer edges than this cannot fix a direction.
FEWEST_EDGES = 12
# An item's pixels are sorted into steps of distance this large, as a share of
# it. A step with fewer than this share of its pixels ends the item.
DEPTH_STEP = 0.04
STEP_SHARE = 0.02
# The least width of the crop that an item's outline is read from.
SMALLEST_CROP = 160
# An item with fewer depth points than this is too small or too hidden.
FEWEST_POINTS = 20


def find_edges(grey):
    """The long straight edges of a picture, as x0, y0, x1, y1."""
    found = cv2.createLineSegmentDetector().detect(grey)[0]
    if found is None:
        return np.empty((0, 4))
    edges = found.reshape(-1, 4).astype(float)
    length = np.hypot(edges[:, 2] - edges[:, 0], edges[:, 3] - edges[:, 1])
    return edges[length > 0.02 * math.hypot(*grey.shape)]


def to_points(depth, focal):
    """Every depth pixel as a point: x right, y down, z into the picture."""
    height, width = depth.shape
    u, v = np.meshgrid(np.arange(width) + 0.5 - width / 2, np.arange(height) + 0.5 - height / 2)
    return np.stack([u / focal * depth, v / focal * depth, depth], axis=-1)


def to_normals(points, step=3):
    """The surface direction at each point, facing the camera."""
    across = points[step:-step, 2 * step:] - points[step:-step, :-2 * step]
    down = points[2 * step:, step:-step] - points[:-2 * step, step:-step]
    normal = np.cross(down, across)
    length = np.linalg.norm(normal, axis=-1, keepdims=True)
    out = np.full(points.shape, np.nan)
    out[step:-step, step:-step] = normal / np.maximum(length, 1e-12)
    return out


def axes_from_surfaces(normals):
    """Three square directions that most surfaces in the depth map share."""
    normals = normals[np.isfinite(normals).all(axis=-1)]
    normals = normals[::max(1, len(normals) // 8000)]
    best, best_count = np.eye(3), 0
    for yaw in range(-45, 46, 5):
        for pitch in range(-30, 31, 15):
            axes = Rotation.from_euler('YX', [yaw, pitch], degrees=True).as_matrix()
            for turn in range(25):
                along = normals @ axes
                nearest = np.abs(along).argmax(axis=1)
                close = np.abs(along).max(axis=1) > math.cos(math.radians(20 if turn < 10 else 10))
                pull = np.zeros((3, 3))
                for a in range(3):
                    mine = close & (nearest == a)
                    pull[:, a] = (normals[mine] * np.sign(along[mine, a])[:, None]).sum(axis=0)
                u, _, vt = np.linalg.svd(pull)
                turned = u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt
                if np.allclose(turned, axes, atol=1e-6):
                    break
                axes = turned
            if close.sum() > best_count:
                best, best_count = axes, close.sum()
    return best


def edge_errors(axes, focal, middle, direction):
    """The angle from each edge to the vanishing point of each axis."""
    errors = []
    for x, y, z in axes.T:
        toward = np.stack([focal * x - z * middle[:, 0], focal * y - z * middle[:, 1]], axis=1)
        toward /= np.maximum(np.linalg.norm(toward, axis=1, keepdims=True), 1e-12)
        cross = toward[:, 0] * direction[:, 1] - toward[:, 1] * direction[:, 0]
        errors.append(np.arcsin(np.clip(cross, -1, 1)))
    return np.stack(errors, axis=1)


def solve_camera(edges, size, axes, focal, trust=LENS_TRUST):
    """Turns the axes and the lens until the edges meet their vanishing points.

    "trust" is the share by which the given lens may be wrong.

    Returns the axes, the focal length, its error as a share, and how many
    edges follow each axis. The counts are zero when the edges decide nothing.
    """
    nothing = axes, focal, trust, [0, 0, 0]
    if len(edges) < FEWEST_EDGES:
        return nothing
    middle = (edges[:, :2] + edges[:, 2:]) / 2 - np.array(size) / 2
    direction = edges[:, 2:] - edges[:, :2]
    length = np.linalg.norm(direction, axis=1)
    direction = direction / length[:, None]
    weight = np.sqrt(length / length.mean())
    start = focal
    unit = math.radians(0.5)
    for limit in (8, 5, 3, 3, 3, 1.5):
        errors = edge_errors(axes, focal, middle, direction)
        axis = np.abs(errors).argmin(axis=1)
        used = np.flatnonzero(np.abs(errors).min(axis=1) < math.radians(limit))
        if len(used) < FEWEST_EDGES:
            return nothing
        rows = np.arange(len(used))

        def cost(step):
            turned = axes @ Rotation.from_rotvec(step[:3]).as_matrix()
            now = edge_errors(turned, focal * math.exp(step[3]), middle[used], direction[used])
            pull = (math.log(focal / start) + step[3]) / trust * 0.15 * math.sqrt(len(used))
            return np.append(now[rows, axis[used]] * weight[used] / unit, pull)

        found = least_squares(cost, np.zeros(4), loss='soft_l1')
        axes = axes @ Rotation.from_rotvec(found.x[:3]).as_matrix()
        focal = focal * math.exp(found.x[3])
    noise = max(0.2, 1.48 * np.median(np.abs(cost(np.zeros(4))[:-1])))
    # Edges on one object share their errors, so count a tenth as independent.
    known = found.jac[:-1].T @ found.jac[:-1] / (10 * noise ** 2)
    known[3, 3] += 1 / trust ** 2
    error = math.sqrt(np.linalg.pinv(known)[3, 3])
    return axes, focal, error, [int((axis[used] == a).sum()) for a in range(3)]


def upright(axes):
    """Orders the axes as right, down, forward, with forward nearest the view."""
    vertical = int(np.abs(axes[1]).argmax())
    down = axes[:, vertical] * np.sign(axes[1, vertical])
    level = [a for a in range(3) if a != vertical]
    ahead = max(level, key=lambda a: abs(axes[2, a]))
    forward = axes[:, ahead] * np.sign(axes[2, ahead])
    return np.stack([np.cross(down, forward), down, forward], axis=1)


def floor_below(points, normals, down):
    """How far the floor lies below the camera, in the depth map's own units."""
    flat = np.isfinite(normals).all(axis=-1)
    flat &= normals @ down < -math.cos(math.radians(12))
    below = (points @ down)[flat]
    below = below[below > 0]
    if len(below) < 200:
        raise SystemExit('no floor found in the picture: give --known instead of --camera-height, '
                         'or use a picture that shows the ground')
    width = np.percentile(below, 99) / 60
    count, edge = np.histogram(below, np.arange(0, below.max() + 2 * width, width))
    count = np.convolve(count, np.ones(3), 'same')
    lowest = max(i for i in range(len(count)) if count[i] >= 0.25 * count.max())
    while lowest > 0 and count[lowest - 1] > count[lowest]:
        lowest -= 1
    return float(np.median(below[np.abs(below - edge[lowest] - width / 2) < 1.5 * width]))


FLOOR = ('floor', 'ground')
FACING = {'+x': (1, 0), '-x': (-1, 0), '+y': (0, 1), '-y': (0, -1)}


class Camera:
    """A solved camera: turns depth pixels into world metres."""

    def __init__(self, size, focal, axes, scale, height, at=(0.0, 0.0), facing='+y'):
        self.size, self.focal, self.scale = size, focal, scale
        x, y = FACING[facing]
        world = np.array([[y, -x, 0], [0, 0, -1], [x, y, 0]], dtype=float)
        self.turn = axes @ world
        self.pos = np.array([at[0], at[1], height], dtype=float)

    def world(self, points):
        return points * self.scale @ self.turn + self.pos

    def pixels(self, places):
        seen = (np.asarray(places, dtype=float) - self.pos) @ self.turn.T
        return seen[..., :2] / seen[..., 2:] * self.focal + np.array(self.size) / 2

    def on_floor(self, pixel):
        """The floor point behind a picture pixel, or None above the horizon."""
        across, down = (np.array(pixel) - np.array(self.size) / 2) / self.focal
        ray = np.array([across, down, 1.0]) @ self.turn
        return self.pos - ray * self.pos[2] / ray[2] if ray[2] < -1e-3 else None

    def describe(self):
        ahead, down = self.turn[2], self.turn[1]
        level = np.cross(ahead, [0, 0, 1])
        level /= np.linalg.norm(level)
        roll = math.degrees(math.atan2(down @ level, down @ np.cross(ahead, level)))
        return {'pos': rounded(self.pos), 'target': rounded(self.pos + 10 * ahead),
                'lens': round(self.focal / self.size[0] * SENSOR, 2), 'roll': round(-roll, 3)}


def rounded(values, digits=3):
    return [round(float(v), digits) for v in values]


def at_pixel(points, size, pixel):
    """The depth map's point behind one picture pixel, from its neighbours."""
    height, width = points.shape[:2]
    x = int(np.clip(pixel[0] / size[0] * width, 2, width - 3))
    y = int(np.clip(pixel[1] / size[1] * height, 2, height - 3))
    return np.median(points[y - 2:y + 3, x - 2:x + 3].reshape(-1, 3), axis=0)


def solve(picture, depth, focal, args):
    """The camera and the depth map's points, from a picture and its raw depth."""
    size = (picture.shape[1], picture.shape[0])
    if args.lens:
        focal = args.lens / SENSOR * size[0]
    shrink = min(1.0, EDGE_SIDE / max(size))
    small = cv2.resize(picture, None, fx=shrink, fy=shrink, interpolation=cv2.INTER_AREA)
    grey = cv2.cvtColor(small, cv2.COLOR_RGB2GRAY)
    per_pixel = depth.shape[1] / size[0]
    points = to_points(depth, focal * per_pixel)
    axes = axes_from_surfaces(to_normals(points))
    axes, solved, error, counts = solve_camera(
        find_edges(grey), (grey.shape[1], grey.shape[0]), axes, focal * shrink,
        1e-4 if args.lens else LENS_TRUST)
    axes, focal = upright(axes), solved / shrink
    points = to_points(depth, focal * per_pixel)
    if args.known:
        x0, y0, x1, y1, metres = args.known
        length = np.linalg.norm(at_pixel(points, size, (x0, y0)) - at_pixel(points, size, (x1, y1)))
        scale = metres / length
        height = floor_below(points, to_normals(points), axes[:, 1]) * scale
        source = f'{metres} m between pixels {x0:g},{y0:g} and {x1:g},{y1:g}'
    else:
        height = args.camera_height
        scale = height / floor_below(points, to_normals(points), axes[:, 1])
        source = f'camera height {height} m'
    camera = Camera(size, focal, axes, scale, height, args.camera_at, args.facing)
    facts = {'scale_from': source, 'lens_error': round(error * focal / size[0] * SENSOR, 2),
             'tilt_from': 'edges' if sum(counts) else 'surfaces',
             'edges_per_direction': counts}
    return camera, points, facts


def measure_item(world, distance, mask, camera, stands):
    """The visible extent of one outlined item in world metres, or None.

    When the whole item shows and stands on the floor, its lowest points must
    lie at z = 0. That fixes its distance better than the depth map does, so
    the item is moved along the view lines until they do.
    """
    height, width = distance.shape
    inside = cv2.resize(mask.astype(np.uint8), (width, height), interpolation=cv2.INTER_AREA)
    inner = cv2.erode(inside, np.ones((3, 3), np.uint8))
    inside = (inner if inner.sum() >= FEWEST_POINTS else inside) > 0
    if inside.sum() < FEWEST_POINTS:
        return None
    far = distance[inside]
    middle = np.median(far)
    places = world[inside][one_thing(far, middle)]
    moved = 1.0
    if stands and not mask[-1].any():
        foot = camera.on_floor(lowest(mask))
        if foot is not None:
            near = world[inside]
            near = near[near[:, 2] <= np.percentile(near[:, 2], 5)]
            reach = np.linalg.norm((near - camera.pos)[:, :2], axis=1)
            moved = float(np.linalg.norm((foot - camera.pos)[:2]) / np.median(reach))
            places = camera.pos + moved * (places - camera.pos)
    low, high = np.percentile(places, [2, 98], axis=0)
    return {'centre': rounded((low + high) / 2), 'size': rounded(high - low),
            'distance': round(float(middle) * moved, 3),
            'distance_from': 'depth map' if moved == 1.0 else 'floor contact'}


def one_thing(far, middle):
    """Which distances belong to the item: those joined to its middle by steps
    that each hold a fair share of its pixels. Stray pixels do not."""
    step = np.round(np.log(far / middle) / DEPTH_STEP).astype(int)
    held = {int(s) for s, count in zip(*np.unique(step, return_counts=True))
            if count >= STEP_SHARE * len(far)}
    low = high = 0
    while low - 1 in held:
        low -= 1
    while high + 1 in held:
        high += 1
    return (step >= low) & (step <= high)


def lowest(mask):
    """The middle of the lowest edge of an outline, in picture pixels."""
    rows, columns = np.nonzero(mask)
    bottom = np.percentile(rows, 99.5)
    return float(np.median(columns[rows >= bottom])), float(bottom) + 1


def read_depth(path):
    """The depth model's map and lens for one picture, as depth and pixels."""
    import torch
    # The package's exporters and pose tools need heavy extras that this tool
    # does not use, so empty modules stand in for them.
    for module, name in (('export', 'export'), ('pose_align', 'align_poses_umeyama')):
        blank = types.ModuleType(f'depth_anything_3.utils.{module}')
        setattr(blank, name, None)
        sys.modules[blank.__name__] = blank
    from depth_anything_3.api import DepthAnything3
    model = DepthAnything3.from_pretrained(DEPTH_MODEL).to(device(torch)).eval()
    read = model.inference([path], process_res=DEPTH_SIDE)
    depth, inner = read.depth[0], read.intrinsics[0]
    with Image.open(path) as picture:
        width, height = picture.size
    focal = (inner[0, 0] / depth.shape[1] * width + inner[1, 1] / depth.shape[0] * height) / 2
    return depth.astype(float), float(focal)


def device(torch):
    if torch.cuda.is_available():
        return 'cuda'
    return 'mps' if torch.backends.mps.is_available() else 'cpu'


def read_outlines(picture, boxes):
    """The outline of the main thing in each box.

    Each item is read from its own crop, so a small one fills enough pixels.
    The model offers several outlines: the item, a part of it, or a group. The
    one that fills the box best is the item.
    """
    import torch
    from transformers import Sam2Model, Sam2Processor
    where = device(torch)
    processor = Sam2Processor.from_pretrained(OUTLINE_MODEL)
    model = Sam2Model.from_pretrained(OUTLINE_MODEL).to(where).eval()
    for box in boxes:
        left, top, right, bottom = around(box, picture.shape)
        inner = [box[0] - left, box[1] - top, box[2] - left, box[3] - top]
        asked = processor(images=Image.fromarray(picture[top:bottom, left:right]),
                          input_boxes=[[[float(v) for v in inner]]], return_tensors='pt').to(where)
        with torch.no_grad():
            got = model(**asked, multimask_output=True)
        offered = processor.post_process_masks(got.pred_masks.cpu(), asked['original_sizes'].cpu())
        outline = np.zeros(picture.shape[:2], dtype=bool)
        outline[top:bottom, left:right] = best_fit(offered[0][0].numpy().astype(bool), inner)
        yield outline


def around(box, shape):
    """A square window twice the size of a box, kept inside the picture."""
    side = max(2 * (box[2] - box[0]), 2 * (box[3] - box[1]), SMALLEST_CROP)
    window = []
    for low, high, most in ((box[0], box[2], shape[1]), (box[1], box[3], shape[0])):
        start = int(max(0, min(most - side, (low + high - side) / 2)))
        window.append((start, int(min(most, start + side))))
    return window[0][0], window[1][0], window[0][1], window[1][1]


def best_fit(outlines, box):
    """The outline whose own box agrees best with the box it was asked for."""
    def fit(outline):
        rows, columns = np.nonzero(outline)
        if len(rows) < 5:
            return 0.0
        left, right = np.percentile(columns, [1, 99]) + [0, 1]
        top, bottom = np.percentile(rows, [1, 99]) + [0, 1]
        shared = (max(0, min(right, box[2]) - max(left, box[0]))
                  * max(0, min(bottom, box[3]) - max(top, box[1])))
        both = (right - left) * (bottom - top) + (box[2] - box[0]) * (box[3] - box[1])
        return shared / (both - shared)
    return max(outlines, key=fit)


def read_items(path, picture_name):
    """The inventory's entries with a box in this picture."""
    if not path:
        return []
    with open(path, encoding='utf-8') as handle:
        cells = json.load(handle)['cells']
    return [{'cell': cell['cell'], 'name': item['name'], 'box': item['box'],
             'stands': item.get('support') in FLOOR and item.get('visibility', 'full') == 'full'}
            for cell in cells if cell['picture'] == picture_name
            for item in cell.get('objects', []) if item.get('box')]


def draw_check(picture, camera, points, masks, path):
    """Draws what was solved on the picture, so a wrong camera can be seen."""
    shown = picture.copy()
    rng = np.random.default_rng(7)
    for mask in masks:
        rim = mask & ~cv2.erode(mask.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
        shown[rim] = rng.integers(90, 255, 3)
    image = Image.fromarray(shown)
    draw = ImageDraw.Draw(image)
    width, height = camera.size
    stroke = max(2, width // 600)
    ahead, right = camera.turn[2].copy(), camera.turn[0].copy()
    ahead[2] = 0
    ends = []
    for side in (-1, 1):
        ends.append(tuple(camera.pixels(camera.pos + 1000 * (ahead + side * 0.5 * right * [1, 1, 0]))))
    draw.line(ends, fill=(255, 220, 0), width=stroke)
    floor = camera.on_floor((width / 2, height * 0.85))
    if floor is None:
        floor = camera.pos + 4 * ahead / np.linalg.norm(ahead) * [1, 1, 0] - [0, 0, camera.pos[2]]
    for step, colour in (((1, 0, 0), (255, 60, 60)), ((0, 1, 0), (60, 220, 60)), ((0, 0, 1), (80, 140, 255))):
        line = [tuple(camera.pixels(floor)), tuple(camera.pixels(floor + np.array(step)))]
        draw.line(line, fill=colour, width=stroke * 2)
    image.save(path)


def measure(args):
    picture = np.asarray(Image.open(args.picture).convert('RGB'))
    name = os.path.basename(args.picture)
    items = read_items(args.inventory, name)
    if args.inventory and not items:
        raise SystemExit(f'{args.inventory} lists no item with a box in {name}')
    raw, focal = read_depth(args.picture)
    camera, points, facts = solve(picture, raw, focal, args)
    distance = raw * camera.scale
    world = camera.world(points)
    os.makedirs(os.path.join(args.out, 'masks'), exist_ok=True)
    np.savez_compressed(os.path.join(args.out, 'depth.npz'), depth=distance.astype(np.float32))
    write(args.out, 'camera.json', {
        'picture': name, 'width': camera.size[0], 'height': camera.size[1],
        'sensor_width': SENSOR, 'camera': camera.describe(), **facts, 'landmarks': []})
    masks = []
    for n, (item, mask) in enumerate(zip(items, read_outlines(picture, [i['box'] for i in items]) if items else [])):
        item['mask'] = f'masks/{n}.png'
        Image.fromarray(mask).save(os.path.join(args.out, item['mask']))
        item.update(measure_item(world, distance, mask, camera, item.pop('stands'))
                    or {'centre': None, 'size': None, 'distance': None})
        masks.append(mask)
    write(args.out, 'measured.json', {'picture': name, 'camera': 'camera.json', 'depth': 'depth.npz',
                                      'scale_from': facts['scale_from'], 'items': items})
    draw_check(picture, camera, points, masks, os.path.join(args.out, 'check.png'))
    seen = camera.describe()
    missed = [i['name'] for i in items if i['centre'] is None]
    print(f"camera: pos {seen['pos']}, lens {seen['lens']} mm (within {facts['lens_error']} mm), "
          f"roll {seen['roll']} degrees, tilt from {facts['tilt_from']}")
    print(f'scale: {facts["scale_from"]}')
    print(f'items: {len(items) - len(missed)} of {len(items)} measured')
    if missed:
        print('too small or hidden to measure: ' + ', '.join(missed))
    print(f'look at {os.path.join(args.out, "check.png")}: the yellow line is the horizon, and the '
          'red, green and blue lines are one metre along x, y and z from the floor')


def write(folder, name, data):
    with open(os.path.join(folder, name), 'w', encoding='utf-8') as handle:
        json.dump(data, handle, indent=1)
        handle.write('\n')


def painted_room(size, pos, target, lens, roll, block):
    """A picture and the true depth of a striped room with one block on its floor."""
    import project_landmarks
    right, up, ahead = (np.array(v) for v in project_landmarks.view(
        {'pos': pos, 'target': target, 'roll': roll}))
    width, height = size
    unit = SENSOR / lens / width
    x, y = np.meshgrid((np.arange(width) + 0.5 - width / 2) * unit,
                       (np.arange(height) + 0.5 - height / 2) * unit)
    ray = ahead + x[..., None] * right - y[..., None] * up
    pos = np.array(pos, dtype=float)

    def through(low, high):
        near, far = (low - pos) / ray, (high - pos) / ray
        return np.minimum(near, far).max(axis=-1), np.maximum(near, far).min(axis=-1)

    with np.errstate(divide='ignore', invalid='ignore'):
        depth = through(np.array([-4.0, -8.0, 0.0]), np.array([4.0, 9.0, 3.5]))[1]
        enter, leave = through(*(np.array(corner, dtype=float) for corner in block))
    hit = (enter > 0) & (enter < leave)
    depth = np.where(hit, enter, depth)
    place = pos + ray * depth[..., None]
    stripes = (np.floor(place / 0.5 + 1e-6).astype(int).sum(axis=-1) % 2).astype(float)
    shade = np.where(hit, 30 + 40 * stripes, 120 + 100 * stripes)
    return np.repeat(shade[..., None], 3, axis=2).astype(np.uint8), depth, hit


def selftest():
    block = ([0.6, 2.0, 0.0], [1.4, 2.6, 0.9])
    size, pos = (1600, 900), [0.5, -5.0, 1.7]

    def solved(target, lens, roll, *extra, guess=1.0, blank=False, scale=0.21, block=block):
        picture, depth, hit = painted_room(size, pos, target, lens, roll, block)
        if blank:
            picture = np.full_like(picture, 128)
        args = arguments(['a.png', '--out', 'x', '--camera-at', f'{pos[0]},{pos[1]}', *extra])
        small = cv2.resize(depth, (DEPTH_SIDE, DEPTH_SIDE * size[1] // size[0]), interpolation=cv2.INTER_NEAREST)
        camera, points, facts = solve(picture, small * scale, lens / SENSOR * size[0] * guess, args)
        return camera, points, facts, hit, small

    def tilt(target, lens, roll, camera):
        found = camera.describe()
        want, got = (np.array(t, dtype=float) - p for t, p in ((target, pos), (found['target'], found['pos'])))
        angle = math.degrees(math.acos(min(1, want @ got / np.linalg.norm(want) / np.linalg.norm(got))))
        return angle, abs(found['roll'] - roll), found['lens'] / lens

    # A view into a corner fixes the tilt, the roll and the lens.
    corner = [3.0, 4.0, 1.2]
    camera, points, facts, hit, small = solved(corner, 24, 1.5, '--camera-height', '1.7', guess=1.06)
    angle, roll, lens = tilt(corner, 24, 1.5, camera)
    assert angle < 0.3 and roll < 0.2 and abs(lens - 1) < 0.015, (angle, roll, lens)
    assert facts['tilt_from'] == 'edges' and facts['lens_error'] < 1, facts
    assert abs(camera.scale * 0.21 - 1) < 0.02, f'the scale is off: {camera.scale * 0.21}'

    # The block stands on the floor, so its place follows from its outline even
    # when the depth map puts it too far away.
    truth = np.array([1.0, 2.0, 0.45])
    for error in (1.0, 1.2):
        inside = cv2.resize(hit.astype(np.uint8), small.shape[::-1], interpolation=cv2.INTER_NEAREST) > 0
        wrong = np.where(inside, error, 1.0)
        world = camera.world(points * wrong[..., None])
        item = measure_item(world, small * wrong, hit, camera, stands=True)
        assert item['distance_from'] == 'floor contact', item
        off = np.abs(np.array(item['centre']) - truth)
        assert off[0] < 0.1 and off[2] < 0.08 and off[1] < 0.35, (error, item)
        assert abs(item['size'][2] - 0.9) < 0.08, (error, item)
    # A few stray pixels on the far wall do not stretch the item.
    stray = hit.copy()
    stray[:300, 700:720] = True
    assert measure_item(camera.world(points), small, stray, camera, stands=False)['size'][1] < 1
    loose = measure_item(world, small * wrong, hit, camera, stands=False)
    assert loose['distance_from'] == 'depth map' and loose['distance'] > item['distance'] * 1.1, loose
    cut = hit.copy()
    cut[600:, 900:1000] = True
    assert measure_item(world, small, cut, camera, stands=True)['distance_from'] == 'depth map', (
        'an item cut by the bottom edge has no floor contact in the picture')
    assert measure_item(world, small, np.zeros_like(hit), camera, True) is None

    # The floor contact of a deep item is its near edge, not its whole length.
    deep = ([0.6, 2.0, 0.0], [1.4, 4.5, 0.25])
    camera, points, _, hit, small = solved(corner, 24, 0, '--camera-height', '1.7', block=deep)
    item = measure_item(camera.world(points), small, hit, camera, stands=True)
    assert abs(item['centre'][1] - 3.25) < 0.25 and 1.9 < item['size'][1] < 2.6, item
    assert camera.on_floor((800, 10)) is None, 'a point above the horizon met the floor'

    # Distances that run on belong to the item, both ways from its middle.
    far = np.concatenate([np.linspace(5, 9, 900), [2.0, 2.1, 14.0]])
    assert one_thing(far, np.median(far)).tolist() == [True] * 900 + [False] * 3

    # The floor is the lowest large surface, not a table or a few stray points.
    rng = np.random.default_rng(3)
    below = np.concatenate([rng.normal(1.7, 0.05, 4000), rng.normal(1.0, 0.05, 6000),
                            rng.uniform(2.4, 2.6, 60)])
    flat = np.stack([0 * below, below, 0 * below], axis=1)
    found = floor_below(flat, np.tile([0.0, -1.0, 0.0], (len(flat), 1)), np.array([0.0, 1.0, 0.0]))
    assert abs(found - 1.7) < 0.02, f'the floor is at {found}'

    # A view straight along the room leaves the lens open, and says so.
    ahead = [0.5, 8.0, 1.7]
    camera, _, facts, _, _ = solved(ahead, 24, 0, '--camera-height', '1.7', guess=1.05)
    angle, _, lens = tilt(ahead, 24, 0, camera)
    assert angle < 0.3 and facts['lens_error'] > 1, (angle, facts)
    camera, _, facts, _, _ = solved(ahead, 24, 0, '--camera-height', '1.7', '--lens', '24', guess=1.05)
    assert abs(camera.describe()['lens'] - 24) < 0.05 and facts['lens_error'] < 0.05, camera.describe()

    # Without edges the surfaces give the tilt.
    camera, _, facts, _, _ = solved(corner, 24, 0, '--camera-height', '1.7', blank=True)
    assert facts['tilt_from'] == 'surfaces' and tilt(corner, 24, 0, camera)[0] < 2, facts

    # A known length sets the scale and gives the camera height.
    foot, head = camera.pixels([[4, 3, 0.5], [4, 3, 2.5]])
    known = ','.join(f'{v:.0f}' for v in (*foot, *head)) + ',2'
    camera, _, facts, _, _ = solved(corner, 24, 0, '--known', known)
    assert abs(camera.pos[2] - 1.7) < 0.08, camera.pos
    assert '2.0 m between pixels' in facts['scale_from'], facts

    # The view direction turns with --facing.
    for facing, way in FACING.items():
        turned = Camera(size, 1000.0, np.eye(3), 1.0, 1.7, (0, 0), facing)
        assert np.allclose(turned.turn[2][:2], way) and np.allclose(turned.turn[1], [0, 0, -1])
        assert np.linalg.det(turned.turn) > 0, f'{facing} mirrors the scene'
        assert np.allclose(turned.pixels(turned.world(np.array([1.0, 0.5, 4.0]))),
                           np.array(size) / 2 + [250, 125])

    # The item is the outline that fills its box, not its part or its group.
    outlines = np.zeros((3, 100, 100), dtype=bool)
    outlines[0, 40:50, 40:50] = outlines[1, 20:60, 30:70] = outlines[2, 5:95, 5:95] = True
    assert best_fit(outlines, [30, 20, 70, 60]) is not None
    assert best_fit(outlines, [30, 20, 70, 60]).sum() == 1600
    for box in ([0, 0, 10, 20], [500, 300, 900, 700], [1590, 880, 1600, 900]):
        left, top, right, bottom = around(box, (900, 1600))
        assert 0 <= left <= box[0] and box[2] <= right <= 1600, (box, left, right)
        assert 0 <= top <= box[1] and box[3] <= bottom <= 900, (box, top, bottom)
        assert right - left >= SMALLEST_CROP and bottom - top >= SMALLEST_CROP

    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, 'inventory.json')
        things = [{'name': 'crate', 'support': 'floor', 'box': [1, 2, 3, 4]},
                  {'name': 'trunk', 'support': 'floor', 'box': [1, 2, 3, 4], 'visibility': 'partly hidden'},
                  {'name': 'lamp', 'support': 'beam', 'box': [1, 2, 3, 4]}, {'name': 'jug'}]
        with open(path, 'w', encoding='utf-8') as handle:
            json.dump({'cells': [{'picture': 'a.png', 'cell': 'r1c1', 'objects': things},
                                 {'picture': 'b.png', 'cell': 'r1c1', 'objects': things}]}, handle)
        read = read_items(path, 'a.png')
        assert [(i['name'], i['stands']) for i in read] == [
            ('crate', True), ('trunk', False), ('lamp', False)], read
    print('SELFTEST measure_picture ok')


def numbers(count):
    def read(text):
        values = tuple(float(v) for v in text.split(','))
        if len(values) != count:
            raise argparse.ArgumentTypeError(f'needs {count} numbers with commas between them')
        return values
    return read


def arguments(argv=None):
    ap = argparse.ArgumentParser(prog='measure_picture.py')
    ap.add_argument('picture', nargs='?', help='the concept picture')
    ap.add_argument('--out', help='output folder')
    ap.add_argument('--inventory', help='inventory JSON whose items have boxes')
    scale = ap.add_mutually_exclusive_group()
    scale.add_argument('--camera-height', type=float, help='metres from the floor to the camera')
    scale.add_argument('--known', type=numbers(5), help='x0,y0,x1,y1,metres between two pixels')
    ap.add_argument('--lens', type=float, help='millimetres on a 36 mm wide sensor, when it is known')
    ap.add_argument('--camera-at', type=numbers(2), default=(0.0, 0.0), help='x,y of the camera')
    ap.add_argument('--facing', choices=FACING, default='+y', help='the axis the view runs along')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args(argv)
    if not args.selftest:
        if not args.picture or not args.out:
            ap.error('give a picture and --out, or --selftest')
        if not args.camera_height and not args.known:
            ap.error('give --camera-height or --known: a picture alone holds no scale')
    return args


def main():
    args = arguments()
    if args.selftest:
        selftest()
    else:
        measure(args)


if __name__ == '__main__':
    main()
