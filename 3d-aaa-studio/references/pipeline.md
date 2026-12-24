# From a concept picture to an engine scene

A model can pass every check and the scene still look wrong. This reference
gives the order that stops that. The design numbers are fixed on a true-size
clay mock-up that the author signs for placement alone; the light is then
fixed on the same mock-up lit by its planned fixtures and signed on its own.
The scene is measured against the concept on matched framing before any final
target is painted. Three steps gate money or days of work, because only they
are costly to undo: paid generation runs, production bakes and final targets.

Open this reference when you are building a scene for a game, a product or a
film, lighting it, detailing its materials, placing its items, baking it, or
judging a finished scene against its concept and targets.

Sections:

- [The rule that this file exists for](#the-rule-that-this-file-exists-for)
- [The order of work](#the-order-of-work)
- [Adversarial review across rounds and
  sub-agents](#adversarial-review-across-rounds-and-sub-agents)
- [Stage 0: mood art and cameras](#stage-0-mood-art-and-cameras)
- [The scene plan: decompose the concept
  before the mock-up](#the-scene-plan-decompose-the-concept-before-the-mock-up)
- [Stage 1: the mock-up review](#stage-1-the-mock-up-review)
- [Spend triangles and textures by
  role](#spend-triangles-and-textures-by-role)
- [Set the first-frame budget before anything is
  built](#set-the-first-frame-budget-before-anything-is-built)
- [Stage 2: materials](#stage-2-materials)
- [Stage 3: models and dressing](#stage-3-models-and-dressing)
- [Stage 4: freeze and production bake](#stage-4-freeze-and-production-bake)
- [Delivery](#delivery)
- [Stage 5: parity](#stage-5-parity)
- [Stage 6: final targets and
  verification](#stage-6-final-targets-and-verification)
- [What does not help](#what-does-not-help)
- [Measure by one contract](#measure-by-one-contract)
- [Gates and thresholds](#gates-and-thresholds)
- [The harness](#the-harness)
- [Roles: builders and adversarial
  reviewers](#roles-builders-and-adversarial-reviewers)
- [Credits](#credits)

## The rule that this file exists for

**A model approved in a studio is not approved.** Blender's default light, a
neutral backdrop and a three-quarter hero view flatter almost anything. The
player sees the model in the target light, at the output camera distance,
with the output's post-processing. Judge it there or not at all.

## Adversarial review across rounds and sub-agents

**Every review gate runs this way:** concept acceptance, reference views, the
scene plan, mock-up placement, light and fidelity, materials, dressing, the
bake, parity, final targets, and any other check on any deliverable. A gate
is never signed on one pass.

- **Independent reviewers, split at runtime.** Reviewers are separate agents
  that wrote none of the work under review. How the team is split is decided
  at runtime from what is being reviewed and what it is compared against:
  there is no fixed team shape. Depending on the work it may split by
  source, view, region, item group, stage output or check type; the lead
  running the gate chooses the split at runtime. Each reviewer reads fresh
  source views, renders, files, measurements or test runs, and writes its
  own findings file and verdict without seeing another reviewer's findings
  or the builder's answer first. A builder never reviews its own work.
- **A reviewer may run on the same model as the builder,** or on a
  different AI model. A separate reviewer agent that did not build the work,
  with fresh inputs, is what the rule requires.
- **Read pictures with the newest Astra model through Codex,** or with another
  strong vision model that takes the same crops and gives the same lists. Astra
  reads the pictures for the plan (the planner's inventory and the structure
  reading) and for the mock-up review, where it checks each render against the
  concept first and then against the plan. A separate reviewer agent on its own
  or another model reads the same crops for the plan; when Astra built the
  mock-up, a separate reviewer agent that did not build it reviews it. Run Astra
  through `tools/read_pictures.py`. It checks in order that `codex` is
  installed, that it is signed in and that it lists an Astra model that reads
  pictures, then takes the newest one listed:

  `python3 tools/read_pictures.py --check`

  When a check or a run fails, the tool stops and names the cause. Tell the
  author which check failed and ask how to proceed. Never switch to another
  model silently: pass `--model` only with a model the author chose. Every
  output names the model that read the pictures.

  Each crop is a separate run from an empty folder, so the model sees the
  picture and cannot copy the plan. Expect half a minute to six minutes a crop;
  `--jobs` sets how many run together. Finished answers are kept, so the
  same command after a failure reads only what is missing. Give crops that
  overlap: an item cut by the edge of a crop comes back as a fragment. A
  model can be wrong, so open the crop before you act on what it says.
- **Mandatory rounds.** Every gate takes multiple rounds and runs until a
  round closes with zero open findings in every reviewer's report. Minimum
  mandatory rounds: plan review at least ten, mock-up fidelity at least five,
  every other gate at least three. A clean early round means that attack was
  too narrow; the next round changes angle (closer views, overlays,
  measurements, per-item checks, edge cases). The plan cap is fifteen
  rounds; at any other gate's cap, stop and take open findings to the author
  for a ruling.
- **Reviewers close findings, not the lead.** Only the reviewer who raised a
  finding closes it, after re-measuring the fix, or the author signs it off in
  writing with its numbers. The lead cannot relabel an open finding as a
  residual, a trade-off, a refinement, a carried note or a camera limit, and
  cannot stop the gate while any reviewer's report still counts an open
  blocker, major or minor. A finding marked partly fixed counts as open.
  Reaching the mandatory round count does not end the gate either.
- **Report every open row before any stop.** Before a stop, a handover or a
  gate verdict, copy each reviewer's latest totals: blockers, majors and
  minors open and partly fixed. Answer each open row with its fix or the
  author's written ruling. If the lead shows a completion score, it must be
  built from the open-row counts and must show them beside it. A message that
  omits open rows, or that calls them residuals without the author's ruling,
  is a premature stop and the gate is not signed.
- **A missing item is never a residual.** Anything the target pictures show
  that is absent from the plan, registry or build is an open missing-item
  finding until its row, registry entry and part exist. Placement, scale,
  visibility and view-conflict gaps are open findings too until fixed or
  ruled on by the author. When two pictures or a fitted camera conflict,
  write the decision request to the author with both measurements; do not
  pick a side and label it a residual.
- **Every small detail of every item belongs in the plan.** A plan row
  records what the target pictures show of the item, not a summary of it:
  every visible part and its count, hardware, fasteners, handles, straps,
  cords, trim, markings, colour blocks, contents, open or closed state, wear
  and posture. A row that gives only the kind, size and place is incomplete.
  Each detail the pictures show and the row omits is a missing-detail
  finding at its picture weight until the row names it and the built item
  carries it.
- **A pictured pose and its support are part of the item.** The target
  pictures show each item's shape, lean, tilt, grouping, contact and
  silhouette, not only its kind and place. When the pictures show an item
  leaning against, resting on, hanging from or braced by another item or a
  building member, the row records that support, the lean angle and the
  contact point, and the built item touches that support there. A plan row
  that says "upright", "straight", "flat", "aligned" or "neat" where the
  picture shows a lean, tilt, uneven spread or irregular grouping is a
  missing-item finding, and so is the build that draws it that way. Each
  item that the pictured item touches or leans on has the contact in its
  own row too.
- **Read each item at close crop before writing or accepting its row.**
  Crop the target picture at the item so the item fills at least 500 px in
  the crop, list every visible part, mark, count, colour and contact in
  order over the crop, then compare the list line by line with the plan row
  and the built mesh. Repeat for every item in every target picture. No
  plan size limit excuses skipping this zoom pass: detail wins over compact
  rows.
- **Every round starts from close-up crops.** Open round one and every
  later round with close-up crops of the target pictures at the items under
  review, listed item by item before the reviewer opens the plan, registry
  or build. A round counts only when the work changed since the last round
  or when the round uses new crops or a new angle of attack. Re-measuring
  unchanged work the same way does not count.
- **No canonical simplification without the author's written ruling.** Do
  not replace a pictured pose, support, count, outline or part with a
  simpler canonical form because the pictured form is hard to place,
  touches a neighbour, conflicts with another view or failed a clearance
  check. Fix the placement so the pictured form fits (move the item, its
  neighbour or its support), or write the conflict to the author with both
  measurements. "Plausible", "tidy", "enough", "stands in for" and "reads
  as" never drop a pictured detail. A detail the picture shows is kept at
  its pictured size, angle, support and count until the author rules it out
  in writing.
- **Audit from the pictures again, every wave.** A review round that checks
  only the plan, registry and build against each other can close a
  well-traced wrong shape. Every audit wave starts again from the target
  pictures: for each picture, list each visible item's detail, pose, count,
  support, grouping and silhouette first, then compare with the plan row,
  registry pose and built mesh. Carry nothing forward as "unchanged" or
  "holds" without reopening the picture crop at the item's place. Run
  several such picture-first waves until a wave finds no detail, pose,
  support, grouping, count or part gap, not only a geometry or trace gap.
- **Shape and detail gaps rank with missing items.** A pose, support,
  grouping, outline, part-count or visible-detail gap that changes how an
  item reads in the picture is a blocker or major by its picture weight,
  never a minor text or fit note. Reviewers measure the pictured angle,
  spread, outline and details from the concept crop and report the built
  difference in the same units, so the builder can correct the item rather
  than explain it.
- **A finding carries its measurement and pass test.** Each finding names
  the picture and crop box, the target measurement in metres or pixels,
  the plan value, the built value, the tolerance, the fix and the test that
  closes it. The builder answers the whole finding in one built change; a
  partly fixed finding stays open until that test passes.
- **Reuse or add reviewers and builders at runtime.** The lead running the
  gate decides at runtime, from the findings and the work under review,
  whether to reuse existing reviewers and builders or start new ones. Reuse
  them across consecutive rounds to carry context: they recheck earlier
  fixes, recall crops and evidence, and follow open threads, re-deriving and
  re-measuring from the sources each round rather than trusting the
  builder's claim or an earlier inventory. Start new independent readers,
  reviewers or builders when a gap was missed, a pass was later found wrong,
  reviewers show anchoring on the builder's framing, a new region or check
  type appears, or at gate checkpoints. New readers write their findings
  before seeing earlier reviews. No earlier survey, inventory, measurement or
  review result is trusted as complete.
- **Each round rechecks and opens one new attack.** Every round starts with
  the open findings and the changes since the last build, checks those
  fixes, then chooses one new attack from the gate's risk list and asks
  what is in the target, references or specification and still missing,
  wrong or unrecorded in the deliverable.
- **Batch fixes into one rebuild per round.** Collect a round's verified
  fixes into as few rebuilds as possible and do not start a full round for
  a single small patch. Start the next round only after the batch is built
  and the readiness checks pass.
- **One separate record.** Each reviewer writes blocker, major and minor
  findings with evidence and fix into a separate review file beside the
  deliverable; nothing goes inside the deliverable. The builder merges and
  de-duplicates all findings, answers every one, fixes the work and starts
  the next round. A gate passes only when every merged finding is closed by
  its reviewer or signed off by the author, and the final round reports zero
  open findings. No gate is signed on a round that skipped a required tool,
  crop or measure, or while the lead's summary hides an open reviewer row.

## The order of work

The stages run in this order, and passes overlap where studios overlap them:
the light is blocked in while the space is still being solved, after the clay
pass has signed the placement. Three steps wait for a signature that releases
money or days of work: a paid generation run, a production bake and a final
target. Each waits until its inputs are signed. Every gate is a
number with a threshold fixed before measuring and a negative control that
must fail ([gates and thresholds](#gates-and-thresholds)). A gate that has
never failed is not a gate.

| Stage | What comes out | What it gates |
| --- | --- | --- |
| 0. Mood art and cameras | A few mood and colour-key pictures, never geometry; the content list; the judged cameras with lens and heading | Nothing |
| 0b. The scene plan | A detailed decomposition of every concept picture: frame and cameras, structural skeleton and member connections with angles, openings and reserved zones, every item with its support, mount and relations, clusters and density, per-state light and shadow plan, materials and use, the technique plan with its switch-off order, ambiguities and provenance, reviewed adversarially over rounds | No mock-up, paid run or bake before the plan is signed |
| 1. The mock-up review | The true-size mock-up, read from the one placement registry: first the clay placement pass, every proxy at one flat mid-grey under neutral shading, drawn as elevations of the main faces, a plan and the judged views, signed for placement alone, with the first-view set declared and signed; then the same proxies at their planned flat albedo and roughness, lit by the planned fixtures with shadows, a preview bake, reflection probes and a fixed exposure; the grey, value and hue passes; the light and colour key; a second signature for light alone | No final picture, paid run or production bake before the placement signature; the light gates pass before the light signature |
| 2. Materials | The material standard, the calibration board, the approval board, the path-traced reference | Every albedo in its band before the production bake |
| 3. Models and dressing | One engine-ready model per item; every item placed by the signed table, checked and inventoried | A paid model run only from passed views of a signed item |
| 4. Freeze and production bake | The frozen shell, props and light geometry with their hashes; the production bake | The production bake waits for the freeze |
| 5. Parity | The render against the concept on matched framing: region values and the inventory; the on and off proof of each technique; the measured switch-off order; the frame checklist | The final targets wait for parity |
| 6. Final targets and verification | One target per judged view, painted from the parity render for finish only; the stored frames and numbers | Nothing after it |

**Keep a stage log.** Write one line for each gated step: the date of the
signature, who signed, and what it released. A change to a signed input, such
as a moved wall or a new light, reopens what depended on it, and the log
records the author's decision with its reason and its numbers.

The studios that publish their process work in this order: a blockout first,
the light roughed in on it, then the art passes and a lighting pass (Naughty
Dog, Guerrilla, CD Projekt Red). The order prevents the two costliest
failures: design numbers decided after the work that depended on them, and
targets painted before the light and the content existed, so that every later
comparison fought the target. A target painted before parity is a record of
the shortfall, not a goal.

### Realism is also use

Light makes a surface believable; use makes a place believable. A workshop, a
market street or a ship's deck shows what its people leave out and what their
hands, feet, wheels and weather wear down. A canyon shows water lines, loose
rock and animal paths. A showroom or a new product shows almost none of it. The
amount is a design value for the scene and the shot, recorded with the design,
not a default that every scene receives.

- **Stage 0, concept.** State the use level in the brief: what is left out, in
  how many clusters, how tidy the place is, and where the wear shows. The
  concept set must show it at the judged camera's scale. A picture of a
  working place with empty ground and clean walls is not a fidelity target for
  that place.
- **Stage 1, mock-up.** The use items are inventory items like any other:
  every loose item gets a proxy, a place and a tier, and every wear mark gets
  its place on a surface. The author signs the clutter on the clay placement
  sheet, then the light that falls on it on the lit review. A clean clay
  mock-up of a working place fails the placement review.
- **Stage 2, materials.** The wear in the concept becomes masks and roughness:
  edge wear, foot paths, handle sheen, salt bloom, soot, dust in joints. Match
  the amount to the concept; do not add generic grime, and do not remove the
  marks because a scan came clean.
- **Stage 3, dressing.** Group clutter into sets, keep calm areas between
  them, and keep every item out of the zones others own. If the concept
  overfills a side, cut by the dressing rules and record the cut.
- **Wear lives in the maps and the geometry.** Paint the wear into the
  albedo, roughness and normal maps, or build it as geometry; a live decal
  laid over a baked wall renders wrong, often black, and a flat proxy with no
  UVs or maps cannot carry it, so model the pieces that must show wear. Keep
  each map's mean inside its measured albedo band: wear is local variation,
  never a darkened base. Wear and tear is the second realism indicator beside
  clutter; the right light with no use reads new, and the right wear under
  flat light still reads plastic.
- **Stage 5, parity.** Compare the use layer with the concept as well as the
  light: the clutter items, their clusters and the wear's read at the judged
  camera. A scene that matches the light but drops the gear has not reached
  parity.

The clear play space still wins. Clutter goes where the player does not use the
space: against walls and kerbs, in corners, under furniture, off the path and
outside the reserved zones. [concept](concept.md#show-the-place-in-use) has the
concept rules and [dress the scene](#dress-the-scene) has the placement rules.

## Stage 0: mood art and cameras

**Name the scene's kinds first,** and read
[when each technique is decided](techniques.md#when-each-technique-is-decided).
Ask the picture model for the haze, the wet marks, the plants, the water and
the cloth that the scene will have. A concept without them sets a target that
the finished techniques then miss.

The studio practice for reviews, references and automated checks is in
[craft](craft.md#reviews-references-and-automated-checks).

### The concept sets the mood, not the geometry

Use the concept pictures for mood, palette, materials, contents and
composition. They are not a geometry spec, and generated views cannot be made
to agree with each other.

Of a dozen edits from one master, expect several to paint a different place, and
small parts to drift between views: a finish, a fitting, the size of an object.
Two ends of one straight object can disagree by hundreds or thousands of pixels
under the one camera that the picture's own points imply. A generated view is
not a projection of one arrangement of objects, so redrawing does not reconcile
the set; it buys new drift.

### Rotate one dressed picture into the set

For concept views, dress one picture fully and rotate its camera with a
multi-angle model, rather than generating each view from the brief. fal.ai
hosts these, for example `fal-ai/qwen-image-edit-2511-multiple-angles`, with
azimuth, elevation and zoom controls; other services carry equivalents.

- Choose the angles from the judged cameras, and record the source picture,
  the model and every angle with the set.
- Correct the source before rotating. A mistake in the source repeats in
  every view.
- Review each rotation for invented, moved or lost items, especially at large
  angles. If one fails, fix the source or the prompt and rotate again; do not
  patch one view alone.
- The rotations keep the contents more consistent than independent
  generations, but they remain concept art. They are never geometry, and the
  mock-up and the camera fit still decide the layout.
  [concept](concept.md#one-dressed-picture-many-views) has the method.

Studios name three kinds of concept art (Naughty Dog): mood art made before
any blockout, a production concept painted over the blockout to settle detail
and look, and lighting keys. Make a few mood and colour-key pictures at this
stage, never geometry. Any paintover of the blockout is a light and colour key
([Stage 1](#the-light-and-colour-key)), and the final
targets come after parity ([Stage 6](#stage-6-final-targets-and-verification)).

What the concept does fix, and must be honoured:

- **One look.** Pick the moment, the palette, the weather and the light
  direction the concept shows, and compose the scene for it. A scene that tries
  to satisfy a day shot and a night shot at once matches neither. If the output
  needs more than one look, tune the one the concept shows, then make the others
  follow it; do not average them.
- **Contents and composition.** What stands in the scene, where the focal
  object sits, and how each camera frames it come from the pictures, subject to
  the space and clearance the product needs.
- **The surface language.** The materials, colours, wear and mood are read
  from the pictures as design intent. The values come from calibrated
  references in [Stage 2](#stage-2-materials), never from the picture's pixels.

Never build a space to a drawn one that cannot hold what must happen in it.
Record each departure in the plan with the numbers that forced it; a departure
without a number is a guess.

### Measure what the concept holds

A concept shows how much there is, as well as the mood: how many objects, how
many light sources, how much surface detail and how much contrast. A concept can
carry ten times the distinct objects of the first render of the same view. A
target painted from a thin render inherits the thinness, so measure the concept
first. For every judged view, write:

- every object by kind and count, as rows of the
  [inventory](#the-itemised-inventory-and-the-loop-that-uses-it);
- the material classes, the visible light sources, the shadow and reflection
  features, the atmosphere and the post effects;
- the look numbers by [one contract](#measure-by-one-contract): tone, light
  structure, texture contrast, warm light sources apart from warm surfaces,
  and the region values of the focal surface, the lit walls, the darkest
  corner and the floor.

The list becomes the inventory of the mock-up in Stage 1, so the mock-up
holds every planned item, and the region values are what Stage 1 and Stage 5
hold the scene to.

### Make the judged cameras real

1. **Choose the shots that will be judged:** the main view, the interaction
   or gameplay view, a second angle, a detail view. Choose them once and keep
   them.
2. **Make each one a real camera in the project,** inside the product's
   camera limits. An invented camera is a picture you cannot match. Store the
   poses as data the build reads, so a headless render uses the same camera.
3. **Fit each concept to its judged camera, and record the lens and the
   heading:** the horizontal field of view, the eye height and the direction.
   Generated concepts often imply a narrower lens than a game camera: about 80
   degrees across against 95 to 105 is common. A framing gap of that size moves
   whole-frame numbers as much as a gap in the light does. Keep each judged
   camera within 5 degrees of its concept's lens and heading. Where it cannot
   be, only region-matched measures may block ([Stage
   5](#compare-like-with-like)).
4. **Give each target picture a camera that can stand where it was taken.**
   If the output camera cannot reach that viewpoint, matching cannot be judged
   at all.

### Prove a picture can be reproduced

A picture is usable as a *target* only if some camera can reproduce it from the
scene it describes. Test that before you accept the art, not after the models
exist. A generated concept usually fails; a photograph usually passes, and a
photographed place that passes can serve as a reference.

- Choose landmarks whose geometry you know: the corners of the focal object, a
  doorway, the corners of a building or a room, two lamp posts. Solve the camera
  and read the reprojection error.
- **A fit within a few pixels at 2000 px wide** means the picture and the scene
  agree, and the picture can be a target.
- **A fit in the hundreds of pixels** means the picture's geometry contradicts
  itself or the scene's, and no camera will reproduce it. Name the landmarks
  that disagree and by how much, then choose deliberately: redraw the concept,
  change the plan, or use the picture as mood art only. Record which you chose.
- **A wide lens is not a fix.** A camera fit solves for the lens, so a wider one
  spreads the same disagreement across more of the frame.

Test it on one picture before drawing the rest of the set. Ten more pictures
drawn to a contradiction is ten redraws.

### Draw concept art to the space that exists

A generated concept image invents whatever space it likes unless you tell it
otherwise: a smaller room, a wider street, a taller focal object, a perspective
that cannot be taken. Draw it to the dimensions the project has.

- **Put the dimensions in the prompt and in the reference**: the space's length,
  width and height, the focal object's footprint, the clearance the product
  needs around it, the sizes of what is fixed, and what is deliberately
  absent.
- **Put the camera in the prompt**: eye height, field of view, direction. Give
  the model a render of the real scene as the composition base wherever the
  service allows one.
- **Require the usable space to be visible.** The picture must show a place
  where the focal object can be used with the clearance the product needs. If
  a composition cannot show that honestly, change the camera rather than the
  space.
- **Keep an older picture for art direction only**: palette, light, materials.
  Never for dimensions.

Output of the stage: the mood pictures, the content list, the look numbers and
the camera file, checked in beside the scene.

## The scene plan: decompose the concept before the mock-up

**The master concept picture is the ultimate authority on what is in the
scene.** When the accepted set holds more than one picture, the plan names
one master picture first; its reading governs any conflict with another
picture, and the others only add what the master cannot show. Never average
conflicting pictures. The plan carries the master file name at its head.

The mock-up never starts from a quick look at the pictures. First the concept
set is taken apart into a written scene plan, and that plan is reviewed
adversarially before any stand-in mesh exists. [scene-plan](scene-plan.md)
holds the method, the plan template and the review loop; the rules are:

- **Read every picture as a 3D space, whole to parts.** Start with the whole
  picture: the ground and what encloses it, the structure in every direction,
  and the zones of use. Then divide into regions and sections and
  reverse-engineer each part: the structure, the item, the item's faces, its
  pose, its contacts, its support, and the light and shadow that prove it.
  Return to the whole to catch missing large members. Recover the camera, fix
  one frame and unit, measure from known-size anchors, and use image tools such
  as crops, line detection, vanishing points, camera fitting or depth as aids,
  not as truth. Ask for extra concept views or detail drawings where the set
  hides a joint or side.
- **Break down the structure and its joints in both directions.** List every
  structural member with its section, material, span, angle and connection to
  what it bears on and what bears on it: in a building, the frames across it and
  the members that tie those frames along it, floor framing, braces, rafters and
  cladding at every level; elsewhere, what [its kind of
  scene](scene-plan.md#read-the-concept-as-a-3d-scene) names. State whether a
  post stands on a wall or inboard of it, where every brace lands, the roof
  pitch, the stair rise and run, and the bay rhythm. A member with no joint, no
  support, or a missing tie between frames is a finding.
- **Place every item against gravity and the structure, with pose and
  contacts.** For each item record its support or mount: on the floor,
  resting on or stacked on a named item, leaning against a named member or
  wall, hung from a named beam or hook with its chain or rope, or fixed to a
  wall. Record its full pose (yaw, pitch, roll) and every touching pair by
  body part (`object.part -> target.part`) with coordinates and angle. A
  leaning object names its floor contacts and its upper bearing edge or
  points; its width runs along the wall where the picture shows it and both
  upper ends meet the wall. Compute contact height and offset from the base,
  height and lean to check for gaps or penetration. Record what stands
  beside, inside or on it, its parts and materials, and the display detail a
  person can name at the judged camera: a label, dial, motif or card face.
  Record the count and density of every cluster. Leave out cracks and
  surface grain; those belong to materials.
- **Use shadow and light as evidence.** A contact shadow proves contact; a
  cast shadow gives a light's direction, height and softness; a pool shows
  the cone and aim; a reflection shows what a glossy surface faces. Write the
  per-state lighting plan with the sources, places, aims, colours and pools
  the pictures show, and no ambient source they do not show.
- **Label every value and record its source.** Every value in the plan
  carries one of three labels: `measured` (read from a named picture crop,
  projection or probe), `derived` (computed by a stated formula from named
  measured values and contacts) or `author's decision` (set by the author's
  written ruling). All three give an exact number and the method or ruling
  behind it. A part no picture shows is an `author's decision` item, raised
  as a numbered question for the author; until the author rules it stays a
  question, not an open measurement blocker repeated each round. Where
  views conflict, say which view governs and why; list hidden sides with
  their label, items kept or cut with reasons, and numbered questions for
  the author. Never substitute a guess or an approximate number.
- **Plan the rendering techniques with the contents.** The plan holds a
  [technique plan](techniques.md#the-technique-plan), and no mock-up starts
  while a technique id is missing from it.
- **Exact specification and exact inventory of the plan.** The scene plan is
  an exact inventory and specification of everything in the scene under the
  hard rule in
  [scene-plan](scene-plan.md#hard-rule-exact-inventory-and-exact-specification),
  and it carries no change log. The plan review follows
  [scene-plan](scene-plan.md#adversarial-review-of-the-plan): at least ten
  mandatory rounds, each opening with a missing-from-plan sweep whose count
  must reach zero, each checking projected item boxes and depth order, and
  each tracing plan ids to the registry and builder. The signed plan is the
  input to the mock-up, and every shell member, stand-in, fixture and zone
  carries its plan id.

## Stage 1: the mock-up review

The craft for this stage is in [craft](craft.md): blockout, scale and metrics,
light in practice, probes, shadows and reflections, and the cheap tests before
the light gates block anything.

Any scene with a shell, such as a room or a street, or with items whose sizes
or places the author has not yet confirmed at true size, gets a mock-up review
before any final picture, paid run or production bake. The mock-up is built
from the signed scene plan
([the scene plan](#the-scene-plan-decompose-the-concept-before-the-mock-up)),
not from the inventory alone. The review has two
sign-offs on one very low-fidelity 3D model of the scene, read from the one
placement registry and drawn by the engine from its own judged cameras and
from above: the clay pass first, for placement alone, then the lit review, for
light alone. The stand-ins, the shell, the human figure and the reserved zones
are common to both; the lit review adds the light:

- **The shell at true size,** with its openings.
- **Every inventory item as a stand-in mesh, never a card:** a low-fidelity
  model built in Blender from the finished model's envelope, at its real size,
  place and facing, with the same origin convention: the base for a grounded
  piece, the hook or hanger for a hanging one, the mount face for a wall item.
  In the clay pass it is one flat mid-grey. In the lit review it carries its
  class's planned albedo and roughness as flat values, with no textures, so
  light, shadow and reflection behave as they will on the finished surfaces.
  The inventory may come from the mood pictures. Items absent by the author's
  decision are listed as `by design` rows and not drawn.
- **A human-height figure** (about 1.8 m), with objects of known size: a door
  about 2 m tall, a seat about 0.45 m high.
- **The focal object at its true size.**
- **The planned fixtures, lit,** each at its real place, in lumens and Kelvin,
  with its real shade, cone and height, and with its shadows. Reference
  values: a decorative lamp gives 200 to 300 lm and a ceiling lamp for a
  regular room 400 to 800 lm (Unity HDRP); a 60 W incandescent bulb gives
  800 lm (US Department of Energy); a standard incandescent lamp is about
  2,400 K, a soft white one 2,550 to 2,700 K and a candle flame 1,850 K.
- **A preview bake at about a quarter of the final light-map density, the
  reflection probes, and one fixed exposure per lighting state** set from the
  focal surface, under the colour pipeline chosen
  [by test](#one-colour-pipeline-chosen-by-test).
- **The zones other things own:** the focal object's working space, the
  camera paths and limits, the drop of a hanging fixture, display spaces, door
  swings and vehicle paths ([below](#reserve-the-zones-something-else-owns)).

### Sign the placement on a clay pass first

The first of the two signatures is a clay placement pass. Draw the shell and
every inventory item as its low-fidelity envelope mesh at true size, place and
facing, at one flat mid-grey albedo under neutral shading: no designed fixture,
no light map, no colour and no reflection. Draw an orthographic elevation of
every main face (each wall, street front, bank or side of the object), a
top-down plan, and the judged-camera views at low fidelity. The pass judges
placement alone: the item list, each size, the clearances to neighbours and to
every reserved zone, the supports and the touching pairs.

Before the author sees it, run the placed-mesh audit under
[the stand-in audit](#a-stand-in-is-a-low-fidelity-model-of-the-real-one):
no undeclared interpenetration, every item's declared support consistent with
its geometry, and no item held by nothing. The author then signs the placement
sheet. Where a support or a touching pair is unclear, record the author's
answer in the sheet; never settle it by taste. The signed layout is frozen
before any light is traced, and a later move reopens this signature, not the
light review.

### Run the readiness checks before a fidelity round

A build enters a fidelity round only after these checks pass. Each
reviewer receives the frozen build and the check tables.

1. **Structured scene record and trace check.** The structured scene record is
   the source for the plan tables, the placement registry and the builder
   input ([format](scene-plan.md#the-scene-record)). Three commands close the
   trace. `scene_record.py check --ready` finds no fault and no open author
   question. `scene_record.py build --check` finds no copy that differs from
   the record. `audit_scene.py registry.json` measures every contact and
   support on the built meshes. Compare each built size and turn with
   `builder.json` as well; any difference past the tolerance (at most 1 mm
   and 0.5 degrees) fails the build. A builder runs this before delivering.
2. **View inventory matrix.** For each accepted picture, list every visible
   object with its plan id or a recorded reason for absence. An object
   seen in one picture only still has its row. An unlisted pictured object
   fails the check. `scene_record.py check` with the inventory and its grid
   lists every inventoried thing that no row covers.
3. **Part and silhouette probes.** Count the parts the plan names (bars,
   folds, slats, links, panels, caps, trim) in the built mesh and compare
   with the plan and the picture. Compare each item's outline, place and
   distance with the picture through the measured camera, and each item's
   orientation by eye:

   `blender -b --factory-startup --python tools/compare_scene.py --
   registry.json --measured measure/ --picture pictures/main.png
   --out compare/`

   It finds each part that does not show, each outline that is out of place,
   with the move and the size change that correct it, each measured item that
   no model names, and each area that is nearer or further than in the
   picture. Open `overlay.png` and look at the outline a finding names before
   you change the build: the outlines and distances are estimates from one
   picture, so some findings are false. A missing or reduced part fails the
   check.
4. **Light probes.** For each judged camera and lighting state, define
   fixed regions once: the whole frame, the large surfaces and each light
   pool. Measure mean and median luminance, the count of pixels above the
   stated bright thresholds, the peak value and the mean RGB against the
   same regions of the target pictures. Adjust exposure, colour
   temperature, fixture power and aim, then motivated bounce, in that
   order until every region sits inside its tolerance. Run the probes
   before the first fidelity round and after any lighting change.

A build that fails any check returns to the builders without using a
fidelity round.

### Adversarial fidelity rounds before the author sees it

A separate reviewer, or a team of independent sub-agents split by view,
region or check type, who built none of the mock-up runs at least five
adversarial fidelity rounds on the rendered mock-up against the signed plan
and the accepted pictures before the author sees a sheet. Each reviewer
writes its own findings file; the builder merges, answers and records every
verdict. Rounds one to five
are mandatory even if an early round reports no findings: the next round then
changes angle (plan-to-render trace, projected item boxes, close-up crops of
each cluster, material classes, draped and hardware paths, depth order).
After round five, stop when a round closes with no open findings.

Each round checks the drift three ways:
- **The trace.** Every plan id and child row has one registry entry and one
  builder handler; a builder that skips an unknown id fails the build; every
  handler builds the plan's size, material class and path detail; generic
  filler appears only on the tier the plan names background or card, at the
  plan's count and place. Any plan-to-registry or registry-to-builder gap is
  a blocker. `scene_record.py` generates the plan tables, registry and builder
  input from the structured scene record, and `build --check` is rerun after
  every change. The files prove that a row was built; only the picture proves
  that it was built right, so each row is also checked in the render below.
- **The picture.** The reviewer renders every judged view from the concept's
  camera. Astra then checks each render against the concept picture and
  against the scene plan, with a new output file for each round:

  `python3 tools/read_pictures.py compare --grid inventory/grid.json
  --concept pictures/main.png --render renders/main.png
  --rows builder.json --out reviews/round-1-main.json`

  For every cell it asks two questions in separate runs. The first shows the
  concept and the render and asks for every difference; it never shows the
  plan, so a mistake in the plan cannot hide a mistake in the render. The
  second adds the plan rows and asks which rows the render does not meet and
  which pictured things have no row. Give it all rows, with the walls, floor
  and structure: a thing left out of the file comes back as missing from the
  plan. A row that records its box in the picture goes only to the cells it
  touches, which keeps the runs short. When Astra built the mock-up or cannot
  run, the [model rule](#adversarial-review-across-rounds-and-sub-agents)
  says who reads instead. Then overlay the projected plan boxes and ids, and
  check every structural joint for its fitting, plate, strap, fastener and
  fastener pattern. Whole-frame glances do not count as a round.
- **The findings.** Open the two crops of every finding before it goes to
  the builder, and mark it true or false with the reason. Join the copies
  that overlapping cells and the two questions give. Sort the true ones by
  cause: the render does not meet the plan, so fix the mock-up; or the plan
  does not match the concept, so fix the plan first. When many things in one
  view moved the same way, check the camera and the shell before you move any
  item. A run with no findings is not a pass on its own: confirm that it read
  every cell and that `rows_in_no_crop` is empty or explained, because a row
  that no view shows has not been checked.
- **The record.** Each round writes its findings with picture, region,
  plan id and fix into a separate review file kept beside the plan (never
  inside the plan, which carries no change log); the builder fixes the plan
  or the mock-up, rebuilds, and the next round re-checks the fix and hunts a
  new angle. The review file names the round count and the closing verdict.

A mock-up finding that comes from a missing or wrong plan row returns to the
plan and is re-reviewed under the plan's own rounds before the mock-up is
rebuilt. The author's placement and light signatures are not requested until
the closing round passes.

### Declare and sign the first view

The first view is chosen and signed, like the light, before any production
asset is exported. At the mock-up, the author names what the opening camera
must see: the focal object, the interactive items and the near surroundings
in that view. That declared set alone gates the first frame. Every other
item is built and staged to arrive after it, so the scene may be larger
than its first view without delaying the play frame. The placement sheet
records the declaration, so the placement signature releases it.

The first-frame budget is measured against the declared set, never against
the whole scene. Count the set's download and resident bytes, its textures,
its triangles, its draw calls and its pipeline builds against the device
class's budget; count every item outside the set as staged, with the load
budget its later arrival may spend. Record the declaration with the scene's
other numbers, beside the placement registry and the stage log, so the
signature and the budget read from the same record. A first view that
cannot load inside its first-frame budget is a gate failure: cut the set or
its assets, or move an item to the staged set with the author's recorded
decision.
Never keep an item in the first view and lower the budget or the loading
target to fit it.

### Cut load time in the order the measurement names

A first frame that misses its budget is usually waiting on bytes, not on
triangles. Measure the declared first view before cutting it: its download on
the wire, its resident texels, and the upload and transcode time under the
target device's processor and network. The wire bytes compress, so count what
crosses the socket, not what sits on disk. In a scene with baked light, as a
rough guide, texture bytes are most of the first-view download and of the
upload, the light map is the largest single file, and the models' geometry is a
small part; mesh simplification then cuts the GPU's triangle and pipeline cost,
not the wait. A scene of dense foliage or terrain can differ, so measure. Cut in
this order:

1. **Texture bytes.** The [per-class
   caps](#spend-triangles-and-textures-by-role) first, then shared materials
   and atlases that pack a class's maps into fewer pages. This is the largest
   term in the download and in the upload.
2. **The light map.** It is usually the largest single file. A bake's map is
   raw bytes in the engine's format, so the cuts are a smaller map or a
   better-packed atlas, not a codec. Judge the first of those before any
   re-bake: downsample the existing production bake to the candidate size
   (average radiance in linear light, average and renormalise the direction,
   keep the UVs), write the map beside the old one, point the scene at it with
   the matching normalisation, and render the judged cameras. This shows the
   lighting at the candidate density in minutes and costs no bake. Only when
   the author accepts the density does the full production bake run.
3. **Geometry and pipelines.** Simplify and stage the overwrought meshes, and
   build the pipelines of later features after the first frame. These cut the
   GPU's frame cost and the first pipeline build, and they shorten the staged
   set's arrival, not the first view's download.
4. **The runtime split.** Give the first view its own texture group and load
   every other model in a later group, instantiated hidden and shown once its
   pipelines are warm and its maps are on the GPU. This is what lets a scene
   larger than its first view play early; it cannot make a first view of
   hundreds of megabytes fast on its own.

### Fail the mock-up against the concept before the author sees it

A mock-up built from the inventory alone can hold every listed item and still
show a different place. Items drift into free ground and wall space, clusters
lose their order, and extras appear where no concept picture draws them. A
separate reviewer who placed nothing compares every judged render with the
concept picture it matches, region by region, before the author sees it. Give
the reviewer the concept pictures, the renders and the placement registry,
and have the reviewer write the findings to a review file beside the mock-up.

The reviewer fails the mock-up on four things:

- Structure: posts, frames and their braces, openings, steps and doors, or rock
  faces, banks, trunks, hulls and panels, including the line each stands on,
  and any beam, arch or opening that no concept picture shows.
- Layout: where each cluster stands in the scene, the face or zone it belongs
  to, its depth from the judged camera, and the ground and wall space the
  concept leaves clear.
- Items: each item the concept shows, its count and the density of each
  cluster, since a mock-up can hold one of each listed type in a thin row
  where the concept crowds a corner, with nothing added that no concept
  picture shows.
- Relative position: what stands beside, on, under or against what. An item
  the concept draws beside another item sits beside it in the mock-up, not in
  another free spot.

Every placed item names the concept picture and the region that shows it
there. An item the concept does not draw where the mock-up puts it fails the
review even when the inventory lists it: move it to the place the concept
draws, or record the author's decision to add it. `tools/audit_scene.py` with
`"require_concept": true` fails any model whose entry names no concept source
and is not listed in `invented` with the author's reason. Render again after
the fixes and repeat until no finding remains open. Show the review file with
the mock-up sheet so the author reads the findings already settled.

### The groups of neighbours pass before the whole scene

A scene has natural groups: a shelf's props, a tool board, a shop front, a camp
fire with its seats, a stretch of river bank. Give each group its own close
mock-up at true size, in the clay pass for placement and then in the planned
light from the camera that judges that area, and put the group in front of the
author before the whole scene. The group checks relative size, contact, spacing
and front-to-back order, and its place in the concept picture: an item the
concept draws in a corner, on a sill or beside another item is mocked there, not
near there, and the author's approval of the region and then the full scene
fixes the final placement. A move forced by a measured clearance is recorded as
a departure for the author to approve. A group that passes both its clay and lit
reviews is not re-checked in the full mock-up; a group that fails is fixed
there, not in the scene review. Record the group, its items, its camera and its
approval beside the item list. Every one of these mock-ups is a low-fidelity
render: rough meshes at flat albedo, never a reference picture. The reference
that feeds a mesh run is drawn separately, at high fidelity, with the item alone
and whole in neutral light.

### A stand-in is a low-fidelity model of the real one

Build each stand-in in Blender from the mesh it stands for: the same envelope,
origin, mount and facing, with the polygons and the texture detail removed.
Do not use a flat card for a solid piece, an arbitrary cube for a shaped one,
or a different origin convention from the finished model. The mock-up's whole
job is to test the real size, place, contact and clearance, and a stand-in
whose origin or bounds differ from the finished model tests a different
object.

An anchor test alone misses real faults. A bench a few centimetres deeper than
its signed depth crosses a reserved zone, a decal turned across its wall stands
edge-on as a blade, a chair reaches into the wall, and a hanging prop placed at
ground height stands buried, while every anchor is inside its zone. These show
only when each placed mesh's real box is measured against the walls, the ground
and the reserved zones.

Then audit the placed stand-ins by their real bounds, not their anchors:

- Measure each mesh's world box from its bounds and node transforms in the
  exported file, and check it against the wall planes, the floor and every
  reserved zone.
- Fail any overlap above 0.1% of the smaller box between two placed boxes
  unless the pair is declared and signed.
- Declare what holds every item. Fail the audit when the declared support is
  not what its geometry rests on or touches, and when an item is held by
  nothing.
- Declare each wall item's mount face and allowed recess. A raw wall-plane
  test fails brackets, back plates and recessed pieces that correctly sit
  inside the wall while nothing visible crosses the surface.
- Every placed item makes direct contact with the surface it rests on or hangs
  from: wall, floor, table top, ceiling or another item. Measure the model's box
  against the local drawn surface, not a nominal plane, so a rough wall, a
  recess or a niche is judged where it actually is, with a 2 mm gap tolerance
  and a 20 mm penetration tolerance, and fail a larger gap or a deeper crossing.
  An item that
  deliberately does not touch declares its support and reason (a suspended
  fixture meeting its cable or ceiling, a decal, an embedded fixing), and the
  audit fails an undeclared float. Measure the box, because a gap reads as a
  floating prop and a deep crossing buries the mount.
- Declare the signed pieces that may enter a reserved zone, with the reason,
  and fail the audit on any other entry.
- A fixture whose direct light must stay off the focal object gets its range
  set below the measured nearest point of that surface, and a test holds it
  there. A range that only looks right washes the focal surface and defeats
  the light plan.

A proxy costs minutes and no credits; a wrong size or a flat light found after
a model, a bake or a texture pass costs a rebuild. Studios work the same way.
Bethesda proves each modular kit without textures before its greybox (Burgess,
GDC 2013). Naughty Dog lights its block mesh early: its lighting artists
"block in lights and mood while we are still solving the space". The Chinese
Room's concept artists paint over the blockout imported into the engine.
Environment artists move a mannequin through the blockout to check scale. The
mock-up is the scene's blockout, and the light pass runs on it.

### Confirm the scene with the author before and during the mock-up

The author confirms the scene twice before either sheet asks for a signature:

- **Before the build.** Send the author, in plain words with the concept crops:
  the full item list, each item's purpose and each `by design` absence; the
  story of each side of the scene; the focal object at true size; the planned
  light pools and fixtures; and every open choice. The author says which items
  and groups are wanted and which light reads are right; record the answers in
  the sheet. A stand-in the author did not ask for wastes the pass, and a
  missing group makes a side read empty.
- **While it is drawn.** Show the author the engine's renders from every
  judged camera and from above as soon as each exists, one view at a time,
  with the plan. Ask what reads empty, wrong, missing or too lit; record each
  line with its view and item; make the change and re-render. The author sees
  the scene first here, not at the signature.
- **At each signature.** The placement sheet records the layout decisions and
  the lit sheet the light decisions; a later change carries a recorded author
  decision.

### Play metrics

- **Fix the sizes every later piece must respect:** the door openings, the
  narrowest walkable width, the clear floor the activity needs, the camera
  paths and their clearances. One studio fixes one door size for the whole
  game and makes the narrowest walkway at least two character widths
  (Bethesda). An activity needs its object plus the room that people use
  round it: a workbench its working side, a door its swing, a vehicle its
  turning path. Take the width from the published clearance for that activity.
- **Lay the space out from the focal object outward.** The focal object is the
  centre of the judged frames, so the space between it and each side decides
  what that side can hold. Where a view has no single object, as in a
  landscape, lay it out from the sight line to its main landmark.
- **Test the metrics now.** Changing them after the art pass is costly (The
  Level Design Book).

### Reserve the zones something else owns

Some space in a scene is not yours to fill. It belongs to a player, a camera, a
door or a fixture, and an item placed in it is misplaced even when one frame
looks fine. A coil of rope inside a display space, a prop under a camera path
or a crate inside a door swing all pass their own renders and still
break the scene.

List the reserved zones before placing anything:

- Each display space that a player or the author fills later, from its floor to
  its head and across the whole surround, not only the piece's envelope. A hook
  above the clear height still blocks the picture.
- Every camera's path and the drop of any hanging fixture, walked from each
  camera stop.
- Door swings and the clear floor at each door; the path of each vehicle.
- Each light fixture's own extent and the cone it casts.
- The sight line from each judged camera to the subject it judges.

Then keep a placement table, one row per item: its home spot in the scene's own
coordinates, the spot the picture puts it at, its clearances to its neighbours
and to every reserved zone, and the camera that judges it. The builder writes
the table; a reviewer who placed nothing re-derives it from the pictures and
compares. A row with no measured clearance fails.

Assert the table in a test over the scene data: every placed item matches its
signed row within 1 cm and 1 degree, no `by design` item is in the scene, and no
item's anchor lies inside a reserved zone, at any height, with one test per
zone. The anchor is the first test, not the last: a wide item's real box can
cross the line while its anchor is clear. Measure each placed mesh's box from
its geometry and transforms as well, and fail on any unsigned entry (the
stand-in section above has the method). Check the drawn result in the target
engine too. Then walk the whole item list against the table in one pass, nearest
first, and walk it again after any rebuild, new prop or change of a zone, camera
or light. Misplacement returns with the next placement, not with the item that
failed before.

### The light pass on the mock-up

The light pass runs only after the clay placement is signed, on the same
stand-ins now lit by the planned fixtures.

1. **Grey, to judge the light alone.** Bake with every surface at a grey of
   sRGB 128 (linear 0.21). Switching the shader to grey over a coloured bake is
   not the same: the map keeps the coloured bounce. With one albedo
   everywhere, a luminance ratio in the frame is an illuminance ratio.
2. **A value pass:** bake again with each surface class at its planned albedo,
   the proxies' own values.
3. **A hue pass:** flat colours sampled from the concept on the same surfaces,
   to test the palette under the planned light. They are placeholders; Stage 2
   replaces each one with a calibrated albedo, because a colour picked from a
   picture holds the picture's light.

Check the read on the value pass from every judged camera by squinting,
blurring and a greyscale view: the focal surface is the brightest large shape,
and the scene falls away from it. Check it again after every later art and
light pass.

Preview bakes are free to repeat. Epic's preview builds "do not do a very good
job" of occlusion, so judge the rig on a preview and the contact detail on the
production bake.

**The light gates,** before the author signs the lit sheet, measured by the
[metric contract](#measure-by-one-contract) from every judged camera on
matched framing ([Stage 5](#compare-like-with-like)):

- **Region values.** The lit wall or face, the darkest area, the ground beside
  the focal object, the ground at the front of the frame and the shadow under
  the focal object, and outdoors the sky and the sunlit and shaded sides, each
  in display stops against the focal surface, read on the value pass, where each
  surface carries its planned albedo as the concept's do. Each sits within 0.5
  stop of the concept's value. A band is adopted only after its controls: every
  concept view passes it, the known flat renders (an even fill, the ambient term
  raised until it carries the scene) fail it, and it survives the photograph
  test in [craft](craft.md#cheap-tests-before-you-trust-the-plan). The
  whole-frame key-to-median ratio is reported, never gated: it ignores where the
  light is, and an opening or a lit niche can set it.
- **The activity's own lighting standard,** where the place has one (a sports
  field, a workplace, a road), as an illuminance check in a unit test, not as a
  ratio on a picture. One example: the standard for tournament pool tables asks
  for at least 520 lux at every point of the bed and at least 50 lux around it.
  It sets two minimums, not a ratio between them.
- **The light rules below,** each with its own check.

Every light judgement names its capture mode: a display capture under the
locked tone curve with neutral post, or a linear capture with tone mapping and
post off.

### The light rules

Study these before tuning, because a fill-lit scene cannot be rescued by
surface detail. They hold indoors and outdoors: outdoors the key is the sun, the
moon or a lamp, and the sky is an occluded source like any other.

1. **No constant, unoccluded ambient term.** Epic's words: "Avoid ambient
   lighting! Ambient lighting like the Ambient cubemap adds a constant ambient
   term to your level, which reduces contrast in indirectly lit areas." The
   same page asks for "high contrast between the directly lit areas and
   indirectly lit areas", and asks that the dark areas are not "completely
   black, but still have detail noticeable". Lightmass keeps an environment
   colour for the rays that miss the scene, which is an occluded source. What
   the rule forbids is a constant term that reaches every surface whatever
   stands in the way. The page's line that a good scene "should look flat and
   boring in the Unlit view mode" is about albedo: mid values near 0.5 let the
   light show, and dark values near 0.08 hide it.
2. **Motivated fill is allowed.** Studios add fill and bounce lights freely,
   each with a believable source and direction: a lit floor, a fire, a window.
   A Naughty Dog lighter adds fills and bounce only "to compliment the key"; an
   environment art director says seniors add "fake invisible rim, fill and
   bounce lights". Shape or occlude each fill, and turn off its specular when
   it is faint. Naughty Dog's lead level lighting artist: "It should never
   look like unnatural lights are placed anywhere, e.g. a light coming from an
   unseen source." A light in the bake with no fixture to explain it is a
   fault. Fix a brightness shortfall with a motivated source, the shape of the
   space or the exposure, never by raising a constant term.
3. **One tested conversion from physical units.** Live and baked lights share
   one conversion from lumens and Kelvin to the engine's values, and a unit
   test proves it: one light over a white plane, the engine against a path
   tracer, at five distances, within a quarter of a stop.
4. **The light-map strength is pinned to its physical value,** with a test
   that holds it within 5%. When the map reads wrong, fix the bake or the
   conversion and leave the strength alone.
5. **Light the areas the light plan marks lit, and only those.** Each wall area
   the plan marks lit gets a motivated source close enough for the gradient the
   plan asks for: a point source's light falls by about 2.9/d stops per metre at
   a distance of d metres, so about 2.9 stops a metre at 1 m, 1 at 3 m and 0.5
   at 6 m. Add bounce, which is nearly even, and a wall far from every source
   reads as an even wash. Areas the plan marks dark get no source. Sunlight does
   not fall off across a scene: outdoors the gradient comes from shadow, sky
   occlusion and haze. A small source casts no shadow when no judged view would
   show it.
6. **Bake the static shadows of small fixed objects.** A frame, a shelf or a
   lamp on a wall casts a shadow line about a centimetre soft: a 15 cm shade 0.5
   m away, over an object 5 cm off the wall, gives a penumbra of about 1.5 cm.
   Bake those shadows into their light group at about 0.75 cm a texel on the lit
   patches, two texels across the penumbra. Keep runtime shadows for what moves.
   Elsewhere a light map of a few centimetres a texel holds indirect light well.
7. **Openings show the outside in the same units and exposure.** A sky or a
   lit street through a door is a source in lumens or nits under the scene's
   exposure, not a picture tuned by eye; where the concept shows a brighter
   outside, the sky reads brighter than the floor inside.
8. **Split a number into its sources before changing a light.** Capture each
   light group alone, each bake pass, the fill and the emission, at the fixed
   exposure in linear mode, and record the share each gives to the focal
   surface and to each wall. Every light change cites that table: the source,
   its share, and the number the change moves. Without it the easiest control,
   a fill or an ambient term, gets turned again and again while the real
   fault, the shape of the space or a missing fixture, stays.
9. **Store a direction where normal maps must shade.** Unity's docs say that
   non-directional light maps "don't work with normal maps". Store an ambient
   colour plus one direction per texel, as The Last of Us and Call of Duty
   did, and pass it to the material. The limits: only the directional part
   follows the normal map; the direction jumps at shadow edges and needs a
   filter; and direct light can stay live instead, so normal maps get real
   direct shading. Unity's manual says its directional mode "uses twice as
   much texture memory as Non-directional mode"; in general the direction
   costs as much again as the radiance when both use the same bytes a texel.
10. **Seat every prop with several effects together.** Use a shadow from the
    key light, sharp near the contact (a baked shadow, a runtime shadow map or
    contact shadows); occlusion of the indirect light (baked occlusion in the
    floor's light map, and screen-space occlusion for what moves); specular
    occlusion, so a cubemap does not glow in the gap; and, for a wall object,
    a light above it. Apply ambient occlusion to indirect light only. The
    [small shadows](techniques.md#shadow-and-contact) in joints and cracks (S5)
    are the exception: they come from the material's own occlusion map and the
    light's direction. Unreal
    offers distance-field occlusion as an option for moving props: it is
    "fully dynamic" and "can be used with precomputed lighting". Static props
    rest on "precomputed lighting to make objects feel grounded", with contact
    shadows.
11. **One light regime per prop, chosen by size and shape.** Large, concave or
    self-shadowing objects go in the light map. Small, convex objects take
    probes and still cast into the light map (Unity, Call of Duty). A Naughty
    Dog lighting artist's own rule of thumb splits by the main character's size
    instead: larger geometry gets a light map, smaller geometry gets
    vertex-baked light. Never neither, and never a shaded copy at a different
    density from the surface it stands on: keep neighbouring light-map densities
    within a factor of 2.
12. **A baked light map carries diffuse light only; metals need live specular.**
    A metal with metalness near 1 has almost no diffuse response, so a metal
    object in a light-mapped group loses its sheen and reads flat or black,
    however bright the bake. Keep specular-dominant surfaces, such as
    polished or brushed metal, glass and glazed ceramic, on live light with a
    reflection probe or environment reflections, or give the object a material
    path that keeps those reflections while the rest takes the map. A metal
    that must sit in the baked group gets its own live fill and reflections,
    with the reason recorded. Judge it at the scene's camera against its
    material reference: the highlight shape, roughness variation and bevel
    highlights are the tell, not the mean brightness. A file format's default
    is not the material's: some formats treat a material that names no
    metalness factor as fully metal, while a lit surface normally starts
    dielectric. Code that rebuilds a material for the bake must state the
    effective metalness itself, taking the dielectric value unless the source
    names a factor or the object keeps live reflections, rather than inherit
    the format's default; otherwise every prop in the baked group can draw
    black through the map. Check the rebuilt material, not only its texture,
    with a test.
13. **Every visible surface declares a light regime, and the scene proves it.**
    A surface takes one of four: the baked map, its own glow, the sky outdoors,
    or an unlit draw. A surface with none draws black, and a scene is not
    finished while one does. Make the scene report every placed object and the
    table that declares no regime, and fail a test on any of them; keep a
    registry-level test that fails an object with no regime, with the objects
    still owed the bake in one list that may only shrink. Fix a missing
    regime by lighting the surface or adding it to the bake, never by naming
    its black a look.
14. **Fidelity and photorealism decide dark materials.** A material that is
    dark by default is not therefore right for the scene. Judge it at the
    judged cameras and lift it with fill, a retuned albedo or exposure until
    it reads as the real thing does; where the right look is not clear, ask
    the owner. A black silhouette in a scene that shows its neighbours is a
    defect, not a mood.
15. **A wash close to geometry is unshadowed, or moved.** A shadow-casting
    spot close to a curved surface draws shadow-map acne: hard black shapes
    on lit rails, spindle tops and other rounded forms, which read as a
    material fault and are not one. Make the close wash cast no shadow and
    let the bake carry the object's occlusion, or move the source far enough
    that its shadow map resolves the curve. Read the pattern and the source's
    distance before changing the surface.

### A calibrated map stays fixed; new surfaces get their own page

When the shell's light map is approved and the surfaces it shares it with are
still changing, split the bake by surface class: the shell (the room, the
facades, the terrain) keeps its calibrated page, and the props that take the
bake pack into a page of their own, sized to what they need. Both pages come
from the same bake scene and the same compose settings, so the lighting agrees
across them; the material path binds each surface to its page, and the tests and
audits cover both. The gain is that the approved look never moves, density is
not traded for space, a prop cannot overflow the shell's page, and a prop page
bakes in a fraction of the shell's cost. The cost is one more texture pair and
binding, and two pack, bake and compose runs to keep consistent; weigh that
against a single shared page and record the choice. A page is a unit of change,
not only of space.

### Fidelity sets the density; the page count is a cost, not a limit

Set the texel density a surface needs from the judged cameras, not from the
atlas: a light map carries smooth indirect light, so past a few hundred texels
per metre extra density stops changing the drawn result. Then split into as many
pages as the density needs (two is not a target), splitting by surface class
rather than per object, and count every page against a stated budget: a
full-size page is a fixed texture-memory and download cost for the whole scene,
and the bake, pack and compose runs multiply with each one. Below the budget,
split to keep the density; above it, lower the page size, move the closest
surfaces to a finer detail pass, or reduce samples, never coarsen every surface
to fit one page. Record the chosen density per class, the budget and the pages
against it in the scene's own notes.

### Select every light-map UV set by name, and keep one

A source model can carry more than one second UV set: an older light map's, a
decal's or a previous bake's. A packer that creates a new light set without
removing the old ones, or a bake that takes the second layer by position, maps
surfaces through the wrong coordinates and fills the page with the wrong layout;
the result reads as blotches or bright patches and costs a full rebake to find.
Strip every non-texture UV set before creating the light set, keep exactly one
named light set, assert the pair at pack time, select it by name in every bake,
mask and export step, and switch the other layers' render flags off, comparing
by name, never by object identity, which a scripted API may rebuild on each
access. Have the bake prove it: after the first pass, compare the share of the
page it lit with the packed coverage the packer recorded, and stop when the
light reaches far beyond it. The exporter takes its object list from the packer,
so the two can never disagree about a source. When an exporter reads vertex
buffers directly, it decompresses an optimized source first with a lossless copy
that keeps node names and vertex order; the runtime keeps the compressed file,
so the picture the author judges is the one that ships.

**The light atlas never shares a material map's UV set.** A material's colour,
normal and roughness maps read one texture coordinate set, and the light atlas
owns another. Audit every material before the bake and remap any map that reads
the light atlas's set: a map bound to those coordinates is drawn through the
atlas's layout and returns the wrong texels. The atlas is separate data, and a
bake that overwrites a material map's coordinates corrupts the surface.

### A decal bakes with its shadow off

A flat decal, stain or wear patch that dresses a surface sits in that surface's
plane, so as an occluder in the bake it would cut the very light it should
receive; leaving it out leaves a dark patch. Bake it with the surfaces, on the
page that carries them, with shadow casting turned off for that mesh: it takes
the light and casts none. Do the same for small placeholders that stand in a
surface's plane. A decal with no light regime of its own is a dark patch waiting
to happen.

### An overlay that draws live stays out of the bake

A glass pane, or a decal built as a separate object for look, can sit in front
of a baked surface without belonging to that surface's material. Take it out
of the bake scene with an explicit flag that the exporter reads, for example
`bake: false`, and list it in the scene's notes as a live overlay. An
unmarked overlay enters the baked scene, casts or receives light, and shifts
the bake under and around it. Choose per object: a decal that dresses a
surface belongs to that surface and bakes with its shadow off, as above; an
overlay that must stay separate draws live and is excluded.

### No black surface: check the object, the material and the drawn frame

A black surface is a defect unless the reference frames show that surface dark,
and the expensive way to find one is after the production bake, where the fix
costs a rebake. Find it before any light is traced, in this order, and each gate
catches what the previous misses. First read the model files: an unpainted
proxy, a near-black colour with no texture, a metal (which a light map cannot
light) or a transparent material is visible from the material table in seconds.
Then draw the scene live-lit by its own sources at the judged cameras, with no
bake, and look: black parts show at once, because nothing about them depends on
the bake. Then run a quarter-density preview bake and audit its frames: a
connected near-black region whose ring is lit is a hole in the light, not a
shadow; keep a recorded allowance of legitimately dark surfaces per camera and
let it only shrink. Only sources that pass all three reach the production bake.
Every drawn object must also declare a regime (map, glow, sky or unlit), and
every baked material must be dielectric with its environment off or metal with
its reflections kept; both are code rules with tests, and both cost nothing when
they fail.

**A dark face is not automatically a bake fault.** Sample the colour map and
the normal map before blaming the light. Painted shading stays dark through
any bake, and a carved crease stays dark because its geometry turns it from
the light, so measure the albedo and the shading first. Only a face that is
bright in both maps and dark in the frame points at the bake.

When a black surface reaches a drawn frame, isolate the cause before any
other change. Swap the colour map for a plain colour: if the black goes, the
map carries it. Turn the light-map direction off: if the black goes, a stored
direction deletes the light. Raise the radiance floor: if the black goes, the
map holds a zero. If the mark is flat and the page outside the islands is
clean, check the face's light-map UV area: a collapsed light UV samples one
texel across the whole face and draws a flat dark mark, so repair the light
UVs after the optimize pass. Record the test and its result with the fix.

### Every texture carries a gutter

A game texture packs its UV islands close together, and mip filtering reads
across the gaps: with a black background between islands, the smallest mip
levels bleed black into every seam, and a thin part or a crate's edge shows dark
bands at play distance. Padding is part of the texture: fill every unused texel
of every page from its nearest island, until no unused texel is left, and make
the fill before encoding, because a codec cannot invent what the image does not
hold. A fixed ring around each island is not enough: at the lower mip levels the
filter reaches the page's black background, and a lit surface then draws a thin
black band along the island edge. A power-of-two resize or a block codec can
widen a seam that was already thin. Bake a margin when the maps are authored,
pad the exported texture, and check a close-range render of a UV-seamed object
before a model ships. A texture audit that judges only mean colour misses this
class; look at the seams. Measure each page's remaining pure-black share and the
gutter around each island; fill every gutter and report its width before
shipping. A report's gutter share is the area outside the islands, not a measure
of black; read the pad tool's pure-black and near-black shares on their own. The
gutter is also the map's border, so a UV coordinate that passes 0 or 1 samples
it and draws it as a line across the surface. A re-unwrap, including an
optimizer's own, can put a panel's range across the edge: a u range of 0.82 to
1.18 wraps across the border and draws a hard dark line down the panel. The fix
belongs on the model: repoint those prims at a plain UV accessor over the safe
square of the same texture, 0.02 to 0.98, and leave the compressed geometry
alone. Before blaming a light or a bake for a straight dark line, read the UV
range against the texture's border: a border fault shows in every frame at every
light.

Padding removes black only between islands. It cannot change a texel inside
an island. A black surface on a fully padded page is painted shading inside
the islands, so padding it again cannot remove it. Read the colour map's dark
content against the reference: a page that reports no black outside its
islands can still paint an object's legs black. Lift generator-baked shading as
a recorded build step, as the Stage 3 rule says, and leave a material the
reference shows dark, such as soot, iron, asphalt or slate, at its
measured value.

Padding must cover every variant that ships, not only the ones an optimizer
rewrote: a batch that pads only its own exports leaves the direct exports'
gutters intact, and each shows as a hard black patch wherever a seam falls. Gate
the export on a per-image measure of pure black outside the islands, and measure
the gutter around each island. Ship nothing while any image's after-pad black
share is above zero; the report's numbers decide, not how the surface looks at
one camera. Name the padding tool and its report in the project's notes.

### Mips, filtering and alpha masks

Mip maps and sampler settings decide whether a texture holds its detail at
distance or shimmers. Audit them on the files and on the material slots, not
on the albedo alone.

- **Every compressed texture carries a full mip chain.** Check each file's level
  count and payload (`levelCount` in KTX2): every level down to 1x1, no missing
  level, no truncation. Embedded PNG or JPEG images take engine-generated mips;
  verify that they do. Judge the chain by its levels and payload, not by the
  albedo's black share.
- **Set linear magnification and linear mip filtering.** Every material texture
  slot uses linear magnification and linear filtering between linear mips
  (`LINEAR` and `LINEAR_MIPMAP_LINEAR` in glTF). Fail nearest magnification,
  minification without mips, and a missing sampler. Record every omitted sampler
  and the wrap value it relies on; in glTF, wrap defaults to `REPEAT`.
- **Request anisotropy on slanted surfaces.** Surfaces seen at a grazing angle
  shimmer without anisotropic filtering. A glTF sampler has no anisotropy
  field, so the value comes from the engine loader. Verify that the loader
  exposes an anisotropy option and that its default is not off. When the
  engine has no option, record it as an engine requirement or a known
  limitation, not as an asset fault, and state the quality preset's cap.
- **Check alpha-mask coverage under mips.** If a material uses alpha mask or
  cutout, check the mask coverage at every mip level. A mask that thins or
  vanishes at lower mips changes the silhouette at distance.
- **Keep light maps valid.** A two-level light map holds radiance at level 0
  and direction at level 1 at half size. Apply padding in memory and check for
  a mip or level defect before approval.
- **Report the audit numbers.** Count each used texture's chain, each material
  slot's filters and wrap, and each material's alpha mode. Compare the result
  against the gates for mip chain and sampler filtering.

### Light every display space from the top

A display space, such as a shop window, a museum case, a lit niche or a product
plinth, holds items that change, so its light cannot be painted into what stands
there; it belongs to the space. Give each recess one visible strip under its
head and one bright spot standing at that strip, aimed straight down the back
lining to the floor, wide and soft-edged, with shadows off. The spot's place
does more than its power: a source set behind the back panel is 0.2 m from the
head and 2 m from the floor, so the light dies at mid-height and the recess
reads black below it, while the same source at the mouth keeps those distances
within one order and the wash reaches the floor. One source is enough: a second
spot that washes the same lining lights it twice and fights the first, so it
goes. Give display spaces of one kind the same arrangement, so an item that
moves between them meets the same light, and include the source in the bake so
its bounce is in the map. A recess lit only from outside reads black inside and
cannot show whichever item later stands in it. An open plinth has no head: hang
its source above it, out of the judged frames or as a visible lamp.

### Rebuild a model's materials once, never once per placement

A renderer's material table is a fixed resource. Rebuilding materials for every
placement of the same model spends it once per copy, and a scene that looked
fine grows past the limit the moment every prop takes its bake, and the failure
is a whole-scene one, not a warning. Key the rebuild by the model's own file:
placements that share a model share its materials, textures and shader. Count
materials when props are added, and when the table fills, share what repeats
before reaching for a renderer setting: a material table, like memory and draw
lists, is a budget that a scene either stays inside or fails on.

### Hold the live scene to the look frame it was chosen from

A look is chosen by comparing candidate frames, and the live scene drifts from
the chosen one as the shell, its bake and its props change. Keep the chosen
look's own frame and compare the live render at the same camera with it,
numerically: mean luminance and the tonal histogram, not an impression. A large
gap is a global problem, and the global controls (exposure first, then the
calibrated map share and the rig scale) are what correct it. Do not tune a lamp
while the whole frame sits off its chosen exposure; the local fix then fights
the global one, and the approved look is the reference that decides which is
right.

### A baked map lights diffuse surfaces only; metals keep their reflections

A baked irradiance map carries no specular response. Turning a baked material's
environment reflections off is right for dielectrics, whose light is the map,
and wrong for metals: with nothing to reflect they draw black, which reads as a
defect on a bucket, a bolt, a hinge or an iron edge. Scope the rule to
the page that carries the props: there, zero the environment for dielectrics and
keep it for metals, and hold both cases in a test. A page whose look is already
calibrated keeps the environment setting it was calibrated with, even for
metals: nearly every optimized material ships a metalness map, so switching the
environment on by map presence re-exposes the whole page and loses the approved
brightness. A page, like a light regime, is a unit of calibration. A packed
metalness map is not proof of metal: one image often carries metalness,
roughness and occlusion, and its values can mark parts of a wooden surface as
metal; keep the environment only where the surface is metal by design, and
settle a suspect material with a flat-colour render (colour map only, metal map
removed) before it ships. No material rule can read inside a texture, so the
drawn-frame audit is the check that catches what the map hides. Decide
metalness from a numeric factor the source states and the baked variant keeps,
above a recorded threshold, never from the presence of a map: set that factor
on every genuinely metal prop (a bucket, a bell, a wheel rim) and leave it
zero on wood, cloth and stone.

### Bake on the GPU; a wedged pass is retried or split

A light bake runs on the GPU. A pass that stops reporting is retried with a
watchdog or split into a smaller page; it is never moved to the CPU, where the
same pass takes hours to days for no gain in quality. The CPU path is a
diagnostic only. Record the GPU pass time beside the map so a slow run is judged
against a known figure.

### Capacity shortfalls are weighed, not defaulted away

When a pipeline limit is reached (an atlas that no longer holds the props at the
chosen density, a texture or memory budget, a bake time), enumerate the routes
before choosing one: another atlas page, a larger page, splitting by surface
class, a shared page across items, level of detail, or more time. Weigh each
against fidelity, cost and the engine's limits, choose the route that keeps the
judged look, and record the trade-off with its numbers. A fallback that silently
coarsens the map or drops detail is not a choice; it is a defect in waiting.

### A placement failure with free space is a packing fault, not capacity

When a packer reports that an island does not fit while the atlas still holds
free area, the cause is fragmentation, not capacity. Each island needs one
contiguous rectangle, and a packer that orders islands by their source UV area,
or seats them in raster first-fit order, leaves narrow gaps and then fails on a
large or long island late in the list. Order islands largest first by their
pixel area at the target density, try both orientations, and lower the density
only after that ordering is in place. Do not split the atlas or coarsen the map
on a placement failure until the ordering is right and a measured density still
cannot hold the set.

### Audit baked light for noise, not only brightness

Sampling noise in a baked indirect pass does not show in a mean brightness; it
shows as blotches on large flat surfaces at the density the props are given.
Measure it: the mean absolute difference between neighbouring lit texels of the
shipped map, and per-island variance at each prop's texel density. Keep the
shipped map under a recorded ceiling and aim for a clean target in low single
digits of 255; a noisy map is fixed in the bake (more samples, a denoise step),
or by raising the prop density on its own page, never by accepting the blotches.
Check the drawn result too: a flat prop at close camera distance must read even,
not mottled. A texture audit that judges only the mean misses this class.

### The fidelity review is a gate of scene production

Checking the actual visual fidelity belongs to the making of the scene, not only
to its tests. Before a scene or a change to one is called finished,
render it at the judged cameras and stand each frame beside its reference; judge
every visible item at the camera distance the player meets it (value, albedo,
highlight shape and contact shadow), not only whether it draws. A scene that
passes its tests but reads wrong beside its reference is not finished. Record
the frames and the judgement with the scene; this gate runs during development,
not in CI.

### Every visible source glows from its real output

A pool of light with no visible source breaks the first rule of a lit scene.
Each fixture's emissive surface takes its luminance from its light's output and
the fixed exposure. A diffuser's luminance is about its flux over pi times its
area, in candelas per square metre. Shades are translucent, with a visible bulb
where the concept shows one. Where the concept shows them, shade glass and lit
niches read at or above the focal surface, and bulb cores read at L* 85 or more.
Bloom is one small spread with no threshold, the same for every scene, chosen
once for the project and never tuned per shot.

### One colour pipeline, chosen by test

- **Choose the tone curve once,** with an unlit colour chart rendered with
  tone mapping off or neutral, and lock it for the project. Unreal says to set
  its tone curve "project-wide", not "changed dynamically or on a shot-by-shot
  basis".
- **Fix the exposure from the focal surface,** one per lighting state. Auto
  exposure that meters the whole frame brightens or darkens the focal object
  whenever the view changes. Take the starting value from a published exposure
  table for the scene's light: interiors usually sit at EV100 4 to 7, and
  daylight far above them.
- **Keep the grade, the vignette and the bloom neutral during light work.** A
  Ready at Dawn lighter keeps all post off "except exposure" until the end.
- **Measure light ratios on a linear capture,** with tone mapping and post
  off, or record the inverse curve used. A ratio read through a tone curve, a
  grade and a vignette measures all three.

### Light is read by its edges, not only by its brightness

A scene reads as lit when four things are right together. Brightness numbers
catch the large shapes; these catch the rest.

- **Points of brightness.** Every bright patch has a fixture or a reflection of
  one: a lamp core, the sun, a lit window, a fire, a specular on a rail, wet
  stone or glass. A bright patch with nothing to explain it is a fault, and a
  visible fixture that throws nothing is the same fault the other way.
- **Points of contact.** Where two surfaces meet, shadow gathers: feet, legs,
  wall bases, a trunk in the grass, a tyre on the road. Every prop is seated,
  and the floor beneath it darkens toward the contact. A prop that floats reads
  as pasted on however good its material is.
- **Shadows.** Each fixture throws the shape that its size, height and cone
  imply, with the reference's direction, length and softness. The focal object
  casts across the floor, the shades cut their own beam, windows and doors
  throw light patches, and a shadow that climbs a wall means the light sits
  below its subject. Contact and cast shadows are separate jobs: check both.
- **Reflections.** Gloss is where the scene shows itself: the floor's sheen, the
  rail's highlight, brass, glass, wet patches. Match the kind of surface the
  picture shows, and the surface reads. A glossy plane with no image in it
  reads as plastic.

**Audit the picture's shadows, not only its means.** For each judged camera,
list every shadow, bright patch and reflection in the reference picture (the
concept, the key or the final target), mark each
one present, missing, misplaced or too soft in the render, name the cause (a
lamp, a fixture, the bake, the occlusion or the geometry), and rank the fixes
by what they buy. This list finds what a mean brightness hides, such as a wall
that is dark because its light is weak, or a door whose hinge moved.

### What a flat render means

A render that is flat is almost never short of polygons. Check these in order;
each hides the ones after it.

| Symptom | Usual cause | Fix and measure |
| --- | --- | --- |
| Walls read flat, relief invisible | Baked light without direction, or normal maps too weak | Write the map's direction and pass it; measure the wall's shading range |
| Everything evenly lit, no pools | A constant ambient term or a large fill carries the scene; lit walls far from every source | Split the frame into its sources; cut the constant term; give each wall the plan marks lit a motivated source; re-expose from the focal surface |
| The visible lamp does not look like the source | The lamp's cone is aimed only at the focal object, or its glass is dark | Widen it or add a soft light for the surroundings; give the glass its luminance from the light's output |
| Props look pasted on | No contact shadow or occlusion, mixed light regimes | The grounding stack, shadows on, one regime per prop |
| Surfaces look plasticky | Flat roughness, no grime, albedo outside its band | Material standard: class band, roughness variation, wear masks, normal amplitude |
| Frame is bright but dull | Grade lifts the shadows; exposure raised to fix the mean | Return contrast: black point, split tone, matched palette |

Keep the invariants the product needs: surfaces the user interacts with lit by
one fixed rig in every look, a glare band where the activity needs one, a focal
surface that does not change with the hour.

### The light and colour key

Studios paint a production concept over the lit blockout to settle the look.
Here that paintover is a light and colour key only. Repaint the lit mock-up
from each judged camera with an image model, with the mood concept as its
reference for light and colour. The key adds no content: content parity is
still judged by the inventory, and an object, a light or a material the key
shows and the mock-up lacks is ignored, not built. The key is not a target.
The final targets are painted after parity, for finish only
([Stage 6](#stage-6-final-targets-and-verification)).

### The two signed sheets

The author marks the clay pass up and the agent changes it and renders again,
until the author signs the placement sheet. From every elevation, the
plan and every judged camera, the author checks:

- the item list, the sizes and the counts against the tables;
- the clearances to neighbours and to every reserved zone;
- each support, and each touching pair.

The placement sheet holds:

- **The item list:** every item, its size, its place and facing, its class,
  its support, and the pairs that touch.
- **The dimension table:** the size of the space; the distance from the focal
  object to each side, and whether it sits visually centred; each opening that
  must stay and each that may shrink from the concept; each hero object's size;
  per side, the object counts and places, and what is absent by design; and the
  material class and route of every surface ([Stage
  2](#choose-the-route-by-surface-class)).
- **The placement table,** one row per item, as described
  [above](#reserve-the-zones-something-else-owns).
- **The lens and heading of each judged camera.**
- **The first-view declaration:** the focal object, the interactive items
  and the near surroundings the opening camera must show, the first-frame
  budget the declared set meets on each device class, and the items staged
  to arrive after it.

With the placement signed, the light pass runs. The author marks the lit
mock-up up and the agent changes it and renders again, until the author signs
the light sheet. From every judged camera and from above, the author checks:

- the pools of light and their falloff;
- the contact shadows and the cast shadows;
- the reflections on glossy proxies;
- the view through each opening.

The light sheet holds:

- **The light plan:** each fixture's place, its lumens and Kelvin, its shade
  and its shadows; the areas that must read lit and dark; the lighting states
  and their exposures; and the activity's own lighting standard.

The signed placement table is a file that a placement test reads. Record each
signature and its date in the stage log, and every accepted departure from the
concept with its reason. A later change to a signed size, place, count or
light carries the author's recorded decision; a design that drifts without a
decision is the fault.

## Spend triangles and textures by role

Give every item a role before it is modelled. The role sets the triangle cap
and the levels of detail; the item's class sets the texture size. Decide both
with the item list, so the cost is part of the design and not a repair after
the assets exist.

| Role | What it is | Triangles |
| --- | --- | ---: |
| Focal object | The item the frame is about | 250,000 |
| Interactive | An item the player uses or moves | 25,000 each |
| Near dressing | Read closely at a judged camera | 40,000 each |
| Far dressing | Fills the scene, never judged closely | 10,000 each |
| Background | A silhouette or a distant group | 2,000 each, or a card |

The shell (rooms, facades, terrain) takes its own cap, at most 400,000
triangles. The caps are a starting division of the first view's 800,000
triangles, not a published figure, and they suit a scene that must load in a
browser: raise them for a desktop or a console from its own budget. Retune a cap
when a measured frame justifies it, and record the change with its numbers. The
scene totals bind before the role caps: in this example at most 800,000 placed
triangles before the first frame, and the device class's scene budget for the
full scene.

- **Share one level-of-detail set between copies.** An item placed more than
  once ships one set, used by every copy. Four copies of a heavy prop cost
  their triangles four times and their textures once, so report the placed
  total, not the unique total.
- **Stage the levels by play distance.** An item the player can reach within
  one metre may ship its full mesh alone. Every item beyond that distance
  ships at least two levels, and its lowest level carries the silhouette at
  the farthest judged camera.
- **An exception is signed by the author, with its cost.** A model above its
  role's triangle cap or its class's texture cap needs the author's dated
  exception, stating the added triangles, the resident and downloaded bytes,
  and the load time it costs.
- **Record the item's numbers.** The placement sheet carries every item's
  role, triangle count, texture sizes and material class, beside its signed
  row.

Set each texture's size from the pixels the item covers at the judged cameras
and the closest play distance, never from the atlas or the source map. Starting
caps for the same browser example are below; another target sets its own in the
same form:

| Class | Texture, texels a side |
| --- | ---: |
| Prop | 512 |
| Hero prop | 1,024 |
| Large surface: walls, facades, ground | 1,024 |
| Large surface with close relief: stone, the ground underfoot | 2,048 |
| Focal object | 2,048 |

The hero prop class covers the items the judged cameras read closely; the prop
class covers far dressing and background. A map above its cap needs the same
signed exception, with its resident bytes, its download bytes and the frame
that shows the gain.

## Set the first-frame budget before anything is built

Name the target's reference devices before production: one for each class that
ships, such as a desktop, a console, a phone or a browser on any of them. For
each, write the limits for download or install size, memory for textures,
pipelines, triangles, draw calls, frame time and time to the first frame. Take
them from the platform's requirements and the engine's documentation, then
measure on the device. Where the scene arrives over a network, name its speed
too. Hold the first frame to these numbers. The budget is a pass line, not a
range: the declared first view meets it, or an item leaves the first view for
the staged set with the author's recorded decision.

**A budget never removes a technique.** Meet it, here and in every later gate,
with lighter assets, levels of detail and later loading. Only the measured
[switch-off order](techniques.md#switch-off-only-at-run-time) takes a technique
off a device.

### Example: a browser on a mid-range phone

These numbers are for this one target. For another, fill the same table from its
own device.

The reference device is a mid-range Android phone of the Pixel 8a class: 8 GB
of RAM, Chrome, a 2400 by 1080 screen and the engine's low preset. The
reference network is 20 Mbit/s, with a 10 Mbit/s floor. Measure a production
build on a cold cache, over both profiles, and record the device, the network,
the engine's conditions string and each term of the load beside the result.

| First-frame pass line | At 20 Mbit/s | At 10 Mbit/s |
| --- | ---: | ---: |
| First view downloaded | 20 MiB | 10 MiB |
| Resident textures | 80 MiB | 64 MiB |
| Pipelines built | 24 | 24 |
| Placed triangles | 800,000 | 800,000 |
| Draw calls | 200 | 200 |
| Navigation to the drawn play frame | 20 s | 20 s |

The full scene, after the first frame, has its own budget: 256 MiB of GPU
textures on a phone and 512 MiB on a desktop. Never bypass the engine's
texture cap, and never raise the shared heap above its supported maximum
without a measurement that shows the reference device holds it. A texture
budget the target device cannot hold is a liveness fault, not a performance
one: the device loses its context and the frame never arrives.

Count the costs that the asset list does not show:

- a material fetch that follows its model, one round trip each;
- a file downloaded twice, such as a model read again for its material
  factors;
- textures decoded and resident before they are visible;
- pipeline compilation, at about 0.12 s a pipeline on the reference phone;
- the copy a phone keeps of each texture's texels after upload.

A model that streams after the first frame is a budget entry like any other:
count its bytes against the staged set, and count its pipelines against the
first frame only if the engine builds them there. The loading screen never
waits for a staged item.

## Stage 2: materials

Read the technique plan's surface, ground and plant rows first. They say
which masks, thickness, height and porosity data each material must carry.

The craft for this stage is in [craft](craft.md#materials-in-practice), with
texel density in practice and the detail maps.

For every surface class in the scene, such as stone, timber, cloth, leather,
metal, rock, bark, asphalt, glass and paint, fix:

- the albedo band, from a calibrated reference;
- the roughness range and what varies it;
- the normal and height detail, and its scale;
- the texel density, from the camera;
- the route, chosen by surface class.

### Choose the route by surface class

Studios choose a material's source by its surface class. The same rule stands
in this skill's main file, its README and its AGENTS file. A project may record
its own order in the dimension table, with its reason.

| Surface class | Route | Why |
| --- | --- | --- |
| Natural and irregular: stone, rock, ground, bark, moss, rough timber, concrete, plaster | A calibrated scan, edited so the scans agree in one scene | Irregular shape and colour statistics are hard to invent (DICE, Unity, Remedy) |
| Patterned and man-made: tiles, brick bonds, board layouts, corrugated metal, trims | A procedural layout, often with scanned material inside it | It must tile exactly and make variants cheaply (Remedy, IO Interactive) |
| Hard-surface props: metal, painted wood, plastic, leather | Painted over bakes from a shared base-material library | One wear language across many assets (IO Interactive, DICE) |
| Wear, dirt, damp, growth | Procedural masks over scanned imperfection layers, and decals | The placement follows the story; the texture under it is real |

A generated picture supplies look, never values. Record each material's route,
its source and its licence.

### Albedo from a calibrated reference

- **Never colour-pick albedo** from concept art, a repaint or a lit photograph.
  Naughty Dog's texture artists "can't just color pic from the image for local
  values because those surface values are altered by the light".
- **A calibrated reference** is a de-lit scan, a measured value, or a
  cross-polarised photograph with a colour chart in frame: shot in overcast
  light or shade, converted from RAW to linear, white-balanced on a grey patch,
  with the remaining light removed.
- **Edit calibrated scans so they agree in one scene.** Unity's Book of the
  Dead team and Remedy both tuned brightness and colour across their scans.
- **Compare the rendered frame with the concept, never albedo values with a
  painted picture.** Diffuse albedo looks more saturated than the material does
  in life (Activision), so matching albedo to a painting pushes it wrong.
- **Count light once.** Keep only short-range cavity occlusion in the albedo,
  bake no surface colour into a light map (a Blender "Combined" bake, or a
  "Diffuse" bake with "Color" ticked, includes it, and the engine then
  multiplies by the albedo again), and apply medium and large occlusion to
  indirect light only.

**The class bands.** Mark each material with its class, so a check can read the
band, and run the check over every source base-colour map. Values are linear
albedo, with sRGB in brackets; the measured values are material medians. A row
tagged synthesis is an estimate from neighbouring measured classes: check it
against a cross-polarised photograph with a chart before it becomes a rule.

| Class | Albedo, linear (sRGB) | Source |
| --- | --- | --- |
| Grey granite, quarry-fresh | 0.33 to 0.37 (156 to 164); L* 67.4 ± 3.5, and the source does not say whether specular is included | primary |
| Old concrete; grey plaster; clean cement | 0.24 (135); 0.22 (129); 0.46 (181) | primary |
| Oak, fresh sanded | about 0.31 diffuse; 0.35 measured with specular (185, 155, 124), chroma 21 | primary |
| Oak, weathered grey outdoors | about 0.14 diffuse; 0.18 measured with specular (122, 116, 110), chroma 5 | primary |
| Varnished wood; rough wood | 0.13 (101), chroma 29; 0.60 (203) | primary |
| Paint: mid grey; white; black | 0.37 (163); 0.75 to 0.85; 0.03 to 0.07 | primary |
| Worn asphalt; charcoal; fresh snow | 0.10 to 0.15; 0.02 to 0.04; 0.81 to 0.90 | primary |
| Grey card | 0.18 (118) | primary |
| Weathered granite | 0.18 to 0.33 (118 to 156), chroma under 8 | synthesis |
| Riven slate | 0.06 to 0.12 (70 to 98) | synthesis |
| Brown leather | 0.05 to 0.15 | synthesis |
| Rope, manila or hemp; tarred rope | 0.25 to 0.45; 0.05 to 0.10 | synthesis |
| Unbleached canvas | 0.45 to 0.65 | synthesis |
| Any other non-metal | 50 to 243 sRGB | primary |
| Metal, metallic 1 | F0 0.45 to 1.0 linear; base colour 186 to 255 sRGB | primary |

The fallback band is Unity's validator and Lagarde's chart: 50 to 243 sRGB for
a non-metal. The "30 to 240" seen in some guides is one guide's tolerant band.
A measured dark material may sit below 50; record it as an exception with its
measurement.

### The boards and the path-traced reference

1. **A calibration board,** a debug object in the scene: an 18% grey card, a
   colour chart, the scene's material swatches, and grey and chrome balls,
   under one neutral test light of known illuminance and the fixed exposure.
   The grey patches read within a third of a stop of the value the test light
   and the exposure predict. The chart patches from sRGB 80 to 231, where
   Khronos's neutral tone mapper is exact, read within a mean dE00 of 3.
   Leave out the black patch, which Fresnel lifts by about 4%.
2. **An approval board:** every material class at play distance, in the
   scene's light and post chain, beside a neutral-lit swatch, judged by someone
   who did not make it. This board is the only place a material is judged.
3. **A path-traced reference:** render the master camera in an offline path
   tracer at the same exposure and compare the high-dynamic-range values
   region by region (CD Projekt Red; Activision matched a real box, then a path
   tracer, then the game). A region that differs names a shortcut in the
   renderer: missing occlusion, an energy error in the light map, or albedo
   counted twice.

### Texel density from the camera

- **Density is fixed on the asset; the distance sets the screen's density.**
  A surface facing the camera gets `H / (2 d tan(v / 2))` screen pixels per
  metre, where H is the render height in pixels, d the distance in metres and
  v the vertical field of view. The GPU shows about one texel per screen pixel
  and reads a smaller mip for the rest, so texels above that figure at the
  closest normal camera distance are never seen.
- **Set each surface's density to at least the screen's figure** at its
  closest normal camera distance. The one studio figure is Crytek's: most
  assets at about 512 texels per metre (Crysis 3, Ryse), heroes higher and
  background lower. The 1,024 px/m often quoted is a tool manual's example for
  first-person views.
- **Check density in steps of 2.** Engines bin it by mip level. Keep
  neighbouring surfaces within a factor of 2, and touching surfaces within 1.3
  times, a house rule that may force a texture up for little gain. Keep each
  tiling material within a factor of 1.4, half a mip, of its recorded
  density, and give the focal object at least one texel per screen pixel at
  the nearest play camera.
- **The smallest readable feature** covers at least 3 texels, because block
  compression needs 3 to 4 for a crisp edge, and at least 2 screen pixels at
  the closest normal distance.
- **Every near surface has a detail layer;** one is the engine norm. When the
  surface's contrast at the play camera measures the same with the layer on and
  off, correct its scale or strength.

### Tiling scans need real-scale UVs or world-aligned projection

- A tiling scan repeats every scan width: a 2 m surface scan repeats six times
  across a 12 m wall, with every unique mark repeating with it.
- On per-plank or per-stone UVs a tiling scan breaks, because each piece shows
  its own crop at its own scale.
- Map structured surfaces, such as planks, coursed stone and trims, at real
  scale onto a tiling or trim material, then add variation with vertex-colour
  layers, height blends and decals (Insomniac, Naughty Dog, Ready at Dawn,
  Arkane).
- Where the UVs are poor, use world-aligned projection. It costs three
  projections, it shows a blend seam where the planes meet, and the texture
  swims on a moving object.
- A procedural material made in Blender must be baked for a glTF engine, which
  gives either a unique texture, at a memory cost, or a tiling one that
  repeats again.

### Get a material reference, not a concept

A concept picture is design: it settles what a surface should look like, at the
wrong scale, with invented light and no albedo or roughness values. A AAA
surface needs a reference of its own that the maps can be derived from and
measured against.

- **Choose the source in licence order.** CC0 first (Poly Haven, ambientCG)
  for generic surfaces, because it carries no tracking or resale risk.
  Megascans on Fab second, free and commercial-use friendly but forbidden to
  redistribute raw. Substance 3D Assets third, usable only inside a larger
  work and tied to a subscription. Bought kits last, for shape and modularity
  that is cheap but rarely matches the material language without retexturing.
- **Start with the free scan libraries.** The Megascans library is free on Fab
  (since November 2026) under the Fab Standard License: about 23,000 scanned
  surfaces and props, usable in any engine and in commercial work, with base
  colour, normal, roughness, AO and a separate displacement map. Poly Haven and
  ambientCG are CC0. Search Fab with its Free pricing filter, so the results are
  the free assets and no paid listing is assumed, and record the licence each
  listing shows. Check a download's scan size and texel density before judging
  it: a Megascans surface covers about 2 by 2 m at 4,096 px/m. The Fab licence
  forbids reselling or redistributing the raw assets: keep them in the private
  project, ship only derived maps, and record the licence. A download behind an
  account is asked of the owner; never enter their credentials.
- **A photograph of your own** follows the calibration steps above, with a
  scale in frame and its licence recorded.
- **Derive the maps by recorded steps, whatever the source.** Remove the light
  from the base colour, take the height, then derive the normal, occlusion and
  roughness by steps another person can repeat. Wet and dry states and the
  wear the story implies are separate masks.
- **Ask the owner when the reference is doubtful.** If you cannot tell whether
  an item's material is good enough, ask; do not proceed on a guess, and do
  not let a weak reference quietly set the material.
- **If a reference moves the heights, redo the mesh before the bake.** A changed
  height map can change displaced geometry and the light-map coordinates; that
  work belongs before the bake.

### What makes a surface read as real

A surface reads as real when the light finds something to catch at every scale
the camera resolves. The light pass makes relief visible; it cannot invent it.
**Every light map, material, reflection and surface effect is set to the
photoreal standard.** The map's density and direction, the albedo and
roughness, the reflection source, the normal and detail maps and the post
chain are chosen for high fidelity at the judged cameras, never for
convenience, speed or a flatter look. A shortcut that leaves a metal dull, a
cloth flat or a stone waxy is a defect even when it costs less.

- **Glossy focal surfaces reflect the lights.** Give a glossy focal surface a
  reflection source captured with the fixtures in it and the fill out of it,
  so its highlights show the lamps and not an even wash.
- **Lived-in layers.** Time leaves moisture or tide staining at a wall's base,
  soot where heat or smoke reach, dust in joint lines, lichen in damp spots,
  wear on the arrises, and a sheen where hands and feet pass. Each is a mask,
  and the roughness varies with it so wet and dry answer the light differently.
- **Roughness that tells the surface's story.** Most surfaces are not evenly
  rough. Vary it with the wear, damp and dust masks, and push a detail normal's
  variance into roughness in the lower mips so a bumpy, glossy surface does not
  turn mirror-like in the distance (Activision).
- **Audit before changing.** Measure the current density per material, the
  normal map's mean and high-percentile tilt, the height relief, the detail
  contrast and the colour; then write what the concept shows that the build
  does not, with where each shows in the picture. Change the item that buys
  the most per megabyte.
- **Audit the file that ships, not the source that was built.** For every
  item, name the file the registry or scene loads, its map sizes, the physical
  size those maps cover and the density that results. A model directory holds
  several resolutions; without distance switching the engine draws exactly the
  file the scene names, so the scene must name the highest-detail build, and
  any light-bake export must build from that same file. A scene that
  names the wrong file ships props at a quarter of their built density, and
  the repair needs no new art.
- **Use the free levers before new art.** Normal-map scale and occlusion
  strength are authored values, and their defaults are not neutral: a normal
  scale of 0.35 cancels fine grain at the closest camera. Check both on every
  item before rebuilding a map.
- **A baked-light set is judged by the drawn frame.** Where the albedo carries
  the scene's light, its roughness and occlusion numbers are light terms, not
  material values; only the rendered result can be trusted.
- **A material rebuilt for the bake states its own metalness.** Take the
  dielectric value unless the source names a factor or the object keeps live
  reflections, never the file format's default. A metallic surface in a baked
  group with the sky locked out draws black however bright the bake.
- **Every surface has a light path, and the scene proves it.** Report the
  placed objects and the table that declare no regime; fail a test on any.
  Check the drawn frame too: a surface reads at the judged camera, not merely
  in its own studio render.
- **Close the audit in a table.** Item, shipping file, map size, density,
  normal tilt, verdict (hold, short, weak or geometry), route and cost, ranked
  by value per megabyte. Every "short" has a change; every "hold" is recorded
  as accepted.

## Stage 3: models and dressing

Read the technique plan's plant, water, cloth, particle and distance rows
first. They say which models need wind weights, bent normals, pinned edges,
ground joins or far levels, and these are cheap only while a model is made.

The craft for this stage is in [craft](craft.md): kits, trims and tiling;
layers, blends and decals; levels of detail and bevels; and dressing a scene.

### References and models

Cut the concept into items. For each: a crop, a silhouette, its material class,
its real size from the signed dimension table, and the views the player will
see, including what the camera sees from underneath, from behind, and from the
far side in an orbit. Reference sheets are made the way [pictures](pictures.md)
says, and agree with the crop in proportion, silhouette and colour before any
model run.

Per item, in the order [blender](blender.md) gives: blockout at true size,
base shape, finish and repair, bake albedo, roughness, normal and occlusion at
the density the standard fixes, cut levels of detail, encode for the engine.

**The gate, and it is the one that matters:** render the game mesh in the
approval board's light, at the game camera's distance, at the strongest preset
that ships, and compare it with the item's crop. Silhouette overlap, colour
difference, and how the surface answers the light. A model that only looks
right under a studio light goes back.

### Lift the painted shadow in a generated colour map

A generated model's colour map can carry light that the generator painted into
it. That light adds to the scene's own light, and under a dim source the painted
dark side multiplies to black even when the map holds no black texel. The black
sits inside the UV islands, so a fully padded page still draws it. Audit the
colour map's dark content against the reference before any other change. For
example, a chair with a quarter of its surface texels below 90/255 draws black
bands; without its colour map the bands go, and lifting each texel below 90 to
90 repairs it. Request delight at generation when the model allows it, and lift
the painted shadow the map still holds as a recorded build step. Raise every
texel whose brightest channel is below a floor to that floor by scaling all
channels together, which keeps the hue and leaves brighter grain alone. Judge
the model in the scene's light after the lift, because a band from the painted
shadow shows only there.

A deliberately dark material is content, not shading. Soot, iron, asphalt
and slate take their measured value from the reference, and a lift applied
blindly changes the look the author approved. Decide which texels the
reference shows dark, and lift only the shading the generator added.

### Before lifting a tiling page, check for a collapsed light UV

A tiling page's dark content can darken a face, but it is not the first
suspect. Remove every candidate material's texture and capture again: a face
that stays dark is not darkened by its page. Check the face's light-map UV
area too, because a collapsed light UV samples one low-radiance texel
across the whole face and draws the same flat mark. Repair that with the
light-UV pass after the optimize pass, never by lifting the texture. Lift a
page only after both tests leave the texture as the cause.

### Dress the scene

- **Write the place's people and history first.** Who works, lives or passes
  here, what they do at each spot, what happened last; for nature, what water,
  wind, frost and animals did. Derive every prop from it and reject a prop you
  cannot derive (Bethesda, Naughty Dog: "Nothing is random, and everything must
  have a purpose or a cause").
- **Big, then medium, then small, in clusters, from the focal object outward.**
  Give each side that the concept dresses one large anchor first, then a few
  medium pieces, then small items in clusters with clear floor between them.
  Repeat irregularly, and keep calm areas beside busy ones.
- **Measure clearances as widths in metres,** taken from the play metrics.
- **Place decals by purpose:** one wear or grime decal for each contact zone,
  such as a door sill, a kerb, a wheel track, or the ground around legs. No
  studio publishes a decal count per area.
- **Let physics settle loose items,** then check that nothing fell through a
  support (Bethesda's own tools do this).
- **Cut in this order** when the budget is short: anything inside a reserved
  zone, items no judged camera sees, single small unique items that need their
  own model, and copies that read as copies from one camera. Keep each
  side's large anchor last, because it carries the silhouette that makes that
  side look dressed.

### Carry a stain decal in a feathered alpha

A soot or stain decal carries its shape in a feathered alpha texture, never in
a rectangular panel with a solid dark material; a panel draws a hard black
rectangle on the stone. Build one deterministic texture instead: soft lobed
noise, the alpha forced to zero at the panel's square edge, and a near-black
core. Draw it with alpha blending and a roughness near 0.9, and the rectangle
disappears into a smudge. Check the material path's colour space on the drawn
frame: a base map that the path reads as linear turns a mid-grey core brown, and
the core can need a value near black to read as soot. Measure the drawn result
rather than trusting the texture's numbers.

### Place by the signed table, then check from the cameras

Place every item at the position the signed placement table gives it, in the
scene's own coordinates, by a layout script that reads the one registry. Then
check it from each judged camera against the concept: an overlay of the concept
at partial opacity on the render, and each significant object's displacement in
pixels. Correct occlusion order and correct relative sizes matter as much as
position.

Matching a camera to a concept to start a blockout is common practice; solving
each object's place from its pixel in a generated concept is not, because the
concept's geometry contradicts itself. Use a pixel solve only where the camera
fit is within a few pixels, and only for objects on a known plane, and follow
it with the clearance and contact checks.

### Front-to-back order and relative placement

Placement is not only where an item is, but what stands in front of what. Work
the order out from the pictures and hold it, because a wrong order hides the
thing the picture shows.

- **List the order for every wall and surface:** a picture flat on the wall, a
  clock in front of it on a shelf, a bench against the skirting, a screen across
  a doorway. The concept fixes the order; it is design, not a rendering
  accident.
- **Place relatives.** A mounted item's back sits on the wall it hangs on, a
  frame is flush to its wall, a shelf stands clear by its brackets, and an item
  on that shelf stands in front of the wall and the picture behind it. Check the
  clearances in metres, and that nothing interpenetrates, z-fights or hides an
  item the picture shows.
- **Verify in depth from every judged camera.** Check each wall's mounted items
  close up, not only in the main views: nothing that should show is hidden by
  something that should be behind it, and the shadows fall in the right order,
  since a shelf in front of a picture shadows it.
- **Have an adversarial reviewer check it.** A reviewer who did not place the
  items writes the order down from the pictures, then checks the build camera by
  camera and fails any place where an item hides one the picture shows.

### Check every placed transform

A model is not placed because it is in the scene. For every item write down:

- its position in the scene's frame, its yaw and pitch, its size and scale;
- what it stands on, rests against or hangs from, and where it touches;
- its gap to its nearest neighbours and its place in the front-to-back order;
- from each judged camera, its apparent size in pixels, the angle at which its
  faces show, and which way it faces (front, handle, opening).

Check contact: no item floats above its support or sinks into it. Check
alignment: frames and shelves parallel to their walls, furniture square to the
room, parked cars along the kerb, posts vertical. Check the relation: a chair
tucked to its table, a sign behind a lamp, a crate clear of a doorway. An item
turned, scaled or offset wrongly fails the view exactly as a missing one does.

A reviewer who did not place the items measures each transform independently
from the concept and the plan and fails any it cannot reproduce. A screenshot
alone does not pass a placement. Every other scene file takes these
placements from the same registry
([Stage 4](#one-registry-for-every-placement)).

### No item overlaps another, and every item names what holds it

A placement is two facts, not one: where the item is, and what keeps it there.
Check both from the geometry, before anyone judges a frame.

- **No item mesh enters another.** The allowance is a stated tolerance, not a
  visible share: no two item meshes share space beyond it, however small or
  well hidden the overlap. A pair that touches by design is a declared
  exception in the scene file, with its reason: a rope wound on a post, a
  chair pushed under a table, a tool lying in its tray. A pair that overlaps
  without one is an accident.
- **Every item is held by something named.** Its support is the floor, the top
  of another item, a wall or a fixing on it, or a named suspension such as a
  chain, a rail or a bracket. An item floats when none of these lies within
  the tolerance stated for it, and a floating item fails the build.
- **A prop with an obvious natural support belongs on it.** Boots, crates,
  tools, sacks and coils stand on the floor or on the surface a person would
  put them on. They never hang in mid-air because the picture's depth is
  unclear.
- **Ask when the support, the touching pair or the intent is unclear.** The
  author knows how the place is used. Ask, then record the answer in the scene
  notes against the item. Never settle it by taste, and never let a derived
  support stand in for a decision the author has not made.
- **Measure wall contact over the footprint, against the nearest surface.** On
  a bumpy, carved or recessed wall, one ray from the box centre passes an item
  that the relief covers around it. Cast rays over the whole face, find the
  nearest surface triangle, and judge the face against that hit; a flat card
  must clear the relief over all of its area, not only at its centre. An
  exception may waive a standoff; penetration always fails.
- **A hanging item's support is drawn, and its loop rests on it.** A peg,
  hook, rail or rod that holds the item belongs in the scene and shows at the
  judged camera, and the loop or ring's top is measured against the support's
  top. A loop in free air is a float, and a box that clears the wall does not
  prove a round body clears it.

### No coincident surfaces or z-fighting

Two faces that share a plane fight for the depth test. A box audit cannot see
them. Scan triangles in world space after node and registry placement
transforms, and fail any exposed coincident or near-coplanar pair.

- **Fail exposed coplanar and near-coplanar triangles.** Look for pairs that
  are parallel or near-parallel, lie within a small plane gap, and overlap in
  area in that plane. Check pairs inside one model and pairs across objects.
  Box bounds miss self-overlaps, duplicated faces and partial face overlaps.
- **Test visibility from the judged and play or orbit cameras.** A pair is
  exposed when either face can be seen from a camera through open space. Cast
  rays from each camera to the overlap. Do not infer that a pair is hidden from
  its box. A pair behind a skirting, behind beams, behind a wall or below
  water is not z-fighting.
- **Double-sided materials draw both faces.** Back-to-back coplanar faces in a
  double-sided material fight even when one face points away. Delete duplicate
  and internal faces. Do not rely on face winding to hide them.
- **Build joints as butt joints.** Overlapping boxes at a joint share a face
  plane and produce duplicate coplanar faces. Cut or offset the parts so one
  face meets the other. A small normal offset of about 1 mm is the fallback
  when the source geometry cannot change.
- **Separate surfaces beyond the depth precision of the worst supported path.**
  Read the depth format in the engine's documentation. Reversed 32-bit float
  depth resolves about 1e-6 relative separation (WebGPU, and WebGL2 with
  `EXT_clip_control`); the WebGL2 path without that extension resolves about
  4e-5. Set every close gap for the coarsest path that ships. Exact coplanar
  faces fight on every path.
- **Lift decals and thin layers, or bias their material.** A flat decal on a
  host surface needs a real gap or a material depth bias set at creation. A
  blended or alpha decal must not write depth. Depth bias and alpha blend
  cannot separate coplanar faces in the same draw or material; fix that
  geometry instead.
- **Preserve light-map UVs when editing baked geometry.** A normal offset in a
  shipped file must keep every UV set, including the light-map one. Update each
  recorded source hash for the edited file, and verify bake freshness.
- **Validate the audit before trusting a zero count.** Run the triangle scan on
  a synthetic positive pair of two coincident quads and on known hidden pairs.
  It must report the positive pair and clear the hidden pairs. A spatial query
  that mixes coordinate spaces or bounds can silently prune true pairs.
- **Verify the result in frames from the judged and play cameras.** A scan is
  necessary, not sufficient. Move or orbit the camera past each repaired view
  and check that no flicker remains.

### The itemised inventory, and the loop that uses it

The content list from Stage 0 is a list of kinds. The inventory is a list of
*things*. Keep one table per judged view, beside that view's capture:

| Item | Class | Place in the picture | Asset id that draws it | Apparent size (px) | Status |
| --- | --- | --- | --- | --- | --- |

- One row per item: four coats are four rows, each coil of rope its own, and a
  rack lists the rack and every piece on it. Items under about 3 px become one
  class row rather than individual rows.
- Status is `present`, `missing` or `by design` (with the plan reference).
  `Present` needs the id actually placed and drawn from that camera; a model
  that exists only in the library counts as `missing`.
- The view passes only when no row is missing and every present row's size is
  within half to twice the concept's. The header count is not the evidence.
- Refresh the table after every model, material or placement change. A table
  older than the capture beside it proves nothing.

The reconciliation loop is the default working cycle, run after every build
without being asked:

1. Draw every judged camera at the concept's size from the built scene.
2. Refresh the inventory and measure the same regions by the contract.
3. Fix the largest player-facing gap, in the order of
   [the causes of a mismatch](#finding-the-cause-of-a-mismatch): framing
   first, then light, then content, then materials, then post.
4. Draw again. Stop only when no row is missing and every number is in band.

### One command rebuilds the scene, and every rebuild is diffed

Build the shell and the scene from committed sources with one command. No hand
edit to an exported file, no uncommitted script and no copied file holds part
of the scene. Every rebuild runs a structural diff against the shipped file:
materials, meshes, triangles per named part, the texture cap, and the bounds
of named parts such as windows and door pivots. A loss the change does not
name fails the rebuild, and a clean rebuild reproduces the shipped file's
hashes. A rebuild from an older script otherwise reverts finished work without
anyone seeing it.

### Remove what the rebuild replaced

The asset library keeps three sets and nothing else: the sources a build reads,
the current build output, and the files the client ships. After each rebuild,
delete the earlier levels, the textures whose hashes changed, tuning backups and
models no longer placed by any scene, in the same change. Keep the licence
notes. Audit the shipped manifest both ways: every listed file exists, and every
file the client loads is listed.

## Stage 4: freeze and production bake

### Freeze, then bake once

- **Freeze before the production bake.** The shell (walls, floor, beams,
  openings), every light-mapped prop and the light geometry are frozen after
  the placement and light reviews. Preview bakes before that are unlimited.
- **The bake fixes geometry, not intensity.** It records the hashes of the
  geometry and of the light geometry: each light's position, cone, shadow
  flag and group. Each group's intensity and colour is a scale applied at
  load, so a change of strength or colour is a multiplication, not a rebake.
  Horizon Zero Dawn baked its light sets apart and blended them; Unreal's
  stationary lights keep their direct part live for the same reason.
- **Break up big meshes.** A bake is never faster than its slowest object.
- **A change to a frozen source after the bake** reopens this stage, with the
  author's recorded decision. The count to watch is production bakes made
  invalid by a later change to the shell or a prop: it should stay at 0.
- **A bake keys on its frozen scene.** Record at build time the placements
  export, the shell source the bake imports, the rendered shell the engine
  draws, and a manifest of every prop source file. The bake refuses an input
  that changed after it and names the one that moved; any placement or model
  edit rebuilds the bake. Never point a bake at a fit-out or intermediate
  file where a derived scene exists: bake the merge whose UV set the shipped
  model samples, and record both shells' hashes beside the map.

### Keep each bake pass saved, and recompose instead of re-baking

Write every pass to its own file, named and hashed: the raw bake, any denoise
or firefly-removal pass, the packed chart, the direction pass and the compose.
A compose fault found later is repaired by recomposing the saved passes, not
by running the production bake again. A full re-bake is for changed geometry
or changed light, never for a compose error. Make the compose name the passes
it reads and record their hashes, so a recompose cannot pair a new pass with
an old one. Keep the pass files until the composed map is signed.

### One registry for every placement

A bake scene, a probe capture or a collision build that repeats a placement is
a copy, and copies drift. A prop left on an old wall line bakes contact and
cast light where nothing stands, and no picture of the scene catches it.

- **Every such scene reads every placement from the one registry,** or from
  an export of it, and never holds coordinates of its own.
- **A test compares each copy with the registry** and fails when any placement
  differs by more than 1 cm.
- **The bake's lights are the registry's lights.** Derive every contributing
  light's position, cone, shadow flag, group and value from the registry, and
  rebuild the list after any light decision. A copied list, or values from
  before a change, leaves the map under-baked: the engine draws the direct
  light live, so the error shows as a scene that reads dark against the
  focal surface rather than as a missing lamp. The lights that came with later
  dressing are the ones a copied list forgets.

### Tie the bake to its sources, and fail loudly

- **Record the sources in the bake:** a hash of each light-mapped mesh's
  light-map coordinates, by node name, and of the light geometry. The loader
  compares them with the scene it draws and refuses a mismatch.
- **Freshness is checked, not remembered.** Compare the hashes or timestamps
  of every input a bake, direction pass or compose reads. A valid-looking
  output file proves nothing about the age of its inputs: a compose that
  pairs fresh radiance with a stale direction writes a complete map that
  draws black where the two layouts disagree.
- **A missing or mismatched bake stops the scene.** A scene that names a light
  map, a probe set or a material package and cannot load it, or cannot match
  its hashes or its format, stops with an error and never reports ready. It
  never draws without the bake, and it never falls back to another file. A
  capture made in that state is not evidence.
- **Test the refusal.** One test removes the file and one changes its format;
  the scene must refuse in both. These are the gate's negative controls.
- **Log what each capture loaded.** Record in each capture's log the bytes it
  uploaded to the GPU, by type. A capture whose log lacks the light map's
  bytes was drawn without the map, and is not evidence for a light judgement.

### Light-map layout

- **A chart change rebuilds every payload that keys off it.** Radiance and
  direction are one pair, both indexed by the packed chart. After any
  repack, re-run the direction pass and the compose, not only the bake. Make
  the compose refuse a direction input older than the raw bake or the packed
  scene.
- **A downward direction is a blackout, not a subtle error.** The engine
  multiplies the baked light by the direction, so a direction that points
  away from its surface deletes the light there. A direction map from before
  a repack lands on the new islands with other surfaces' directions, and the
  surface draws holes.
- **The direction belongs to the placed object, and stays on its face's
  side.** The direction is a unit world-space vector at each light texel, so a
  prop baked in its own frame must have it rotated by the placement transform,
  or the loader must do it; a direction left in the prop's frame lands on the
  wall at the wrong angle and deletes light. The engine weights the map by
  `(1 + s·u) / (1 + n·u)`, from 0 to 2, where `s` is the shading normal, `n`
  the geometric normal and `u` the stored direction; the weight is 1 at the
  mesh normal, and a direction that is merely wrong must not blacken a lit
  face. A stored direction that opposes the face deletes light the radiance
  holds, and the surface draws a hard band independent of its texture and its
  shadows: a direction more than 120 degrees behind is clamped, and one at
  exactly 180 degrees gives 0. Where the direction build finds a vector behind
  the surface, mirror it to the surface's side; lean a near-parallel one
  toward the normal. Grazing directions do not blacken a surface, so do not
  chase them. Read this before blaming a light or a shadow for a band that
  survives both.
- **Give every triangle unique light-UV space.** Deduplicate vertices before
  charting, then pack with no overlapping charts and no zero-area or collapsed
  triangles. On a shared page, uniqueness holds across every model: two props
  that overlap sample one texel, and one takes the other's light. A face whose
  light-map corners collapse onto a line samples a line of the atlas, and the
  black patch that follows survives every change of light, probe and camera. A
  headless island pack can leave collapsed faces and overlapping corners without
  reporting failure, even hundreds of thousands of them. Detection does not
  repair: audit after packing and abort the bake on any overlap or collapse,
  listing the triangle pairs, and keep a separate repair step for an atlas that
  already failed. A repair that runs in place of the audit hides the next fault.
  Use a pack whose result is checked or a deterministic one.
- **Chart the mesh that ships, or re-project it.** Build the light chart after
  the model is simplified, or re-project the chart onto the simplified mesh.
  A decimation after the chart is built folds the interpolated UVs, and the
  folded chart overlaps where the surface is flat and visible. Verify the
  chart on the mesh that ships, not on the source before simplification.
- **Match vertices and triangles by position across a simplification.**
  Simplifiers and optimizers do not preserve index order, so a tool that maps
  or restores light UVs across a simplification step must match vertices and
  triangles by position, never by index.
- **A plane grouping cannot separate coplanar self-overlaps.** A triangle
  that still folds onto its own plane after a height-field or planar chart
  needs its own UV corners in reserved chart space. Grouping faces by plane is
  not enough, and moving a shared corner reshapes its neighbours.
- **Prove the map's effect with a blank or a switch, and clear both payloads.**
  A blank map is the negative control only when it clears both payloads:
  clearing the radiance alone leaves the direction the engine still
  multiplies in. Clear both, or disable the map through a switch proven to
  change the image, before calling the result a proof.
- **Give every object the same texel density before the pack.** A pack that
  mixes UVs from two scales lets the object measured in the larger unit take
  the page and shrinks every other object's chart. Measure each object's
  density, bring them to one value, then pack. Print a per-object density
  table and fail a chart whose objects disagree.
- **A page holds only the surfaces that bind to it.** When one class of
  props has a page of its own, remove them from the shell's page in the same
  change. Islands nothing samples still take atlas space, so the packer gives
  up its highest density (48, then 40, 32, 24 texels a metre) or fails
  outright, and the extra texels move the page's percentile normalisation and
  with it the drawn brightness. The walls and floor never lose density to
  this; the props' own page carries them, and they still import as light
  blockers so their shadows stay.
- **Bake the shell's page from the shell the shipped model was built from.** A
  merge step that re-packs the second UV set produces a layout the shipped
  model samples and nothing older does. A scene built from the un-merged
  source bakes an atlas the engine never reads, and every wall samples
  arbitrary islands as blotchy light. Before paying for the bake, check the
  scene build's reported atlas share and texel density against the shipped
  shell's figures.
- Pad charts by at least 2 texels at the lowest light-map resolution the mesh
  will use, and about 4 when the map is block-compressed (Unity; Epic).
- **State the island gap in baked-map texels at the shipped size.** A pack
  margin shrinks with the final scale, so a gap that is safe before packing
  may be below a texel after it. Hold the gap at the smallest sampled page,
  which can be half the size of the radiance page, and never rely on the
  loader's padding ring to hide a collision.
- Keep neighbouring surfaces within a factor of 2 in light-map density.
  Frostbite's preview works best with "relatively consistent texel density over
  the scene", and a prop at a quarter of the density of the floor under it
  reads as pasted on.
- **No packed chart ships a zero radiance texel.** A light-mapped dielectric
  takes no environment light, so a zero texel draws pure black. Fill every
  zero inside the chart, dilated by the bake margin, to convergence; floor any
  leftover with its nearest lit value or the page minimum; fail the compose
  while any zero remains. A fixed fill radius is not a guarantee, because a
  wider unlit region keeps its black centre, so sample every prop's light UVs
  in the shipped radiance and ship nothing until none returns zero.
- **The compose floors every texel and fills the direction outside the
  surface.** The encoder's near-black line is about 0.0024 in decoded linear
  light, between sRGB bytes 7 and 8, and a texel below it draws black at the
  scene's exposure; an encoded black still draws as a black patch. A bake
  keeps a bounce or an occluded ambient source, so the page carries light on
  its own, or it writes a calibrated per-page floor and states the intensity
  convention it uses (the map scale times the material intensity). Raise every
  page texel to at least one encoded byte above the black threshold (about
  sRGB 8) as a guard at the encoding step, and fill the direction outside the
  surface; a crevice or a face with wrong light UVs then reads as deep shade,
  never black. A renderer-side minimum is a fallback for a page that cannot be
  baked again, not the primary fix: it hides a dark page and moves every
  surface the map lights.
- Spend the map where the light changes fast and the camera looks; surfaces the
  player never sees take the lowest density (Epic).

### Bake correctness

Check these before any radiance bake is traced, and again before its output is
judged. Each one fails in a way that no light or texture change can repair.

1. **Bind every texture node to the material UV set, and refuse an unbound
   node.** Textures sample the material UV set and the light map samples the
   light set (`TEXCOORD_0` and `TEXCOORD_1` in glTF). An importer can create
   image texture nodes with no Vector input, and a bake that switches the active
   render UV to the light set then samples every texture at the light UV: albedo
   draws black or scrambled wherever it is dark in that mapping, in dark patches
   that no light-direction work removes. Bind each texture node's Vector input
   to the material UV layer before the scene is saved, refuse to bake a scene
   with an unbound node, and prove it with a DIFFUSE COLOR pass. Its per-texel
   correlation with a direct material-UV evaluation is about 1.0, with a mean
   absolute difference near zero, and solved patches, such as a flat floor, soot
   or slate, match the material values to rounding. This is the first check of
   any bake scene, before any radiance bake.

2. **Store incident E/π, and keep the material's specular share in the
   interreflection.** The DIFFUSE INDIRECT pass stores incident E/π with no
   primary-surface albedo, but the interreflection still uses the material
   BSDF, including the specular energy compensation and the specular reflection
   from surrounding surfaces. Measured at Principled Specular IOR Level 0.5 and
   roughness 1, the effective per-bounce reflectance is ρ×0.9862 + 0.0138, and
   a closed cube conserves the 0.0138 specular share. An energy-only share is
   not enough once the scene is asymmetric or locally bright: model a
   directional GGX lobe, or accept a material-model difference of a few per
   cent. Compare references at matched clamp, and state which albedo the bounce
   path uses.

3. **Compare estimator outputs at clamp 0 and looks at the production clamp.**
   Cycles' `sample_clamp_indirect` clamps the vector L1 form of each light
   contribution; the internal limit is three times the UI value, and 0
   disables it. Compare estimator outputs at clamp 0, compare the look at the
   production clamp, and never cross-compare the two files.

4. **Do not expect Cycles to honour a light's range.** Cycles ignores
   `use_custom_distance` and the cutoff entirely, while EEVEE and glTF
   consumers honour the punctual range. A bake that applies no range is
   therefore not a bug: carry the range in the rig description for the engine,
   and record a bake that applies one as a deliberate divergence.

5. **Mirror the live rig's shadow flag on every bake light.** A bake uses each
   light's shadow flag as the live rig sets it, and the bake-only aperture
   meshes are the only unshadowed geometry by design. A bake that makes a
   shadowless light cast darkens recesses the engine lights.

6. **Build the bake scene from the shipped page, and prove per-mesh chart
   equality.** A packed page's per-mesh light UVs are atlas slots, while an
   older scene's per-mesh UVs may hold local slots of the same islands, and a
   union mask cannot see a slot permutation. When a page is repaired or
   repacked after the bake scene was written, build the bake scene from the
   shipped page itself and check every target triangle's chart against it.

7. **Decode every reference with a program other than its writer.** The stored
   EXR holds channel-planar scanlines (B, then G, then R per scanline), engine
   frame row 0 is v = 0, and Blender's pixel buffer is bottom-up. Verify a
   full-image load in a second program, never only the writer's own reader: an
   interleaved-scanline writer and a missing vertical flip have each passed a
   self round-trip and failed conforming readers.

8. **Compare firefly replacement like with like.** Replacement is an
   asymmetric filter, so two masks with different counts bias a comparison.
   Compare raw to raw, or send the replaced-texel list with the rule's
   parameters and the raw companion.

9. **Calibrate the baker on a box with a closed-form answer.** A closed cube
   with one interior point light has an analytic indirect, the normalized
   per-bounce radiosity series. Bake a grey box, a coloured box, and a box
   whose light is off-centre, with probes at face centres and quarter points to
   expose a misplaced specular lobe, at clamp 0, and publish the analytic
   values beside the files.

10. **Gate the bake's footprint by geometry, and keep the share as a
    diagnostic.** An outside-chart hit passes when its UV lies within the
    loader's padding ring, 8 texels at the shipped radiance size and half a
    ring for the direction, plus a stated epsilon. Geometric integrity is the
    hard test: no triangle without a covered texel, and no centroid-uncovered
    area beyond recorded exceptions. Keep the flat outside share and the
    per-target table in the record as diagnostics.

### Before a baked page ships: run the gates and the debug views

A page is not finished because it looks right in one frame. Run the engine's
gates and read its debug views before the page ships.

- **The engine's gates:** the uv-audit on the light set, the padding and
  black-share gate, the light-map report, and a diff against the reference
  page. A gate that cannot fail proves nothing
  ([gates and thresholds](#gates-and-thresholds)).
- **The runtime debug views,** at the judged cameras: the light map, the
  zero-light view, the direction view and the weight view, plus a per-pixel
  probe where a face reads wrong.
- **The scene's lighting report is a gate, not advice.** A surface with no
  light path, or a shadow light too close to geometry, is a failure until it
  is fixed or declared with its reason. A warning left in the report is a
  defect the frame checks are not asked to find.

### What a new baker must guarantee

A new baker, or a replacement for the one that made the current map, meets
these terms before anyone judges its output:

- **Unique charts:** every triangle owns its own light-UV space, deduplicated
  before charting, with no overlap or collapse across every model on the page
  ([light-map layout](#light-map-layout)).
- **Linear radiance without albedo:** the page stores light only, never surface
  colour
  ([albedo from a calibrated reference](#albedo-from-a-calibrated-reference)).
- **Raw linear output:** the baker passes the raw linear float buffer to the
  encoder, never a display-encoded file. A save path that applies the display
  transform is a bake fault, even when the image is tagged linear: Blender's
  image save can display-encode an EXR that is tagged Linear Rec.709. Verify
  one texel with a known analytic value through the full write and encode
  path, and compare it to the analytic value, not to a reference file produced
  the same way; a test that compares two files from the same wrong path proves
  nothing.
- **A calibrated floor:** above the encoder's near-black line, with its
  intensity convention stated ([light-map layout](#light-map-layout)).
- **Placement-aware direction:** unit world-space vectors, rotated by each
  prop's placement, on the surface's own side
  ([light-map layout](#light-map-layout)).
- **The engine's exact file layout:** radiance rows top-down, and the
  direction at half resolution.
- **An edge-repeating padding ring:** every unused texel filled from its
  nearest island
  ([every texture carries a gutter](#every-texture-carries-a-gutter)).
- **Determinism:** the same sources produce the same bytes.
- **NaN is a failed bake:** reject the pass, never clamp it and ship it.

Passing the engine's audits is the acceptance test. A baker that cannot pass
them is not ready, however its frames look.

## Delivery

The detail, with starting budgets and how to measure each loading stage, is in
[craft](craft.md#delivery-in-practice). The first part holds for every target;
the second is for a browser only.

- **Set the budgets per device class before building,** one set each for
  desktop, console, phone and browser: GPU-resident bytes, draw calls,
  triangles, download or install size, and time to the first frame. Enforce
  them in the build's tests. The engine's documentation says how it loads,
  streams and compresses; follow it, and measure on the device.
- **Repair light UVs after every optimize pass, and before the bake.** An
  optimizer can collapse a face's light-map UVs to a point, and the face then
  samples one texel across its whole area and draws a flat dark mark. Changing
  the albedo or the light does not remove it. Measure every triangle's light-map
  UV area after each optimize pass, move one corner by one texel where the area
  is zero, and repeat until a dry run reports none. Moving a triangle's light
  UVs after the bake makes it sample light that was never baked for it, so a
  post-export repair is valid only for sub-texel rounding, or for a collapse
  that keeps the triangle inside its own padded island. A real move of a texel
  or more needs the atlas repaired before the bake, then a rebake. Padding and a
  rebake alone do not repair a collapsed face, because it still samples one
  texel.
- **Repack the light-map atlas before choosing a codec.** Charts that fill a
  fifth of the atlas waste four fifths of every byte that follows; aim for at
  least 60% coverage.
- **The engine's per-role texture maximum is a load gate.** Read the target
  engine's stated maximum size for each texture role before compressing
  anything. A texture over that maximum can pass the asset tool and fail the
  whole scene load, and the error names the texture. Measure every shipped
  texture against its role's maximum in the asset pipeline, so the check
  happens before a scene is drawn. If one is over, re-encode it from the
  pre-compressed export, such as the PNG the build wrote, never from the
  already-compressed file, where a resize decodes and re-encodes it.
- **Budget by the format each texture lands in, not by the file size.** Three
  uncompressed RGBA8 maps with full mips cost 4, 16 and 64 MiB at 512, 1024
  and 2048; block-compressed (BC7 or ASTC 4x4) they cost a quarter of that.
  Count the mips on both sides. Have the loader report each texture's GPU
  format, so a silent fallback to an uncompressed one shows.
- **Count the loading in parts.** The first thing a player sees is the loading
  screen, and a bar that stands still for a few seconds reads as a hang. Make
  each part an item the engine's loader counts, and make every stage (read or
  download, decode, transcode, upload) feed the progress display. A stage the
  counts cannot see is a stall by definition.
- **No silent gap over a second, on any device.** Measure the gaps between
  progress updates on a cold start, not only the total time, and re-measure
  after any asset change. One second keeps the flow of thought (Nielsen), and
  nothing supports a looser limit on phones.
- **Ship the parts of baked data together.** The metadata, the radiance and
  the direction are separate files fetched together; a loading test and a
  test that the parts assemble are the proof.
- **Ship only what the manifest references.** Fail the build on an
  unreferenced, missing or wrong-hash file.

### For a browser target

- **Ship bulk data as binary files beside a small JSON manifest.** Base64 adds
  a third to the download, and its decode is the slow step: on a fast desktop
  at full CPU speed, 56 MB took about 10 ms with `Uint8Array.fromBase64`,
  about 90 ms with `atob` and a byte loop, and about 2 s with
  `Uint8Array.from` and a callback; a slower CPU multiplies each. The parse
  itself is fast: a JSON file of a few huge strings parses in tens of
  milliseconds. Decode in a worker and transfer the buffer instead of copying
  it.
- **Store light maps as compressed HDR.** UASTC HDR in KTX2 transcodes to BC6H
  on a desktop, at 1 byte a texel, and to RGB9E5 at 4 bytes where the GPU has
  neither BC6H nor ASTC HDR, the format to use where nothing else exists;
  WebGPU has no ASTC HDR format. Direction maps are
  low-range data: UASTC LDR, transcoded to BC7 or ASTC 4x4. Avoid RGBM inside
  block compression.
- **A phone's page budget sits far below the page's memory cap.** A WebKit
  engineer gives 2 to 3 GB for a whole iOS Safari page, GPU memory included,
  and kills are reported from 0.3 GB. Enforce the budgets in the browser test
  suite.
- **Count progress in manifest items,** not in `Content-Length` on a compressed
  response. Animate the indicator on the compositor, with a CSS transform or
  opacity, so it moves while the main thread works.

## Stage 5: parity

Turn on the finish that the technique plan names (bloom, grade, sharpening and
lens), neutral until now. Before the measurements, [prove each
technique](techniques.md#prove-each-technique-on-the-drawn-frame) that the plan
draws, substitutes included, with an on and an off capture, or its named check.
An effect that a preset or a misspelt setting turned off leaves no error, only a
flatter picture. Next, measure the [switch-off
order](techniques.md#switch-off-only-at-run-time) on each class of device. Then
a reviewer answers the [frame checklist](techniques.md#the-frame-checklist) for
each judged view, with the views on the lowest preset beside them.

- Render the judged cameras at the strongest preset that ships, with the
  automatic quality control locked, headless, at a pinned viewport, from the
  frozen and baked scene.
- **Draw the judged frames on the real GPU,** and record the renderer's name
  with each frame. For a browser target, a headless browser defaults to a
  software rasteriser: Playwright's headless Chromium starts with SwiftShader,
  exposes no WebGPU adapter, and an engine falls back to WebGL2 on the CPU,
  where a frame can take minutes and neither its timing nor its precision is the
  device's. Launch it with the platform's GPU flags instead (on macOS Chromium,
  `--use-angle=metal --enable-gpu`), and read the renderer from
  `WEBGL_debug_renderer_info`. Fall back to software only where no GPU path
  exists, such as a bare CI runner or a VM, and say so in the report: software
  timing is not the device's timing.
- Measure each frame against its concept by the
  [metric contract](#measure-by-one-contract), on matched framing, and refresh
  the inventory.
- Hold the region values within 0.5 stop of the concept's, as in Stage 1, and
  check the light and colour against the key.
- Audit the light by its edges against the concept.
- Fix what fails in the scene, with the lever named, and draw again. A
  shortfall is never painted over.

### Refresh the served assets before a capture

An editor's asset cache or a local dev server can keep serving the asset copy it
linked or resolved when it started, so a file changed on disk is not the file in
the capture. Re-run the step that links or copies the build's public assets
before every capture, then check the served file's hash or modification time
against the build. A capture of the old file shows the old scene and is not
evidence. Where the project has a link or copy script, run it as part of the
capture command, so the step cannot be forgotten.

### Audit the placed meshes before approval

Before a reviewer judges a frame, `tools/audit_scene.py` reads the placed
models as geometry and reports each card standing in for a solid object (under
eight triangles, or a sheet thinner than 1% of its length and 2% of its width),
each pair of props whose meshes cross where their boxes share more than 0.1% of
the smaller, and every item that nothing holds. Each model names its support:
`floor`, `wall`, `suspended`, or the model it rests on. The audit checks that
declaration against the boxes and fails a `floor` item above or below the
floor, a stacked item whose named support does not meet it, and a `wall` or
`suspended` item that rests on the floor or on another item. A model with no
declaration gets one derived from the geometry, and the report says so; the
author still confirms it in the scene notes. The audit judges every box at its
placed position, so each model gives its `at` in world metres: a model audited
at the origin can never show a floating or overlapping placement, the fault the
owner sees in a frame. Paper, wear decals and distant backdrops are named with
their reason, and a built-to-touch pair is declared in `touch` with its reason.
A surviving stand-in, a floating prop or an undeclared overlap fails here,
before anyone spends time judging a frame that cannot be finished.

With `"require_connections": true` in the scene file, the audit checks how
every part is held, whatever the part is: a beam, pipe, cable, shelf, chair
leg, branch or held object. Copy each pair from the plan's
[pose and contact schedule](scene-plan.md#pose-contact-and-orientation) into
the part's `connections`: the point, the target, and one of `rests on`,
`hangs from`, `leans against`, `fixed to` or `inserted into`. An end that
touches nothing gives `free` with its reason. The audit measures each
connection on the real mesh and fails:

- a target that is not in the scene, or a point that is not on the part;
- a gap, an overlap or an insertion depth more than 1 mm out; a scene of
  uneven generated meshes states a wider `connection_tolerance`;
- a long part with an end that is neither connected nor free;
- a part that declares no connection;
- a part or a group that no chain of connections joins to the floor or a
  declared anchor, however well its own pieces fit together.

It can only judge what the plan declares. A bracket that nobody listed is
found by reading the picture, not by this check. Connections to an anchor
with no model in the scene are listed as `unmeasured`; check those by eye.

With `"require_concept": true` in the scene file, the same audit also fails
any model whose entry has no `concept` source naming the picture and region
that show it, unless the model is in `invented` with the author's recorded
reason. This keeps every placed item traceable to the approved concept and
every departure an authored decision.

This audit is not enough for surfaces. It cannot see two faces in the same
plane, duplicate faces at a joint or a self-overlap inside one model. Run the
triangle-level coplanar and overlap scan from "No coincident surfaces or
z-fighting" in world space after node and placement transforms, and validate
it on a synthetic positive pair and known hidden pairs before trusting a zero
count. Visibility must be tested from the judged and play or orbit cameras,
not inferred from boxes.

### Mock-up-to-final parity

The concept comparison does not catch a stand-in that survived, or an item
that broke while it was rebuilt. Before the final targets are painted, put the
approved mock-up frame and the final frame from the same camera side by side
and go item by item: presence at the approved size and place, production finish
(no flat-shaded or class-albedo surface, no proxy, no card outside the
background and backdrop tiers), no interpenetration, hung items square on their
mounts from two angles, real geometry for every freestanding item at every
judged angle, light on every item in a lit pool, reserved spaces free of wear,
no holes or black triangles, the focal surface's own light even across it, and
every object able to exist where it stands (supported, oriented under gravity
and its mount, clear of and scaled against its neighbours, lit and shadowed as
it would be there). A failure returns that group to the mock-up stage for a
fresh approval; it is a production defect, never a design change.
[scenes](scenes.md#the-mock-up-to-final-parity-check) holds the checklist and
the record.

### Compare like with like

A whole-frame number compares two framings as much as two looks. A
whole-frame measure may block only when the judged camera is within 5 degrees
of the concept's lens and heading; otherwise only region-matched measures
block. Match regions by what they show: the focal surface, each wall, the
floor near the focal object and the floor at the frame's edge, each named in
both pictures. A box that names a surface must cover that surface in the
picture it is drawn on; check it before trusting the number. The measuring
tool also withholds whole-frame numbers when the focal object's share of the
frame differs by more than 25%, which catches a gross framing error without
the camera fit.

### Finding the cause of a mismatch

A frame differs from its reference for some reason. Each cause below is cheap to
test, and any of them can hide the ones after it. Measure first; changing
things by guesswork is what costs the most time.

1. **Framing.** If the camera does not match, nothing else can be judged.
2. **Exposure and white balance.** Compare the frame's mean luminance, its
   black and white points, and the same figures from the target. A difference
   here moves every pixel at once.
3. **Light: direction, softness and falloff.** Compare where the shadows fall,
   how hard their edges are, and how the light drops across the space.
4. **Indirect light and occlusion.** Check whether corners, undersides and
   joins darken the way the target's do. Many engines need a baked light map, a
   probe grid or ambient occlusion for this, and many ship those effects off
   until asked. A baked map without direction leaves flat walls; a constant
   term that carries the scene leaves no pools.
5. **Material response.** Compare highlights, roughness and colour for each
   surface class, at the size the camera sees them.
6. **Geometry and silhouette.** Compare edges, bevels and proportions. A
   bevelled edge catches a highlight that a sharp one misses.
7. **Placement and scale.** Compare each object's screen position and size.
8. **Content.** Anything the target has and the scene lacks, and anything the
   scene adds that the target does not have.

Then fix the earliest cause that fails and measure again. Fixing a later cause
first hides the error and wastes the work.

[diagnosis](diagnosis.md) lists what the common faults look like and what
causes each one.

**The shape of a patch names its cause.** A hard-edged patch whose borders
follow the chart's islands implicates the per-texel lookup: the chart's UVs
against the payload's layout. A patch shaped like the world (a shadow, an
object, a wall join) implicates geometry or shadowing. Prove the lookup by
clearing both payloads or disabling the map, not by retuning lights.

### Habits that prevent most mismatches

- **Keep the scene to what the concept contains.** Every invented piece is a
  difference to explain. Where a product rule and the picture disagree, decide
  deliberately and record the departure.
- **Turn on the effects the engine offers before blaming the assets.** Bloom,
  occlusion, reflections and grading are commonly off by default, and they
  change how the same asset reads.
- **Fidelity is the default, and speed is measured.** Draw what matches first.
  When a device then misses its frame rate, follow the [switch-off
  order](techniques.md#switch-off-only-at-run-time).

## Stage 6: final targets and verification

Composition, colour, grade and the photoreal checks are in
[craft](craft.md#composition-colour-and-grade).

No final target is signed while an `engine lacks it` row of the technique plan
is open: the technique is built, or the author has signed the row with a date.

The final target for each judged view is painted from the parity render, so it
agrees with the scene by construction.

1. **Repaint the parity render** with an image model, with the mood concept as
   the reference for mood, palette and light, and the render as the
   composition reference. The repaint may change palette, light and finish; it
   may not add an object, a light or a material the render does not hold.
2. **Check the camera.** Fit a camera to the repaint's known geometry. A
   repaint that kept the geometry fits within a few pixels; one that invented
   geometry is rejected. Store the camera with the image.
3. **Keep one place across the set.** Same palette, same time of day, same
   light logic. The shots must read as one place photographed from different
   positions.
4. **Have the author sign each target,** and record it in the stage log. The
   signature answers the question an EA art director asks of a frame painted
   over a game camera: "If it looks like this when we're done, are we good?"
5. **Store the frames, the targets and their numbers** in the repository, with
   the hashes of what each was made from, and fail the build when a later
   change moves them beyond tolerance. This is what stops quality drifting
   backwards.

The original concept stays the art direction even when it cannot be reproduced
exactly. It is the reason the set looks like this place.

### Post effects in output units

Engine sliders mean different things in each engine: the same "0.1" is a
fraction in one and a percentage in another. State each effect by what it does
to the picture, and measure that:

- **Vignette:** the corner's fall against the centre on a flat grey frame, in
  stops.
- **Colour fringe:** the colour split at the frame's corner, in pixels at a
  stated resolution.
- **Grain:** the noise at mid-grey, in sRGB codes.
- **Bloom:** it spreads light from every bright point. Keep the threshold off,
  which keeps the energy, and keep one small spread for every scene, chosen
  once, for example against a photograph of a bare bulb at the scene's
  exposure.

### Blind tests

A blind test is evidence only at a size that can fail. With three artists who
only guess, the chance that at least one misidentifies the render is 87.5%, so
"one artist fails" passes by chance. A formal test needs at least 15 observers
(ITU-R BT.500); fewer is informal. BT.500 also says observers should not have
worked on the system under test, so the people who built the scene are not
observers. BT.500 is a television picture-quality method; using it here is by
analogy. Show single images, renders mixed with photographs of comparable real
places, for up to 5 seconds each, and report the observers' sensitivity (d
prime) with its interval. A test against generated concept art measures style
match, not realism. Keep blind tests for people; an image classifier is a
different test.

## What does not help

Five changes look like progress and buy little.

1. **More polygons or larger textures everywhere.** Flat light stays flat.
   Raise density only where the closest camera resolves it.
2. **Repainting targets before parity, or redrawing the concept.** Generated
   concepts do not converge, and an early target records the flatness it was
   painted from.
3. **Tuning the fill, the light-map strength, the exposure or the post sliders
   to hit a mean.** Split the number into its sources and fix the source.
4. **Chasing the concept's object count.** Dress each wall from the written
   story and one anchor instead.
5. **Small blind tests and whole-frame scores across framings.** One artist's
   miss is chance, and a whole-frame score across two framings mostly
   measures the framing.

## Measure by one contract

Every number in a scene review is computed by one contract: fixed definitions,
and a golden set of pictures with their expected values that any
implementation, in any language, must reproduce within 1%. Two formulas for the
same warm share, or for edge density, can give opposite verdicts on the same
pictures, and a render at the wrong size moves every number measured on it.

The skill's reference implementation is `tools/measure_frame.py`, run in
Blender's own Python. The golden pictures and their values are in
`tools/golden/` beside it.

```bash
blender --background --factory-startup \
  --python <skill-dir>/tools/measure_frame.py -- \
  concepts/master.png captures/master.png --regions boxes.json \
  --newer-than scene.glb --newer-than lightmap.ktx2 --json report.json
```

The first picture is the reference, a concept, a key or a final target; each
later one is a capture measured against it. The last line is `MEASURED {...}`.

- **One working width and one set of formulas.** Each picture is resized to
  1,280 px wide with its own aspect by a Lanczos-3 filter. An 8-bit picture is
  rounded back to 8 bits and decoded from sRGB to linear light. The formulas
  are in the script's header.
- **The metrics.** Tone: L* percentiles, the mean, the near-black share (below
  L* 10), the near-white share (above 90) and the median of the middle band.
  Light structure, with the texture blurred away at 2% and 5% of the width: the
  key-to-median ratio (95th over 50th percentile, reported and never gated),
  shadow depth (50th over 5th) and the spread (90th over 10th). Texture
  contrast: the spread of luminance about its own blur, in stops, where the
  blurred L* is at least 10, with a robust spread (1.4826 times the median
  absolute deviation) for dark or noisy frames. Edge share: pixels whose L*
  gradient is above 5 a pixel. Warm light sources (L* above 70, chroma above 15,
  hue 30 to 90 degrees) apart from warm surfaces (L* 20 to 70, the same hue and
  chroma). Regions: each named box's median L*, chroma and hue, and its median
  luminance in stops against the box named `focal-surface` and against the whole
  frame.
- **Display stops.** Stops on a display picture are display stops: powers of
  two in the displayed luminance, after the tone curve, the grade and the
  vignette. They are not scene light ratios, and in the dark end they
  exaggerate them. Read scene ratios on a linear capture.
- **Light sources in renders.** The colour test for warm light sources also
  catches lit warm surfaces in a render, so give the engine's emissive mask
  with `--emissive-masks masks.json`; the light-source share is then the share
  of mask pixels, and the report says which way it was read. The colour test
  serves only concept pictures, which have no mask.
- **The focal surface.** Region values are read against the box named
  `focal-surface`. When two concepts paint the focal surface at different
  lightness or colour, that difference rides on every number referenced to
  it; record it beside the band.
- **Lens.** Measure a picture's lens from the vanishing points of its straight
  edges (two orthogonal horizontal points give the focal length); checked on
  renders of known lens, the method holds to about 5 degrees.
- **Capture modes.** `--mode display` (the default) measures the frame the
  player sees. `--mode linear` measures a capture with tone mapping and post
  off, 8-bit or a float file, for light ratios. Two pictures of different
  modes are never compared.
- **Every report records** the tool, its version and formula set, the mode,
  each picture's size and hash, and the hash of every build input given with
  `--newer-than`, such as the scene, the light map and the placement table.
- **Refusals.** The tool refuses, with exit code 2, a float picture in display
  mode; a picture upscaled by more than 5% to reach the working width; a
  capture whose aspect differs from the reference's by more than 1%; and a
  capture older than any build input.
- **Framing.** Whole-frame comparisons are reported only when both pictures
  carry a box named `focal-object` whose shares of the frame agree within 25%.
  Otherwise the tool says it withheld them and compares the named regions.
- **Boxes are data.** Region boxes live in a checked-in JSON file, keyed by
  picture file name, as fractions of the frame.
- **Re-measure.** `--check report.json` re-measures a stored report. It
  refuses when a picture or a build input changed, and fails when any number
  moved by more than 1%.
- **The golden set and the controls.** `--selftest` measures the ten golden
  pictures against their values, then proves that each refusal fires. The
  golden pictures are their own controls: an even frame has no pool, a smooth
  pool is not texture, a lamp colour is a light source and a wood colour a
  surface, and a half of the frame at a quarter of the light reads two stops
  under the focal surface. The controls also prove that an emissive mask sets
  the light-source share and that a mask of the wrong size is refused. A new
  formula is a new version with a new golden
  set (`--make-golden`). Run the self-test after any change to the tool.

## Gates and thresholds

Rules for every gate:

- The threshold is written down before the measurement, here or in the
  project's own record.
- Every gate ships with a negative control that must fail: a light map without
  direction for the direction check, a capture of the wrong camera for the
  framing check, a fill-lit frame for the light gate, a stale capture for the
  freshness check. A gate whose control passes is broken, and a look gate is
  trusted only after it has blocked at least one deliberate negative-control
  change.
- Prove a test switch changes the image before trusting its result. A switch
  read from page global state inside a render worker, where that state does
  not exist, silently does nothing, and any test that relied on it proved
  nothing. Pass page state into the scene's setup data, and confirm the
  switch changes the drawn frame before citing it as evidence.
- A look gate also ships with a positive control that must pass: a
  path-traced frame of the planned fixtures, or a photograph of a comparable
  place. A gate that nothing real can pass is as broken as one that nothing
  fails.
- A re-baseline or a threshold change needs a recorded reason with the numbers
  before and after. Never move a threshold to make a failing frame pass.
- Where the source is synthesis, calibrate the value once on the first scene
  and record the calibrated value with the scene.

The Source column says who states the number. Primary: a studio, an engine
maker, a standards body or a paper states it. Practitioner: an artist's or
engineer's own write-up states it. Synthesis: worked out here from the
sources, or chosen as a starting value; the Basis column gives the derivation
and the risk.

| Gate | Pass | Stage | Basis | Source |
| --- | --- | --- | --- | --- |
| Camera fit, RMS reprojection | 4 px or less at 2,000 px wide | 0, 6 | A fit in the hundreds of pixels means the picture contradicts itself; risk: a few pixels may be loose for a close detail view | synthesis |
| Judged camera | Within 5 degrees of the concept's lens and heading; otherwise only region-matched measures block | 0, 5 | A framing gap moves whole-frame numbers as much as a gap in the light; risk: some concepts imply no buildable camera | synthesis |
| Focal framing guard | Whole-frame numbers withheld when the focal object's share of the frame differs by more than 25% | 5 | Catches a gross framing error without a camera fit; risk: a coarse proxy for the 5-degree rule | synthesis |
| Clay placement review | The author's dated signature on the placement sheet, for placement alone: the item list, sizes, clearances, supports and touching pairs; the placed-mesh audit passes before the sheet is shown; before any light work, final picture, paid run or production bake | 1 | A wrong size or place found after a bake costs a rebuild; risk: a slow author holds the work, and a derived support is not the author's decision | synthesis |
| Lit mock-up review | The author's dated signature on the light sheet, for light alone, after the clay placement is frozen, before any final picture, paid run or production bake | 1 | A flat light found after a bake costs a rebuild; risk: a slow author holds the work | synthesis |
| First-view set declared and signed | The placement sheet carries the author's dated signature and names what the opening camera must see: the focal object, the interactive items and the near surroundings, against a named reference device for each class that ships; the declared set meets that device's first-frame pass line (for a browser on a mid-range phone: at most 20 MiB downloaded and 80 MiB resident at 20 Mbit/s, 10 MiB downloaded and 64 MiB resident at 10 Mbit/s, 24 pipelines, 800,000 placed triangles and 200 draw calls); every item outside it is budgeted as staged | 1, 6 | A scene that waits for every asset puts minutes between navigation and play; risk: an opening camera that reveals an item the author left out sends a staged item into the first frame | synthesis |
| First-frame load time | Start to the first drawn play frame within the limit set for each device class; for a browser on a mid-range phone, at most 20 s at 20 Mbit/s, and at most 20 s at the 10 Mbit/s floor with the first view under 10 MiB | 1, 6 | The term model gives 20.1 s at 20 Mbit/s and 19.8 s at 10 Mbit/s from engine start, download, pipelines, scene build and one draw; risk: the device and network rates are assumptions until measured on the phone | synthesis |
| Per-class item caps | Every item ships at or under its class's texture size (for a browser: props 512 texels a side, hero props 1,024, large surfaces 1,024, or 2,048 with close relief, focal object 2,048) and its role's triangle cap; a model over either carries the author's signed exception with the triangles, bytes and load time it adds | 1, 3 | Uncapped props can take a scene several times over a phone's triangle and draw budgets; risk: a cap set too tight flattens a hero surface that the judged camera reads closely | synthesis |
| Signed placement table | 0 placed items more than 1 cm or 1 degree from their signed row without a recorded decision; 0 `by design` items in the scene | 1, 3 | One pixel at a judged camera is a few millimetres; risk: a leaning or settled item needs a recorded waiver | synthesis |
| Reserved zones | 0 item anchors or placed boxes inside a reserved zone, at any height | 1, 3 | A misplaced item still passes its own render, and an anchor test passes a wide item whose box crosses the line; risk: none beyond drawing the zones right | synthesis |
| Region values | Each region, including the shadow under the focal object, within 0.5 stop of the concept's, in display stops against the focal surface, on matched framing; adopted only after every concept view passes and the known flat renders fail | 1, 5 | A starting band that the two controls test before it blocks anything; risk: a painted concept is not a photometric record | synthesis |
| Key-to-median ratio | Reported, never gated | 1, 5 | It ignores where the light is, and an opening or a lit niche can set it; risk: none | synthesis |
| Bands against photographs | The bands hold at least 80% of held-out photographs of comparable spaces and every concept view, and fail the known flat renders, with openings masked | 1 | A painted concept is not a photometric record; risk: it needs 20 to 30 licensed photographs | synthesis |
| Framing feasibility | Every judged view has a standing point inside the space and the camera limits, with its lens within 5 degrees | 0, 1 | A view that no camera can frame can never block; risk: none | synthesis |
| Value read | On the frame at 64 px wide, blurred and split at L* 33 and 66, the focal surface is one connected region in the top band, and no larger non-emitting region is there | 1, 5 | Values are planned before detail; risk: the band edges are a choice, and a lit opening may land in the top band | synthesis |
| White point | One per lighting state; a grey card lit only by the chosen neutral source reads a* and b* within ±3 | 1 | A single chart cannot balance mixed light; risk: a warm look is chosen on purpose, so pick the neutral source on purpose | synthesis |
| Probe spacing | About 0.5 m near static geometry; 2 m and more in open space | 1, 4 | Quantum Break's probe grid | primary |
| Activity lighting standard | Passes as an illuminance unit test; the light gates give one example | 1 | The activity's own published standard | primary |
| Live-to-baked conversion | One light over a white plane, engine against a path tracer, at five distances inside the light's range: within 1/4 stop, with a falloff exponent of 2 ± 0.1 | 1 | A quarter stop is under what a viewer notices in a large area; risk: the path tracer must model the same light shape | synthesis |
| Light-map strength | Within 5% of its physical value | 1, 4 | A hand-tuned strength hides a wrong bake or conversion; risk: needs a path-traced or analytic reference | synthesis |
| Planned light falloff | Each lit wall's measured fall within 0.5 stop of the light plan; 0 lights in the bake without a fixture | 1, 5 | A point source falls by about 2.9/d stops a metre; risk: bounce flattens near walls more than the formula says | synthesis |
| Openings | Where the concept shows a brighter outside, the sky through an opening at least 1 stop above the floor inside | 1, 5 | An opening reads as a source only when it is brighter than the floor it lights; risk: a dusk or night look may want the opposite | synthesis |
| Glowing sources | Where the concept shows them, shade glass and lit niches at or above the focal surface; bulb cores at L* 85 or more | 1, 5 | A source reads as a source when it is brighter than what it lights, and L* 85 is near a display frame's white; risk: a dim, shaded fixture may sit lower | synthesis |
| Exposure | One fixed exposure per lighting state, set from the focal surface; for example, interiors usually EV100 4 to 7 | 1 | Unity's lighting guide | primary |
| Colour pipeline | Unlit chart, tone mapping off or neutral: mean dE00 1 or less, maximum 2 or less | 1 | About 1 is a just-noticeable difference; a chart tool's seller counts a camera at a mean of about 3.4 as "very good"; risk: strict for a stylised curve | synthesis |
| Non-metal albedo | Each source base-colour map's median inside its class band; with no band, 50 to 243 sRGB | 2 | Unity's validator; Lagarde's chart | primary |
| Metal | F0 0.45 to 1.0 linear; base colour 186 to 255 sRGB | 2 | Unity's validators | primary |
| Roughness | Varies over every surface, between 0.05 and 0.95 | 2 | A material-validation write-up's rule of thumb | practitioner |
| Calibration board | Grey patches within 1/3 stop of the value the test light and exposure predict; chart patches from sRGB 80 to 231 at mean dE00 3 or less, maximum 6 or less | 2 | The neutral tone mapper is exact only from 80 to 231; risk: Fresnel lifts the darkest patches | synthesis |
| Path-traced reference | Highlights within 1 stop of the path-traced frame | 2, 5 | Activision's working tolerance | primary |
| Texel density | At least the screen's pixels per metre at the closest normal camera distance; on the focal object, at least one texel per screen pixel at the nearest play camera | 2 | About one texel shows per screen pixel; risk: high pixel ratios and portrait phones raise the figure | synthesis |
| Density between neighbours | Within a factor of 2; touching surfaces within 1.3 times | 2 | Engines bin density by one mip, a factor of 2; 1.3 is a house rule that may force a texture up for little gain | synthesis |
| Tiling material density | Within a factor of 1.4, half a mip, of its recorded value | 2 | Half of the engines' one-mip step; risk: none known | synthesis |
| Scanned albedo on the board | Rendered lightness within 1/2 stop of the path-traced frame under the test light | 2 | A larger gap points at the colour path, not the scan; risk: none | synthesis |
| Detail map | Detail density at least 4 times the base, tile 0.5 m or less at a ratio that is not a whole number, albedo within about 10 to 15% of neutral | 2 | Below that the detail repeats in step with the base; risk: a visible repeat at grazing angles | synthesis |
| Smallest readable feature | At least 3 texels and 2 screen pixels at the closest normal distance | 2 | Block compression needs 3 to 4 texels for a crisp edge; risk: temporal anti-aliasing blurs a little more | synthesis |
| Mip chain | Every compressed texture has a complete mip chain to 1x1 with every level present and no truncation | 2 | Missing lower mips sample black or one texel and show bands at distance; risk: a single-level texture needs a recorded exemption; negative control: a texture with levelCount 1 | synthesis |
| Sampler filtering | Every texture slot uses linear magnification and linear mip filtering, with anisotropy requested on surfaces seen at a slant | 2 | Nearest magnification shows texel edges and non-mipmapped minification shimmers; risk: the anisotropy cap varies by device preset; negative control: nearest or non-mipmapped sampler | synthesis |
| Levels of detail in a small space | The full mesh plus one level at half the triangles, only for props of 5,000 triangles or more, switched by screen size; no impostors | 3 | Engines switch by screen size, and nothing there is far; a landscape or street needs the whole range; risk: a pop on slow camera moves, so cross-fade | synthesis |
| Bevel width | At least 2 screen pixels at the nearest normal distance | 3 | Below that the highlight on the edge vanishes; risk: thin triangles cost GPU time, so bevel trims in the normal map | synthesis |
| Dressing of each side | Every side that the concept dresses (a wall, a street front, a bank) has a large anchor; each side's dressed length within about 15 percentage points of the concept's, or a written reason | 3 | A side without an anchor reads undressed; risk: a generated concept can overfill | synthesis |
| Silhouette | Overlap (IoU) 0.95 or more against the orthographic reference; warn from 0.90 | 3 | A starting value from the skill's view checks; risk: strict for thin or organic shapes | synthesis |
| Proportion | Primary dimension within 2%; fail above 5% | 3 | A starting value; risk: loose for a part that must fit another | synthesis |
| Size | Within 1% of the signed table; fail above 3% | 3 | A starting value; risk: loose for parts that must fit | synthesis |
| Model colour | Mean dE00 3 or less on the masked albedo; fail above 5 | 3 | A starting value; risk: the reference crop holds the scene's light | synthesis |
| Render similarity | SSIM 0.85 or more at the play camera | 3, 6 | A starting value; risk: SSIM rewards blur | synthesis |
| Contact | No gap wider than one pixel at the nearest judged camera; no hard prop sunk into a hard floor; soft items may sink 5 to 10 mm; a deliberate lean carries a waiver | 3 | No studio publishes a tolerance; risk: one pixel depends on the lens and the resolution | synthesis |
| Exposed coincident surfaces | 0 exposed coplanar or near-coplanar visible triangle pairs at the judged and play cameras, inside one model and across objects | 3 | Coplanar faces fight at every depth precision; risk: a hidden pair needs an occlusion check, not a box test; negative control: two coincident quads | synthesis |
| Technique plan | Every technique id is in the plan with a status, and a `leave out` row names a subject that the scene lacks; every `use` row names its engine setting; every row that draws something has an on/off pair that differs where the row says, or the named check where the technique has no off state; at stages 5 and 6, 0 open `engine lacks it` rows without the author's dated signature | 0b, 5, 6 | A setting that does nothing gives no error; risk: a pair with something else changed; negative control: a misspelt option, whose pair is identical | synthesis |
| Switch-off order | Every technique that a preset lowers or switches off has its frame time before and after, measured on that class of device, and each step before it was taken first | 5, 6 | A cost guessed beforehand removes work that the device can carry; risk: a hot device or a busy computer gives a false time; negative control: a step that saves nothing | synthesis |
| Frame checklist | No `no` left open in any judged view, answered by a reviewer who did not build the scene | 5 | It asks if the frame is good, where a comparison asks only if it changed; risk: `cannot tell` read as a pass; negative control: a frame with contact shadows off | synthesis |
| Surface separation and decals | Every close surface pair is separated by more than the depth precision of the worst supported path, or biased; blended decals write no depth | 2, 3 | A thin gap resolves on the best path and fails on the worst; risk: depth bias is set when the material is created; negative control: a coplanar decal | synthesis |
| Interpenetration and support | 0 undeclared overlaps above 0.1% of the smaller box; every item's declared support matches its geometry; 0 items held by nothing; the audit passes before the clay placement signature | 1, 3 | A visible overlap or an unsupported prop passes its own render; risk: a box test misses a concave shape, and a derived support is not the author's decision | synthesis |
| Inventory | 0 rows missing; every present row's apparent size within half to twice the concept's | 3, 5 | A starting value; risk: a generated concept may overfill | synthesis |
| Scene rebuild | 0 losses the change does not name; a clean rebuild reproduces the shipped file's hashes | 3 | A rebuild from an older script reverts finished work unseen; risk: a tool that writes timestamps breaks the hash | synthesis |
| Placement copies | 0 placements in a bake, capture or collision scene more than 1 cm from the registry | 4 | A copied placement stays behind when the original moves; risk: none beyond keeping the test | synthesis |
| Invalidated bakes | 0 production bakes made invalid by a later change to the shell or a prop | 4 | A bake made before the freeze is made again; risk: none | synthesis |
| Bake sources | 0 mismatches between the bake's recorded hashes and the scene drawn | 4 | The loader refuses a mismatch; risk: none | synthesis |
| Bake layers | Three or four separate light-group layers at most | 4 | Each layer costs memory and decode time; risk: fewer layers mean more rebakes | synthesis |
| Light-map padding | At least 2 texels at the lowest resolution; about 4 when block-compressed | 4 | Unity; Epic | primary |
| Light-map density | Neighbouring surfaces within a factor of 2 | 4 | Frostbite asks for consistent density but gives no ratio; risk: none known | synthesis |
| Light-map atlas | At least 60% of the atlas covered by charts | 4 | Empty atlas space costs memory and download in every format; risk: tight packing bleeds without padding | synthesis |
| Loading gap | No silent gap over 1.0 s on a cold start, on any device | 4, 6 | Nielsen's one-second limit | primary |
| Main-thread work while loading, browser | Chunks of 50 ms or less; input answered within 100 ms; a first load interactive in 5 s or less on a mid-range phone | 4, 6 | RAIL | primary |
| Browser scene budgets | 1,000 draw calls a frame on a desktop and 200 on a phone; 3M and 750k triangles; 20 MB and 10 MB before the first frame | 4, 6 | PlayCanvas gives 100 to 200 draw calls as a rough target for low-end phones; risk: the triangle figures come from a native headset | synthesis |
| GPU memory | Inside the device class's budget; a proposal for one browser scene is 512 MiB on a desktop and 256 MiB on a mid-range phone | 4, 6 | In a browser, iOS Safari's page cap is 2 to 3 GB, and kills are reported from 0.3 GB; risk: iOS publishes no limit | synthesis |
| Region luminance | Within 10% of the target's region | 6 | A starting value; risk: strict in near-black regions | synthesis |
| Colour difference | Mean dE00 5 or less, 95th percentile 10 or less, against the final target | 6 | A starting value; risk: a repaint shifts colour by design | synthesis |
| Metric contract | The golden values reproduced within 1%; a stored report re-measures within 1% | all | One definition per number; risk: none | synthesis |
| Clipped highlights | Under 0.5% of pixels, leaving out fixtures and sky | 6 | A starting value; risk: a bright scene may want more | synthesis |
| Post effects | Vignette 0.5 stop or less at the corner on flat grey; colour fringe 1 px or less at the corner at 1080p; grain 2 sRGB codes RMS or less at mid-grey | 6 | Engine sliders do not transfer, so the effect is measured; risk: these are taste, made measurable | synthesis |
| Bloom | Threshold off; one small spread for every scene, never tuned per shot | 5, 6 | Bloom spreads light from each bright point; risk: one spread may suit one lens look only | synthesis |
| Blind test panel | At least 15 observers for a formal result, none of whom worked on the scene; fewer is informal | 6 | ITU-R BT.500, a television method used here by analogy | primary |
| Blind test result | Pooled d prime 0.5 or less, with the upper 95% bound 1.0 or less | 6 | Chance alone fails one of three guessing artists 87.5% of the time; risk: observers who know the scene are biased | synthesis |

## The harness

Eight small tools, built once per project and reused for every scene. The
measuring is the skill's own script; the rest are per project.

| Tool | What it does |
| --- | --- |
| Measure | `tools/measure_frame.py`: every frame number, by the contract and its golden set |
| Camera fit | Recovers a camera from landmarks, fits each concept to its judged camera, and checks a repaint's geometry |
| Render compare | Renders the judged cameras headless at the pinned size, then calls the measure tool |
| On and off captures | Draws one judged view with a named technique on and then off, with nothing else changed |
| Picture comparison | The perceptual number and difference map of two aligned captures |
| Frame times | Runs the shipped build on each class of device and records the frame time with a step of the switch-off order on and off |
| Material board | The calibration board and the material samples in the engine |
| Reference store | The signed sheets, the signed targets, the approved frames and their reports, with a regression check |

The project's tools that render draw the frames in the target engine or in
Blender; the measuring needs only Blender.

## Roles: builders and adversarial reviewers

- **One builder per group of items**, each with its own scratchpad and its own
  credit limit, so one stuck item blocks nothing else.
- **An adversarial reviewer agent for every stage.** It did not build the thing
  it judges, it is not the same agent that passed the last review, and its job
  is to find faults, not to agree.
- **A builder never approves its own work.** A builder that says its stage is
  done has reported, not passed.
- **Brief the reviewer to attack.** Tell it what the work claims, where the
  evidence is, and that its value is what it finds. Ask for a per-item verdict,
  the file and line for every finding, and the fix. Do not tell it the answer
  you expect.
- **Findings go to a file outside the project's documents.** Accepted findings
  are folded into the plan, the research or this process, and the review files
  are deleted.
- **Grade findings, and act on the blockers before anything else.** Blockers
  often do not show in the picture: a broken CI, asset links that work only on
  the builder's machine, a flaky test, a camera that can see through a wall. An
  agent told to break the work finds them.
- **The author signs the gated steps.** A reviewer passes or fails the work
  against the gates; the author's signature releases a paid run, a production
  bake or a final target.

Two independent reviewers are better than one at the last gate: one judges the
pictures against the concept and the targets, the other reads the code and the
build. They
disagree more usefully than a single voice.

## Credits

The harness costs no credits: it renders and measures locally. Credits go to
base shapes, to the keys of Stage 1 and to the final targets. A scene measured
at every stage re-runs fewer paid models, because a wrong shape or a wrong size
is found before a bake, not after a review.
