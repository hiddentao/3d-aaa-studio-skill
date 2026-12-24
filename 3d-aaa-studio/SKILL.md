---
name: 3d-aaa-studio
description: Make AAA-quality 3D models and whole scenes from concept pictures, and choose the rendering techniques that give a scene its AAA look. An image model makes the concept art, Tripo3D the base mesh, Blender the finish, and the engine draws it. For a scene it fixes the order (mood art, scene plan with a technique plan, a mock-up signed for placement and light, materials, models, bake, parity, final targets) and lists the techniques to plan for: bounce light, soft and contact shadows, sky, haze and volumetric light, reflections, full map sets, wetness, ground joins, plants, water, cloth, particles, levels of detail, lens, exposure and grade. Use to design, light, build or review a 3D scene, room, landscape or environment; when a scene looks flat, fake or not AAA; for a 3D model, prop, character or building from text, concept art or a photo; for fixing, baking, LODs or export; or for Tripo3D, tripo-cli, tripo-mcp, Tripo Bridge or Blender MCP.
license: MIT
metadata:
  repository: https://github.com/hiddentao/3d-aaa-studio-skill
---

# Tripo3D models, finished in Blender

**The rendering techniques are not optional.** Apply all of them wherever the
scene has their subject and the platform can run them; what the engine lacks is
built, or a named substitute stands in until then. Only a measured frame rate
switches one off, at run time.

Tripo3D turns a picture or a prompt into a textured mesh in about a minute.
Each run costs credits, its controls are coarse, and a new model version gives
a different mesh for the same request. Blender is free and exact, and a script
gives the same result every time. So this skill spends its care on the
pictures before the run, takes the base mesh from Tripo3D once, keeps it, and
makes every refinement in Blender. Pay for a new run only when the shape is
wrong. Size, facing, lumps, tint and triangle count are all Blender fixes.

**The method does not depend on these tools.** Another image model, mesh
generator or modelling tool can take the same step with the same inputs, checks
and record. Read its documentation, and the target engine's, for the settings.
[null3D](https://null3d.dev) is the recommended engine. The author's own choice
of engine wins.

**A model, or a whole scene, is not finished because it passed a review in
Blender.** A scene is finished when a target-engine frame matches its concept
on matched framing, measured, and its final targets are signed. One agent
builds each stage; an adversarial reviewer that did not build it judges it.

**A scene is made in seven stages.** Passes overlap where studios overlap;
only three costly steps wait for the author's signature: a paid run, a
production bake and a final target.

0. **Mood art, cameras, scene plan.** Mood and colour-key pictures, never
   geometry, each fitted to a judged camera; then the signed scene plan.
1. **The mock-up review.** For any scene with a shell, or with items whose sizes
   or places the author has not confirmed at true size, a true-size mock-up
   from the one placement registry with two sign-offs. First the clay
   placement pass: every item as a low-fidelity mesh built in Blender from
   the finished model's envelope, origin and mount, at its real size, place
   and facing, at one flat mid-grey under neutral shading; never a flat card
   or a mesh whose bounds or origin differ from the finished piece; a
   human-height figure; the reserved zones; and orthographic elevations, a
   plan and the judged views. The placed-mesh audit runs first and fails on
   any undeclared interpenetration, any exposed coincident surface and any
   item whose declared support its geometry contradicts or that nothing holds.
   An independent reviewer then fails the mock-up against the concept pictures
   for structure, item presence and relative placement. The author signs the
   placement sheet: item list, sizes, clearances, supports and touching pairs.
   The lit review then lights the stand-ins at their class's planned albedo and
   roughness as flat values, with the planned fixtures in lumens and Kelvin,
   shadows, a preview bake, the reflection probes and one fixed exposure. The
   light pass runs on it. The author reviews the light alone and signs the
   light sheet: the light plan and each camera's lens and heading. No paid
   run or bake comes before the placement signature.
2. **Materials.** The route by surface class; albedo from a calibrated
   reference in its class band; a calibration board under neutral test light;
   full mip chains with linear filtering and anisotropy on slanted surfaces.
3. **Models and dressing.** Each model judged in the scene's light at play
   distance; every item placed by the signed table, checked and inventoried,
   with no exposed coincident faces; the scene rebuilt by one command, with
   every rebuild diffed.
4. **Freeze and production bake.** Freeze the shell, the light-mapped props
   and light geometry, then bake. Every bake or capture scene reads its
   placements from the one registry, and the bake records the hashes of its
   sources and refuses to draw a missing or mismatched bake. Every triangle
   keeps its own light-UV space: audit after packing and stop the bake on an
   overlap or collapse
   ([pipeline](references/pipeline.md#light-map-layout)). Bind every texture
   to the material UV set, and check the bake scene's shadow flags and light
   ranges, before tracing light
   ([pipeline](references/pipeline.md#bake-correctness)).
5. **Parity.** Measure the render against the concept on matched framing. Fix
   the scene, never the picture; see [diagnosis](references/diagnosis.md).
6. **Final targets and verification.** Paint each target from the parity
   render, have the author sign it, and store the frames and numbers.

[craft](references/craft.md) holds the studio practice under each stage, and
[pipeline](references/pipeline.md#the-order-of-work) gives each stage's
output, gate and numbers, and one table of thresholds with the source of each.

**Every scene gets a technique plan.** A forgotten technique shows only after
the art that needed it is paid for. Before the mock-up:

1. Name the scene's kinds and other subjects, then give every id in
   [techniques](references/techniques.md#the-technique-plan) a status. Draw a
   substitute only until the technique is built, or where no route exists.
2. Read each setting in the engine's current documentation, never from
   memory, and prepare the art for it at the stage that the row names.
3. At parity, prove each row that draws with an on and an off capture or its
   check; then a separate reviewer answers the
   [frame checklist](references/techniques.md#the-frame-checklist).

**Exact scene plan (hard, unviolable rule):** exact rows, no skipping, no
approximations, no size limit, no change log in it. Read, measure and compare
the pictures with the tools those references run. **Every review gate:**
multiple rounds until zero open findings, independent sub-agent team, see
[pipeline](references/pipeline.md#adversarial-review-across-rounds-and-sub-agents).
**Realism is light first.** No constant, unoccluded ambient term lights the
scene; a fill or bounce light needs a believable source and direction, and no
specular when it is faint. Lights use one tested conversion from lumens and
Kelvin, shared by live and baked lights, and the light-map strength stays at its
physical value. Each area the light plan marks lit has a source close enough for
the planned gradient; dark areas get none. Bake the static shadows of small
fixed objects at about 0.75 cm a texel on lit patches; sky, outside and interior
share units and exposure; each visible fixture glows from its real output. Split
a number into its sources before changing a light, and read light ratios on a
linear capture. Every light map, material, reflection and effect is set to the
photoreal standard, never to convenience.
[pipeline](references/pipeline.md#the-light-rules) has the rules and sources.

**Realism is also use.** Light makes a surface believable; use makes a place
believable. A workshop, a ship's deck or a market street shows gear left in
clusters, wear where hands, feet and wheels pass, dust, salt, soot and repairs;
a showroom or a new product stays clean. The amount is a design value recorded
with the design, never a default: say it in the brief, carry the items into the
mock-up, paint wear into the maps or build it as geometry, never as live decals
over baked light, keep each map's mean in its band, and compare it at parity.
The right light with no use reads new; the right wear under flat light still
reads plastic. A place clean in the concept gains no clutter, a used one loses
none, and clutter stays out of the reserved zones.
[concept](references/concept.md#show-the-place-in-use) and
[pipeline](references/pipeline.md#realism-is-also-use) carry the rules.

**Make one dressed picture, then rotate it.** When a scene needs several
concept views, dress one fully and derive the others with a multi-angle model
such as `fal-ai/qwen-image-edit-2511-multiple-angles`, not from the brief.
Correct the source first, because its mistakes repeat, and use the rotations
as concept art ([method](references/concept.md#one-dressed-picture-many-views)).

**Choose each material's route by its surface class.** Natural, irregular
surfaces (stone, rock, ground, bark, rough timber, concrete, plaster) start from
a calibrated scan. Patterned man-made layouts (tiles, brick bonds, boards,
trims) are procedural, often with scanned material inside. Hard-surface props
use a shared base-material library. Wear, dirt and damp are procedural masks
over scanned imperfection layers; a project may record its own order. Albedo
comes from a calibrated reference and sits in its band; a colour picked from
concept art or a repaint holds that picture's light. Set texel density from the
screen's pixels per metre at the closest camera. Free scans: Megascans on Fab,
Poly Haven and ambientCG. Record each licence and route, never enter
credentials, and ask the owner when in doubt.
[pipeline](references/pipeline.md#stage-2-materials) has the bands and checks.

**Measure by one contract.** Every frame number has one definition; a golden
set with expected values ships in `tools/golden/`, and any implementation
must reproduce it within 1%. `tools/measure_frame.py` refuses mismatched
framing or size and captures older than the build, recording its version,
mode and build hashes. Every gate has a failing negative control and a
threshold fixed before measuring.
[pipeline](references/pipeline.md#measure-by-one-contract) has the contract.

**Every judged view carries an itemised inventory; comparison is a loop.** List
each item with its asset id or missing and its apparent size; a library model
or out-of-frame item is missing. Fix the largest gap in order (framing, light,
content, materials, post), then redraw until nothing moves.

**[Five changes do not help](references/pipeline.md#what-does-not-help):** more
polygons or larger textures everywhere; repainting targets before parity;
tuning sliders for a mean; chasing object count; small blind tests.

**Place by the signed table, then check it.** Record each item's position,
yaw, pitch, scale, support, contact and gaps, and check them from every judged
camera; an item turned, scaled or offset wrongly counts as missing. Test each
placed mesh's real world box, never only its anchor, against walls, ground
and reserved zones. A reviewer who placed nothing re-derives every transform.
[pipeline](references/pipeline.md#reserve-the-zones-something-else-owns).

**Ship compressed, counted parts inside a budget for each device class:**
desktop, console, phone, browser. Repack the light-map atlas, store light maps
as compressed HDR textures, and leave no silent gap over a second in a loading
screen. After each rebuild, delete what it replaced, in the same change. For a
browser, keep a small metadata file with binary payloads beside it, never base64
inside JSON. [pipeline](references/pipeline.md#delivery) has the formats and
budgets.

Commands checked with `tripo-cli` 0.11.4 and Blender 5.3.0. For newer flags,
trust `tripo docs`.

## Reference files

One model from setup to a finished GLB; open references only as needed.

| Reference | Open it when you are | Lines |
| --- | --- | --- |
| [setup](references/setup.md) | installing or signing in, adding the MCP server, working on Linux, or tempted by another Tripo route | 167 |
| [concept](references/concept.md) | writing the spec, choosing a quality tier, or making and accepting concept art | 238 |
| [scenes](references/scenes.md) | making the items of a scene, such as a street, a workshop or a canyon camp, from one scene concept | 368 |
| [pictures](references/pictures.md) | making the reference views, preparing and measuring them, and having them reviewed | 384 |
| [generation](references/generation.md) | choosing a model or parameters, AAA settings, using several pictures, chaining Tripo's own steps, or counting credits | 236 |
| [blender](references/blender.md) | fixing a model, checking it against the views, baking a game mesh, handing it to an engine, or working in a live Blender | 468 |
| [scene-plan](references/scene-plan.md) | decomposing concept pictures into a reviewed 3D scene plan: structural members and joints, items, supports, density, light and shadow evidence, the plan template and the adversarial review loop | 736 |
| [pipeline](references/pipeline.md) | building a scene in its seven stages: mood art and the scene plan, the mock-up review, materials, dressing, the bake, parity and final targets; spending triangles and textures by role; setting the first-frame budget; measuring frames by the metric contract; or looking up a gate and its source | 3104 |
| [craft](references/craft.md) | needing the studio practice under a scene stage: reviews, blockout scale, kits and trims, layers and decals, texel density, levels of detail, materials, dressing, light, probes and reflections, composition and grade, photoreal checks, delivery, and the cheap tests before trusting a plan | 608 |
| [techniques](references/techniques.md) | planning a scene or making one look better: the rendering techniques for light, shadow, sky and haze, reflections, surfaces, ground, plants, water, cloth, particles, distance, characters, lens and final image, with the subject that calls for each, the art it needs and how it fails; the technique plan, the run-time switch-off order, the on/off proof and the frame checklist | 684 |
| [diagnosis](references/diagnosis.md) | looking at a frame that seems wrong, accepting a picture, or proving a rendering fix: common faults of light, buildings, ground, plants, water, cloth and lens with their causes, and the habits that keep a fix from moving the fault | 226 |
| [errors](references/errors.md) | reading a failed command's exit code, or a script error | 51 |

The seven scripts this file runs are in `tools/` beside it. Below,
`<skill-dir>` means the folder that holds this `SKILL.md`.

## 1. What a human must do first

An agent cannot do these. Ask for them before you run anything.

1. **A paid Tripo3D API account,** at <https://developers.tripo3d.ai>
   (international) or <https://developers.tripo3d.com> (China mainland). API
   credits are separate from Tripo Studio credits. Paid matters for rights:
   Tripo's terms give paid users the rights to their outputs, publishing and
   sale included (section 5.2.2), and keep free users' outputs for Tripo
   (section 5.2.1).
2. **The API key in the system's secret store.** On macOS the human runs this
   and types the key at the prompt, so the key never passes through chat:

   ```bash
   security add-generic-password -a "$USER" -s tripo3d-api-key -w
   ```

   Without a key, the browser sign-in in
   [setup](references/setup.md#signing-in-without-a-key) works too.
3. **Blender 5.x,** with `blender` on the path. Live control also needs the
   Blender Lab MCP add-on with *Allow Online Access* on; see
   [blender](references/blender.md#live-blender).
4. **The brief and the go-ahead.** What the model is for, its size, and the
   concept they accept. The human also answers before any run over the credit
   limits in section 6.

Never ask for the key in chat, and never write it into a file you create. Read
it from the secret store inline, as section 2 does.

## 2. Set up Tripo3D

Once per machine:

```bash
node --version                      # needs 22.12 or later
npm install -g tripo-cli            # installs the `tripo` command
tripo login --key "$(security find-generic-password -s tripo3d-api-key -w)" \
  2>&1 | sed -E 's/tsk_[A-Za-z0-9_-]+/tsk_<hidden>/g'
tripo doctor                        # every check "ok": true
```

`tripo login --key` tries both regions, keeps the one that accepts the key and
saves it in `~/.tripo/config.json` with mode 0600, so no later command needs
the key. A zero balance in `tripo doctor` is a warning, not a failure.

Use `tripo-cli`, Tripo's official tool, for every Tripo call. The older
`Tripo-Developer/tripo-mcp` server crashes on start and drives a Blender
add-on that no longer exists. The Tripo Bridge add-on in Blender only takes
models that a person sends from the Tripo website.
[setup](references/setup.md#routes-that-do-not-work) has the detail.

## 3. Write the spec

Before any picture, write `spec.md` with the human: what the model is for,
the target engine, its size in metres, which face is the front, each part and
the side it is on, the materials, the parts that Blender will build instead
(thin parts, glass, foliage), and the game mesh budget. Choose a quality
tier: an AAA hero model gets 2048-pixel views, Tripo's most detailed settings
and a bake onto a game mesh.
[concept](references/concept.md#the-spec) has the fields and the tiers.

When the concept shows a whole scene, indoors or outdoors, ask the human where
the player can go, what they can use, how close the camera comes and what the
scene's budget is. Then sort every item into a tier: interactive (its own AAA
run), set dressing (a cheaper run, copies reused), background (a picture on a
card or in the wall's texture, no run) or backdrop (one wide picture). When an
item is unclear, put it in the background. The human moves items between tiers
before anything is spent. A separate run for each item gives better models than
one run for a group.

**Low-fidelity meshes first, the paid pipeline after approval.** After the
author approves the item list and tiers, walk every concept picture and build
each item as a low-fidelity Blender mesh: envelope, reading parts, origin and
mount. Every mock-up, of an item, a group or the whole scene, is a
low-fidelity flat-albedo render that tests size, contact, order and place,
never a card and never a final picture. The author passes each group of
neighbours at true size in the planned light, then the full scene and its
placements. The mesh run's reference is the opposite: the item alone and
whole, high fidelity, neutral-lit, its views approved before the run. Never
feed a crop or the scene to Tripo3D, and never run a paid item before the
mock-up and its references are approved. [scenes](references/scenes.md) has
the tiers, inventory, measuring and drawing.

**The final scene ships production meshes only.** No proxy, low-fidelity mesh or
flat class-albedo surface survives into the final render. A card or impostor
stays only on the background or backdrop tier, where no judged camera sees that
it is flat; an item the camera can circle is real geometry at every angle. For a
scene meant to resemble real life, judge each object in its real place:
supported or hung by something that can hold it, oriented as gravity and its
mount take it, clear of and scaled against its neighbours, lit and shadowed as
it would be there, at the place the author approved on the region and full-scene
mock-ups. Before the scene is finished, run the mock-up-to-final parity check:
the approved mock-up frame and the final frame from the same camera, judged item
by item on presence, approved place, finish, overlap, hanging square, real
geometry, light, reserved spaces, missing faces and the focal surface's even
light ([checks](references/scenes.md#the-mock-up-to-final-parity-check)).

## 4. Make the concept art

The concept is the design target. The human gives it, or you make two to four
candidates with an image model that takes reference pictures, and the human
accepts one. It shows the whole object alone, in a three-quarter view from a
little above, in soft neutral light on a plain background.

Image models confuse an object's own left and right. Name each face that
shows by its place in the picture ("the face on the LEFT of the picture is the
front"), and leave the hidden sides out of the concept prompt.
[concept](references/concept.md#concept-art) has a prompt that passed.

## 5. Make the reference views

Tripo3D copies its input pictures: shape, proportions, surface and colour. A
fault in a picture comes back in the mesh, and a new run costs the credits
again. So:

1. **Write a checklist** from the spec and the concept alone: each part,
   its side, ratios and colours that can be measured.
2. **Make the front** from the concept: straight on, level with the middle of
   the object, from far away, on a plain white or light grey background, in
   soft even light. Pass it before you make anything else.
3. **Make the left, back and right** from the concept and the passed front.
   "Left" is the object's own left side. When a view will not take the right
   outline, flip its passed opposite view and edit only its surface.
4. **Paint thin parts out** (antennas, wires, rope), and leave glass out.
   Blender builds them.
5. **Prepare and measure** the views:

   ```bash
   blender --background --factory-startup \
     --python <skill-dir>/tools/prepare_views.py -- \
     pictures/crate views/crate --size 2048
   ```

   It gives the views one scale and ground line, a plain or transparent backdrop
   (`--alpha`), and figures: how far opposite views agree in outline (good views
   score 0.97 to 0.99), each view's proportions and colour, and warnings.
6. **Have them reviewed** by a separate reviewer, another agent or a person
   who did not make them, whose job is to fail them against the concept and
   the checklist. Run Tripo3D only on views that passed, and write down the
   points the reviewer let through, for the Blender finish.

[pictures](references/pictures.md) has the prompts, the camera, background
and light rules, the rules for characters, props, buildings and organic
models, Tripo's own picture tools, and the reviewer's brief.

## 6. Generate the base model

**Choose the input.** Four passed views give the best mesh; name the files
`front.png`, `left.png`, `back.png` and `right.png`, as `prepare_views.py`
does. One passed front view also works. A quoted prompt works too, with less
control.

**Choose the model.** Without `--model`, every run uses P2, which costs about
three times as much as H3.1.

| Model | Flag | Dry-run estimate | Use it for |
| --- | --- | --- | --- |
| H3.1 | `--model tripo-v3.1` | 10 to 50 credits; a picture with detailed PBR maps is 40; AAA settings are 60 to 70 | Detailed solid objects: statues, props, rocks, AAA models |
| P2 (default) | `--model tripo-p2` | 100 to 130 credits; a plain picture is 110 | Clean low-poly topology, quads |

**Dry-run it.** A dry run sends nothing and spends nothing. For an AAA model:

```bash
tripo make views/crate/front.png views/crate/left.png \
  views/crate/back.png views/crate/right.png \
  --model tripo-v3.1 --seed 7 -p geometry_quality=detailed \
  -p face_limit=500000 -p pbr=true -p texture_quality=detailed \
  -p texture_version=v3.5-20260815 -p delight=true \
  --name crate -o tripo-out/crate --dry-run --json
```

`valid` must be `true` and `errors` empty. Each entry in `warnings` is a
setting the CLI removed, so that requirement will not be met; settle it
before paying. `generation_credits_estimate` is the list price of the
generation alone. For a standard prop, drop `geometry_quality=detailed` and
lower `face_limit`; [generation](references/generation.md) has the
parameters.

**Choose the route.** When the human has a Tripo account and a fal.ai
account, compare the two before you pay: the dry run's credits at the
human's own rate per Tripo credit (list price USD 0.01), against fal.ai's
current rate for its Tripo endpoint. Check `tripo balance` too, because
credits already bought are already paid for. fal.ai's H3.1 endpoints lack
`delight`, `texture_version` and 8K textures, so a request that needs them
goes direct. Show the human both figures.
[generation](references/generation.md#tripo-direct-or-falai) has the steps.

**Run it** without `--dry-run`. The command blocks until the model,
`preview.png` and `task.json` are in the `-o` folder, then prints one JSON
line. Take the model's path from its `model_file` field, because the file name
changes with the options (`pbr_model.glb`, for example). Look at
`preview.png` before you go on.

**Keep the raw result.** Download links expire after about five minutes, and
a later model version gives another mesh from the same seed, so the downloaded
files are the only copy:

```bash
mkdir -p assets/raw/crate
cp tripo-out/crate/* assets/raw/crate/      # model, task.json, preview.png
```

Commit that folder, or keep it with the project's source assets, beside the
spec, the concept and the passed views. Every Blender step reads this copy
and never the network, so a rebuild gives the same files.

**Stop and ask the human:**

- before any run estimated at more than 50 credits, any P2 run, and any batch
  whose estimates add up to more than 150 credits;
- after exit code 4, not enough credits, because every retry fails the same
  way: give the human `tripo topup` and wait;
- before `tripo redo`, because it is a new paid run with a new seed and no dry
  run.

## 7. Finish it in Blender

All seven scripts run with no window and never use the network.

**Find the front.** Tripo's docs give +x as a generated model's forward axis.
Blender's front view looks along +y and shows the side that faces -y, so turning
+x to -y is `--turn -90`. Not every mesh follows the default, so render the raw
model first and look at `front.png`:

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/preview_model.py -- \
  assets/raw/crate/<model>.glb build/crate-raw --size 640
```

It writes `front.png`, `side.png` and `top.png` in a few seconds.

**Finish it:**

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/finish_model.py -- \
  assets/raw/crate/<model>.glb build/crate.glb \
  --height 0.75 --name crate --turn -90 --levels 0.4,0.12 --texture 1024
```

The script bakes every transform into the vertices, joins the parts into one
object and merges doubled vertices. It turns the model by `--turn` degrees
about the vertical axis, scales it to `--height` metres, centres it and
stands its lowest point on the ground. Then it shrinks textures longer than
`--texture` texels and writes `crate.glb`, plus `crate-1.glb` and
`crate-2.glb` cut to 40% and 12% of the triangles. Its last line,
`FINISHED {...}`, gives the size, the shrunk textures, and each file's
triangles and bytes. Only `--height` is required. `--turn` defaults to 0, and
without `--levels` or `--texture` it makes no copies and keeps the textures.

Render the finished file the same way and look again. If it faces the wrong
way, change `--turn` and finish again from the raw file. Never rotate the
exported file.

**Check it against the views.** `compare_views.py` renders the finished model
the way `prepare_views.py` framed each view, and measures how far the outlines
agree. A good model of a simple solid scores 0.93 to 0.95 against its four
views. Look at the overlay of any view that scores well under that, and give the
pictures to the same reviewer.
[blender](references/blender.md#checking-the-model-against-the-views) has the
detail.

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/compare_views.py -- \
  build/crate.glb views/crate build/crate-compare
```

**Fix in Blender before you pay for a new run.** Scale, facing, pivot, one
dimension off the spec, triangle count, texture size, colour, small lumps
and holes, fused parts and thin parts left out of the pictures are Blender
work. Go back to Tripo3D only when the shape itself is wrong.
[blender](references/blender.md#which-fix-goes-where) has the table.

**Bake an AAA model onto a game mesh.** `bake_maps.py` cuts the detailed
model down to a game mesh, or takes your own with `--low`, and bakes colour,
normal, roughness and metalness maps onto it. A solid prop goes from
about 440,000 to 30,000 triangles in under a minute with the same outline
agreement:

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/bake_maps.py -- \
  build/crate.glb build/crate-game.glb --triangles 30000 --size 2048
```

**Hand the engine what it reads:** one file per model, with levels of detail
only if the engine does not make its own, and textures in its format.
[blender](references/blender.md#for-the-target-engine) has the steps.

**Use live Blender to try things,** such as sculpting a hand or comparing
views. Every change that ships goes into a script that rebuilds the model from
the raw file: a hand edit cannot be repeated or reviewed, and the next run loses
it. If the project already has Blender build scripts, add these steps there.
