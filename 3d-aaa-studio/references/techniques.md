# The rendering techniques of an AAA scene

**The techniques are not optional.** Apply all of them wherever the scene has
their subject and the platform can run them; what the engine lacks is built, or
a named substitute stands in until then. Only a measured frame rate switches one
off, at run time.

Good models under weak rendering still look like a student project. This
reference lists the techniques that studios use to draw a scene, the subject
that calls for each one, and what the art must carry for it to work. Most of
them fail silently when the art was not prepared: light cannot pass through a
leaf whose material has no thickness, and a rock cannot blend into ground that
stores no height.

When a technique is on and the picture still looks wrong, go to
[diagnosis](diagnosis.md).

Open it before the concept is drawn, again when you write the scene plan, and
at the start of every later stage.

Sections:

- [The technique plan](#the-technique-plan)
- [Switch off only at run time](#switch-off-only-at-run-time)
- [Name the scene's kinds](#name-the-scenes-kinds)
- [When each technique is decided](#when-each-technique-is-decided)
- [Habits that come before any effect](#habits-that-come-before-any-effect)
- [Light](#light)
- [Shadow and contact](#shadow-and-contact)
- [Sky, air and weather](#sky-air-and-weather)
- [Reflections](#reflections)
- [Surfaces](#surfaces)
- [Ground and rock](#ground-and-rock)
- [Plants](#plants)
- [Water](#water)
- [Cloth and ropes](#cloth-and-ropes)
- [Particles and effects](#particles-and-effects)
- [Detail and distance](#detail-and-distance)
- [Characters and small life](#characters-and-small-life)
- [Camera and lens](#camera-and-lens)
- [The final image](#the-final-image)
- [Tools that judge the picture](#tools-that-judge-the-picture)
- [Where these techniques meet the bake
  rules](#where-these-techniques-meet-the-bake-rules)
- [Choices with a better one](#choices-with-a-better-one)
- [Prove each technique on the drawn
  frame](#prove-each-technique-on-the-drawn-frame)
- [The frame checklist](#the-frame-checklist)
- [Sources](#sources)

## The technique plan

**Every scene carries a technique plan.** When the scene holds a technique's
subject, the technique is core: it gets a row, and it is built. The plan is
part 11 of the [scene
plan](scene-plan.md#the-plans-parts), and no mock-up starts without it. A
technique nobody wrote down is noticed at parity, after the models that needed
it have been paid for.

1. [Name the scene's kinds](#name-the-scenes-kinds) and its other subjects.
2. Walk every table below, id by id. A technique is core when its `Core for`
   cell is `all` or names a kind or a subject that the scene has. Commas
   separate alternatives, and one of them is enough. A `when` or `unless`
   clause covers every alternative before it. A core technique whose own
   subject is absent in every state of the scene takes `leave out`, with that
   subject named: under full cloud there is no sun for a sun shadow.
3. Give each core technique its own row. Techniques that lack the same subject
   may share one `leave out` row, such as `W1 to W12 | no water`. Every id
   stands in the plan once, so a forgotten one shows.
4. Read the target engine's current documentation for each row, and write the
   setting that turns it on, never from memory. An unknown setting is often
   ignored without an error, and the scene ships without the technique. A
   value that the lit review tunes is marked `set at 1 lit` and goes on the
   light sheet.
5. Give the row one status:

| Status | Means | The row must also hold |
| --- | --- | --- |
| `use` | The engine has it and the scene uses it | The engine setting and the asset that feeds it |
| `engine lacks it` | The platform could run it, but the engine has no such feature | The nearest thing that the engine can do, drawn now; what the eye loses; what must be built |
| `platform lacks it` | No target device has a route to it, in hardware or in software | The routes that were checked, the substitute drawn now, and what the eye loses |
| `leave out` | The scene has nothing for the technique to act on | The missing subject, by name |
| `author's no` | The author refuses a technique that the scene could use | The author's written decision, its date and its reason |

```text
| id | technique | status | setting, substitute or reason | devices and loss | what the art must carry | stage | proof |
| S2 | soft shadow edges | use | sun angular size 0.53 degrees | all: none | nothing | 1 lit | s2-on.png, s2-off.png |
| G2 | objects joined to the ground | engine lacks it | skirt of gravel meshes at each foot; build: read the ground picture in the object shader | all: the ground's colour does not climb the object | gravel meshes | 3 | g2-on.png, g2-off.png |
| R8 | traced reflections | engine lacks it | R2, then R1; build: trace a tree of boxes in a compute shader | all: things outside the view are missing | simple ray meshes, R1 captures | 4 | r8-on.png, r8-off.png |
| F11 | HDR output | platform lacks it | checked: HDR canvas, HDR video layer, wide-colour canvas; none here; F1 to the standard range | all: glints stop at white | - | 5 | f11-on.png, f11-off.png |
| A8 | cloud shadows | leave out | the brief sets a clear sky | - | - | - | - |
| N1 | small life | author's no | no animals, decision of 3 March: the town was left long ago | - | - | - | - |
```

A technique that runs only on some target devices is `use`, with the
substitute for the others in the fifth column. The proof of a row that draws a
substitute shows the substitute on and off.

**`leave out` has one valid reason: nothing to act on.** Cost, time, taste and
"the preset has it off" are not reasons, because nobody knows before the frame
is drawn what the technique gives or costs. [Measurement on the
device](#switch-off-only-at-run-time) settles later what runs there.

**A missing hardware feature is not a missing route.** A browser with
compute shaders can [trace rays][bvh] and [choose clusters of
triangles][clusters] although it has no ray queries or mesh shaders. When its
engine does neither, L12, R8 and D10 are `engine lacks it`.

**An `engine lacks it` row is not finished.** Build the technique, in the engine
or beside it, then change the row to `use`. The substitute stands only until
then. Such a row blocks the final gate, unless the author signs it with a
date.

**The agent never proposes `author's no` for cost, time or speed.** Those
belong to the [switch-off order](#switch-off-only-at-run-time). A yes to "may
we skip this, it is slow?" is a guessed cost with a signature under it.

**A technique row never adds an item.** Birds, leaves, motes, clouds, weeds
and decals are content, and the master picture decides content. When a core row
needs something that no picture shows, ask the author: a yes enters the scene
plan as an `author's decision`, and a no makes the row `author's no`.

The reviewer of the scene plan fails the plan when:

- a technique id is missing, or a cell marks a technique as optional;
- a `use` row has no setting;
- an `engine lacks it` row has no substitute, or does not say what must be
  built;
- a `platform lacks it` row does not name the substitute and the routes that
  were checked, or the reviewer finds a hardware or software route;
- a `leave out` row does not name the missing subject, or a judged view shows
  that subject;
- an `author's no` row has no written decision, or answers a proposal of the
  agent about cost, time or speed;
- the switch-off order is missing.

## Switch off only at run time

**The scene ships with every technique of its plan on.** Only the engine's
quality control, or a quality preset, may lower or switch off a technique, on a
device whose measured frame rate requires it. A cost that somebody guessed
beforehand removes work that the device may well have carried.

Write the switch-off order under the technique plan. What viewers miss least
goes first. The settings and savings stay empty until they are measured:

```text
| step | id | lower first | then switch off, and draw | what the eye loses | device | frame time before and after |
| 1 | F14 | - | off | faint texture in flat areas | - | - |
| 2 | E1 | 10 m in place of 20 m; half the motes | off | no dust in the far beams | - | - |
| 3 | C2 | 12 cloth points a side in place of 24 | C1 | flags no longer fold | - | - |
```

1. **Order the steps by what the eye loses.** Compare the on and off captures
   and a moving clip of each technique in the judged views, and put the
   smallest visible loss first. Until those exist, start from this order:
   grain, colour fringe and flare (F14, F10, V8); sparkle and thin films (M22,
   M18); shadows inside relief (M19); the far part of small life and particles
   (N1, E1, E5); traced light, which hands over to its substitute (L12, R8);
   shadow pages, which hand over to S1 and S6 (S10); simulated cloth and smoke,
   which hand over to C1 and E4 (C2, E9).
2. **Name what is only ever lowered.** Light, shadow and contact, haze and
   clean edges (L2, S1, S2, S3, S4, A2, F6) carry the picture. Light units,
   exposure, tone curve and grade (L1, F1, F2, F4) stay the same on every
   preset, so that the mood survives on the weakest device.
3. **Lower before you switch off.** Take resolution, distance, sample count
   and number of objects, in that order, and measure before you go on to
   "off". A lowered technique still does part of its job. The render size of
   the whole frame is such a setting too, with F13 to repair it.
4. **Measure on the device.** Use the shipped build, its heaviest judged view
   and a moving clip, and read frame time as
   [craft](craft.md#delivery-in-practice) says. Measure with everything on.
   While the device misses its target, take the next step and measure again, and
   stop at the first step that reaches it. Write the device and both frame times
   in the row. A step that saves nothing measurable leaves the order, and its
   technique stays on.
5. **Let the engine take the same steps.** When its quality control works
   live, it steps down only after the frame time has stayed over the target,
   and steps up more slowly, so that the picture does not flicker between two
   states. Lock it during every capture.

A preset holds only steps that were measured on its class of device. A device
of no known class starts with everything on.

The [first-frame
budget](pipeline.md#set-the-first-frame-budget-before-anything-is-built)
decides when a technique arrives, never whether it does: its shaders and maps
may load after the first frame.

Comfort is separate from speed. A viewer may turn off blur, shake and bob on
any device (V6).

## Name the scene's kinds

A scene has one or more kinds. Write them at the head of the technique plan,
with every other subject that a `Core for` cell names and the scene holds, such
as rain, a waterfall, glass or a mirror.

**A scene of a place imitates a photograph unless its brief says otherwise.** So
it carries the marks of film and lens (F10, F14, V8). A single product or a
plain backdrop does not, unless its brief asks for a photograph: there grain is
noise on a clean surface, and a dark corner is a stain on the page.

| Kind | Take it when the judged cameras show |
| --- | --- |
| `interior` | A room, a hall, or a view from inside one |
| `outdoor` | Open sky or land |
| `night` | A state, dusk included, where lamps, windows or the moon give much of the light |
| `plants` | Grass, trees, hedges, moss or pot plants |
| `water` | Any surface of water, still or moving |
| `cloth` | Flags, awnings, curtains, sails, laundry, ropes or cables |
| `far` | Anything beyond about 100 m that the haze does not hide |
| `moving sun` | A time of day that changes while the scene runs |
| `fast` | A camera or subject that crosses the frame in under a second |
| `people` | Characters or animals |

`all` in a table below means every scene, a single displayed object included.

## When each technique is decided

A technique decided late costs a rebuild. Use this table as the checklist at
the start of each stage.

| Stage | Decide or prepare |
| --- | --- |
| 0. Mood art and cameras | The kinds; the hours and the weather; the sun's side for each judged camera; near, middle and far layers; the subject and lens of each view (V1, V2, V3). Ask the picture model for the air, the wet marks, the plants and the cloth that the scene will have, or the target will show a scene without them |
| 0b. The scene plan | The technique plan, with every id in it. The switch-off order, with its measurements still empty. The author's decision on each technique that the author refuses |
| 1. Mock-up, clay pass | Shapes that a technique needs: where light probes stand, water depth and shore slope, where cloth is pinned, ground height under every foot, cards kept out of near view |
| 1. Mock-up, lit review | Light, bounce, shadow softness, contact, haze density, sky and fixed exposure (L, S, A and R rows, W1, W3, F1, F2, F6, F9, F13, F16, F17), before any texture exists |
| 2. Materials | The map set, detail and far scales, layer masks, wetness, light through thin things (M rows, G1, G3, G9, F7); the path-traced reference (T1) |
| 3. Models and dressing | Rounded edges, levels of detail, wind weights, crown normals, leaf cover in small mips, ground joins, decals, small life (P, C, D, N and E rows, the other G and W rows) |
| 4. Freeze and bake | Light maps, probes with sky visibility, reflection captures, the ground picture |
| 5. Parity | First the finish: bloom, grade, sharpening and grain (F4, F5, F8, F10, F14) and the lens effects (V4 to V8), then F3, F15, F11 and F12. Then the proof for each row that draws something, with T2. Then the measured switch-off order. Last, the views on the lowest preset and the frame checklist |
| 6. Final targets | Nothing new. The target is painted from the parity render |

## Habits that come before any effect

1. **Set a target first.** Pick photographs or signed concept views before
   building. Without one, each review asks "is it better than yesterday?"
   and never "is it good?".
2. **Read each judged view in grey** with the value plan in
   [craft](craft.md#composition-colour-and-grade). Colour hides a weak value
   plan; grey does not.
3. **Put the main light to the side of the main view.** A sun behind the
   camera removes every shadow that shows form. A sun behind the subject
   leaves it black.
4. **Let the main light lead, and set the exposure from the focal surface.**
   When shade is still too dark, look for missing bounce (L2) or use F2. A
   flat fill hides the shapes instead.
5. **Keep quality even.** One flat wall beside a scanned one makes both look
   wrong. Raise the weakest item in view before you improve the best.
6. **Leave quiet areas.** Detail everywhere gives the eye no subject.
7. **Move everything with one wind.** Still flags beside swaying trees read
   as a fault at once.
8. **Look at every lighting state after each change.** A fix for noon often
   breaks dusk.

## Light

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| L1 | Real light units with a fixed exposure per lighting state | Sun, sky, lamps and screens keep true ratios | all | Lumens, lux and Kelvin in the light plan | Lights are scaled by hand until one view looks right; every other hour is then wrong |
| L2 | Bounce light that varies by place: light maps, or a grid of light probes | Shade is lit by what stands near it: warm beside brick, dark in a corner | interior, outdoor | Probe volumes or light-map UVs; walls thicker than the gap between probes, because light leaks through thinner ones | One hemisphere light fills an alley and a field alike |
| L3 | Sky visibility: how much sky each place sees | Streets, forest floors and porches go darker than open ground | outdoor | Bake it with the probes | Screen-space occlusion is asked to do it; it reaches about a metre |
| L4 | Bounce that follows the sun | Sunlit ground warms the shade at every hour | moving sun | Bake how surfaces return a plain white light, then multiply by the live sun and sky | The bake holds one hour's sunlight, and evening shade glows like noon |
| L5 | The sky, or a captured panorama (HDRI), as the light source | Shade takes the sky's colour, and metal has something to reflect | all | A captured panorama for a fixed hour or a product shot; a computed sky for a moving sun | A panorama's painted sun disagrees with the scene's sun; remove it from the picture or align the two |
| L6 | Area lights for windows, signs, panels and studio lights | Broad soft highlights in place of pin points | a window, a sign, a panel or a studio light that lights a surface | Real sizes on fixtures | The engine's area light casts no shadow, so light passes through walls; pair it with a shadowed light |
| L7 | Many small lamps, few with shadows | A street or hall full of light at a steady cost | interior, night, when many lamps are lit | A ranked list: the lamps whose shadows a judged view shows | Every lamp casts shadows, or none does |
| L8 | Light patterns: window bars, shade patterns, leaf shade | Light has texture, and a shade draws its own shape | window bars, a patterned lamp shade or leaves between a light and a surface | A grey picture for each opening, shade or tree | The pattern stays still while the tree that makes it moves |
| L9 | Glowing surfaces that light their surroundings | A lit window falls on the pavement | a lit window, sign, screen or fire | The surface as a source in the bake, or a matching area light | A bright window beside a black street |
| L10 | Rooms behind windows | Glass shows a room that shifts with the view | windows seen from outside | A room picture for each window kind, lit for each state | A flat yellow rectangle |
| L11 | Measured lamp profiles | A lamp draws the pool and scallops that its real fixture draws | a lamp that lights a surface in view | The measured light profile (IES file) of each fixture, aimed as the fixture is | Every lamp throws the same smooth cone |
| L12 | Bounce light traced live | Bounce follows moving doors, lamps and people | interior, outdoor | Simple ray meshes, and F17 to calm the noise; L2 with L4 as the substitute | Bounce lags behind a door that opens, or crawls in dark corners |

Where L12 runs, it replaces the bounce of L2 and L4, or the same light counts
twice. L2 and L4 serve the devices and distances without it.

## Shadow and contact

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| S1 | Sun shadows in several distance ranges | Crisp near, present far | outdoor, an interior that direct sun enters, when the sun or the moon casts shadows | A shadow distance that covers what the judged views show | Shadows stop at a visible line on a hill |
| S2 | Edges that soften with distance from the caster | Sharp at a post's foot, soft at its top | all | The sun at 0.53 degrees across (0.0093 radians); larger under thin cloud | One blur width everywhere: contact looks loose and roof edges look cut with scissors |
| S3 | Contact shadows, short rays in screen space | A dark line where a stone meets the ground | all | Nothing, but the object must truly touch | They hide a floating object in one view only |
| S4 | Ambient occlusion | Creases and corners darken | all | Occlusion maps for detail smaller than the screen effect sees | Dark halos round thin posts; it also darkens direct sun |
| S5 | Occlusion of highlights, and small shadows from the occlusion map | Mortar joints, cracks and moss stay dark in sun and do not shine | all | An occlusion map on every surface with relief | Without the map, wet corners glow |
| S6 | Shadows past the last range | Far hills and houses keep their shade | far, when the sun or the moon casts shadows | A coarse height map or a slow, wide shadow map | Valleys stay sunlit at sunset |
| S7 | A finer shadow for the subject | The statue or product gets clean shadows | one named subject seen near, such as a statue, a product or a hero | Name the subject | It is spread over the whole scene and gains nothing |
| S8 | Capsule shadows: a soft dark patch under people in shade | Walkers stand on the ground, not over it | people | A few capsules along each body | Only sun shadows exist, so people float in the shade |
| S9 | Shadows that take colour | Stained glass and thin cloth throw their colour | coloured glass or thin coloured cloth in the light | A colour map on the glass or cloth | Coloured glass casts a grey shadow |
| S10 | Shadow detail placed by the view (virtual shadow maps) | Leaf, rope and tile shadows are crisp near and far, from one map | outdoor, when a sun or moon that casts shadows stands still | Pages drawn again only where something moves; where S10 runs, it draws the shadows of S1 and S6 | Moving trees renew every page, and the shadow flickers or arrives late |

## Sky, air and weather

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| A1 | A computed sky | True blue, red sunsets, twilight | outdoor, an interior with the sky in view | One time of day that drives sun, sky, haze and exposure together | Sky, light and fog are set apart and disagree |
| A2 | Haze that takes the sky's colour behind it | Distance and size; far land melts into the sky | outdoor, far | A density for each state; more haze for a small place that must feel large | One grey fog colour draws a hard line at the horizon |
| A3 | Ground mist under the wide haze | Low places hold air | low ground or still water in cool or damp air | A second, lower layer | It is as thick on the hill as in the hollow |
| A4 | Volumetric light: fog cells lit through the shadows | Shafts between trees and through windows, halos on lamps | outdoor, night, an interior with openings, smoke or dust | Openings and gaps that let a shaft form; thin density at first | Rays drawn as a screen effect, which vanish when the sun leaves the view |
| A5 | Haze that is dark where little sky is seen | Alleys and caves keep their depth | outdoor, a cave, an interior with haze | L3 | Fog glows in a dark lane |
| A6 | Local fog volumes | Mist at a waterfall's foot or in one hollow | a waterfall, spray, steam, or mist in one place | A soft shape at each place | The whole scene is misted to get one patch |
| A7 | Clouds with depth | A sky with scale that changes | outdoor, when the sky holds clouds | Cover and height for each state | A flat cloud picture slides over a scene whose light never changes |
| A8 | Cloud shadows | Patches of sun and shade show the land's size | outdoor, when clouds pass before the sun or the moon and it still casts shadows | The same clouds as the sky, on land, water, plants and haze | Shade moves on the ground and not on the sea |
| A9 | Falling rain, lit by the scene | Rain that is bright against dark and shows each lamp | rain | Streaks in several depths, lit by the sun, the sky and the lamps; A13, A14 and A15 for what the rain does | Grey lines painted over the picture at one depth |
| A10 | Weather as one control | Cloud, haze, wetness and light change together | more than one weather, or weather that changes | One record for each state | Rain under a clear noon light |
| A11 | Moon and night light | A dark world that still has light and form | night | A moon with a real side; F16 for the colour of night | Night is made by lowering the exposure of day |
| A12 | Snow and sand that settle, build up and drift | Upper faces are covered, and drifts lean on walls | snow, blown sand, ash | An upward-facing mask, a wind side, the shelter picture of A15, the touch picture of G8 | Snow lies under roofs and on vertical walls |
| A13 | Rain rings and splashes | Puddles and stone answer each drop | rain, when water or hard ground is in view | Ring normals on wet, level surfaces; small splashes at edges | Rings run down walls or lie under a roof |
| A14 | Running water on surfaces | Drops and streams crawl down glass, walls and leaves | rain, a wet window, a wall that water runs down | A flow mask from slope; A15 for shelter; M9 for the wet surface | Streams slide over a dry wall, or all at one speed |
| A15 | Dry ground under roofs and trees | Shelter reads as shelter | rain, snow, when a roof, a bridge or a tree gives shelter | A depth picture from above, kept current for things that move | Rain falls indoors, or the dry patch has a hard square edge |
| A16 | Rainbow in spray or rain | A bow stands in the mist when the sun is behind the viewer | spray, mist, rain, when the sun shines on it | The angle between the view and the sun, about 42 degrees from the point opposite the sun, on lit drops only | It stays in one place as the viewer walks, or shows in shade |
| A17 | Clouds that dim and colour the sky's light | Shade goes greyer and flatter as cloud comes over | outdoor, when the sky holds clouds | Sky light and captures that read the same cloud cover as A7 | The sky turns grey and the shade stays blue |
| A18 | Shadows of hills in the air | Dark bands and shafts stand in the haze behind a ridge | far, when hills or towers stand against a low sun | S6, read by the haze as well as by the ground | The hill is dark and the air behind it glows |
| A19 | Clouds in front of hills | Peaks and towers go into the cloud | far, when hills or towers reach the clouds | Clouds that read scene depth, with a soft edge where they meet land | Every cloud is drawn behind the land, or cuts it with a hard line |
| A20 | Star map | True star patterns that turn with the hour | night, when stars can show | A star catalogue or a measured picture, in the units of the sky; dimmed by moon, haze and lamps | Even white dots, or stars that shimmer and shine through the moon |

## Reflections

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| R1 | Local reflection captures fitted to the room or street | Reflections line up with the walls | interior, night, a street, a courtyard | One capture for each area of distinct light, away from near objects | Polished floors reflect an open sky indoors |
| R2 | Screen-space reflections | Wet stone and water mirror what is in view | water, wet ground, polished or glazed surfaces | A roughness map: only smooth parts reflect | Used alone, reflections vanish at the frame's edge |
| R3 | A flat mirror pass | A still pool or a mirror reflects what the view does not show | a flat mirror, still water | Few objects in the mirror pass; it draws the scene again | It is used on rough water, where nobody can see it |
| R4 | A stated order of fallbacks | No hole where one method ends | all | Write the order: mirror or traced, then screen, then height map, then local capture, then sky | Bright sky shows through a missing reflection |
| R5 | Reflections dimmed by local light | Wet stone in a dark lane stops shining | interior, outdoor | L2 or L3 | Every glossy thing in shade glows |
| R6 | Captures relit for the hour | Reflections change with the sun and the lamps, with no new capture | moving sun, lamps that switch, weather that changes | Captures that store surface colour, normal and depth, lit again by the live lights | A wet street at dusk reflects noon |
| R7 | Reflections from the height map | Hills and far shores stand in the water, also when they are off the screen | water, when hills, a far shore or large buildings stand behind it | S6's height map with a colour for each place | The mirrored ridge does not line up with the real one |
| R8 | Reflections traced live | Mirrors, metal and glass show what stands behind the viewer | water, a mirror, glass, polished or glazed surfaces | Simple ray meshes, and F17 to calm the noise; the order of R4 as the substitute | Rays hit rough meshes, and a near mirror shows a cheap copy of the room |

## Surfaces

[craft](craft.md#materials-in-practice) and
[Stage 2](pipeline.md#stage-2-materials) hold the bands, density and routes.
These rows decide what each surface must be able to do.

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| M1 | The full map set: colour, normal, roughness, occlusion | Joints catch light, mortar stays matt, edges cast tone | all | All four maps from one source, so they line up | A colour map and one roughness number: every wall looks painted on |
| M2 | Roughness that varies | Hands, feet and rain leave traces that only light shows | all | Variation in the map, checked with a moving highlight | Metal with one value reads as plastic |
| M3 | Detail maps near, and a second larger scale far | Fine grain close up, strata and stains far off, no visible repeat | all | A tiling detail map; where the surface is also seen far, a second scale for normals as well as colour | The far scale changes colour only, and the cliff still shows a fine grid |
| M4 | Repeats broken by random patches (stochastic or hex tiling) | Sand, moss and plaster never show their tile | large natural surfaces, such as sand, soil, moss, rock, plaster or concrete | Natural, irregular textures only | It is used on bricks and breaks the courses |
| M5 | Mask-driven layers | Dirt sits low, moss on top, rust runs down | all, unless the brief says that the place or object is new or spotless | Slope, height, cavity and curvature masks, baked once | An even layer of grime on every face |
| M6 | Worn edges and dirty corners | Age where use happens | all, unless the brief says that the place or object is new or spotless | A curvature mask, or vertex colour | The same pale edge on every object, used or not |
| M7 | Decals: stains, cracks, leaves, paint | Large surfaces stop looking endless | all, unless the brief says that the place or object is new or spotless | Feathered atlas, by purpose; see the [bake rules](#where-these-techniques-meet-the-bake-rules) | A decal with its own colour hides relief it should only darken; change the surface's material for damp |
| M8 | Trim sheets | Rounded, detailed edges on sills, cornices and beams from one texture | buildings, joinery, furniture, other built edges | A strip layout shared by the kit | Each edge gets its own texture and memory runs out |
| M9 | Wetness that depends on the material | Plaster goes much darker, stone richer, metal hardly changes | water, rain, damp | A porosity value for each class; puddles that fill from the lowest point; a damp rim | One darkening factor for everything, which looks varnished |
| M10 | Relief from parallax | Gravel, paving and bark have depth on a flat mesh | gravel, paving, brick, bark, rock, cracked ground or carved relief seen near | A height map with its real depth in centimetres; M20 where the outline shows | Relief swims or tears at a slant |
| M11 | Light through thin things | Leaves, cloth, paper and wax glow against the sun | plants, thin cloth, paper, wax, a lamp shade | A thickness map; the glow comes from each real light and its shadow | Crowns glow by themselves at night |
| M12 | Soft light under the surface | Marble, wax and snow look soft; N5 does it for skin | marble, jade, wax, milk, fruit, snow | A thickness or curvature map | It is used on rough stone or plaster, which turn to wax |
| M13 | Fuzz (sheen) | A soft bright rim on moss, velvet, wool and far foliage | cloth, clothes, upholstery, moss | A sheen colour and roughness | Moss without it is green paint |
| M14 | Clear coat | A clear shell on lacquer, glazed tile, car paint and varnish | lacquer, glazed tile or pottery, car paint, varnish | A second, smooth layer over the rough one | The whole material is made smooth, and the wood under the lacquer disappears |
| M15 | Stretched highlights (anisotropy) | Brushed metal, hair, silk and vinyl records | brushed metal, hair, silk, vinyl | A direction map | The direction ignores the object's real grain |
| M16 | Glass with thickness | Bottles bend and tint the view; window panes only reflect and tint | glass, clear plastic, ice, gems | Solid glass refracts, thin panes blend | Every pane refracts, and flat windows bend the view like a lens |
| M17 | Colour-aware occlusion | Cracks in pale plaster stay warm | all | Nothing: the shader reads the base colour | Occlusion turns white plaster grey |
| M18 | Thin films | Soap, shell and oil shift in colour with the angle | soap, shell, oil or coated glass in view | A thickness map for the film | The whole object turns into a rainbow |
| M19 | Shadows inside parallax | Joints and pebbles shade each other as the sun moves | every surface that has M10 | The height map of M10, read again toward the light | Deep relief that is lit evenly, and looks printed |
| M20 | Displacement: relief as real geometry | The outline and the shadow show the stones | gravel, paving, brick, bark, rock, cracked ground or carved relief, when its edge or outline shows near | A height map and enough triangles near the camera; a fade to M10 with distance | Cracks open where two pieces meet, or feet sink in |
| M21 | Rough diffuse light | Clay, plaster and dry soil look flat and dry, not like smooth plastic | plaster, concrete, clay, stone, dry soil or sand, cloth | A shader whose diffuse part reads roughness | Dry walls darken toward their edges like a ball |
| M22 | Glints | Snow, sand, frost and mica sparkle grain by grain | snow, sand, frost, mica or metallic paint in view | A glint density and grain size for each material | The sparkle crawls when the camera is still |
| M23 | Reflectors | Road signs, cat's eyes and animals' eyes shine back at the lamp | night, when signs, road studs, safety cloth or animals are in view | A mask, and a shader that returns light to its source | They glow with no lamp near the viewer |

Order of work by surface. Do every step; the first gives the most.

| Surface | First | Then | Last |
| --- | --- | --- | --- |
| Stone | Full maps; real geometry for near stones, steps and wall tops | Dark joints, a far scale, moss and dirt masks | Wetness and a waterline band |
| Wood | Full maps with the grain along the beam; pale worn edges | Trims for frames; darker, rougher end grain | Clear coat, for lacquer only |
| Plaster | Normal and roughness maps | Streaks under sills, damp at the base, patches of bare stone | Repeat breaking on long walls |
| Roof tiles | Curved tiles as geometry near the camera and on every roof edge | A tint and a small tilt for each tile | Moss and dirt between rows |
| Metal | A roughness map with real variation | Rust and stains that run onto the wall below | Stretched highlights on brushed parts |
| Moss | Its own material: fuzz, soft tinted light, dark occlusion | Height-based edges against stone, tufts on the outline | Light through the outer layer |
| Cloth | Fuzz, and light through thin weave | Folds in the mesh, not only in the normal map | Fading and stains where sun and hands reach |

## Ground and rock

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| G1 | Layers joined by height | Sand fills the gaps between stones first | ground where two or more materials meet | A height map for each layer | A soft cross-fade that looks like fog on the ground |
| G2 | Objects joined to the ground | Rocks, walls, posts and trunks look planted | outdoor, a cave | A picture of the ground's colour, normal and height from above, read by each object near its foot; or stones, grass and soil placed round the foot | A clean hard line all round the base. This is the first thing that says "placed by hand" |
| G3 | Maps laid from three sides on steep faces | Cliffs show no stretched rock | cliffs, boulders, steep ground, a cave | World-aligned rock maps, joined by height | Copied boulders show the same face at each turn |
| G4 | Cliffs and boulders as meshes on the terrain | Overhangs and broken outlines | cliffs, boulders, rocky slopes | A few rock models at several sizes and turns | A height field alone gives melted hills |
| G5 | Dressed edges | Grass at walls, leaves in corners, moss on the shaded side | outdoor | A pass along every edge in each judged view | Bare lines where two materials meet |
| G6 | Placement by rules | Plants and stones stand where slope, water, shade and neighbours allow | plants, stones or debris spread over the ground | The rules and a fixed random seed; the generator saves one row for each piece, and that list joins the exact inventory | Even spacing, or the same size and turn |
| G7 | Erosion in the land | Gullies and fans look cut by water | natural hills, slopes, cliffs, canyons, banks | A step in the terrain tool, before the scene plan is signed | It is run after houses stand on the land |
| G8 | Footprints and marks | Feet, wheels and hulls leave traces | snow, sand, mud, dust, wet ground or tall grass, when something crosses it | A top-down picture of touches with a memory | Marks fade while the player looks at them |
| G9 | The blended ground kept as a picture | Ground carries many layers, marks and decals, and stays sharp far off | ground that blends several layers, marks or decals | Pages of blended colour, normal, roughness and height, redrawn where the ground changes | A page arrives late and the ground stays blurred, or a new mark does not show |

## Plants

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| P1 | Dense ground cover from blades and tufts | Fields and banks, not a green carpet | grass or low plants that cover ground | Several tuft models; cover that thins with distance; placement saved as in G6, or placed by the engine from a fixed seed with its count recorded, if the author agrees | Tufts stand in rows on bare ground |
| P2 | Clumps: near blades share height, lean and colour | Grass reads as plants | grass or low plants that cover ground | One random value for each clump, not each blade | Even grass, which reads as noise |
| P3 | Wind at three scales: trunk, branch, leaf | A tree moves in parts | plants in moving air | Weights in vertex colour: 0 at the root, 1 at the tip, a phase for each branch | The whole tree slides like a card |
| P4 | Crown normals bent outward | A crown shades as one soft mass | trees, shrubs | Copy normals from a hull round the crown | Each leaf card catches light alone, and the crown sparkles |
| P5 | Leaf cover kept in small mips | Far trees stay full | leaves, needles, fences or nets drawn as cut-out cards | Raise each mip's alpha until its cover equals the first level's | Crowns thin out and vanish with distance |
| P6 | Leaf cards cut close to the leaf | More leaves for the same time | leaves or grass drawn as cut-out cards | A cut mesh for each card | Large empty cards drawn over each other |
| P7 | Colour differences by plant, branch and leaf | No two trees are copies | several plants in view | A tint for each plant and leaf group; dead leaves; darker ground under crowns | A forest of one green |
| P8 | Plants that part and spring back | A walker belongs in the field | plants, when something walks or drives through them | The touch picture of G8 | The grass passes through the walker's legs |

## Water

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| W1 | Colour lost with depth, and a bent view of the bed | Clear shallows, deep blue or green | water | A real bed with real depth, dressed with stones | One flat blue plane |
| W2 | A soft shore: foam, clear edge and a wet band on the land | Water meets land, not a cut line | water with a shore, a wall or an object standing in it | Depth at the shore; a dark, slick, stained band on rocks, posts and walls | A hard straight line, or full white foam all round. Keep foam below full opacity |
| W3 | Waves that suit the place | Ripples in a pool, swell in a bay, wind lines on a lake | water open to wind | Wind, depth and distance to the shore | Ocean waves in a garden pond |
| W4 | Flow that follows the bed | A stream runs round its stones | water that flows, such as a stream, a river or a gutter | A flow direction map | Foam slides one way through a bend |
| W5 | Light patterns on the bed and banks | Sun moves on the stream floor and under bridges | clear, shallow water in direct sun or strong lamp light | Draw the pattern on the bed's own surface, so that real shadows cut it | The pattern is painted on the water and shines in the shade |
| W6 | Ripples and wakes from things | Boats, falls and fish mark the surface | water, when something moves, falls or floats in it | A small ripple grid with a memory | A fall lands on calm water |
| W7 | Things that float and rock | Boats rise, roll and pull their ropes | boats, buoys or other things that float | The water's height at three or four points of each hull | Moored boats stand still on moving water |
| W8 | Falling water in strands | Ropes of water with gaps, a curved lip, spray at the foot | a waterfall, a spout, a fountain | A curved mesh, strands, mist (A6, E2) | A white sheet with a scrolling texture |
| W9 | Light inside waves | Thin crests glow green in low sun | waves with thin crests | Wave height for the shader | The whole sea glows |
| W10 | Waves that break at the shore | Swell slows, stands up, breaks and leaves a wet line | a beach, a rocky shore, a reef, when swell reaches it | Bed depth out to the first breaker | Open-sea waves run through the sand |
| W11 | The view from under water | Haze, a waterline and a bright window overhead | water, when the camera can go under | A second fog state | The air's fog stays on below the surface |
| W12 | Rapids | Water speeds up, humps over stones, breaks white and calms below | a stream or river, when it is steep or full of stones | The flow map of W4 with speed and drop; foam born at stones and carried down; spray (E2) | The same ripples run over still pools and steep drops |

## Cloth and ropes

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| C1 | A wind bend in the vertex shader | Awnings, parasols, bunting and far laundry ripple | cloth in moving air | A weight from 0 at the fixed edge to 1 at the free edge; the normals must bend too | The cloth moves and its shading does not |
| C2 | Simulated cloth | A free-hanging flag sags, folds and swings back | a sheet of cloth that hangs free within about 15 m | An even grid mesh, pinned points, simple collision shapes | Large jumps of the camera or the pole make it explode; reset it instead |
| C3 | Ropes, cables and strings of lamps that hang and sway | Lines have weight | ropes, cables, chains, strings of lamps | A hanging curve between two real fixings | Straight thin cylinders |
| C4 | Baked cloth motion | One large sail or curtain with film-quality folds | a large sail or curtain that nothing touches | A texture that stores each frame of the motion | It must react to a gust or a body, which it cannot |

C1, C2 and C4 share the work. C2 moves cloth that hangs free near a judged
camera, C4 sails and large curtains that nothing touches, and C1 the tight,
small or far cloth, where a simulation shows no difference.

## Particles and effects

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| E1 | Dust, pollen and motes in the light | Air has depth | a beam of light, woodland, a dusty or sunlit room | A sparse, slow emitter near the camera | It looks like snow |
| E2 | Lit and shadowed particles | Mist and smoke are bright in sun and dark in shade | mist, spray, steam, smoke, dust | Particles that read the sun, one shadow and the sky | White sprites glow in the dark |
| E3 | Soft particles | No hard line where smoke meets the ground | mist, spray, steam, smoke, dust, fire | Scene depth in the particle shader | Flat cards cut through the floor |
| E4 | Smoke lit from six sides, with frames blended by motion | A lit side, a bright rim, smooth change | smoke, steam, fire | Two light textures and a motion map for each flipbook | Frames jump |
| E5 | Falling leaves, petals and embers that settle | The place sheds | trees that shed, fire | A source under each tree or fire, never over the whole scene | Leaves fall from an empty sky |
| E6 | Heat shimmer | Hot roofs, fires and engines | fire, an engine, hot ground, a hot road or roof | A small area above the source | It covers the frame |
| E7 | Trails and ribbons | Blades, birds and boats leave a joined strip | blades, birds, boats or lights that leave a strip | A strip that follows the object | Separate dots |
| E8 | Mesh particles | Near leaves, chips, shells and stones tumble with real faces | leaves, debris or stones that fly or fall near the camera | A few small meshes with spin, light and shadow; cards take over far off | Flat cards turn edge-on and vanish |
| E9 | Live simulation of smoke, steam, mist or fire | A plume parts round a walker and curls after a blade | a plume of smoke, steam, mist or fire, when something passes through it | A small box round the plume, simple shapes for what touches it, and light as in E2; it replaces E4 for that plume | The box edge cuts the plume, or the smoke passes through the walker |

## Detail and distance

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| D1 | Rounded edges on everything near | Each edge catches a highlight | all | A bevel at least two pixels wide at the nearest view | Razor edges, the clearest mark of a cheap model |
| D2 | Real geometry where the outline shows | Roof edges, steps, wall tops and gravel break the line | all | Geometry for the nearest pieces, maps for the rest | A brick wall with a ruler-straight corner |
| D3 | Levels of detail with a cross-fade | Shapes change with no jump | outdoor, far, a detailed model seen from near and from far | Levels cut from the finished mesh, switched by size on screen | A tree jumps as the camera nears |
| D4 | Far objects as lit pictures (impostors) | Woods and towns stay full to the horizon | far, when many separate objects stand there | Captures from many angles, with normals and depth | One is used near enough to show that it is flat |
| D5 | A far town or wood as one mesh | Distant places stay complete | far, when a town, a village or a wood is in view | A merged mesh with baked maps for each block | Houses vanish one at a time |
| D6 | Even texture density | No object looks borrowed from another game | all | One target for each distance band | A sharp barrel on a blurred floor |
| D7 | Full mip chains and slanted-view filtering | Roads, walls and roofs stay sharp at a slant | all | Anisotropic filtering turned on in the loader, whose default is often off | Grey, blurred floors a few metres out |
| D8 | Texture detail streamed by view | Near surfaces stay sharp inside a fixed memory | a world with more texture detail than memory holds | Full mip chains in separate loads | Blurred walls stay blurred after the camera stops |
| D9 | World cells | A large world loads round the viewer without a stop | a world that the viewer travels through, too large to load at once | A grid of cells, each with a far stand-in (D4, D5); light and collision cut the same way | A hole or a jump where the next cell arrives |
| D10 | Fine clusters of triangles chosen on the graphics card | Dense stone and wood keep their shape at every distance, with no visible switch | scanned or dense models, such as rock, stone, wood, statues or buildings | Finished meshes split into small clusters with coarser parents; D3 as the substitute | Leaves and thin parts break up, or shadows use another shape |

## Characters and small life

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| N1 | Small life | Birds, fish, insects, a cat: the place is alive | outdoor | A few instances whose wings or bodies bend in the shader, with paths that avoid walls | A flock circles for ever on one path |
| N2 | Feet that meet steps and slopes | People stand on the ground | people or animals on steps, slopes or rough ground | Leg bones that can be corrected at run time | Feet hang over the lower step |
| N3 | Crowds with different poses, clothes and starts | A street of separate people | several people in view | Several bodies and an offset for each clip | Everyone steps together |
| N4 | Loose parts that lag | Skirts, hats and straps follow the body | people or animals with loose clothes, hats, straps, hair, ears or tails | Spring bones | Clothes move like armour |
| N5 | Light inside skin | Ears and noses glow against the light, and shade has a warm edge | people, when bare skin is in view | A thickness map, with scatter in the skin shader | Skin looks like wax, or like painted wood |
| N6 | Skin detail | Pores, fine hair and oily spots catch light | people within about 3 m | Pore normals, and two layers of shine that vary over the face | One smooth shine over the whole face |
| N7 | Wrinkles that follow the face | A frown folds the brow and pales the stretched skin | people within about 3 m, when the face moves | Wrinkle normals and colour for each expression | Folds that are always there, or none in a smile |
| N8 | Eyes | A wet eye with depth that looks at something | people or animals within about 3 m | A separate cornea that bends light, a wet line, shade from the lids, a gaze target | Flat, painted eyes that glow in shade |
| N9 | Hair | Strands with two highlights, light through the edge, and soft shade inside | people with hair within about 3 m, animals with fur | Strands or cards with a direction map (M15); depth order that holds; N4 for motion | A solid helmet, or edges that sparkle |

## Camera and lens

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| V1 | Named, composed views | Each stop reads as a picture | all | Five to eight views for a scene, each with one subject and near, middle and far layers | A camera path that passes between subjects |
| V2 | A lens chosen for each view | Wide shows space; long brings the backdrop near | all | A focal length in the camera record | One wide lens for everything, which shrinks the subject |
| V3 | Scale cues | A large place feels large | outdoor, far, a large hall | Doors, steps, people, birds and haze | The valley looks like a table model |
| V4 | Depth of field | One subject stands out | a close view, a long lens | The focus distance to the subject; a lens opened by that distance | Strong blur in a wide view, which turns a valley into a toy |
| V5 | Motion blur | Fast motion looks smooth | fast, a wheel or blade that spins | Velocity from every moving thing, wind included; a reset at each camera cut | It is on in a slow scene, where it only softens. Give the viewer a switch |
| V6 | Comfort | Nobody feels ill | fast, a camera that sways or bobs, a blurred view | A switch for shake, bob and blur; follow the system's reduced-motion setting | The effect cannot be turned off |
| V7 | Handheld camera | The view breathes as if a person holds it | a camera that stands for a person or a film operator | Small, slow, recorded or layered motion, more with a long lens; V6 | Even shaking, or motion while the viewer aims or reads |
| V8 | Lens flare | A bright lamp or low sun spills into the lens | the sun or a bright lamp in or near the frame, when the scene imitates a photograph | Brightness and cover read from the frame; faint ghosts tied to the lens of V2 | It shines through a wall, or hides the subject |

## The final image

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| F1 | A tone curve that suits the subject | Highlights roll off and keep their colour | all | One curve, chosen by test: film-like for a place, neutral for a product | It shifts blue to cyan and orange to yellow, or changes the brand colour of a product |
| F2 | Local exposure | A bright sky and a shaded lane both keep detail | interior with openings, outdoor, bright lamps in a dark place | A coarse brightness grid, applied before the tone curve | Bright halos round roofs, or a flat picture with no contrast |
| F3 | Automatic exposure | The view adapts from sun to shade | a camera that crosses between bright and dark places | Narrow limits; a mask that ignores the sky | The picture pumps, or night turns into day |
| F4 | One mild grade for each lighting state | A single mood with neutral whites | all | Three to five colours for each state, from the colour script | One strong grade hides the materials |
| F5 | Bloom from real brightness | Lamps, sun glints and fire glow | all | L1, so that only bright things glow; threshold off and one small spread, see [post effects](pipeline.md#post-effects-in-output-units) | White walls glow |
| F6 | Clean edges: four or more samples, or temporal smoothing | Smooth outlines, calm leaves | all | Separate cures for outlines, sparkle, leaf cut-outs and motion shimmer | One cure is expected to fix all four |
| F7 | Bumps turned into roughness in small mips | Far stone stays matt and wet tiles do not sparkle | all | A bake step on every normal and roughness pair | Distant bumpy rock becomes a mirror |
| F8 | Light sharpening | Detail lost to smoothing returns | a picture that F6 smooths over time or that F13 upscales | A low value, judged at full size | Pale outlines round branches |
| F9 | Dither | Sky and fog have no bands | all | Last in the frame | Steps of colour in a clear dusk |
| F10 | Vignette and colour fringe | A touch of lens | a scene that imitates a photograph or a film | Each stated in output units, see [post effects](pipeline.md#post-effects-in-output-units) | A viewer notices them |
| F11 | Wide colour or HDR output | Deeper reds and seas, glints above white | all, when a target screen can show it | A grade made for that output | The normal-screen grade is sent to an HDR screen |
| F12 | Even frame times | Motion looks smooth, not only fast | all | Shaders built before first use; moving objects blended between fixed steps | A good average rate with a freeze at each new material |
| F13 | Upscaling from a lower render size | Detail held at a steady rate on weak devices | all, as the lowered resolution of the switch-off order | Velocity from every moving thing, sharpening (F8) | Ghosts behind leaves and thin wires |
| F14 | Film grain | Flat areas hold a fine, living texture | a scene that imitates a photograph or a film | Grain by brightness, new in each frame, after sharpening, see [post effects](pipeline.md#post-effects-in-output-units) | A still pattern lies over the picture like dirt |
| F15 | Exposure metered from the light | A white wall stays white and a coal heap stays black when F3 adapts | a camera that crosses between bright and dark places | A meter that reads the light falling on surfaces, before their colour | Snow is metered down to grey |
| F16 | Colour shift of night vision | Dark areas lose red and lean to blue while lamps keep their colour | night | A shift that depends on real brightness (L1), applied before the tone curve | A blue filter over the whole frame, lamps included |
| F17 | Noise that is stable over time | Soft shadows, haze and traced light look smooth | all, when any effect uses random samples | One set of noise pictures made for time as well as space, and a filter that knows motion | Shade boils when the camera stands still |

## Tools that judge the picture

They draw nothing in the scene, and every scene needs them. Their engine setting
is the tool and its version.

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| T1 | A path-traced reference of the main view | Missing bounce, shade and reflections show beside a correct picture | all | The same scene, lights and exposure in an offline path tracer; see [the boards](pipeline.md#the-boards-and-the-path-traced-reference) | Its materials or lights differ from the scene's, and the gap is blamed on the engine |
| T2 | Perceptual picture comparison | A number and a map for what a person would notice | all | Two aligned captures at the viewing size and distance; a tool made for it, such as [FLIP][flip] | It compares two framings, or a pass on the number replaces a look at the map |

## Where these techniques meet the bake rules

The [light rules](pipeline.md#the-light-rules) win when a technique seems to
disagree with them. These are the points where agents get it wrong.

- **Haze is lit air, not fill.** It takes light from the sun, the sky and the
  lamps through their shadows. A fog colour that brightens a dark corner is
  the constant ambient term that rule 1 forbids; darken it with A5.
- **A live decal belongs on live-lit surfaces only.** Over a baked wall it
  renders wrong, so bake it into that wall's maps, carry it in the wall's own
  material, or [bake the decal mesh with its shadow
  off](pipeline.md#a-decal-bakes-with-its-shadow-off). Outdoors, under a live
  sun, projected and mesh decals are the normal tool.
- **Exposure is fixed in every judged capture.** F3 is for the free camera.
  Lock it before measuring, or each light reading measures the meter. Turn F2
  off for light ratios as well, because it changes them by design.
- **Lens, bloom, grade and sharpening stay neutral until the light sheet is
  signed.** They enter at the start of stage 5. The tone curve (F1) is chosen
  and locked in stage 1. An effect used to repair weak light hides the fault
  until the next lighting state.
- **Light maps suit a fixed sun, probe grids a moving one.** A light map that
  holds sunlight is wrong at every other hour.
- **A card or impostor never stands in near view.** D4 is for the background
  tier, past the distance where a judged camera can see that it is flat. The
  mock-up uses real stand-in meshes even for those items.
- **Wind and cloth do not cast into the bake.** Leave moving leaves, flags
  and curtains out of the light map, or their shadow stays on the wall when
  they swing away. Give them live shadows.

## Choices with a better one

Each choice here has a technique in the catalogue that does its job better.
They take no row. Use the technique in the last column.

| Tempting choice | Why it is worse | Take instead |
| --- | --- | --- |
| One fill light or fog colour for the whole scene | Shade and air look the same in a lane and in a field | L2 with L3; A2 with A5 |
| Virtual shadow maps under a moving sun | The pages are drawn again in each frame, so most of the saving is lost | S1 with S6; S10 when the sun stands still |
| Rays as a screen effect | They vanish when the sun leaves the frame | A4 |
| Live 3D simulation of smoke or fire that nothing touches | A stored simulation shows the same plume, with finer detail | E4; E9 when something touches it |
| A flat mirror pass on rough water | Waves break the mirror picture, so nobody can see it | R2 with R7 |
| Lens dirt, strong fringe, heavy grain | They hide the work, and viewers notice them | F10, F14 and V8, inside the [post effects](pipeline.md#post-effects-in-output-units) limits |

## Prove each technique on the drawn frame

A setting in the code is not proof. Settings with a wrong name, effects that a
preset turns off, and maps that a loader dropped all leave the picture as it
was, with no error.

1. Draw the same judged view twice, with the technique on and then off, and
   with nothing else changed.
2. Compare the two at full size. A `use` row passes when the difference is
   visible at the place that the row names, and in the direction that its
   table promises. Judge a row that draws a substitute by what the substitute
   promises. Prove a replaced row, such as L2 where L12 runs or S1 where S10
   runs, with its replacement switched off.
3. No difference: the technique is not running, or this view gives it nothing
   to act on. Check the engine setting, the quality preset, the input maps and
   the device's graphics path. Do not raise the strength until you know that
   it runs.
4. A difference you can only see by switching is still a pass for S2, S3, S4,
   M17, M21, F6, F8, F9, F10, F14 and F17. For any other row, first take a
   view that shows its subject, then correct its input. The row becomes
   `leave out` only when no view of the scene holds the subject.
5. Check it on an even test surface too: a grey floor, a white ball, a plain
   wall. A dressed garden hides a dark line that a grey floor shows.
6. Look at a moving clip for S1, S10, A8, A13, A14, L12, R8, M22, D3, D9, D10,
   V7, F3, F6, F12, F14, F17 and every P, W, C and E row. A still picture
   cannot show a pop, a shimmer or a slide.
7. Some rows have no off state: L1, A10, R4, M8, G6, G7, D1, D2, D6, D9, V1,
   V2, V3, V6, F12, T1, T2 and any effect that the engine cannot turn off.
   Write `check` in the proof cell with the evidence: a unit test for L1, one
   capture for each weather for A10, the density table for D6, each switch
   tried for V6, the frame-time log for F12, the stored reference and
   difference map for T1 and T2, a named capture for the rest.

Take the proofs with every technique on and at full render size; F13 alone is
proved at the lowered size that it repairs. Next, measure the [switch-off
order](#switch-off-only-at-run-time), which gives the presets their content.
Then draw the judged views on the lowest preset that ships, where subject,
light and mood must be the same, and hand all of them to the reviewer for the
checklist below.

## The frame checklist

The reviewer answers each question for each judged view with yes, no or
cannot tell, and writes the place in the picture that shows it. Each no is an
open finding. The author of the scene never answers for their own pictures.

1. Can you name the subject within two seconds?
2. Is the strongest contrast on or beside the subject?
3. In grey, do near, middle and far separate?
4. Are the main outlines clear, with nothing important cut off and no edges
   that only just touch?
5. Can you tell where the main light comes from, and do all shadows agree?
6. Do shaded areas show detail and some colour, not flat black or grey?
7. Do the sky and the bright areas keep colour and shape?
8. Do sky, haze, light and reflections belong to one hour and one weather?
9. Does every object meet the ground with a contact shadow and a believable
   join?
10. Can you tell stone, wood, metal, leaf and water apart by how they reflect
    light?
11. Do known materials have believable brightness beside each other?
12. Is detail equally fine on neighbouring objects at one distance?
13. Are repeats hidden: no visible tiling, cloned plants or equal spacing?
14. Do surfaces show wear, dirt or damp where use and weather would put them,
    at the level that the brief sets?
15. Can you tell the true size from a familiar object?
16. Is there a quiet area where the eye can rest?
17. Do lens effects go unnoticed until you look for them?
18. Beside a photograph of a similar place, does the picture hold up in
    light, colour and detail?
19. In motion, are leaves, water and shiny edges calm, with no ghosts, pops
    or stutter?
20. On the lowest preset that ships, are the subject, the light and the mood
    the same?

## Sources

The techniques come from published talks, papers and engine manuals. The `Core
for` choices, the starting switch-off order, the 15 m, 3 m and 100 m
distances, and the order of work by surface are synthesis: judgement from
building scenes with them. Move a distance when a judged view shows that it is
wrong, and record it.

- Light that follows the hour from baked data, haze dimmed by sky visibility,
  and local exposure: [Ghost of Tsushima][tsushima].
- Wind, leaves, animals and cloth in one air: [Ghost of Tsushima's
  effects][tsushima-fx].
- Cloud shadows, terrain in the haze and reflection fallbacks: [Red Dead
  Redemption 2][rdr2].
- Small shadows, wetness and moss: [Uncharted 4][uncharted].
- Measured colours, colour-aware occlusion and roughness in mips: [Call of
  Duty: WWII][wwii].
- Terrain layers and far scales: [Call of Duty terrain][cod-terrain].
- Hex tiling: [Mikkelsen][hex]. Leaf cover in mips: [Castaño][alpha]. Cloth
  solver: [XPBD][xpbd].
- Rain, rings and running water: [Lagarde on rain][rain]. Porous wet surfaces:
  [Lagarde][wet]. Physical units: [Frostbite][frostbite].
- Photographs beside renders as the working method: [The Callisto
  Protocol][callisto].
- Contrast at the subject: [Team Fortress 2][tf2].
- Routes without special hardware: [rays in compute shaders][bvh], [clusters of
  triangles in a browser][clusters].
- Noise that is stable over time: [spatiotemporal blue noise][stbn].
  Perceptual comparison: [FLIP][flip].

[tsushima]: https://advances.realtimerendering.com/s2021/jpatry_advances2021.pdf
[tsushima-fx]: https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/
[rdr2]: https://advances.realtimerendering.com/s2019/slides_public_release.pptx
[uncharted]: https://www.advances.realtimerendering.com/other/2016/naughty_dog/NaughtyDog_TechArt_Final.pdf
[wwii]: https://realtimerendering.com/advances/s2018/MaterialAdvancesInWWII-course_notes.pdf
[cod-terrain]: https://advances.realtimerendering.com/s2023/Etienne%28ATVI%29-Large%20Scale%20Terrain%20Rendering%20with%20notes%20%28Advances%202023%29.pdf
[hex]: https://jcgt.org/published/0011/03/05/
[alpha]: https://www.ludicon.com/castano/blog/articles/computing-alpha-mipmaps/
[xpbd]: http://mmacklin.com/xpbd.pdf
[wet]: https://seblagarde.wordpress.com/2013/04/14/water-drop-3b-physically-based-wet-surfaces/
[frostbite]: https://seblagarde.wordpress.com/wp-content/uploads/2015/07/course_notes_moving_frostbite_to_pbr_v32.pdf
[callisto]: https://advances.realtimerendering.com/s2023/SIGGRAPH2023-Advances-The-Rendering-of-The-Callisto-Protocol-JimenezPetersen_SlidesOnly.pdf
[rain]: https://seblagarde.wordpress.com/2012/12/27/water-drop-2a-dynamic-rain-and-its-effects/
[bvh]: https://github.com/gkjohnson/three-mesh-bvh
[clusters]: https://github.com/Scthe/nanite-webgpu
[stbn]: https://research.nvidia.com/publication/2022-07_spatiotemporal-blue-noise-masks
[flip]: https://research.nvidia.com/publication/2020-07_FLIP
[tf2]: https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf
