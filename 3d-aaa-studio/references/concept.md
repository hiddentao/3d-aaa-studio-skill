# Spec and concept art

The mesh copies its input pictures, and the pictures copy the concept art. So a
model starts with a written spec and a concept that the human accepts. Every
later step is checked against these two. A model that must match a whole scene
starts here too and then goes on to [scenes](scenes.md).

Sections:

- [The spec](#the-spec)
- [Quality tiers](#quality-tiers)
- [Concept art](#concept-art)

## The spec

Write the spec before any picture exists, and keep it in the project as
`spec.md` beside the raw files. Ask the human for each field you cannot
take from their brief. Do not guess a size or a budget.

| Field | Example | Used by |
| --- | --- | --- |
| Name and use | A hero prop, seen up close in a game | The quality tier below |
| Target | A desktop, console or phone game, a web page, or a film render, and the engine that draws it | The Blender finish and the hand-off |
| Size in metres | 1.0 wide, 0.7 deep, 0.75 tall | `--height`, and the ratios the reviewer checks |
| The front | The face with the control panel | The front view and `--turn` |
| Parts by side | Front: screen; own left: cable; back: fins | The view prompts and the checklist |
| Materials and wear | Olive-drab painted steel, chipped edges, rubber bumpers | The concept prompt and the colour checks |
| Parts for Blender | A 0.4 m antenna; glass; rope; foliage | What the pictures leave out |
| Pose and movement | A-pose for rigging; a lid that opens | The views, and whether parts are separate runs |
| Game mesh | 30,000 triangles, 2048-texel maps, two levels of detail | `bake_maps.py` and `finish_model.py` |

Name each part by the object's own side: front, back, own left, own right,
top. The object's own left is on the viewer's right when you face its front.

Parts that Tripo3D cannot make well go in the "Parts for Blender" row from
the start: anything only a few pixels thick in a picture (antennas, wires,
rope, chains, twigs), glass and water, foliage, and cloth that hangs free.
The pictures leave them out, and Blender builds them.

## Quality tiers

The tier decides the picture size, the Tripo3D settings and the Blender
work. In a scene, the item's tier in
[scenes](scenes.md#sort-the-items-into-tiers) picks it: interactive items are
AAA heroes, and set dressing is a standard prop. Credit figures are list
prices from dry runs with `tripo-cli` 0.11.4 on 2026-11-27.

| Tier | Pictures | Tripo3D run | Blender |
| --- | --- | --- | --- |
| AAA hero | 2048 px, four views | H3.1 with `geometry_quality=detailed` and `texture_quality=detailed`: 60 credits, or 70 with 8K maps | Bake onto a game mesh with `bake_maps.py` |
| Standard prop | 1024 to 2048 px, two to four views | H3.1 with detailed textures: 40 credits | `finish_model.py` with `--levels` |
| Distant prop | One 1024 px picture | H3.1 with standard textures and a low `face_limit`: 30 credits | `finish_model.py` with `--levels` |

Every AAA run is over 50 credits, so ask the human before it, as SKILL.md
says.

## Concept art

The concept is the design target: what the finished model must look like.
It comes from the human, or you make it with an image model and the human
accepts it.

A concept for a 3D model shows:

- the whole object, alone, with space around it;
- a three-quarter view from a little above, so that two sides and the top
  show;
- real materials and every detail the mesh must have, because the views
  and then the mesh copy only what a picture shows;
- a plain light grey or white background and soft, neutral white light.
  A warm or coloured light moves every colour that the views copy from the
  concept.

For a character, ask for the pose the views need, A-pose or T-pose (see
[pictures](pictures.md#characters-and-creatures)). Tripo's own image tools
have a `t_pose` template that puts a figure into that pose.

### Show the place in use

**Check a sign, flag, statue or symbol before it enters the picture.** Know
what it means and if its place and use are respectful, or use a plain invented
design.

A concept for a single prop shows the object. A concept for a scene shows the
place being used, because the eye reads realism from use as well as from
light.

- **Choose the amount from the scene and the shot.** A workshop, a kitchen or a
  fishing boat carries its gear, its marks and its repairs; a formal hall, a
  showroom or a hero product shot stays clean. State the amount in the brief in
  words the picture can show, such as "a tidied workshop, gear in three small
  clusters, clear floor around the bench", "an old street after rain, two parked
  bikes, no litter" or "a formal hall, no loose objects".
- **Put clutter in clusters, not an even sprinkle.** Give each wall, corner or
  stretch of ground one group, leave calm areas between them, and keep the space
  the game or the story needs clear. The picture must show that clearance
  honestly.
- **Show wear where use happens, at the camera's scale.** A handle darkens
  where hands hold it, a floor wears along a path, salt blooms at a wall's
  base, soot sits above a stove, dust collects in joints. A mark too small to
  see at the judged camera is not worth painting.
- **Carry every use item into the asset list.** The concept's clutter is
  built, carded or recorded as cut. A clean mock-up that drops it without a
  note is a different place.
- **Show the air, the ground joins and the weather.** Ask for haze with
  distance, soft shadow edges, damp or dust where the place has it, and
  plants or stones at the foot of walls. The
  [technique plan](techniques.md#the-technique-plan) starts from the scene's
  kinds, but it adds no item that this picture lacks without the author's
  decision.
- **Keep the use consistent across the set.** One place has one level of
  tidiness and one set of marks; a suddenly spotless view does not belong to
  the same place.

### One dressed picture, many views

Generate one fully dressed source picture from the best camera, then derive
the other views from it with a multi-angle model. Each view generated from the
brief alone is an independent invention, so props, places and light drift
between them.

- **Use a model with camera controls.** fal.ai hosts several:
  `fal-ai/qwen-image-edit-2511-multiple-angles`, and the Plus and 2509
  variants in its LoRA gallery. The 2511 endpoint takes `horizontal_angle`
  (azimuth, 0 to 360 degrees), `vertical_angle` (-30 to 90 degrees), `zoom`
  (0 to 10) and an `additional_prompt`. Other services carry equivalents.
- **Choose the angles from the judged cameras.** Rotate to the cameras the
  game actually uses, not to arbitrary angles.
- **Correct the source first.** A wrong prop, place or light in the source
  repeats in every view. Review the source before rotating.
- **Review every output against the source.** A rotation can invent, move or
  lose items, especially at large angles. Compare each view with the source
  and the dressing list. If a view fails, fix the source or the prompt and
  rotate again; do not patch one view alone.
- **Record the source, the model and every angle** with the set, with the
  seed where the model returns one, so the set can be made again.
- **The rotations are concept art, never geometry.** A large rotation can be
  physically inconsistent; the mock-up and the camera fit remain the geometry
  check.

### Draw the bare frame

Props hide the structure that holds a place up: the foot of a post, the end
of a beam, the line where a wall meets the floor. When the master picture
hides such parts, edit it once to take out every loose item, so the planner
can see the whole frame.

- **Edit the master. Do not draw the place again.** Give an image-editing
  model the master and ask for the same camera, crop and light, with every
  loose item removed, named from the inventory. Tell it to keep every post,
  beam, brace, board, wall, opening and fixed fitting where it is, and to show
  plain floor and wall behind what it removes.
- **Check that the visible structure stayed in place.** An image model also
  redraws what it was told to keep:

  `uv run --script tools/check_edit.py pictures/main.png bare-frame.png
  --inventory inventory/planner-inventory.json --out bare-frame-check.png`

  It looks for each piece of visible structure in the edit and fails the ones
  that moved or changed. When one fails, edit the master again. Never plan
  from a picture that failed.
- **The bare frame never overrides the master.** What it shows behind a
  removed item is a guess. Use it to see how hidden members may run, then
  confirm each one from another view, from the load path or with the author. A
  value that only the bare frame shows goes to the author as a question, with
  the bare frame as the proposal.
- **Keep it out of the measurements.** Do not inventory it, measure it or
  compare a render with it. Store it with the set, marked as an edit, with its
  prompt and model.

The same check serves an edit that should change only the light, such as an
evening version of a day picture. Run it without `--inventory`, and every part
of the picture must stay in place.

### Say where a detail sits in the picture

Image models confuse an object's own left and right. A prompt that puts details
on "the crate's own left side" and "the crate's own right side" comes back with
the sides mixed up. The same prompt with each visible face named by its place in
the picture gives every detail in the right place. So:

- name the faces that show by where they are in the picture: "the face on
  the LEFT of the picture is the front";
- leave the hidden sides out of the concept prompt. The back and the far
  side come in with the views, from the spec.

A concept prompt that passed:

```text
Concept art for one AAA game prop, to be built as a 3D model: a rugged
military field supply crate for a realistic sci-fi game, 1.0 m wide, 0.7 m
deep, 0.75 m tall. Photorealistic, physically based materials, high detail:
olive-drab painted steel with paint chipped on the edges down to bare steel,
black rubber corner bumpers, steel bolts, light dust. Three-quarter view
from above the crate's top edge, so exactly two side faces and the top show.
The face on the LEFT of the picture is the front: a recessed control panel
with a small dark screen and a red latch handle, and nothing else. The face
on the RIGHT of the picture is a side: a blue-grey panel with a coiled black
cable hanging on a steel hook, and nothing else. A thin antenna mast about
0.4 m tall stands on the top at the far corner of that right-hand face. The
whole crate in frame with space around it. Plain light grey background, soft
studio light, a faint contact shadow only. No text, no other objects.
```

### Choosing an image model

Any image model that takes reference pictures as input works for the
concept and the views. Tripo3D's own image tools run through `tripo-cli`
and bill Tripo credits:

```bash
tripo generate text-to-image "<prompt>" --model banana_pro -p size=2K
tripo generate image-to-image concept.png --prompt "<prompt>" -p template=t_pose
```

`tripo docs --topic commands/generate` lists the models (Seedream, Google's
"banana" family and OpenAI's `chat_image` family) and their size rules. On
Tripo's price list, read on 2026-11-27, a picture costs 5 to 20 credits by
model and size. These commands have no dry run.

Any image model that takes reference pictures can do this step, so use the one
the human already pays for. One that works is Google's Nano Banana Pro through
fal.ai (`fal-ai/nano-banana-pro` and `fal-ai/nano-banana-pro/edit`), at USD
0.15 for a 2048-pixel picture on 2026-11-27.

### Accepting the concept

1. Make two to four candidates, each a fresh generation.
2. Check each against the spec: every part on the right side, the ratios,
   the materials. Drop the ones that fail.
3. Show the rest to the human. The human picks one, or asks for changes.
   Make changes as fresh generations from the brief and the best candidate,
   not as edit after edit of one picture.
4. Keep the accepted concept with its prompt, its model, its seed and the
   date. It is the target for the checklist in [pictures](pictures.md).

When the concept and the spec disagree, for example on a size, ask the
human which one wins.
