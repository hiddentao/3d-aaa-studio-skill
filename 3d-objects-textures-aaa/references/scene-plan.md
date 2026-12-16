# From concept pictures to a scene plan

A mock-up built straight from the inventory is a guess at the room. The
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
- [Adversarial review of the plan](#adversarial-review-of-the-plan)
- [The plan template](#the-plan-template)
- [From plan to mock-up](#from-plan-to-mock-up)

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
together, how it connects to the room or another item, which way gravity and
its mount take it, and how the light and shadow fall on it. Texture detail
belongs to the material stage.

## Read the concept as a 3D scene

Work on each picture, then reconcile the set. A picture is evidence about one
moment of one space, not a flat layout.

- **Recover the camera.** Record the eye height, the horizontal field of view
  or an estimate from the vanishing points, the heading, and where the
  horizon and the camera stand. Identify the foreground, midground and
  background and the floor area each object stands on. Note where a painted
  perspective cheats, so the plan does not copy the cheat into 3D.
- **Set the frame.** Fix the origin, the axes and the unit in metres on the
  floor plan, and say which side of a picture maps to which side of the 3D
  scene. Use the same frame in the plan, the placement registry and the
  build.
- **Measure from anchors.** Derive sizes from objects whose sizes are known:
  a door of about 2 m, a seat of about 0.45 m, a table of about 0.75 m, a
  stair riser of about 0.18 m, bricks and floorboards at their real scale, a
  person. Compare items at about the same depth before trusting a ratio.
  Record the size and where it came from.
- **Divide the picture into sections.** Mark floor, walls, roof, openings,
  each wall bay, the stage or focal area, and each cluster of items. For each
  section write what part of the 3D space it shows and how deep it is.
- **Read shadows and occlusion.** What overlaps what sets depth order. A
  contact shadow proves an item stands on or touches its support. A cast
  shadow gives the direction, height and softness of the light that throws
  it. A reflection shows what faces a glossy surface.
- **Reconcile the views.** Rotated and side views can invent or move items.
  Where two views disagree, say which view governs, record the change in a
  table and flag what needs the author's decision.

## The plan's parts

Write every part below. Each section ends with the evidence from the
pictures and the confidence: `seen`, `inferred` or `unknown`.

1. **Frame, cameras and dimensions.** Room or site size, origin, axes, floor
   level, judged cameras with lens, eye height and heading, scale anchors and
   the main bays and spans.
2. **Structural skeleton and connections.** Walk the load path from the
   ground up: foundations and floor, walls and openings, posts and columns,
   primary trusses or beams, secondary members (purlins, joists, braces,
   rafters, battens), tertiary fixtures and cladding. For every member give
   its id, kind, section size, material and finish, its span and bay rhythm,
   its ends and how each end connects (post and beam, mortise or tenon,
   bolted plate, strap, bracket, corbel, lap joint), its angle or pitch, and
   what rests on it. State whether each post stands on a wall or inboard of
   it. List roof pitch, brace angles, stair rise and run, and similar
   geometric values, and check that every brace meets two members.
3. **Openings and fixed surfaces.** Doors, windows, hatches, arches and
   their frames, mullions, sills and heads, with their shapes, sizes,
   positions and the wall each pierces; floors, decking, steps, stage and
   any fixed platforms with their levels, materials, bond or board direction
   and wear. Mark the reserved zones: clear aisles, focal working space,
   camera paths, door swings, hanging fixture drops and judged sight lines.
4. **Items.** One row for each item id, with its count, role and tier in the
   scene. Give its concept source (picture and the region that shows it),
   approximate position in the scene frame, footprint, facing, and how it
   meets gravity and the structure: freestanding on the floor, resting on a
   named item, stacked on a named item, leaning against a named member or
   wall, hung from a named beam or hook on a chain or rope, or fixed to a
   wall with a stated mount. Record the parts that read (envelope, main
   volumes, lid, legs, glass, handle), their materials, colours and finish,
   the contents that show through or inside, the visible display detail such
   as a label, dial, painted motif, card face or crest, the wear at the
   judged distance, and the estimated dimensions.
5. **Clusters and dressing density.** Group the items as the pictures group
   them, give each group its count of each piece, its front-to-back order,
   what it hides and what hides it, and the calm space the concept leaves
   between groups. A plan that lists one of each type where the picture
   shows a row fails the density check.
6. **Lighting and shadow plan.** List every source per lighting state: sun
   through a named opening, sky fill, practical spots, points, area lights
   and emissive surfaces. For each give its kind, position or direction,
   aim and cone, relative power, colour temperature, whether it casts a
   shadow, and what the picture shows it lighting. Derive positions from
   where highlights sit, where shadows start and how long they run. Record
   the pools, the falloff and the dark gaps; what the windows show outside;
   bounce, reflection and mist or dust in the beams. Mark each source on the
   plan and state which fixtures are on in which state. Do not add an
   ambient source the pictures do not show.
7. **Materials, use and wear.** For each surface class give the material,
   the colour family, roughness and gloss character, the pattern and its
   scale and direction, and the wear and use marks visible at the judged
   camera: paths worn in the floor, soot above a lamp, dust on ledges, a
   chair pulled out, cards scattered. Tie each mark to where use happens.
8. **Ambiguities and decisions.** List every item shown partly or only in
   one view, every hidden side that will be invented, every view conflict,
   every item kept or cut and why, and every departure with the number that
   forced it. Put each question that needs the author in a numbered list.
9. **Provenance.** Keep one table that links every plan item and structural
   part to the picture and region that shows it, and later to its mock-up id
   and its model. An item that no picture shows needs the author's recorded
   reason before it enters the registry.

## Adversarial review of the plan

The builder writes the first full plan. A separate reviewer who wrote none of
it then tries to fail it against the accepted pictures:

- Walk each picture section by section. Every visible object, structural
  member, connection, fixture and light source has a row; every row has a
  place in a picture or an author decision.
- Attack the geometry: members that float or miss a joint, braces that meet
  nothing, angles and spans that contradict a view, posts on the wrong line,
  items through walls, items with no support, stacks that cannot hold.
- Attack the placement: moved items, reversed order, missing clusters, one
  piece where the picture shows many, clutter in a calm zone, items in free
  space instead of beside what they touch or lean on.
- Attack the evidence: a shadow that contradicts a stated light, a light
  that cannot produce the shown pool, a material or display detail the
  picture lacks, an item in the plan with no picture source.
- Write each finding as a blocker, major or minor line with the picture and
  region, the contradiction and the fix. The builder revises the plan,
  answers each finding and records the round in the plan's review log.

Repeat the review and revision rounds until the reviewer passes the plan or
finds only details that are too small to read at the judged cameras, such as
a tiny mark in a corner of a wall map. Then the reviewer may stop early. The
soft cap is ten rounds: if open findings remain after ten rounds, stop and
take the plan and findings to the author for a ruling instead of looping. The
author may ask for more rounds.

## The plan template

```markdown
# Scene plan: <name>
Concept set: <files>    Frame: origin, +x, +y, +z, metres
Review log: round, date, reviewer verdict, open findings

1. Frame, cameras and dimensions
2. Structural skeleton and connections
| id | member | section | material | span | connections | angle | bears on |
3. Openings, fixed surfaces and reserved zones
4. Items
| id | item | count | tier | source | position | facing | support/mount | parts | materials | display detail | size | confidence |
5. Clusters and dressing density
6. Lighting and shadow plan (per state)
| id | source | kind | place/aim | cone/power | colour | shadows | pools and evidence |
7. Materials, use and wear
8. Ambiguities, author questions and decisions
9. Provenance: plan id -> picture region -> registry id -> model
```

## From plan to mock-up

The shell builder and the placement registry read the signed plan: every
structural member, opening, stand-in item, support or mount, fixture and
reserved zone has a plan id. A mock-up finding that comes from a missing or
wrong plan row returns to the plan, is fixed there and re-reviewed before the
mock-up is rebuilt. The mock-up review then checks the render against the
plan and the pictures; it does not repeat the plan's work.
