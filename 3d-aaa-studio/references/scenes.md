# Scenes and environments

Tripo3D makes one object per run, as one closed mesh with one texture. A
scene concept, such as a workshop, a street at night or a canyon camp, holds
dozens of objects, large surfaces and repeated parts. Break the scene
into items, make each item as a model of its own, and put the scene back
together in Blender or in the engine.

A separate run for each item gives better models than one run for a group.
Each item then fills its own pictures, gets the whole face budget, and keeps
its own materials. Group items only when the rules below allow it. And not
every item needs a model at all: items that the player never comes near can
stay as pictures in the background.

Sections:

- [Ask about the scene](#ask-about-the-scene)
- [Sort the items into tiers](#sort-the-items-into-tiers)
- [Choose how each item is made](#choose-how-each-item-is-made)
- [Measure each item](#measure-each-item)
- [The low-fidelity item pass](#the-low-fidelity-item-pass)
- [The final scene ships no stand-in](#the-final-scene-ships-no-stand-in)
- [Does it make sense where it is?](#does-it-make-sense-where-it-is)
- [The mock-up-to-final parity check](#the-mock-up-to-final-parity-check)
- [The high-fidelity pass](#the-high-fidelity-pass)
- [Put the scene back together](#put-the-scene-back-together)

## Ask about the scene

Not every item in a scene needs a model. The player cares about what they
use and what they walk past; the rest is background. Before you list the
items, ask the human five questions about the scene:

1. Where can the player go: walk around inside it, see it only from fixed
   views, or pass it at a distance?
2. What can the player touch, use, move or collide with here?
3. How close does the camera come to the ground, the walls and the objects?
4. What is the scene's budget: triangles, texture memory, or the slowest
   device it must run on?
5. What use does the place show: what is left out, where it wears, and how
   tidy it is?

With these answers you can propose a tier for every item, and the human only
corrects the exceptions. Do not ask about each item in turn.

## Sort the items into tiers

List every item in the scene concept, with how many there are and where they
stand. Give each one a tier and a one-line reason:

| Tier | Items | How it is made |
| --- | --- | --- |
| Interactive | What the player uses, moves or collides with: a workbench vice, a cart, a tiller, a door that opens | Its own run at the AAA tier (see [concept](concept.md#quality-tiers)), baked onto a game mesh, with its moving parts as separate items and a collision shape |
| Set dressing | Still items that the camera passes close to and sees from more than one side: a parked bicycle, a market stall, a boulder by the path, a tool cabinet | One run each at the standard tier, placed as copies where it repeats, with a simple collision shape or none |
| Background | Items seen from one side or from far away: signs high on a facade, tools on the far wall, a distant pine | No run. A flat card with the item's picture on it, or relief painted into the wall's texture and normal map. A far item that needs real depth gets one run at the distant-prop tier |
| Backdrop | The view beyond the playable space: the far canyon rim, the skyline, the sea, the sky | One wide picture on a backdrop plane or as a sky map |

The concept's use layer belongs in this list. Every loose item takes a tier
by the same tests, and every wear mark belongs to the surface that carries it.
An item or a mark that the concept shows and the list omits has been cut
without a decision.

Four tests decide the tier. Does the player interact with it? Does it move?
Is it seen close up, or from more than one side? Does it repeat? An item that
fails all four is background. When an item is unclear, put it in the
background. Moving it up a tier later costs one run. Making every item a
model spends credits, and the scene's triangle and texture budget, on things
that no one looks at.

Show the human the whole table, with the tiers and the reasons, and let them
move items between tiers. Spend nothing until they confirm it.

## Choose how each item is made

Some items need a route other than a Tripo3D run, whatever their tier:

| What the item is | Route |
| --- | --- |
| An item that repeats: crates, lamp posts, chairs, barrels, rocks | One run, placed many times. Two designs, such as a low chair and a bar stool, are two items |
| A simple shape: a ball, a plain plank, a pipe | Model it in Blender. A run costs credits for a shape that takes a minute to build |
| The shell: walls, floor, ceiling, beams, a facade, a road, a hull's deck | Build in Blender with tiling materials. Tripo3D gives a closed object with one texture that does not repeat, and a wall needs exact sizes and a texture that does |
| Terrain and plants: a cliff, a river bed, grass, a tree crown | Sculpt or generate the terrain, or build it from scans; scatter plants from a small set of modelled ones with the engine's instancing |
| A part only a few pixels thick against the item it belongs to: rope, chains, cables, rigging, a hanging lamp's rod | Build in Blender. A coiled rope or a bundle that forms a solid mass can be a run |
| Glass, water, flames and lights: lamp glass, a glass dome, the glass of a cabinet door, a stream | Build in Blender or in the engine. In the pictures, show glass as an opaque stand-in or leave it out |
| Text and logos: signs, labels, framed certificates | A plain shape from Tripo3D, with the text added as a decal in Blender or the engine |

Group items into one run only when all of these hold: they touch, they never
move apart, they share a material, they are small, and they always appear
together. A lamp fixed to its post is one item. Three loose jars on a shelf
are three items, or one item placed three times. A cart and the sacks on it
are separate items when the sacks can be taken off.

Write the inventory into the scene's spec, one row for each item, before
any picture is made. This example mixes an indoor and an outdoor scene to show
each tier:

| Item | Count | Tier | Size (m) | Route | Notes |
| --- | --- | --- | --- | --- | --- |
| Workbench | 1 | Interactive | 1.8 x 0.7 x 0.9 | Own run | Vice on the short side; drawer opens |
| Ball bearing | 16 | Interactive | about 0.05 across | Blender spheres | |
| Tall stool | 2 | Set dressing | 0.75 tall | One run, placed twice | Back legs hidden in the concept: invented |
| Street lamp | 12 | Set dressing | 4.2 tall | One run, placed 12 times | Glass and cable built in Blender |
| Sign on the far facade | 3 | Background | 0.6 across | Card from the item's picture | Seen from the front only |
| Canyon rim | 1 | Backdrop | | Wide picture beyond the river | |
| Brick wall | 4 | Shell | from the plan | Blender, tiling material | |

Every tier is the human's to confirm, every size comes from the human or from
the measuring below, and the human confirms the inventory before you spend
anything on it.

### Cards and backdrops

A background card is a flat plane that shows the item's picture, with a
transparent background, placed where the item stands. Make the picture as in
[The high-fidelity pass](#the-high-fidelity-pass), facing the camera,
name it `front.png`, and cut it out with `prepare_views.py --alpha`. A card
looks right only from the front, so use it for items that the camera sees
from one side.
Some engines, and some asset tools, can also turn a finished model into cards
for far copies; some asset tools do it with an impostor command. Check the
target engine's documentation for the equivalent.

A backdrop is one wide picture of the view beyond the playable space. Ask an
image model to extend the concept's view outside into a wide picture with
nothing in front of it, and place it on a plane beyond the openings, or use
it as a sky map. It shows no change of angle as the camera moves, so keep it
for what is far away.

## Measure each item

A scene concept gives few sizes, so measure from objects whose size is
known: a door is about 2 m tall, a seat about 0.45 m high, a stair step
about 0.18 m. Compare items that stand at about the same distance from the
camera, because perspective shrinks the far ones. Write each size into the
inventory and ask the human to confirm the sizes that matter, such as a
boat that must fit its berth.

## The low-fidelity item pass

The mock-up's stand-ins are low-fidelity meshes of the real items, not boxes
and not flat cards. Make them in Blender before any paid run, from the item
list the author approved:

1. Walk the whole approved concept set, the messy-detail and wall-band
   pictures included. For each item, record the pictures that show it and cut
   a crop of it from the clearest one.
2. Build a low-fidelity mesh of the item in Blender from the crop and the
   inventory's measured size: its envelope, the parts that read at play
   distance, and its origin and mount (the base, the hook or the wall face).
   Keep it low-poly and untextured, with its class's planned albedo as a flat
   value.
3. Group the items that stand together in one part of the scene, such as a
   shelf, a shop front, a camp fire and its seats or a stretch of river bank,
   and give each group its own close mock-up at true size, in the planned light
   and from the camera that judges that area. The author checks each group's
   sizes, contact, spacing and front-to-back order before the whole scene is
   assembled. Fix a group before the full mock-up is drawn.
4. Place every item in the full mock-up and check its size, contact,
   clearances and its place in the concept picture. An item that the concept
   draws on a wall, a kerb, a ledge or beside another item is mocked there,
   not near there: walk the concept region by region and match the placement
   first, then check clearance. Where a measured clearance forces a move, the
   move is recorded as a departure and the author approves it. The author
   approves the mock-up and the placements, and that approval fixes the final
   placement.

Record per item: the source pictures, the crop, the low-fidelity mesh and its
size, and the author's approval. Record per group: its items, its judging
camera and the author's approval. A wrong item costs one group check; found
only in the full scene, it costs a rebuild of the whole review. No item gets
a paid run before this pass is approved.

Every mock-up in this pass, of one item, a group or the whole scene, is a
low-fidelity render: rough untextured Blender meshes at flat class albedo,
made only to judge size, contact, order and composition. It is never a
reference picture and never a final image. The picture that feeds an item's
mesh run is the opposite, drawn in the high-fidelity pass: the item alone and
whole, clean and neutral-lit at high resolution.

## The final scene ships no stand-in

The final render holds production meshes only. A proxy, a low-fidelity mesh,
a flat class-albedo surface, or a card outside the background and backdrop tiers
that survives into the final scene is a defect, not a placeholder: the mock-up's
stand-ins are disposable, and every one is replaced before the scene is called
finished. Leaf cards in a crown are production geometry.
Freestanding items that a player or the camera can circle, such as lamps,
chairs, buckets, motors and crates, are real 3D objects at every judged
angle.

The follow-on faults are the same class and are judged with them: a part
that floats instead of meeting its mount; a hung item that hangs at an angle
instead of straight down from its hook; two meshes that interpenetrate; an
item that reads black beside a lit wall with no reason in the design; wear,
dirt or a decal in a space the author reserved as empty; a missing, inverted
or overlapping face that draws as a black triangle; and a focal surface whose
light is uneven or dimmer than its signed rig.

## Does it make sense where it is?

An object is never approved in isolation. For a scene meant to resemble real
life, judge every object at the scene's cameras as a thing that exists in
that place: its position (does it stand on, hang from or lean on something
that can hold it?), its orientation (does gravity and its mount take it the
way it is drawn: a tool hangs down, a ladder leans, a boat sits in the
water?), its relationship to its neighbours (clearance, contact, order and
scale against them), and the light it actually receives (is it lit as that
object would be at that spot, and does it cast the shadow it should?). A
tool that hangs at an angle, a lamp in mid-air, a box through a bench, an
item black beside a lit wall, a crate floating above the floor: each is a
defect even when the model itself is finished. Fix the scene, never the
picture. Judge and audit at the placed position, never the file at its
origin: a check that cannot see where an item stands cannot see it float or
interpenetrate.

## The mock-up-to-final parity check

Before a scene is called finished, draw the approved mock-up frame and the
final render from the same camera and put them side by side. Go item by item
through the approved mock-up and mark each check pass or fail:

1. Every item approved in the mock-up is in the final frame, at its approved
   size and place, as its production model; no stand-in or extra card appears.
   Its place is the one the author approved on the region mock-up and the
   concept picture, not merely a place that clears the play zones.
2. No surface is flat-shaded or an untextured class albedo.
3. No two meshes interpenetrate, and the clearance table still holds.
4. A hung or mounted item meets its mount and hangs square: a tool hangs down
   from its hole, a rail item hangs vertical, a shelf item sits on its shelf.
   Check from two angles, not only the master.
5. No freestanding item is a card or impostor at any judged angle.
6. Every item in a lit pool reads as lit, and any item left dark has the
   design's reason recorded.
7. The reserved spaces, such as empty display spaces, waiting areas, the play
   zones and any area the author reserves, carry no wear, dirt or decal. Every
   display space, such as a shop window, a lit niche or a product plinth, has
   its own light, visible or explained by the scene, and its pool. A display
   space that the light plan marks as lit and that stands dark is a defect, not
   a mood.
8. No black triangle, hole or flipped face is visible.
9. The focal surface's own light matches its signed rig and is even across it.
10. Each object can exist as drawn where it stands: supported, oriented by
    gravity and its mount, clear of its neighbours, scaled against them, and
    lit and shadowed as it would be in the real place. For a scene meant to
    resemble real life this check is critical: it is the one an isolated
    model review cannot make.
11. No visible z-fighting or coplanar flicker appears as the camera moves. No
    duplicate or overlapping faces show inside one model or across objects,
    and every decal clears its host surface.
12. No mip or filter shimmer appears at play distance or during camera
    movement: compressed textures carry full mip chains with linear mip
    filtering, and slanted surfaces request anisotropy.

A failed check returns that group to the mock-up stage: fix the group, have
the author pass it again, and redraw the final frame. Record the checks with
the frame numbers, the reviewer and the result. A group that passes in the
mock-up and fails here is a production defect, not a design change, and the
same class of defect is added to this list.

## The high-fidelity pass

After the mock-up and placements are approved, each item that gets a run
needs its own concept: the item alone, whole, in the scene's design.

**Only after the author approves the item list.** The inventory and each
item's tier are signed off first. Then walk the whole approved concept set,
not one picture: the wide master, the messy-detail picture, the wall-band and
any close pictures. For every item, record which pictures show it and crop it
from the clearest one; a part hidden in that picture may show in another, so
keep the others beside it. An item no picture shows whole gets a close design
from the author before its drawing.

The crop and the scene are inputs to the drawing. The drawing and the views
made from it are the mesh run's inputs. Never feed Tripo3D a scene or a crop.

1. Crop the item from the scene, with some margin. The crop is a reference
   for you and the reviewer. It is not an input for Tripo3D.
2. Give an image model the whole scene and the crop, and ask for the item
   alone (the prompt is below). The result is the item's concept, and the
   human accepts it as in [concept](concept.md#accepting-the-concept).
   For an item with lettering, a tin's label or a sign, feed the mesh run the
   single approved picture, not a generated four-view sheet: the sheet can
   garble the lettering even when each view looks right. Keep a label as a
   decal in Blender when the mesh's own texture still smears it, and read the
   lettering on the finished model at its output size. Generated lettering in
   a baked texture never passes unless it reads cleanly at play distance; a
   label is a decal with a type render, not a texture the mesh improvised.
3. Make the item's views from that concept, as in
   [pictures](pictures.md).
4. Show the item's drawing and its views to the author. The author approves
   them before the item's run; record the approval with the item.

A prompt for drawing an item out of a scene, with a chair as the example:

```text
Image 1 is a scene. Image 2 is a close crop of one item in it: the <item>
that stands <where it is in the picture, for example: at the right of the
picture, beside the forge>. Draw only that item, alone and whole, as
a product photograph for a 3D model reference: three-quarter view from a
little above, the whole item in frame with space around it. Keep its design
exactly as in images 1 and 2: <every distinctive part in words, for example:
its legs are SQUARE in section, straight and slightly tapered, not turned,
not round; a long slot is cut through the middle of the top rail>. <The
material and its colour in words, for example: the whole chair is light
honey-coloured pine with a clear varnish, the same light wood as the
workbench in image 1, not a dark brown.> Complete the parts that image 1 hides,
such as <the back legs>, in the same style. Leave out everything else: no
wall, floor or other object, <no tools, and no coat hung over the back>.
Plain light grey background, soft, even, neutral white light, no coloured
light from the scene, no cast shadow. No text.
```

Name each distinctive part and each colour in words, as above. An image model
puts the common version of a part in place of an unusual one: turned legs for
square ones, a plain rail for a slotted one. When it takes out the scene's
light it also guesses the material colour, and light wood comes back dark
brown. A prompt that names the parts in general terms only fails in both ways.

Rules for this step:

- **Take out the scene's light.** Lamp light, dusk or coloured light in the
  scene shifts every colour. Ask for neutral white light, and judge the
  item's colour as the colour of its material, not as it looks in the lit
  scene.
- **Mark what was invented.** Parts that the scene hides, such as the far
  side of a cabinet or legs behind a table, are invented in this step. List
  them in the item's checklist, and have the human accept them.
- **Small items invent detail.** An item that is only a few dozen pixels
  tall in the scene shows almost no detail, and the drawing invents it.
  Accept that, or ask the human for a close design of the item.
- **One style for every item.** Give the whole scene with each drawing, not
  only the crop, so that wear and colour stay the same across items.
- **Straighten the item.** The scene shows each item at an angle and in
  perspective. The drawing shows it upright and whole. Check its
  proportions against the sizes in the inventory, not against the
  perspective picture.
- **Leave out what Blender builds.** Chains, ropes, glass and lamp rods stay
  out of the item's pictures, as the inventory says.
- **Record the chain per item.** The source pictures, the crop, the drawing
  and its acceptance, the views, and the run's output. A reviewer follows
  the record; an item with no approved drawing does not run.

## Put the scene back together

A scene judged against its concept follows the stage order in
[pipeline](pipeline.md#the-order-of-work): the lit mock-up review comes first,
with the shell and every item as a proxy at true size under the planned light,
signed by the author before any item is modelled. The steps below are Stage 3
of that order.

1. Finish each item with `finish_model.py`, at the height from the
   inventory and with its front to -y.
2. Build the shell in Blender: walls, floor and beams, or the ground, road and
   facades, as simple meshes at the sizes from the inventory, with tiling
   materials from a material library or the project's own. An object generator
   is not the tool for these.
3. Place the items with a layout script that reads the finished files,
   never by hand, so that the scene rebuilds from the raw files. Place a
   repeated item as linked copies that share one mesh: `obj.copy()` without
   copying `obj.data`.
4. Render the scene from each judged camera, and give the render and that
   view's concept side by side to the reviewer.

Keep each item as its own file, load it once and place copies with the engine's
instancing. Large static pieces of the shell, such as a cliff or a whole
building, can keep a detailed mesh where the engine draws clustered geometry;
its documentation says how. For a browser target, see
[blender](blender.md#for-the-target-engine).
