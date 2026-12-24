# From concept pictures to a scene plan

A mock-up built straight from the inventory is a guess at the place. The
first deliverable after the concept pictures is a written scene plan that
takes every picture apart: the structure and how its members connect, every
section of the picture and what part of the space it shows, every item, where
it sits relative to the others, to the structure and to gravity, and the
light and shadow that prove it. The mock-up is built from the signed plan,
never before it.

Sections:

- [What the plan is](#what-the-plan-is)
- [Read the concept as a 3D scene](#read-the-concept-as-a-3d-scene)
- [The plan's parts](#the-plans-parts)
- [Pose, contact and orientation](#pose-contact-and-orientation)
- [Adversarial review of the plan](#adversarial-review-of-the-plan)
- [The scene record](#the-scene-record)
- [The plan template](#the-plan-template)
- [From plan to mock-up](#from-plan-to-mock-up)

### Hard rule: exact inventory and exact specification

**The scene plan must be an exact specification of what is inside the scene.
It cannot skip anything. It cannot approximate anything. This is a hard,
unviolable rule. It cannot be violated under any circumstances, even if the
scene plan grows to be extremely large with extremely large amounts of
detail. The plan file has no size limit.** Every other rule in this
reference serves this rule; every other passage must be read so that it
never allows summarizing, skipping, deferring or approximating. This rule
wins every time.

- **Exact inventory of every single item.** The plan is an extremely
  detailed and thorough inventory of everything in the scene: every
  structural member, joint fitting and fastener, every prop and every piece
  inside a group or container (each box on a shelf, each bottle, each card,
  each chain, each bolt), every surface, mark and light. Nothing that the
  pictures show or that the scene contains may be missing from the plan,
  whether it is near, far, large, small, partly hidden or in shadow. Missing
  items are not allowed under any circumstances. The plan is an exact
  inventory of the scene.
- **No approximations.** Approximations are not allowed under any
  circumstances: no "about", "roughly", "approx.", "~", "approximately",
  "several", "a few", "or so", "stand-in to be refined", "deferred",
  "simplified", "optional", "generic", "misc.", "pending refinement" or any
  other vague or softened substitute. Every row gives exact numbers in
  millimetres or centimetres, exact counts, exact positions, exact angles,
  exact parts and exact materials. When a picture hides a dimension, measure
  it from the crops and the camera projection, or derive it exactly from the
  visible neighbours and contacts. Every value carries one of three labels:
  `measured` (read from a named crop, projection or probe), `derived` (a
  formula over other values, which the tool computes) or `author's decision`
  (set by the author's written ruling). In the
  [scene record](#the-scene-record) each typed number names its evidence, and
  the check fails a number without one. Derive whatever follows from something
  else: a stacked item's height from the top of the item below, a hung item's
  anchor from its beam, a clearance from the two faces. Then a moved item
  moves everything that depends on it. A part no picture shows is an
  `author's decision` value raised as a numbered question for the author; until
  the author rules it stays a question, not an open measurement blocker repeated
  each round. A value filled with a guess, a range standing in for a value, an
  approximation or no label fails.
- **One row per piece.** A count is never a row. Every piece gets its own id,
  place, size, orientation, support, contacts, material and parts. A group,
  cluster, container or stack is a parent row only when every piece inside
  it also has its own child row. Expand the plan without limit until every
  piece is listed.
- **Parallelise the reading.** Divide each picture into regions,
  subsections and single items, and run independent crop readers in parallel
  over them. Each reader writes exact rows for its region; the builder then
  merges the results, reconciles overlaps and re-reads every crop until a
  missing sweep returns zero rows. Parallel readers never replace the final
  whole-plan consistency check.
- **No change log inside the scene plan.** There is no change log in it.
  The scene plan is the exact specification only. Do not put a change log,
  version history, amendment history, review log or list of past edits
  inside it. Review rounds, crop
  inventories, findings and verdicts live in separate review and inventory
  files beside the plan; the plan states the current exact design.

### Master concept picture

**When the set holds more than one concept picture, name one
master concept picture at the start.** The master is the ultimate authority
on what is in the scene: an item, count, place, colour, material, structure
or light that the
master shows governs every disagreement with another picture. Use the other
pictures to supply what the master cannot show (hidden sides, other views,
other lighting states, items behind the camera) and record each view conflict
with the master's reading as the ruling. Never average conflicting pictures
or let a secondary view override the master. State the master file name and
why it was chosen at the head of the plan. Record each conflict in the
plan's conflict table with the master's reading as the default, and ask
the author for a ruling when the conflict first appears, before the item is
built. Do not build an item that only a secondary picture shows while its
ruling waits.

## What the plan is

The plan is the bridge between the accepted concept pictures and the
placement registry and Blender shell. It is a Markdown file beside the scene,
written before any stand-in mesh exists. Each picture is cut into sections
and each section is reverse-engineered into the 3D structure and the items it
shows. The plan is checked by a reviewer who did not write it, improved over
as many rounds as the findings need, and signed before the mock-up starts.

A plan is not a texture brief. Do not record every crack, stain or scratch.
Record what a person can name at the judged camera: what an item is, what it
displays, what it is made of and how its surface behaves, how its parts go
together, how it connects to the scene or another item, which way gravity and
its mount take it, and how the light and shadow fall on it. Texture detail
belongs to the material stage.

## Read the concept as a 3D scene

Work on each picture, then reconcile the set. A picture is evidence about one
moment of one space, not a flat layout.

**Look at the whole picture before its parts.** A person sees the space first:
the ground and what encloses it, the main masses, the directions of structure
and the zones of use. Read that whole-picture structure first, before zooming
into props. Then subdivide the picture into large regions (in a street: left
facades, roadway, right facades, sky, near pavement; in a canyon: near bank,
river, far wall, rim, sky), and subdivide each region into smaller sections and
individual items. For every region and every smaller part, repeat the same
reading: what structure is here, what items are here, how they are posed, what
they touch, what they show, and how they are lit. Return to the whole picture
after the parts to check that nothing large was lost, such as a member joining
two frames, a beam running the length of a building, a ledge that continues
behind trees, or a line of posts hidden behind props.

**Name what the structure is in this kind of scene.** "Structure" in this
reference is whatever carries or encloses the rest, and the same rules of
members, joints and bearings hold for it:

| Scene | Structure to count and measure |
| --- | --- |
| Interior | Walls, openings, posts, beams, roof frames, stairs |
| Street or city | Building lines and storeys, facade bays, kerbs, road camber, poles and the cables between them |
| Canyon or other landform | Terrain profile, rock layers and ledges, fallen blocks, river bed and banks |
| Forest | Ground form, trunks with their spacing and lean, main branches, fallen logs, layers of undergrowth |
| Vehicle or ship | Hull or body, frames, decks, axles, masts, rigging, panels and hatches |
| Single product | Housing parts, seams and gaps, fasteners, moving parts, the plinth or surface it stands on |

In a natural scene, a rock, a trunk or a plant that a person can point at in the
picture gets its own row. A field of grass, leaves or gravel is a surface or a
scatter with its exact area, density, size range and seed.

- **Recover the camera.** Record the eye height, the horizontal field of view
  or an estimate from the vanishing points, the heading, and where the
  horizon and the camera stand. Identify the foreground, midground and
  background and the floor area each object stands on. Note where a painted
  perspective cheats, so the plan does not copy the cheat into 3D. Measure
  where the horizon crosses the frame and never assume a level camera: a
  horizon below the middle means that the camera looks up, and a build seen
  through a level camera then sits at the wrong height everywhere.
- **Set the frame.** Fix the origin, the axes and the unit in metres on the
  floor plan, and say which side of a picture maps to which side of the 3D
  scene. Use the same frame in the plan, the placement registry and the
  build.
- **Measure from anchors.** Derive sizes from objects whose sizes are known:
  a door of about 2 m, a seat of about 0.45 m, a table of about 0.75 m, a
  stair riser of about 0.18 m, bricks and floorboards at their real scale, a
  person. Compare items at about the same depth before trusting a ratio.
  Record the size and where it came from.
- **Divide the picture into sections.** Mark the ground, each enclosing face
  (walls, facades, cliffs, banks), what is overhead, the openings, the focal
  area, and each cluster of items. For each section write what part of the 3D
  space it shows and how deep it is.
- **Census every placed object by its support or zone.** Props sit on, hang
  from, lean against or lie around many kinds of place: structural members
  (posts, columns, braces, tie beams, rafters, purlins, roof frames), walls and
  wall rails, shelves and table tops, floor zones, steps, doorways, ledges,
  banks, branches, decks and the space above them. A picture may fill posts and
  beams with ropes, chains, lamps and signs, or it may spread goods across
  shelves, carts, stalls, steps or ground. Before writing rows, divide every
  picture into zones and supports and make a close crop of each; list every
  object resting on, attached to, hung from, leaning against or lying in that
  place, even when the object is small, distant or partly hidden. Record the
  list per support and zone, including places that carry none, as the placement
  census. A cluster of small props is not optional dressing; if the picture
  shows it, the plan has a row.
- **Inventory first, representation later.** The census covers every prop
  and item in the scene, near or far, close to a camera or never
  approached. Each gets a row with its size, place, support and a tier:
  hero, standard, background, card or baked into a texture. Decide the
  tier after the inventory is complete, never while making it. A distant
  cluster that will later be a card or painted into one big texture still
  holds its rows and counts in the plan and the placement registry, so the
  decision to simplify it is recorded and reversible, not a silent
  omission.
- **Cover every cell of every picture.** Salience bias leaves the small
  and edge-of-frame props out. Run `tools/inventory_grid.py` on the accepted
  pictures to tile each one into overlapping cells and print a checklist:
  `python3 tools/inventory_grid.py --images pictures/*.png --out
  inventory/ --cols 4 --rows 3 --overlap 0.15`. It enlarges each crop, so a
  small item fills enough pixels to read. Then let Astra read every crop:
  `python3 tools/read_pictures.py inventory --grid inventory/grid.json
  --out inventory/planner-inventory.json`. It lists every object and every
  structural member with its count, support, parts, pose and box in the
  whole picture, and lists what it could not identify. It writes the file
  only when every crop has an answer.
- **Finish the inventory by eye.** Open every crop beside its list. Join
  the fragments of a thing that two cells cut, and keep the entry of the
  cell that shows it whole. Remove a part that was listed as a second
  object. Settle each entry under `unclear` with a closer crop or another
  picture, or take it to the author. Choose one name for each kind of thing,
  since two cells may call one coat a coat and a cloak. Then set the tier of
  each object. Do not write "dressing", "clutter" or "stuff" as an object:
  name each thing and count it; a bundle of rolls is five rolls, a wall rail
  has so many chains and rings. The coverage matrix (picture x cell) must be
  complete: an empty cell says why it is empty.
- **Inventory JSON shared shape.** `inventory_grid.py` writes `grid.json`
  with every picture and cell. Both inventories use the same shape:
  `{"cells":[{"picture":"a.png","cell":"r1c1","objects":[{"name":"crate",
  "count":2,"support":"floor","tier":"standard"}],"empty":false}]}`.
  Give a thing on two supports two entries with the same name.
  `read_pictures.py` adds `kind` (object or structure), `detail`, `pose`,
  `parts`, `connects`, `box`, `visibility` and `confidence`; carry them into
  the plan rows. The planner inventory is the source of the placement census
  and item rows; the reviewer inventory is written independently from the
  same grid crops, as a separate agent (session model or another model),
  before the reviewer reads any plan row.
- **Measure the picture.** With the inventory complete, measure the master
  instead of judging distances by eye. Give one real length that the author
  decided, such as the camera height or a door:

  `uv run --script tools/measure_picture.py pictures/main.png --out measure/
  --camera-height 1.7 --inventory inventory/planner-inventory.json`

  It solves the camera's tilt, roll, heading and lens from the straight edges,
  outlines every inventoried item, and gives each one a place, a size and a
  distance in metres. It runs on this machine with openly licensed models, so
  the picture is not uploaded. Open `check.png` first: the yellow horizon must
  pass through the point where the floorboards or wall lines meet, and each
  outline must follow its item. Correct a wrong box in the inventory and run it
  again. On test renders of rooms with a known camera the tilt is right to 0.1
  degrees, an item whose floor contact shows is placed within about 3% of its
  distance, and the others mostly within 10%, with a few far worse. A natural
  scene has few straight edges, so its camera comes from the surfaces in the
  depth map and is less exact: `camera.json` says which was used. So the camera
  and the outlines are measurements, and a place or size from them is a starting
  number: replace it with a derived value wherever a contact, an alignment or a
  standard size fixes it, and check that the projected outline still fits.
  Record the entry number of each item as `measured`, beside its box in the
  row's source, so the mock-up is later compared with the same outline.
- **Every counted piece has a place row.** A count in one row is not a
  placement. Each instance a row counts (each stacked crate, each box in a
  row, each chain on a rail, each item on a shelf, bench, table, cabinet
  shelf or inside a chest) gets a child row with its own id, position,
  support and size, or the plan states its index in a named stack or row.
  The plan expansion, the layout registry and the mock-up builder must hold
  the same item ids and counts; a cluster "contents" row with no child rows
  is a missing placement that the mock-up cannot draw. Name the colour and
  material class in the plan, and let the stand-in take that class instead
  of a palette invented in the builder.
- **Draped, hanging and trailing assemblies record a path.** Any flexible
  piece that is attached, hung, draped or trailed (chain, rope, cable, hose,
  cloth, bunting, rigging, vine, wire: whatever the scene uses) gives its
  full path as points and sizes: the heap or anchor on its support, the
  edge, hook or point it crosses, the hanging run length and direction, and
  the coil, pile, anchor or weight it ends in. State the height at each
  point. "Draped to the floor" is a theme, not a path, and the stand-in must
  build every segment the plan names.
- **Count every structural member and record its joint hardware.** The rule
  covers any built structure in any kind of scene: frames and trusses, beam
  or column grids, floor and bridge decks, roofs and ceilings, stairs,
  railings, shelves, racks, scaffolds, pipe runs. For each structural line,
  bay and level, count its members and their positions and sizes: primary
  and secondary members, posts, struts, braces, ties, collars, plates,
  rails, joists, ribs, purlins or their counterparts in that structure.
  Record the spacing or station of repeated members. At each joint, list
  every fitting that holds it: plates, straps, brackets, cleats, clamps,
  bolts, rivets, pins, welds, lashings or the fasteners of that material.
  For each, record the face or side that carries it, its length and width,
  and its fastener pattern (for example four bolt heads in a vertical row).
  A bare count such as "straps" with no joint, face or pattern is not a
  row. The mock-up builds each fitting as a simple stand-in on that face
  (thin dark plate, small studs or the fitting's shape) and gives openings
  their true outline (arch, light split, bars, louvers), so structure and
  fittings read as the picture shows them.
- **Check screen proportions by projection.** Before fixing the frame, pick
  landmarks the pictures show clearly (post or lamp spacing, door width, wall or
  cliff height, a bridge's ends, a foreground cluster's inner edges) and measure
  their pixel positions in each concept picture. Choose the camera position,
  lens and the main dimensions so a perspective projection of the plan lands
  those landmarks at the concept's frame fractions (for example, a bridge spans
  60% of the frame, the tower behind it stands at 20%, and two foreground rocks
  enter the bottom corners). Record the predicted pixel or fraction of each
  landmark. Do not wait for the mock-up to discover that the lens is too wide or
  the space too broad: the plan owns the camera fit, and the mock-up uses the
  plan's cameras.
- **Crop and read each section at zoom, recursively.** Decompose the scene from
  the whole picture to large sections (overhead, each enclosing face, focal
  area, ground and foreground), then subsections (one bay, one shelf or bench,
  one rail or canopy), then sub-subsections and single items (one joint, one
  crate, one fixture). For every crop, read that crop on its own as a fresh
  question: list every item in it with full detail of shape, parts, material,
  colour, size, orientation, contacts and condition, then add or correct the
  plan rows for that crop. Use this liberally in both the first draft and every
  review round: crop each section and subsection again, read it alone, and
  compare the list with the plan so nothing is read only from the whole-frame
  glance or inherited from an earlier summary. The grid crops from
  `inventory_grid.py` start this pass; add closer crops wherever a crop holds a
  cluster, a joint or a small detail. Record the crop, its region and what it
  adds or corrects.
- **Use image tools as eyes, not as truth.** Crop and enlarge each region,
  raise contrast to trace dark beams, and mark a grid or vanishing lines.
  `measure_picture.py` fits the camera, the depth and the outlines. The tools
  point at candidates and measure; the plan still states the evidence and the
  value labels. When props hide the structure, make a
  [bare frame](concept.md#draw-the-bare-frame) from the master. When the set
  lacks a side, ask for an extra concept view or a measured detail drawing
  from the corrected source and record it with the set. Generated views
  remain concept art.
- **Read shadows and occlusion.** What overlaps what sets depth order. A
  contact shadow proves an item stands on or touches its support. A cast
  shadow gives the direction, height and softness of the light that throws
  it. A reflection shows what faces a glossy surface.
- **Reconcile the views.** Rotated and side views can invent or move items.
  Where two views disagree, say which view governs, record the change in a
  table and flag what needs the author's decision.

## The plan's parts

Write every part below. Each section ends with the evidence from the
pictures and the value labels: `measured`, `derived` or `author's decision`,
with the crop, formula or ruling behind each value.

1. **Frame, cameras and dimensions.** Room or site size, origin, axes, floor
   level, judged cameras with lens, eye height and heading, scale anchors and
   the main bays and spans.
2. **Structural skeleton and connections.** Walk the load path from the ground
   up: foundations and floor, walls and openings, posts and columns, primary
   frames or trusses, longitudinal members that link the frames along the other
   axis (wall plates, aisle or post-line plates, girts, sill beams, ridge and
   purlins), secondary members (joists, braces, rafters, battens), tertiary
   fixtures and cladding. Read the structure in both directions and at every
   level: across the building, along it, at floor, eaves, mid and ridge. For a
   landform, vehicle or product, walk the members that [its kind of
   scene](#read-the-concept-as-a-3d-scene) names in the same way. Count the bays
   and frames and list every member family with its spacing. For every member
   give its id, kind, section size, material and finish, its span and bay
   rhythm, its two ends, and how each end connects (post and beam, mortise or
   tenon, bolted plate, strap, bracket, corbel, lap joint); list what bears on
   it and what it bears on. State whether each post stands on a wall or inboard
   of it. List roof pitch, brace angles, stair rise and run, and similar values,
   and check that every brace meets two members. A member family seen in one
   direction does not excuse missing the members that tie those frames together
   along the other direction. Add the placement census for every support and
   zone: each structural member and bay, wall, shelf, table top, ground zone and
   step, listing the objects fixed to, hung from, resting on, leaning against or
   lying in it, with position, mount and count, and recording places that carry
   none. For every bearing, state the exact level of the carrier's top and the
   borne member's underside from one shared plane formula; a purlin or plate
   that sits above or below the member it is said to carry is a finding. Where
   an opening sits in a framed surface, give the position of every framing
   member around it and the clear gap to the opening edge; no rafter, joist or
   bar crosses a window or door opening.
3. **Openings and fixed surfaces.** Doors, windows, hatches, arches and
   their frames, mullions, sills and heads, with their shapes, sizes,
   positions and the wall each pierces; floors, roads, decking, steps and
   any fixed platforms with their levels, materials, bond or board direction
   and wear. Mark the reserved zones: clear aisles, focal working space,
   camera paths, door swings, hanging fixture drops and judged sight lines.
4. **Items.** One row for each item id, with its count, role and tier in the
   scene. Include every object from the placement census as its own row,
   with its support or zone and mount or rest; a prop seen on a post, beam,
   shelf, step or floor is a planned item, not clutter to improvise at the
   mock-up stage. Set the tier after the census is complete: distant props
   destined for a card or texture stay as rows with that tier. Give its concept
   source (picture and the region that shows it), position in the scene
   frame, footprint, full pose (yaw, pitch and roll), and how it
   meets gravity and the structure: freestanding on the floor, resting on a
   named item, stacked on a named item, leaning against a named member or
   wall, hung from a named beam or hook on a chain or rope, or fixed to a
   wall with a stated mount. Record the parts that read (envelope, main
   volumes, lid, legs, glass, handle), their materials, colours and finish,
   the contents that show through or inside, the visible display detail such
   as a label, dial, painted motif, card face or crest, the wear at the
   judged distance, and the exact dimensions with their value labels. Give
   the pose and contacts to the numbers in
   [pose and contact](#pose-contact-and-orientation).
5. **Clusters and dressing density.** Group the items as the pictures group
   them, give each group its count of each piece, its front-to-back order,
   what it hides and what hides it, and the calm space the concept leaves
   between groups. A plan that lists one of each type where the picture
   shows a row fails the density check.
6. **Pose and contact schedule.** For every item and structural member that
   touches or leans on anything, list each contact as a pair: which part of
   this object (a face, edge, corner, both feet, both upper rail ends, a
   hook, a chain top) meets which part of the other object or surface, with
   the contact coordinates and angle. A leaning object names all its
   contacts: feet on the floor and its upper bearing point or edge flush on
   the wall or member, with the lean angle that puts them there. Its width
   runs along the supporting wall or member where the picture shows it so,
   and both upper ends meet the wall. Derive the angle from the base and
   contact positions, and check that nothing crosses another surface by
   more than the declared tolerance. State how each contact holds (rests on,
   hangs from, leans against, fixed to, inserted into with its depth), and
   give the reason for any end that touches nothing: the
   [placed-mesh audit](pipeline.md#audit-the-placed-meshes-before-approval)
   measures these pairs on the built scene.
7. **Lighting and shadow plan.** List every source per lighting state: sun
   through a named opening, sky fill, practical spots, points, area lights
   and emissive surfaces. For each give its kind, position or direction,
   aim and cone, relative power, colour temperature, whether it casts a
   shadow, and what the picture shows it lighting. Derive positions from
   where highlights sit, where shadows start and how long they run. Record
   the pools, the falloff and the dark gaps; what the windows show outside;
   bounce, reflection and mist or dust in the beams. Mark each source on the
   plan and state which fixtures are on in which state. Do not add an
   ambient source the pictures do not show.
8. **Materials, use and wear.** For each surface class give the material,
   the colour family, roughness and gloss character, the pattern and its
   scale and direction, and the wear and use marks visible at the judged
   camera: paths worn in the floor, soot above a lamp, tyre marks at a
   kerb, dust on ledges, a chair pulled out. Tie each mark to where use happens.
9. **Ambiguities and decisions.** List every item shown partly or only in
   one view, every hidden side whose value needs the author's decision,
   every view conflict with its master reading and whether the author has
   ruled, every item kept or cut and why, and every departure with the
   number that forced it. Put each question that needs the author in a
   numbered list; a hidden-side value stays an `author's decision`
   question until ruled, not an open measurement blocker.
10. **Provenance.** Keep one table that links every plan item and structural
   part to the picture and region that shows it, and later to its mock-up id
   and its model. An item that no picture shows needs the author's recorded
   reason before it enters the registry.
11. **Technique plan.** One row for each rendering technique whose subject is
   in the scene, by the rules in
   [techniques](techniques.md#the-technique-plan): its status, the engine
   setting or substitute, what the art must carry, and the stage that
   prepares it. The techniques with nothing to act on are listed with the
   missing subject. A technique id that the plan does not hold is a missing
   item, and the plan review fails it like any other. The [switch-off
   order](techniques.md#switch-off-only-at-run-time) stands under the table.

## Pose, contact and orientation

A place and a facing are not a pose. Two mock-ups can put a ladder "against
the wall" while one stands on its rails with both upper ends flush on the
wall and the other turns its width away from the wall and drives a rail into
the brick. The plan records pose and touching the same way for every object:

- **Position and orientation.** Record the origin point on the floor or
  mount, the yaw about the vertical, any pitch or roll, and which local axis
  of the model faces the open space, the wall or the path. An object that leans
  has a lean angle in a named plane, positive toward a named member.
- **Contacts by body part.** Record every touching pair as `object.part ->
  target.part` with the contact point or line and its coordinates. Examples:
  ladder left rail foot and right rail foot -> floor; both upper rail ends ->
  wall face at a given height and x; mirror frame back top edge -> wall; boulder
  underside -> river bed; bicycle handlebar -> lamp post; chain top -> beam
  underside; lantern hook -> chain bottom. Record the body parts that touch, not
  only the objects.
- **Flush and square.** For an edge that rests on a wall or post, every
  point of that edge touches the plane, which means the object's width lies
  along the wall, not across it. Check the two ends of the edge, not only
  the centre. For a square object turned to a wall, record the yaw that
  turns its face flat to the wall.
- **Work from the geometry, not by eye.** Compute the contact height and
  horizontal offset from the base position, height and lean angle. If the
  top is short of the wall, the numbers are wrong; if it passes through the
  wall, they are wrong too. State the small tolerance allowed, and check
  both sides in 3D.
- **Clearance is part of the pose.** Record the nearest gap from each
  object to its neighbours, the post it stands beside, and the boundary of
  the reserved path. An object posed in free space where the picture shows
  it touching or leaning fails the pose check.
- **Contact is evidence.** A contact shadow, an occlusion line where the
  object meets its support, and the way its weight sits on the support
  confirm the pose; a picture that shows a gap means the object is not
  touching there.

## Adversarial review of the plan

The general multi-round, multi-sub-agent review protocol in
[pipeline](pipeline.md#adversarial-review-across-rounds-and-sub-agents)
applies here; this section adds the gates specific to the plan.

The builder writes the first full plan. A separate reviewer who wrote none of
it then tries to fail it against the accepted pictures. Every round opens
with close-up crops read item by item before the reviewer opens the plan
rows, registry or build, and counts only when the plan changed since the
last round or the crops or angle are new.

- **Use one reviewer or a team of independent sub-agents.** Adversarial review
  may run as a team of independent sub-agents that each work independently: one
  per picture, region, cluster or check type (structure, joint hardware,
  props and child rows, paths, lighting, projection boxes, trace). Each
  reviewer uses fresh crops and writes its own findings file and verdict;
  no reviewer sees another reviewer's findings before writing its own. The
  builder merges the findings, de-duplicates them, answers every one and
  records each reviewer's verdict for the round. A round passes only when
  every reviewer's open findings are closed and the merged missing-from-plan
  count is zero. Large plans, many pictures and many regions call for this
  split by default.
- **Independent inventory gate before reading the rows.** First walk the grid
  crops alone and fill `reviewer-inventory.json` (same shape as the planner
  file) with every object, count, support or zone; do not open the plan rows or
  planner inventory until it is complete. Then run the diff tool: `python3
  tools/compare_inventory.py --grid inventory/grid.json --planner
  inventory/planner-inventory.json --reviewer inventory/reviewer-inventory.json
  --report inventory-diff.md`. Any finding (cell coverage gap, missing or extra
  object, count or support mismatch, missing tier or support, empty cell
  without note) fails the round. When the two readers used different words for
  one thing, write them in a names file after both inventories are complete and
  pass it with `--aliases`; the report lists every alias and every short name
  it matched, so read that list too. Record the report path and the finding
  count in the review. A review that only checks the plan's existing rows
  against the pictures does not count as a completeness check. The reviewer
  must never copy, edit or reuse the planner inventory to build its own.
- **Recount before reading the rows.** First walk the pictures alone and write
  an independent census: every item, what support or zone it occupies (posts,
  beams, walls, shelves, table tops, ledges, steps, ground), and every fixture.
  Only then compare it set by set against the plan rows and report both missing
  and extra items. Checking only the listed rows lets an omission pass every
  round.
- **Ask what is missing from the plan at the start of every round.** Open
  each round with the direct question: what is in the pictures and the
  scene that the plan does not list yet? Sweep the pictures again for
  members, joint hardware, props, clusters, contents, paths, surfaces,
  display details and light sources with no plan row, and list every one by
  name, count, place and tier. The round's verdict states the missing count.
  A round with any missing item fails, and the review goes on until a round
  finds nothing missing. The reviewer re-asks the question every round from
  a new angle, because a clean list early only means that round did not
  look in the right place; the builder's own earlier rows are never the
  measure of what is missing. Each round may start fresh inventory and crop
  readers again, split across regions or check types; no earlier inventory
  is trusted as complete.
- **Attack completeness by census.** For each support and zone count the visible
  objects in the crops and compare with the census table; a post, beam bay,
  shelf, table, step or floor zone that carries visible props in the picture and
  none in the plan fails the round. Count clusters, not only kinds: if a picture
  shows three parked bicycles and the plan lists one, the plan is short. Check
  that every row carries a tier, including distant clusters marked card or
  texture; an item dropped because it will be simplified later is a missing row.
- **Project the plan through its cameras with the tool.** Write the camera and
  landmark coordinates into a small JSON file and run
  `tools/project_landmarks.py camera.json --report landmarks.md`. Compare the
  generated pixel positions and frame fractions with the concept pictures
  (foreground cluster entries, main span, opening width, horizon, ground share);
  the residual must stay inside the stated pixel tolerance, typically 25 px on a
  1280-wide picture. Paste the tool's table into the plan; never hand-enter
  projection numbers. If any scale, lens or frame amendment is made, rerun the
  tool and update every derived coordinate, angle, slope and plane formula in
  the plan text in the same revision; a reference table that disagrees with the
  builder is a blocker.
- **Check every visible item box, not only frame landmarks.** A landmark
  table of six edges (posts, a door, two foreground corners) can pass while
  a whole cluster sits on the wrong side or hides behind another item.
  For each judged camera, list every foreground and midground item the
  picture shows with its concept pixel box (left, right, top, bottom) and
  the projected box from the registry position and size; compare both, and
  compare the depth order of overlapping items. A residual past the
  tolerance (25 px on a 1280-wide picture) or a wrong overlap order is a
  blocker. A cluster that is off-frame, hidden or twice its concept size in
  a judged view fails the round.
- Walk each picture from the whole to its regions and then its sections.
  Every visible object, structural member, connection, fixture and light
  source has a row; every row has a place in a picture or an author decision.
  Check the large structure first: bays and frames in both directions, every
  longitudinal tie between them, and the floor framing.
- Attack the structure: members that float or miss a joint, braces that
  meet nothing, angles and spans that contradict a view, posts on the wrong
  line, missing members in either direction or at any level, and frames
  that no longitudinal member ties together.
- Attack the bearings and openings: every carried member's underside flush
  on its carrier's top within the stated tolerance, every new member's
  actual rectangle clear of wall-mounted and hung items in its zone (hoops,
  rails, shelves, frames, pilasters, ladders, leaning poles), and every
  opening flanked by framing with a measured clear gap.
- Attack anchors after every change: when a member moves, shortens or is
  removed, every item hung from it loses its anchor. Re-derive each anchor
  on a member that exists at that point, with its drop, and check the item's
  body and chain clear the new member.
- Attack pose and contact: objects that touch the wrong body part, lean at
  an angle that leaves their tops short of the wall or sinks them into it,
  widths lying across a wall where the picture shows them along it, and
  every contact pair whose coordinates or contact height fail a 3D check.
- Attack the placement: moved items, reversed order, missing clusters, one
  piece where the picture shows many, clutter in a calm zone, items in free
  space instead of beside what they touch or lean on.
- Attack the evidence: a shadow that contradicts a stated light, a light
  that cannot produce the shown pool, a material or display detail the
  picture lacks, an item in the plan with no picture source.
- **Check the plan-to-picture trace.** Compare the plan rows with the
  registry and the builder's item table: every plan id has a registry entry
  and a builder handler, every handler builds the plan's size, material
  class and path detail, and unknown ids fail the build instead of vanishing
  silently. Generic filler may stand in only for the tier the plan marks
  background or card, and it still matches the plan's count and place.
- Write each finding as a blocker, major or minor line with the picture and
  crop box, the measured target, the plan value, the built value, the
  tolerance, the contradiction, the fix and the pass test that closes it.
  The builder revises the plan, answers each finding and records the round
  in the separate review record beside the plan, never inside the plan.

**Rounds and stopping.** The review runs at least ten rounds. Rounds one to
ten are mandatory even when a round reports no findings: a clean early round
means that round used too narrow an attack, so the next round changes angle
(close-up crops, projected item boxes, per-cluster census, depth order,
material classes, draped paths). After round ten, stop when a round closes
with no open findings. The hard cap is fifteen rounds: if findings remain,
take the plan and findings to the author for a ruling instead of looping.
The author may ask for more rounds.

The early stop has limits: it covers only texture grain, stains and marks
too small to name, and only after round ten. A named prop on a post, beam or
any other support, a missing cluster or wrong count, an object with no tier,
a misplaced foreground item or a camera whose projected proportions differ
from the picture is never a sub-visible detail, however many rounds have
passed. Before any pass, the reviewer re-runs the inventory diff and the
projection tool, confirms zero diff findings, and records the diff report
path and projection report with the review. No plan is signed on a round
that skipped either tool.

## The scene record

A number typed in three places goes stale in two of them. Keep every number
of the scene in one structured scene record, `scene-record.json`, and edit
nothing else by hand. `tools/scene_record.py` checks it and generates the
plan's tables, the placement registry that `audit_scene.py` reads, the
builder's input and the camera files. The tool's own help text holds the
format, with a complete example.

```bash
python3 tools/scene_record.py check scene-record.json \
  --inventory inventory/planner-inventory.json --grid inventory/grid.json
python3 tools/scene_record.py build scene-record.json --plan scene-plan.md
python3 tools/scene_record.py build scene-record.json --plan scene-plan.md --check
```

- `check` names each fault by row and field: a missing or repeated id, a
  reference or picture that does not exist, a number without a label, an
  approximate word, part counts that do not add up to their total, a loop. With
  the inventory it also lists every inventoried thing that no row covers.
- `build` writes the copies. It fills the plan's marked blocks and leaves the
  text around them alone. Never edit a generated copy.
- `build --check` changes nothing and fails when a copy differs from the
  record. Run it before every review round and before every delivery.
- A question that waits for the author is listed apart from the faults.
  `check --ready` fails while one is open. Work goes on meanwhile, and the
  builder's input marks the rows that wait.
- Text in the record holds no bare numbers. A description quotes a live value
  as `{crate.top.z}`. Plan text outside the marked blocks is not checked, so
  keep positions, sizes and clearances out of it.

## The plan template

```markdown
# Scene plan: <name>
Concept set: <files>    Frame: origin, +x, +y, +z, metres
Exactness: every row exact; no approximations; child row per piece; no
  change log or review log in this file
Value labels: every value is measured, derived or author's decision; each
  table lists the crop, formula or ruling behind its numbers
Source: scene-record.json; scene_record.py generates every marked block

1. Frame, cameras and dimensions
<!-- scene-record:frame -->
<!-- /scene-record:frame -->
2. Structural skeleton and connections
<!-- scene-record:structure -->
<!-- /scene-record:structure -->
3. Openings, fixed surfaces and reserved zones
   Placement census: support or zone | pictures/crops | objects seen (prop,
   side, height, count, mount or rest) | plan item ids | tier | places with
   none
   Coverage matrix: picture | cell | object/count/tier or empty + reason
   Inventory diff: planner-inventory.json vs reviewer-inventory.json,
     report inventory-diff.md, findings 0
   Camera projection: measure_picture.py camera and its lens error;
     project_landmarks.py report table, residuals <= tol
   Item box check: view | plan id | concept box px | projected box px |
     residual px | depth order pass
   Trace check: scene_record.py build --check passes; plan ids = registry
     ids = builder ids (N/N/N); cluster child rows expanded; material classes
     match; draped paths built
   Readiness checks: structured scene record trace, view inventory matrix,
     part and silhouette probes, light probes pass before review rounds
4. Items
<!-- scene-record:items -->
<!-- /scene-record:items -->
5. Clusters and dressing density
6. Pose and contact schedule
<!-- scene-record:contacts -->
<!-- /scene-record:contacts -->
7. Lighting and shadow plan (per state)
<!-- scene-record:lights -->
<!-- /scene-record:lights -->
8. Materials, use and wear
<!-- scene-record:materials -->
<!-- /scene-record:materials -->
9. Ambiguities, author questions and decisions
<!-- scene-record:questions -->
<!-- /scene-record:questions -->
10. Provenance: plan id -> picture region -> registry id -> model
<!-- scene-record:provenance -->
<!-- /scene-record:provenance -->
11. Technique plan: scene kinds and other subjects, then id | technique |
    status (use, engine lacks it, platform lacks it, leave out, author's no) |
    setting, substitute or reason | devices and loss | what the art must
    carry | stage | proof
    Switch-off order: step | id | lower first | then switch off, and draw |
    what the eye loses | device | frame time before and after
```

`scene_record.py build` fills each pair of markers with its table. The items
table, for example, has these columns:

```text
| id | item | count | tier | source | position | yaw/pitch/roll | support/mount | contacts (part -> part) | parts | materials | display detail | size | value labels |
```

## From plan to mock-up

The shell builder and the placement registry read the signed plan: every
structural member, opening, stand-in item, support or mount, fixture and
reserved zone has a plan id. A mock-up finding that comes from a missing or
wrong plan row returns to the plan, is fixed there and re-reviewed before the
mock-up is rebuilt. The mock-up review then checks the render against the
plan and the pictures; it does not repeat the plan's work. The builder uses
the same datum as the plan's contact schedule: a hung item's anchor point is
its top contact, and every part of the body, including a dome or cap above
the nominal body top, hangs inside the stated drop. One structured scene
record generates the plan tables, the placement registry and the builder input
([the scene record](#the-scene-record)). Change a number there, run
`scene_record.py build`, and rebuild the mock-up from `builder.json` in the
same revision. The trace check
([pipeline](pipeline.md#run-the-readiness-checks-before-a-fidelity-round))
then measures every size, contact, clearance and support on the built geometry
and fails any difference past 1 mm or 0.5 degrees; a stale figure beside a
changed mesh is a finding against the builder.
