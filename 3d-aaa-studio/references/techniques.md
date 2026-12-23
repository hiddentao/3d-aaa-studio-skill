# The rendering techniques of an AAA scene

Good models under weak rendering still look like a student project. This
reference lists the techniques that studios use to draw a scene, says which
scenes need each one, and says what the art must carry for it to work. Most of
them fail silently when the art was not prepared: light cannot pass through a
leaf whose material has no thickness, and a rock cannot blend into ground that
stores no height.

When a technique is on and the picture still looks wrong, go to
[diagnosis](diagnosis.md).

Open it before the concept is drawn, again when you write the scene plan, and
at the start of every later stage.

Sections:

- [The technique plan](#the-technique-plan)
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
- [Where these techniques meet the bake
  rules](#where-these-techniques-meet-the-bake-rules)
- [What to leave out](#what-to-leave-out)
- [Prove each technique on the drawn
  frame](#prove-each-technique-on-the-drawn-frame)
- [The frame checklist](#the-frame-checklist)
- [Sources](#sources)

## The technique plan

**Every scene carries a technique plan: one row for each technique that its
kinds make core.** It is part 11 of the [scene
plan](scene-plan.md#the-plans-parts), and no mock-up starts without it. A
technique nobody wrote down is noticed at parity, after the models that needed
it have been paid for.

1. [Name the scene's kinds](#name-the-scenes-kinds).
2. Take every technique whose `Core for` cell is `all` or names one of those
   kinds. Each gets a row. A condition in the cell counts: `water, when boats
   are present` needs both, and an `option` cell is core only when its stated
   condition holds. Add a row for each other option you choose to use.
3. Read the target engine's current documentation for each row, and write the
   setting that turns it on, never from memory. An unknown option is often
   ignored without an error, and the scene ships without the technique. A
   value that the lit review tunes is marked `set at 1 lit` and goes on the
   light sheet.
4. Give the row one status:

| Status | Means | The row must also hold |
| --- | --- | --- |
| `use` | The engine has it and the scene uses it | The engine setting and the asset that feeds it |
| `fallback` | The engine lacks it, or no target device can run it | The substitute, what the eye loses, and the devices it covers |
| `leave out` | The scene does not need it | The reason, which names something in this scene; cost alone is not a reason |

```text
| id | technique | status | setting, substitute or reason | devices and loss | what the art must carry | stage | proof |
| S2 | soft shadow edges | use | sun angular size 0.53 degrees | weakest preset: one blur width | nothing | 1 lit | s2-on.png, s2-off.png |
| G2 | objects joined to the ground | fallback | skirt of gravel meshes at each foot | all: the ground's colour does not climb the object | gravel meshes | 3 | g2-on.png, g2-off.png |
| A8 | cloud shadows | leave out | the brief sets a clear sky | - | - | - | - |
```

A technique that runs only on the stronger devices is `use`, with the weaker
devices' substitute in the fifth column.

**A technique row never adds an item.** Birds, leaves, motes, clouds, weeds
and decals are content, and the master picture decides content. When a core row
needs something that no picture shows, ask the author: a yes enters the scene
plan as an `author's decision`, and a no makes the row `leave out`.

The reviewer of the scene plan fails the plan when a core technique has no
row, a `use` row has no setting, or a `leave out` row gives only cost or time
as its reason.

**Over the frame budget, make a technique cheaper before you drop it.** Lower
its resolution, distance, sample count or number of objects first, in that
order. The planner may leave out a technique that has nothing to act on, and
the author's signature on the plan accepts it. Dropping one that the scene
does show, to save time, is the author's recorded decision. Light, exposure
and grade stay the same on every quality preset, so that the mood survives on
the weakest device.

## Name the scene's kinds

A scene has one or more kinds. Write them at the head of the technique plan.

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
| 0b. The scene plan | The technique plan, one row each. The author's decision on each dropped core technique |
| 1. Mock-up, clay pass | Shapes that a technique needs: where light probes stand, water depth and shore slope, where cloth is pinned, ground height under every foot, cards kept out of near view |
| 1. Mock-up, lit review | Light, bounce, shadow softness, contact, haze density, sky and fixed exposure (L, S, A and R rows, W1, W3, F1, F2, F6, F9, F13), before any texture exists |
| 2. Materials | The map set, detail and far scales, layer masks, wetness, light through thin things (M rows, G1, G3, F7) |
| 3. Models and dressing | Rounded edges, levels of detail, wind weights, crown normals, leaf cover in small mips, ground joins, decals, small life (P, C, D, N and E rows, the other G and W rows) |
| 4. Freeze and bake | Light maps, probes with sky visibility, reflection captures, the ground picture |
| 5. Parity | First the finish: bloom, grade and sharpening (F4, F5, F8, F10) and any lens effect (V4, V5, V6), then F3, F11 and F12. Then the proof for each `use` row, then the frame checklist |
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
| L6 | Area lights for windows, signs and panels | Broad soft highlights in place of pin points | interior, night | Real sizes on fixtures | The engine's area light casts no shadow, so light passes through walls; pair it with a shadowed light |
| L7 | Many small lamps, few with shadows | A street or hall full of light at a steady cost | night | A ranked list: the lamps whose shadows a judged view shows | Every lamp casts shadows, or none does |
| L8 | Light patterns: lamp profiles, window bars, leaf shade | A wall lamp draws its real shape, and light has texture | option | A grey picture for each fixture or tree | The pattern stays still while the tree that makes it moves |
| L9 | Glowing surfaces that light their surroundings | A lit window falls on the pavement | night | The surface as a source in the bake, or a matching area light | A bright window beside a black street |
| L10 | Rooms behind windows | Glass shows a room that shifts with the view | night, option by day | A room picture for each window kind, lit for each state | A flat yellow rectangle |

## Shadow and contact

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| S1 | Sun shadows in several distance ranges | Crisp near, present far | outdoor | A shadow distance that covers what the judged views show | Shadows stop at a visible line on a hill |
| S2 | Edges that soften with distance from the caster | Sharp at a post's foot, soft at its top | all | The sun at 0.53 degrees across (0.0093 radians); larger under thin cloud | One blur width everywhere: contact looks loose and roof edges look cut with scissors |
| S3 | Contact shadows, short rays in screen space | A dark line where a stone meets the ground | all | Nothing, but the object must truly touch | They hide a floating object in one view only |
| S4 | Ambient occlusion | Creases and corners darken | all | Occlusion maps for detail smaller than the screen effect sees | Dark halos round thin posts; it also darkens direct sun |
| S5 | Occlusion of highlights, and small shadows from the occlusion map | Mortar joints, cracks and moss stay dark in sun and do not shine | all | An occlusion map on every surface with relief | Without the map, wet corners glow |
| S6 | Shadows past the last range | Far hills and houses keep their shade | far | A coarse height map or a slow, wide shadow map | Valleys stay sunlit at sunset |
| S7 | A finer shadow for the subject | The statue or product gets clean shadows | option | Name the subject | It is spread over the whole scene and gains nothing |
| S8 | Soft dark patch under people in shade | Walkers stand on the ground, not over it | people | A few capsules along each body | Only sun shadows exist, so people float in the shade |
| S9 | Shadows that take colour | Stained glass and thin cloth throw their colour | option | A colour map on the glass | Coloured glass casts a grey shadow |

## Sky, air and weather

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| A1 | A computed sky | True blue, red sunsets, twilight | outdoor | One time of day that drives sun, sky, haze and exposure together | Sky, light and fog are set apart and disagree |
| A2 | Haze that takes the sky's colour behind it | Distance and size; far land melts into the sky | outdoor, far | A density for each state; more haze for a small place that must feel large | One grey fog colour draws a hard line at the horizon |
| A3 | Ground mist under the wide haze | Low places hold air | option | A second, lower layer | It is as thick on the hill as in the hollow |
| A4 | Volumetric light: fog cells lit through the shadows | Shafts between trees and through windows, halos on lamps | outdoor, night, option for interior | Openings and gaps that let a shaft form; thin density at first | Rays drawn as a screen effect, which vanish when the sun leaves the view |
| A5 | Haze that is dark where little sky is seen | Alleys and caves keep their depth | outdoor | L3 | Fog glows in a dark lane |
| A6 | Local fog volumes | Mist at a waterfall's foot or in one hollow | option, core with a waterfall or spray | A soft shape at each place | The whole scene is misted to get one patch |
| A7 | Clouds with depth | A sky with scale that changes | outdoor | Cover and height for each state | A flat cloud picture slides over a scene whose light never changes |
| A8 | Cloud shadows | Patches of sun and shade show the land's size | outdoor and far together, option otherwise | The same clouds as the sky, on land, water, plants and haze | Shade moves on the ground and not on the sea |
| A9 | Rain, wet ground and dry places under roofs | Weather that touches the place | option | A depth picture from above for shelter; M9 for wet surfaces | Rain falls indoors, or streaks fall on dry ground |
| A10 | Weather as one control | Cloud, haze, wetness and light change together | option | One record for each state | Rain under a clear noon light |
| A11 | Moon, stars and night colour | A dark sky that still has light and form | night | A moon with a real side; slightly blue, low-colour shade | Night is made by lowering the exposure of day |
| A12 | Snow that settles and keeps tracks | Upper faces are covered and feet leave prints | option, core in a snow scene | An upward-facing mask, the shelter picture of A9, the touch picture of G8 | Snow lies under roofs and on vertical walls |

## Reflections

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| R1 | Local reflection captures fitted to the room or street | Reflections line up with the walls | interior, night | One capture for each area of distinct light, away from near objects | Polished floors reflect an open sky indoors |
| R2 | Screen-space reflections | Wet stone and water mirror what is in view | water, option for polished floors | A roughness map: only smooth parts reflect | Used alone, reflections vanish at the frame's edge |
| R3 | A flat mirror pass | A still pool or a mirror reflects what the view does not show | option | Few objects in the mirror pass; it draws the scene again | It is used on rough water, where nobody can see it |
| R4 | A stated order of fallbacks | No hole where one method ends | all | Write the order: mirror or screen, then local capture, then sky | Bright sky shows through a missing reflection |
| R5 | Reflections dimmed by local light | Wet stone in a dark lane stops shining | interior, outdoor | L2 or L3 | Every glossy thing in shade glows |

## Surfaces

[craft](craft.md#materials-in-practice) and
[Stage 2](pipeline.md#stage-2-materials) hold the bands, density and routes.
These rows decide what each surface must be able to do.

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| M1 | The full map set: colour, normal, roughness, occlusion | Joints catch light, mortar stays matt, edges cast tone | all | All four maps from one source, so they line up | A colour map and one roughness number: every wall looks painted on |
| M2 | Roughness that varies | Hands, feet and rain leave traces that only light shows | all | Variation in the map, checked with a moving highlight | Metal with one value reads as plastic |
| M3 | Detail maps near, and a second larger scale far | Fine grain close up, strata and stains far off, no visible repeat | all | A tiling detail map; a second scale for normals as well as colour | The far scale changes colour only, and the cliff still shows a fine grid |
| M4 | Repeats broken by random patches (stochastic or hex tiling) | Sand, moss and plaster never show their tile | outdoor | Natural, irregular textures only | It is used on bricks and breaks the courses |
| M5 | Mask-driven layers | Dirt sits low, moss on top, rust runs down | all, at the brief's use level; `option` for a clean room or a new product | Slope, height, cavity and curvature masks, baked once | An even layer of grime on every face |
| M6 | Worn edges and dirty corners | Age where use happens | all, at the brief's use level; `option` for a clean room or a new product | A curvature mask, or vertex colour | The same pale edge on every object, used or not |
| M7 | Decals: stains, cracks, leaves, paint | Large surfaces stop looking endless | all, at the brief's use level; `option` for a clean room or a new product | Feathered atlas, by purpose; see the [bake rules](#where-these-techniques-meet-the-bake-rules) | A decal with its own colour hides relief it should only darken; change the surface's material for damp |
| M8 | Trim sheets | Rounded, detailed edges on sills, cornices and beams from one texture | interior, outdoor | A strip layout shared by the kit | Each edge gets its own texture and memory runs out |
| M9 | Wetness that depends on the material | Plaster goes much darker, stone richer, metal hardly changes | water, option for rain | A porosity value for each class; puddles that fill from the lowest point; a damp rim | One darkening factor for everything, which looks varnished |
| M10 | Relief from parallax or real displacement | Gravel, paving and bark have depth | option | A height map; real geometry where the outline shows | The outline stays a straight line |
| M11 | Light through thin things | Leaves, cloth, paper and wax glow against the sun | plants, cloth | A thickness map; the glow comes from each real light and its shadow | Crowns glow by themselves at night |
| M12 | Soft light under the surface | Skin, marble and wax look soft | people, option for marble | A thickness or curvature map | It is used on rough stone or plaster, which turn to wax |
| M13 | Fuzz (sheen) | A soft bright rim on moss, velvet, wool and far foliage | cloth, option for moss | A sheen colour and roughness | Moss without it is green paint |
| M14 | Clear coat | A clear shell on lacquer, glazed tile, car paint and varnish | option | A second, smooth layer over the rough one | The whole material is made smooth, and the wood under the lacquer disappears |
| M15 | Stretched highlights (anisotropy) | Brushed metal, hair, silk and vinyl records | option | A direction map | The direction ignores the object's real grain |
| M16 | Glass with thickness | Bottles bend and tint the view; window panes only reflect and tint | option | Solid glass refracts, thin panes blend | Every pane refracts, at a high cost for a flat sheet |
| M17 | Colour-aware occlusion and rough diffuse light | Cracks in pale plaster stay warm; clay and stone look dry | option | Nothing: the shader reads the base colour | Occlusion turns white plaster grey |
| M18 | Thin films and glints | Soap, shell and oil shift in colour; snow, sand and mica sparkle | option | A thickness map, or a glint density | The sparkle crawls when the camera is still |

Order of work by surface. The first step gives the most.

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
| G1 | Layers joined by height | Sand fills the gaps between stones first | outdoor | A height map for each layer | A soft cross-fade that looks like fog on the ground |
| G2 | Objects joined to the ground | Rocks, walls, posts and trunks look planted | outdoor | A picture of the ground's colour, normal and height from above, read by each object near its foot; or stones, grass and soil placed round the foot | A clean hard line all round the base. This is the first thing that says "placed by hand" |
| G3 | Maps laid from three sides on steep faces | Cliffs show no stretched rock | option, core with natural slopes or cliffs | World-aligned rock maps, joined by height | Copied boulders show the same face at each turn |
| G4 | Cliffs and boulders as meshes on the terrain | Overhangs and broken outlines | option, core with natural slopes or cliffs | A few rock models at several sizes and turns | A height field alone gives melted hills |
| G5 | Dressed edges | Grass at walls, leaves in corners, moss on the shaded side | outdoor | A pass along every edge in each judged view | Bare lines where two materials meet |
| G6 | Placement by rules | Plants and stones stand where slope, water, shade and neighbours allow | outdoor | The rules and a fixed random seed; the generator saves one row for each piece, and that list joins the exact inventory | Even spacing, or the same size and turn |
| G7 | Erosion in the land | Gullies and fans look cut by water | option | A step in the terrain tool, before the scene plan is signed | It is run after houses stand on the land |
| G8 | Ground that takes marks | Feet and wheels leave traces | option | A top-down picture of touches with a memory | Marks fade while the player looks at them |

## Plants

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| P1 | Dense ground cover from blades and tufts | Fields and banks, not a green carpet | plants | Several tuft models; cover that thins with distance; placement saved as in G6, or placed by the engine from a fixed seed with its count recorded, if the author agrees | Tufts stand in rows on bare ground |
| P2 | Clumps: near blades share height, lean and colour | Grass reads as plants | plants | One random value for each clump, not each blade | Even grass, which reads as noise |
| P3 | Wind at three scales: trunk, branch, leaf | A tree moves in parts | plants | Weights in vertex colour: 0 at the root, 1 at the tip, a phase for each branch | The whole tree slides like a card |
| P4 | Crown normals bent outward | A crown shades as one soft mass | plants | Copy normals from a hull round the crown | Each leaf card catches light alone, and the crown sparkles |
| P5 | Leaf cover kept in small mips | Far trees stay full | plants | Raise each mip's alpha until its cover equals the first level's | Crowns thin out and vanish with distance |
| P6 | Leaf cards cut close to the leaf | More leaves for the same time | plants | A cut mesh for each card | Large empty cards drawn over each other |
| P7 | Colour differences by plant, branch and leaf | No two trees are copies | plants | A tint for each plant and leaf group; dead leaves; darker ground under crowns | A forest of one green |
| P8 | Plants that part and spring back | A walker belongs in the field | option | The touch picture of G8 | The grass passes through the walker's legs |

## Water

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| W1 | Colour lost with depth, and a bent view of the bed | Clear shallows, deep blue or green | water | A real bed with real depth, dressed with stones | One flat blue plane |
| W2 | A soft shore: foam, clear edge and a wet band on the land | Water meets land, not a cut line | water | Depth at the shore; a dark, slick, stained band on rocks, posts and walls | A hard straight line, or full white foam all round. Keep foam below full opacity |
| W3 | Waves that suit the place | Ripples in a pool, swell in a bay, wind lines on a lake | water | Wind, depth and distance to the shore | Ocean waves in a garden pond |
| W4 | Flow that follows the bed | A stream runs round its stones | option | A flow direction map | Foam slides one way through a bend |
| W5 | Light patterns on the bed and banks | Sun moves on the stream floor and under bridges | water, when it is clear, shallow and in direct sun | Draw the pattern on the bed's own surface, so that real shadows cut it | The pattern is painted on the water and shines in the shade |
| W6 | Ripples and wakes from things | Boats, falls and fish mark the surface | option | A small ripple grid with a memory | A fall lands on calm water |
| W7 | Things that float and rock | Boats rise, roll and pull their ropes | water, when boats are present | The water's height at three or four points of each hull | Moored boats stand still on moving water |
| W8 | Falling water in strands | Ropes of water with gaps, a curved lip, spray at the foot | option | A curved mesh, strands, mist (A6, E2) | A white sheet with a scrolling texture |
| W9 | Light inside waves | Thin crests glow green in low sun | option | Wave height for the shader | The whole sea glows |
| W10 | Waves that break at the shore | Swell slows, stands up, breaks and leaves a wet line | option, core for a beach | Bed depth out to the first breaker | Open-sea waves run through the sand |
| W11 | The view from under water | Haze, a waterline and a bright window overhead | option, core when the camera can go under | A second fog state | The air's fog stays on below the surface |

## Cloth and ropes

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| C1 | A wind bend in the vertex shader | Awnings, parasols, bunting and far laundry ripple | cloth | A weight from 0 at the fixed edge to 1 at the free edge; the normals must bend too | The cloth moves and its shading does not |
| C2 | Simulated cloth | A free-hanging flag sags, folds and swings back | cloth, within about 15 m | An even grid mesh, pinned points, simple collision shapes | Large jumps of the camera or the pole make it explode; reset it instead |
| C3 | Ropes, cables and strings of lamps that hang and sway | Lines have weight | cloth | A hanging curve between two real fixings | Straight thin cylinders |
| C4 | Baked cloth motion | One large sail or curtain with film-quality folds | option | A texture that stores each frame of the motion | It must react to a gust or a body, which it cannot |

Take C1 for cloth that is tight, small or far. Take C2 only for cloth that
hangs free near a judged camera, because it costs processor time in each
frame.

## Particles and effects

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| E1 | Dust, pollen and motes in the light | Air has depth | option | A sparse, slow emitter near the camera | It looks like snow |
| E2 | Lit and shadowed particles | Mist and smoke are bright in sun and dark in shade | option, core with mist, spray or smoke | Particles that read the sun, one shadow and the sky | White sprites glow in the dark |
| E3 | Soft particles | No hard line where smoke meets the ground | option, core with any smoke or mist | Scene depth in the particle shader | Flat cards cut through the floor |
| E4 | Smoke lit from six sides, with frames blended by motion | A lit side, a bright rim, smooth change | option | Two light textures and a motion map for each flipbook | Frames jump |
| E5 | Falling leaves, petals and embers that settle | The place sheds | option | A source under each tree or fire, never over the whole scene | Leaves fall from an empty sky |
| E6 | Heat shimmer | Hot roofs, fires and engines | option | A small area above the source | It covers the frame |
| E7 | Trails and ribbons | Blades, birds and boats leave a joined strip | option | A strip that follows the object | Separate dots |

## Detail and distance

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| D1 | Rounded edges on everything near | Each edge catches a highlight | all | A bevel at least two pixels wide at the nearest view | Razor edges, the clearest mark of a cheap model |
| D2 | Real geometry where the outline shows | Roof edges, steps, wall tops and gravel break the line | all | Geometry for the nearest pieces, maps for the rest | A brick wall with a ruler-straight corner |
| D3 | Levels of detail with a cross-fade | Shapes change with no jump | outdoor, far | Levels cut from the finished mesh, switched by size on screen | A tree jumps as the camera nears |
| D4 | Far objects as lit pictures (impostors) | Woods and towns stay full to the horizon | far | Captures from many angles, with normals and depth | One is used near enough to show that it is flat |
| D5 | A far town or wood as one mesh | Distant places stay complete | option | A merged mesh with baked maps for each block | Houses vanish one at a time |
| D6 | Even texture density | No object looks borrowed from another game | all | One target for each distance band | A sharp barrel on a blurred floor |
| D7 | Full mip chains and slanted-view filtering | Roads, walls and roofs stay sharp at a slant | all | Anisotropic filtering turned on in the loader, whose default is often off | Grey, blurred floors a few metres out |
| D8 | Texture detail streamed by view | Near surfaces stay sharp inside a fixed memory | option, core for a large world | Full mip chains in separate loads | Blurred walls stay blurred after the camera stops |

## Characters and small life

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| N1 | Small life | Birds, fish, insects, a cat: the place is alive | outdoor | A few instances whose wings or bodies bend in the shader, with paths that avoid walls | A flock circles for ever on one path |
| N2 | Feet that meet steps and slopes | People stand on the ground | people | Leg bones that can be corrected at run time | Feet hang over the lower step |
| N3 | Crowds with different poses, clothes and starts | A street of separate people | people | Several bodies and an offset for each clip | Everyone steps together |
| N4 | Loose parts that lag | Skirts, hats and straps follow the body | option | Spring bones | Clothes move like armour |
| N5 | Skin, eyes and hair for near faces | Soft skin, a wet eye with depth, hair with a stretched highlight | people, within about 3 m | Pore detail, a separate cornea, hair cards or strands | Plastic skin and flat painted eyes |

## Camera and lens

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| V1 | Named, composed views | Each stop reads as a picture | all | Five to eight views for a scene, each with one subject and near, middle and far layers | A camera path that passes between subjects |
| V2 | A lens chosen for each view | Wide shows space; long brings the backdrop near | all | A focal length in the camera record | One wide lens for everything, which shrinks the subject |
| V3 | Scale cues | A large place feels large | outdoor, far | Doors, steps, people, birds and haze | The valley looks like a table model |
| V4 | Depth of field | One subject stands out | option, for close views | The focus distance to the subject; a lens opened by that distance | Strong blur in a wide view, which turns a valley into a toy |
| V5 | Motion blur | Fast motion looks smooth | fast | Velocity from every moving thing, wind included; a reset at each camera cut | It is on in a slow scene, where it only softens. Give the viewer a switch |
| V6 | Comfort | Nobody feels ill | fast | A switch for shake, bob and blur; follow the system's reduced-motion setting | The effect cannot be turned off |

## The final image

| Id | Technique | What the eye gains | Core for | Prepare it | It fails when |
| --- | --- | --- | --- | --- | --- |
| F1 | A film-like tone curve | Highlights roll off and keep their colour | all | One curve, chosen by test | A curve that shifts blue to cyan and orange to yellow; or a product shown under a film curve, which changes its brand colour |
| F2 | Local exposure | A bright sky and a shaded lane both keep detail | interior with openings, outdoor | A coarse brightness grid, applied before the tone curve | Bright halos round roofs, or a flat picture with no contrast |
| F3 | Automatic exposure | The view adapts from sun to shade | option, for a free camera that crosses both | Narrow limits; a mask that ignores the sky | The picture pumps, or night turns into day |
| F4 | One mild grade for each lighting state | A single mood with neutral whites | all | Three to five colours for each state, from the colour script | One strong grade hides the materials |
| F5 | Bloom from real brightness | Lamps, sun glints and fire glow | all | L1, so that only bright things glow; threshold off and one small spread, see [post effects](pipeline.md#post-effects-in-output-units) | White walls glow |
| F6 | Clean edges: four or more samples, or temporal smoothing | Smooth outlines, calm leaves | all | Separate cures for outlines, sparkle, leaf cut-outs and motion shimmer | One cure is expected to fix all four |
| F7 | Bumps turned into roughness in small mips | Far stone stays matt and wet tiles do not sparkle | all | A bake step on every normal and roughness pair | Distant bumpy rock becomes a mirror |
| F8 | Light sharpening | Detail lost to smoothing returns | option, core with temporal smoothing or upscaling | A low value, judged at full size | Pale outlines round branches |
| F9 | Dither | Sky and fog have no bands | all | Last in the frame | Steps of colour in a clear dusk |
| F10 | Vignette, grain and colour fringe | A touch of lens | option | Each stated in output units, see [post effects](pipeline.md#post-effects-in-output-units) | A viewer notices them |
| F11 | Wide colour or HDR output | Deeper reds and seas, glints above white | option | A grade made for that output | The normal-screen grade is sent to an HDR screen |
| F12 | Even frame times | Motion looks smooth, not only fast | all | Shaders built before first use; moving objects blended between fixed steps | A good average rate with a freeze at each new material |
| F13 | Upscaling from a lower render size | Detail held at a steady rate on weak devices | option | Velocity from every moving thing, sharpening (F8) | Ghosts behind leaves and thin wires |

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

## What to leave out

These choices look advanced and cost more than they return in a real-time
scene for common devices. They are not in the catalogue and take no row. Use
the technique in the last column.

| Tempting choice | Why not | Take instead |
| --- | --- | --- |
| Light traced for every pixel | It costs most of a frame on common devices, and browsers give no access to ray hardware | L2 with L4 |
| Reflections traced for every pixel | The same, and wild places have few mirrors | R1, R2 and R4 |
| Virtual shadow maps under a moving sun | A moving sun makes the stored pages stale, so most of the saving is lost | S1 with S6 |
| Rays as a screen effect | They vanish when the sun leaves the frame | A4 |
| Live 3D smoke or fire simulation | The cost of a whole scene for one plume | E4, baked from a simulation |
| Lens dirt, strong fringe, heavy grain | They hide the work; viewers dislike them | Nothing |
| Motion blur in a slow, scenic view | It only softens the picture | Leave it for `fast` scenes |

An engine that has one of these built in, on hardware that all your users own,
is a reason to use it. Record the devices in the row.

## Prove each technique on the drawn frame

A setting in the code is not proof. Options with a wrong name, effects that a
preset turns off, and maps that a loader dropped all leave the picture as it
was, with no error.

1. Draw the same judged view twice, with the technique on and then off, and
   with nothing else changed.
2. Compare the two at full size. A `use` row passes when the difference is
   visible at the place that the row names, and in the direction that its
   table promises.
3. No difference: the technique is not running, or this view gives it nothing
   to act on. Check the engine setting, the
   quality preset, the input maps and the device's graphics path. Do not
   raise the strength until you know that it runs.
4. A difference you can only see by switching is still a pass for S2, S3, S4,
   F6, F8 and F9. For any other row, ask if the scene gives the technique
   something to do, and move or remove it if not.
5. Check it on an even test surface too: a grey floor, a white ball, a plain
   wall. A dressed garden hides a dark line that a grey floor shows.
6. Look at a moving clip for S1, A8, D3, F6, F12 and every P, W, C and E row.
   A still picture cannot show a pop, a shimmer or a slide.
7. Some rows have no off state: L1, R4, M8, G6, D1, D2, D6, V1, V2, V3, F12,
   and any effect that the engine cannot turn off. Write `check` in the proof
   cell with the evidence: a unit test for L1, the density table for D6, the
   frame-time log for F12, a named capture for the rest.

Run it again on the lowest preset that ships. Subject, light and mood must be
the same there.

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

The techniques come from published talks, papers and engine manuals. The
`Core for` choices, the 15 m, 3 m and 100 m distances, and the order of work
by surface are synthesis: judgement from building scenes with them. Move a
distance when a judged view shows that it is wrong, and record it.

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
- Porous wet surfaces: [Lagarde][wet]. Physical units: [Frostbite][frostbite].
- Photographs beside renders as the working method: [The Callisto
  Protocol][callisto].
- Contrast at the subject: [Team Fortress 2][tf2].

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
[tf2]: https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_StylizationWithAPurpose_TF2.pdf
