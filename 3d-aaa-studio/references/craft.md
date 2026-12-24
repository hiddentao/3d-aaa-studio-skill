# Scene craft: what studios do at each stage

[pipeline](pipeline.md) gives the order of work, the gates and their numbers.
This reference holds the craft under each stage: how studios build kits and
trims, set density, place decals, dress a scene, light it, grade it, check it
against photographs and deliver it. Open it when a stage needs the detail, and
take thresholds from the pipeline's gates table, where each one carries its
source.

Sections:

- [Reviews, references and automated
  checks](#reviews-references-and-automated-checks)
- [Blockout, scale and metrics](#blockout-scale-and-metrics)
- [Kits, trims and tiling](#kits-trims-and-tiling)
- [Layers, blends and decals](#layers-blends-and-decals)
- [Texel density in practice](#texel-density-in-practice)
- [Mips and filtering in practice](#mips-and-filtering-in-practice)
- [Levels of detail, shadow proxies and
  bevels](#levels-of-detail-shadow-proxies-and-bevels)
- [Materials in practice](#materials-in-practice)
- [Dressing a scene](#dressing-a-scene)
- [Light in practice](#light-in-practice)
- [Probes, shadows and reflections](#probes-shadows-and-reflections)
- [Composition, colour and grade](#composition-colour-and-grade)
- [Reference capture and photoreal
  checks](#reference-capture-and-photoreal-checks)
- [Delivery in practice](#delivery-in-practice)
- [Cheap tests before you trust the
  plan](#cheap-tests-before-you-trust-the-plan)

## Reviews, references and automated checks

- **Paint over the current build often, as review notes.** Art directors paint
  over in-engine screenshots of the latest build: Ubisoft reports "a couple
  hundred" over a production, with assistants doing a daily follow-up; Eidos
  Montréal's art director painted "dozens" a week. These paintovers are notes
  for the next pass, not targets.
- **Expect more in-engine iterations than drawn ones.** One studio needed
  about five in-engine iterations against two drawn ones for a single
  location (Hytale). Plan the schedule for iteration in the engine.
- **Keep the first reference set small, then add per material.** One Naughty
  Dog lead artist keeps a first set of "10 or 15 images" that match the
  concept, then gathers more for each material.
- **One signed target frame per lighting state, reviewed side by side.** A
  visual target is a frame the team agrees to aim at. Take it from a gameplay
  camera, record who approved it, and review the build against it side by
  side at a fixed cadence, weekly or more often (Naughty Dog reviewed "almost
  every week or twice a week"). EA's question is the gate: "If it looks like
  this when we're done, are we good?"
- **Sign-off is by named people.** A creative or art director approves each
  costly step; a review board of the game, art and narrative leads is one
  form of it (Guerrilla). Record the name in the stage log.
- **Name an art lock.** After it a department adds no new content, only fixes
  (Maxis: "all internal models/animations/VFX are checked in and open for
  testing"). A late art lock is a known cause of blown budgets.
- **Automate every check that needs no taste.** Naming, budgets, dependencies,
  the albedo range, texel density and normals run on save and in CI: Unreal's
  Data Validation runs on save and from the command line, Unity's Material
  Validator flags albedo out of range, and one studio passes every mesh
  through a Houdini check of polygon density, texel density and normals before
  import. Keep composition and blind tests for people.

## Blockout, scale and metrics

- **Make kit footprints multiples of each other.** "A 512x512x512 room will
  always tile nicely with a 256x256x256 hallway"; designers snap at half the
  footprint, kept as large as possible (Bethesda).
- **Build a kit in phases.** A proof with almost no mesh detail and no
  textures (1 to 3 weeks), a greybox (1 to 4 weeks), then build-out over
  months. Finish one piece visually before making its variants.
- **Scale for the camera, not only for reality.** "Don't follow real world
  scale" for spaces the player passes through quickly (The Level Design
  Book). A third-person game built rooms at about twice real size (150 to
  200%) but kept furniture close to real, at most a little larger, or the
  characters look like children (Max Payne).
- **Errors on the floor show most.** An architecture rule of thumb, repeated
  in a Remedy talk: "one centimeter on the floor is ten on the wall is a meter
  in the ceiling", because the gaze usually falls downward. Check contact and
  clutter on the floor first.
- **Keep a metrics test map.** A developer-only map of the game's modules and
  objects, played for usability and feel ("Do doors feel too narrow or too
  short?"), settles the metrics before the art pass.
- **Clearances are widths.** Published clearances are widths in metres: an
  accessible route is at least 915 mm and a turning circle 1,525 mm. A share
  of the floor is not a clearance.
- **Bands of detail are relative to the space.** Judge detail in the bands
  that the scene has, such as the focal object, the walls and the view outside
  for a room, or the near bank, the far bank and the ridge for a valley. Fixed
  distance bands miss in both: a small room never reaches the far one.
- **Furnish from the concept's clusters, not the free spots.** The density of a
  concept comes from how its groups crowd a corner, a wall, a kerb or a tree.
  Copy each group's place and order and its number of pieces, not one example
  per listed type, and check that posts, trunks and other structure stand where
  the concept sets them. Have a separate reviewer fail the mock-up against the
  concept region by region. An item moved to an open spot because the list has
  one fails the review even when every listed item is present.
- **Decompose the concept before any mock-up geometry.** Write the scene plan
  first: frame and cameras, every structural member with its joints, angles
  and supports, each picture section mapped to the 3D space, each item with
  its support or mount, neighbours, parts, materials and named display
  detail, cluster counts and density, the per-state light and shadow plan,
  and an uncertainty list. Read the whole picture first, then subdivide into
  regions and parts, and return to the whole to catch members that tie the
  frames along both axes. Record each object's full pose and every touching
  pair by body part (`object.part -> target.part`), with coordinates and
  angles checked against a base, height and lean, so a leaning ladder is
  flush on both upper ends and never enters the wall. Use image tools such
  as crops, line detection, vanishing points, camera fitting or depth as
  aids and ask for extra views where the set hides a joint. Do not record
  cracks or texture grain. Have a separate reviewer attack the plan whole to
  parts for at least ten mandatory rounds, even when an early round reports
  no findings, because a clean early round means the attack was too narrow.
  The plan is an exact specification of everything in the scene under the
  hard rule in `references/scene-plan.md`; it carries no change log.
  After round ten, stop on a clean round; at fifteen open rounds ask the
  author to rule on what is still open. The reviewer checks projected item
  boxes and depth order against the pictures, expands every counted piece to
  its own place row, and judges the render, not only the plan text. Build no
  stand-in until the plan is signed.
- **Check every mock-up render against its light and shell claims.** Close the
  shell at each junction (roof deck to wall top, eaves fascia) and scan the side
  and hero renders for a bright slit where sky shows through. Put each light
  outside its opaque mesh and nearby clutter, then measure the pool it should
  make (bench, doorway, pavement) in pixels; a spot aimed only at the first
  object often overshoots onto what stands behind it, so check that the flanking
  surfaces stay dark and highlights are not clipped. Project the foreground and
  end clusters through the camera's field to confirm the chosen lens frames them
  at the concept's proportions. Keep the plan view square to the scene's main
  axis with roofs and tree crowns hidden, and keep scale figures in the grey
  pass only.
- **Match a camera to the concept only to start the blockout.** Artists solve
  it (fSpy is one tool), overlay the concept on the engine view, and keep
  adjusting the camera as the blockout grows. Painted perspective often
  cheats on purpose; cheat in 3D only where the judged camera needs it.

## Kits, trims and tiling

- **Texture memory is the main limit, so share materials.** Model plain
  shapes, map them to shared tiling materials, and break repeats with vertex
  blending, decals and broken variants, instead of giving every asset its own
  texture (Naughty Dog, Arkane).
- **Count draw calls by material.** Each material costs at least two draw
  calls, three with shadows, and one engine caps a view at about 2,000
  (CryEngine), so fewer shared materials also mean fewer calls.
- **Build the standard pieces first.** Hero pieces are used a few times and
  standard pieces hundreds of times. Players notice repeated clutter before
  repeated architecture (Bethesda).
- **Trim plus tileable, with normal-map bevels.** One trim layout serves every
  material; its strips grow about twice in height from one to the next, and
  every strip edge carries a 45-degree bevel in the normal map, so any
  material swaps in without new UVs. Each material has a trim and a plain
  tileable version: "with those two combined we can cover any surface in the
  game" (Insomniac). A worked 1K sheet uses strips of 8, 16, 32, 64, 128, 256
  and 448 px with an 8 px bevel.
- **Map structured surfaces at real scale.** Planks, coursed stone and trims
  go onto a tiling or trim material at real-world scale, then take variation
  from vertex-colour layers, decals and height blends.
- **Hide repeats by the kind of texture.** Stochastic tiling (random patches
  blended to keep the histogram) hides repeats on stochastic textures such as
  moss, granite, sand and bark, but not on structured ones such as brick
  courses. World-aligned projection ignores the UVs, at the cost of three
  projections and a blend seam.

## Layers, blends and decals

- **Blend a few runtime layers by vertex colour.** Up to four layers in the
  shader, usually driven by vertex colour, give unique-looking surfaces from
  shared textures (The Order: 1886). Add edge loops where a blend needs them.
- **Shape each blend border.** Build surfaces from a library of single-layer
  materials and shape each transition band; height maps make good blend
  masks, with 0.5 grey as neutral and the range stated in centimetres (The
  Last of Us Part II used ±10 cm).
- **A decal can read the surface under it.** A decal that unpacks the
  surface as a virtual layer follows its weave and avoids what stands on it.
- **Place decals by hand, by purpose, from one atlas.** One decal for each
  contact zone where wear and grime gather, such as a door sill, the wall
  under hooks or the floor round furniture legs, drawn from one shared atlas.
  DOOM (2016) allowed up to 4,000 decals per view and showed "generally 1k or
  less".
- **Mesh decals on edges, projected decals on flat surfaces.** Projected
  decals suit mostly flat surfaces and shear on others; mesh decals follow
  edges, curves and splines, and cost fewer pixels and draw calls (Epic).
- **Offset or bias a decal above its host.** A flat decal cannot share its
  host's plane. Lift the mesh a gap wider than the depth precision of the
  worst supported path, or set a material depth bias when the material is
  created. A blended or alpha decal sets depthWrite false. Depth bias and
  alpha blend cannot separate coplanar faces in one draw or material, so fix
  the geometry there.
- **Build joints as butt joints, not overlapping boxes.** Two boxes that meet
  at a corner or rail share a face plane when they overlap. Cut the parts to
  butt together and remove duplicate or internal faces. A double-sided
  material draws both faces, so back-to-back coplanar faces still fight.

## Texel density in practice

- **Check density in a colour-coded debug view.** Engines bin density in
  factors of 2, one mip: CryEngine's view runs a ramp from 0 to 2 times the
  target, and Unreal's streaming view marks missing or extra mips. Render the
  view from the game cameras, not only in the asset editor.
- **Know the screen's density at your distances.** At a 40-degree vertical
  field and 1,440 px of render height, a facing surface gets about 1,978
  screen pixels per metre at 1 m, 989 at 2 m, 659 at 3 m and 330 at 6 m; so
  512 px/m meets one texel per pixel at about 3.9 m and 1,024 px/m at about
  1.9 m. A wider lens gives fewer pixels per metre at the same distance.
  Re-measure with the real render height for phones and high pixel ratios.
- **Too dense is also a fault.** About ten texture pixels per screen pixel is
  a known pitfall (DICE): the texture costs memory the screen never shows.
- **Detail maps fade with distance.** Blur the unique scan base and add fine
  detail from a tiling detail map, faded out by the end of the first level of
  detail (DICE). Make the detail density at least four times the base, with a
  tile of 0.5 m or less at a ratio to the base that is not a whole number, so
  the two never repeat in step. Keep the detail albedo within about 10 to 15%
  of neutral so the material's mean does not move, and fade the detail where
  it falls below one texel per pixel.

## Mips and filtering in practice

- **Ship a full mip chain.** Every compressed texture holds valid levels down
  to 1x1 with no truncation. Embedded PNG or JPEG images need engine-generated
  mips. Check the file's level count and payload, not only the albedo.
- **Use linear magnification and linear mip filtering.** Set LINEAR
  magnification and LINEAR_MIPMAP_LINEAR minification on every texture slot.
  Nearest filtering shows texel edges, and minification without mips shimmers
  at distance.
- **Turn anisotropy on for slanted surfaces.** Floors, walls, rails and any
  surface seen at a grazing angle need anisotropic filtering. The quality
  preset caps the level. Check that the engine loader exposes an anisotropy
  option and that its default is not off: glTF samplers carry no anisotropy
  field, so the loader sets it.
- **Check alpha masks under mips.** If a material uses alpha mask or cutout,
  check that the mask coverage holds at each level. A mask that thins or
  vanishes at lower mips changes the silhouette at distance.

## Levels of detail, shadow proxies and bevels

- **Switch levels of detail by screen size.** Unreal and Unity switch by the
  object's size on screen, and CryEngine by distance together with the
  object's size; none uses a fixed distance band. Unreal's default groups give
  props and architecture four levels at half the triangles each.
- **In a small space, few levels pay off.** Give a prop of 5,000 triangles or
  more its full mesh plus one level at half the triangles, switched by screen
  size with a cross-fade, and use no impostors; nothing there is far enough away
  for more. A landscape or a street needs the whole range, from full mesh to
  impostor.
- **Shadow proxies for static geometry.** Offline meshes with 60 to 80% fewer
  triangles can cast the shadows of static level geometry (Killzone Shadow
  Fall).
- **Impostors for what is far.** Far trees or buildings can become impostors:
  one engine's tree impostor holds 12 x 12 frames in a 2,048 texture and
  draws 8 triangles against 72 for an eight-card billboard (Fortnite).
- **Bevel every real edge.** A bevel catches the highlight that a sharp edge
  misses: "no excuse for having ugly low poly edges" (Insomniac). Fake the
  bevel in the normal map on trims, or model it with face-weighted normals on
  a mid-poly mesh, at the cost of long thin triangles. Make it at least two
  screen pixels wide at the nearest normal distance.

## Materials in practice

- **Foliage starts from scanned atlases.** It is very hard to author by hand,
  so it joins the scan route with natural surfaces.
- **De-light a scan step by step.** Shoot in overcast light or shade
  ("overcast is best"), with a colour chart in every capture; convert RAW to
  16-bit linear TIFF; white-balance on the 60% grey patch, because the
  lightest patch is near clipping; take a cross-polarised reference for the
  albedo; then remove the remaining light with exposure layers masked by the
  object-space normals and inverted occlusion, or with a de-lighting tool
  that takes a normal, a bent-normal and an occlusion map.
- **Dielectric F0 sits from 0.02 to 0.07,** metals from 0.45 to 1.0, and a
  metal's diffuse is zero (Unity's validator).
- **Wet surfaces darken and gloss.** Naughty Dog lerps the base colour towards
  its own square and the roughness towards 0.1 as wetness rises, and painted
  wetness masks "in nearly every scene"; Lagarde scales albedo by 1.0 for a
  non-porous surface down to 0.2 for a porous one.
- **Roughness ranges come from neighbouring measured classes.** No studio
  publishes a table. As a starting point, weathered stone sits at about 0.7
  to 0.95 dry and 0.1 to 0.3 wet, and a worn timber floor at 0.45 to 0.7,
  higher on worn paths; check each against a cross-polarised photograph.
- **Tune under several lighting setups.** Activision tuned most materials in
  a sunny setting and checked them against overcast, sunset and night;
  materials tuned under a sky alone drifted towards less gloss. A gloss error
  shows in the highlight: a "chalky" gunmetal was nine stops off an HDR photo.
- **When a material reads too dark, look for these causes in order:** light
  left in the albedo; occlusion counted twice; a light map that already holds
  the surface colour, so the engine squares the albedo; a light-map energy
  error (Activision's maps were about four times too bright from a
  supersampling bug); an sRGB shortcut, which is most wrong for dark albedos;
  exposure metered after the albedo; and the tone curve.

## Dressing a scene

- **Write the place's people and story first.** For nature, write what shaped it
  instead: water, wind, rock falls, animals, paths. Bethesda dresses to the
  occupants' "preferences and personalities"; XCOM 2's artist wrote "WHO lived
  there" beside each room in the level list.
- **Follow the rules of placed storytelling** (Smith and Worch): build a
  "discernible chain of events"; use objects that already carry meaning ("An
  anonymous rock wouldn't work as well."); tie each moment to the premise; and
  show nothing the player can never do. A deliberate offset, such as a chair
  pulled slightly out from its table, is story, not noise, so tie each offset
  to an event rather than to a random seed.
- **Story props can be layout decisions.** A Naughty Dog designer put living
  plants in an apartment at the blockmesh stage as "one of the main signifiers
  that this space was currently occupied".
- **Turn the concept into an asset list.** Decide whether the concept is
  meant "to inspire" or to "solve a specific visual design problem", then list
  the assets with a priority and a time each; "Small rare details deserve less
  time." (The Level Design Book).
- **Group clutter into reusable sets.** Studios call them clutter sets,
  pack-ins or propping islands; one practitioner uses four or five different
  props per island, plus an occasional story item.
- **A hero prop is rare.** The Level Design Book's example is used "only once
  throughout the entire map".
- **No studio publishes counts; density is tuned by playing.** "We will not do
  enough clutter, and then we will over-clutter... and then we de-clutter.
  Every single day." (Todd Howard). Starfield's item list ended about twenty
  times its first estimate, so plan for growth or cut by priority. The only
  hard caps are technical, such as a live physics body count.
- **Spend detail where the player looks.** Ask whether a detail "will really
  be essential" in a dark corner (Arkane); "we don't reduce detail so much as
  focus it" (Boss Key). Keep calm areas beside busy ones; one practitioner
  aims for about 70% rest and 30% detail.
- **Give every side that the concept dresses a large anchor:** each wall of a
  room, each front of a street, each bank of a river. Keep each side's dressed
  length within about 15 percentage points of the concept's, or write the reason
  for the cut; a generated concept can overfill, so its share is not always one
  to copy.
- **Rotate and offset by hand.** "Place one rock, then duplicate, shrink,
  rotate, and slightly offset... and repeat", in an asymmetric, fractal
  structure (The Level Design Book).
- **Every loose item rests by physics or by a stated contact.** Drop loose
  props with a physics settle, settle the whole area again, then check that
  nothing fell through a shelf or a table (Bethesda). An item that does not
  settle states its contact: two points for a leaning item, a hook for a hung
  one. Check contact points at the lowest subdivision level.
- **Tolerances depend on the camera that judges the view.** A floating gap no
  larger than one pixel at the nearest judged camera is about 1.6 mm at 1.5 m
  and 3.2 mm at 3 m for a 60-degree, 1,080-pixel camera; a narrower lens has
  smaller pixels and a wider one larger. Hard props on hard floors do not
  sink; soft or irregular items, such as coils, sacks and hung cloth, may sink
  5 to 10 mm. An item that leans on purpose carries a written waiver.
- **Check placement with tools, then by playing.** Give each procedurally
  placed asset a footprint (Guerrilla). A level validator that finds floating
  objects has false positives, so read its list (BeamNG). Clear clutter where
  physics runs and plan sight-line blockers with design (Naughty Dog). "No
  screenshot can replace a playtest."
- **Props shape the light.** "A motivated light is a light source with a
  plausible fixture." Two similar sources frame what sits between them. Choose
  props that cast broken shadows, as Naughty Dog chose racks for "cast
  interesting and broken shadows throughout the space", and where the camera
  path is fixed, hide off-camera blockers ("flags") to shape the light. From
  each camera stop, nothing stands between the camera and the focal object's
  point of use, and each lit side shows at least one cast shadow from a prop;
  the reserved cones of the lamps win over that shadow.

## Light in practice

- **The key light is the master.** A Naughty Dog lighter adds fills and bounce
  only "to compliment the key", and warns that too many lights give "muddy,
  confusing direction". Over-lighting is the usual junior mistake: a light on
  every doorway and every radius at maximum; leave "areas of rest"
  (Infinity Ward). Too high a contrast lets players hide in shadow.
- **Set the ratios first and the exposure last.** Realistic light is "all
  about the ratio of direct to indirect lighting and balancing from exposure"
  (Rockstar). Keep post off "except exposure" until the end (Ready at Dawn).
- **Bake-only lights paint the light; black cards remove bounce.** Horizon
  uses "bake-only" lights to "paint with light", and Naughty Dog uses black
  bounce cards to remove unwanted bounce.
- **Film ratios are a vocabulary, not a target.** Key-to-fill of 2:1 (1 stop)
  reads soft, 4:1 (2 stops) dramatic, 8:1 (3 stops) noir and 16:1 or more low
  key. The scene's own targets come from its concept regions.
- **Exposure and luminance.** With the meter constant K = 12.5, luminance is L =
  2^(EV100 − 3) cd/m², so EV100 0 is 0.125 cd/m² and EV100 10 is 128. Take the
  band of the scene from a published exposure table: interiors sit at EV100 4 to
  7 in Unity's guide and home interiors at 5 to 7 in the ANSI table. Meter the
  light before the albedo, as Frostbite and Activision do: metering after it
  exposes a dark room too bright, and Sucker Punch found the loop drove its
  albedos too dark.
- **Light-map density.** Unity's default is 40 texels per metre (2.5 cm), and
  its indirect-only map 2 per metre; Battlefront used about 50 cm and
  Battlefront II about 25 cm texels for indirect light. Put resolution where
  the light changes fast and the camera looks; baked occlusion "requires a
  fairly high lightmap resolution" (Epic).
- **Interreflection grows with albedo.** The total light on a surface is its
  direct light over (1 − ρ), where ρ is the average reflectance, so at ρ 0.5
  at least half of it is bounce. Corners read too bright from a constant
  term, high albedo, a light map too coarse for the corner's occlusion, or a
  bake's dilation and denoising, in that order of checking.
- **Dark areas are never zero.** Keep detail in the darkest corners and check
  them on the target display: on phones and dim screens the bottom two stops
  can crush to black.
- **Bake light groups apart, and few of them.** Keep each group's intensity a
  scale at load, and cap the separate layers at three or four, because each
  costs memory and decode time.

## Probes, shadows and reflections

- **Probe spacing follows geometry.** Quantum Break spaced probes 0.5 m apart
  near static geometry and 2 m and 8 m apart in open space. Sample several
  probes per object, scaled by its size, so one probe does not light a whole
  object (Call of Duty).
- **Probes leak through thin walls.** Fix a leak with thicker walls, probes
  that store visibility, biasing, or masks that split interior from exterior;
  a smaller cell also helps.
- **Light map or probes by object size.** Large, concave or self-shadowing
  objects go in the light map; small, convex ones take probes and still cast
  into the light map under them (Unity, Call of Duty). Vertex-baked light is
  the other option for small geometry, as one Naughty Dog artist's rule of
  thumb uses it.
- **Turn on contact shadows where the engine has them.** Unreal's are off by
  default; its examples use a length of 0.1 of the screen.
- **Shadow maps are fine at close range.** A 90-degree spot with a 512 map
  gives texels of about 2 mm at 0.5 m and 8 mm at 2 m, far finer than a light
  map, which is why moving objects keep runtime shadows.
- **Occlude specular too.** Without specular occlusion a cubemap glows in the
  gap under a prop; intersect a cone from a bent normal and the occlusion
  with the reflection lobe (Activision, Naughty Dog).
- **Spheres have an exact occlusion.** For balls and other spheres, the
  closed-form sphere occlusion of The Last of Us darkens the floor under each
  one against baked or probe light at almost no cost.
- **Place reflection probes by surface and by light.** Put one at the centre
  of each strongly reflective surface and one in each area of distinct light;
  overlap their volumes for smooth blends; parallax-correct them with a box
  that fits the space (Lagarde and Zanuttini). Keep captures away from nearby
  geometry.
- **Fade the cubemap by roughness.** Unreal mixes the cubemap with the light
  map's indirect diffuse, fully at roughness 0.3 and not at all below 0.1, to
  stop leaks in dark areas.
- **Planar reflections draw the scene a second time.** One demo added 23 ms, a
  scene with precomputed light 1.67 ms, so measure yours. Use them for each
  flat mirror and still water, with few objects in the mirror pass.

## Composition, colour and grade

- **Start with a value plan.** "ALWAYS START WITH GOOD VALUE PLAN, EVEN IF IT
  TAKES JUST 5 MINUTES": simple shapes and the "fewest values" first, texture
  only once colour and value are right (Naughty Dog).
- **Check the read by squinting, blurring and greyscale.** "The things that
  are standing out are the things players will likely notice first"
  (Shaver); Valve's engine had a mode where artists "just see value". Check
  again after every art and light pass.
- **A value check by numbers.** Downscale the frame to 64 px wide, blur it,
  convert to L* and split at 33 and 66. The focal surface sits in the top band
  as one connected region, and no non-emitting region larger than it sits
  there. The band edges are a choice; a lit opening may land in the top band.
- **Frame the goal.** Frame it, and "pinch" the space so the player stands
  where the frame works (Shaver). Put the weight near a third, avoid tangents,
  and build foreground, midground and background (Rockstar). Light is a
  strong cue, not a guarantee: players in a task look for meaning, such as
  doors and exits.
- **Build a readability order.** Team Fortress 2 reads in three steps (team
  colour, silhouette, detail), with value contrast between ground, buildings
  and sky, and simple forms behind characters (Valve).
- **Composition depends on how free the camera is.** For a free camera, "The
  player never plays your screenshot"; where the layout constrains the
  camera, "Your layout is a lighting tool." Set beauty cameras early and check
  that each has a foreground, a midground and a background.
- **Salience, reported.** In at least 80% of sampled player cameras the focal
  object can be the peak of a bottom-up saliency map; report it, because
  players in a task follow meaning, so it cannot prove where they look.
- **Design colour per lighting state.** Supply colour keys and a colour script
  with the concepts; "COLOR NEEDS TO BE DESIGNED LIKE EVERYTHING ELSE", and the
  same model with only the lighting changed "COMPLETELY ALTERED THE MOOD"
  (Naughty Dog).
- **Expose for the mid tones.** "Expose the scene such that the most
  interesting parts are in the mid tones", then tone map the rest (Frostbite).
- **Prefer a hue-preserving tone curve.** Per-channel filmic curves shift hue,
  bright blue towards cyan and orange towards yellow; Frostbite moved to a
  hue-preserving display mapping, and ACES also skews hue and desaturates
  bright colours. Lock the curve for the project.
- **Grade with a LUT, per area or lighting state.** Grade a screenshot plus
  an identity cube in a paint tool (32³ sRGB), or grade once in a 33³ LUT for
  HDR output, "grade once, output many" (Frostbite); interpolate grades
  between areas (Mirror's Edge).
- **One white point per lighting state.** Record it in kelvin or xy, and
  check it: a grey card lit only by the chosen neutral source reads a* and b*
  within ±3. A single chart cannot white-balance mixed light, so white-balance
  at run time for it, as Unity's HDRI paper advises; Sucker Punch gave its
  artists a white-balance control (Bradford adaptation).
- **Check on the target display.** SDR is specified from 0.1 to 100 nits, but
  televisions show it at about 200 to 400; look at the dark end and the
  highlights on the display the player uses.

## Reference capture and photoreal checks

- **Shoot your own reference with a chart and balls.** A colour chart, a grey
  ball and a chrome ball in frame record the colour, the intensity and the
  direction of the light (Epic); shoot RAW on an overcast day and calibrate
  the exposure to the chart (EA).
- **Measure real light with a meter.** Frostbite read sun and sky in lux with
  a light meter (113,600 lux at 1 pm, 39,800 at 6:30 pm in July).
- **Meter the game like a camera.** Build an in-game spot meter in EV, read
  it on in-game colour charts against EVs recorded at the real place, and show
  HDR photographs before tone mapping beside the render. The lit-to-shadow EV
  difference is "probably the most important ratio" (Activision); the same
  meter found light maps four times too bright.
- **Keep a material test level.** Tune materials in a level with several
  standard lighting environments and read EV on its grey patches, with the
  lit-to-shadow ratio checked before any material is tuned.
- **Lighting is the first cue.** People judge reflectance more reliably under
  real-world light than under simple lights; no source ranks a material cue
  above lighting.
- **Blind tests by the numbers.** Show single images for up to 5 seconds at
  game resolution: about 20 photographs of comparable real places mixed with
  about 20 game frames. A formal result needs at least 15 observers who did
  not work on the scene. With two choices, a one-sided p below 0.05 needs 15
  of 20 answers right, 26 of 40, or 59 of 100. Untrained observers lean
  towards answering "photo", which flatters a render, so report that bias
  with the result.

## Delivery in practice

For every target:

- **Budget each device class apart.** A desktop, a console, a phone and a
  browser on each of them have different memory, draw-call, triangle and
  download limits. Take each limit from the platform's and the engine's
  documentation, write it into the brief, and measure on the slowest device of
  each class.
- **Measure the frame time, not the refresh.** Report GPU pass time from
  timestamp queries, or the frame time with the frame-rate cap off, over five
  runs, with the median and the spread; capped frame intervals hide the real
  cost.
- **Ship only what is referenced.** Build the output from what the manifest or
  the map references, fail the build on an unreferenced, missing or wrong-hash
  file, and print a size report per file. Folders copied wholesale, such as an
  engine's always-included resources folder, ship everything in them.
- **Show a first frame early.** Load the lowest level of detail first and
  stream the rest, light maps included. A console's 20-second static-screen
  limit is a fail line, not a target.

For a browser target:

- **Know WebGPU's limits.** It has no three-channel 8-bit format (an rgb8 map
  lands as rgba8unorm at 4 bytes); rgb9e5ufloat is the cheapest uncompressed
  HDR format on every device; BC6H needs a feature desktops have and most
  phones lack; it has no ASTC HDR format; the default largest 2D texture is
  8,192 and the largest buffer 256 MiB.
- **glTF has no light-map extension.** Each web engine carries light maps its
  own way, so the bake and the loader agree on a format the project defines.
- **Choose geometry compression by decode time.** The meshopt decoder runs at
  about 1 GB/s; Draco decoded 25 to 39 times slower in its author's tests,
  although its files are usually smaller.
- **Use KTX2 for the early frame.** It stores mips smallest first "to display a
  low resolution image quickly".
- **Keep the main thread free.** Work in chunks of 50 ms or less, answer input
  within 100 ms, and make a first load interactive in 5 s or less on a
  mid-range phone (RAIL).
- **Starting budgets for one browser scene** [synthesis]: GPU-resident bytes 512
  MiB on a desktop and 256 MiB on a mid-range phone; 1,000 draw calls a frame on
  a desktop and 200 on a phone (PlayCanvas gives 100 to 200 as "a rough target
  for low end mobile devices"); 3M triangles on a desktop and 750k on a phone;
  20 MB before the first frame on a desktop and 10 MB on a phone.
- **Measure each stage.** Mark each file's fetch, decode, transcode, upload
  and first frame with performance.mark and performance.measure; observe
  long-animation-frame entries for every frame over 50 ms; time GPU passes
  with timestamp queries (rounded to 100 µs); and test phone memory on a real
  phone, because performance.memory exists only in Chrome and Edge.
- **Prune and deduplicate glTF data** (glTF Transform's prune and dedup). A
  bundler's public folder ships everything in it, so check it like any other
  output.

## Cheap tests before you trust the plan

Each test takes from one hour to half a day and spends no credits. Run them
before the gates block anything.

- **The engine and the path tracer agree in physical units.** Put one point
  light of known output over a white, matte plane. Draw it in the engine with
  the tone curve off and a fixed exposure, and in a path tracer, at five
  distances inside the light's range. One constant fits all five within the
  gates table's tolerance, and the falloff exponent is 2 ± 0.1. A light with a
  range cut-off or a windowed falloff fails, and the engine's light units or
  range need a change before any physical rule can hold.
- **The concept's light is a target real light can reach.** Collect 20 to 30
  photographs of comparable places in the same lighting state, licensed or the
  owner's own, for measurement only. Set the region bands on half of them.
  Measure the other half, every concept view, the known flat renders, and a
  path-traced render of the planned fixtures in physical units, all with the
  openings (doorways, windows, lit niches) and the sky masked, because the
  brightest 5% of a frame follows them. The bands hold at least 80% of the
  held-out photographs and every concept view, and fail the flat renders. If the
  concepts sit outside the photographs' range, take the bands from the
  photographs and record the departure; if the path-traced planned fixtures
  cannot reach the bands, the bands are wrong for this space.
- **A painted vignette is not light.** A concept's fall towards its edges can
  be a painted vignette. Fit the concept's upper and lower luminance against
  the distance from the frame's centre and compare the fit with the engine's
  own vignette curve before treating the fall as light.
- **The concept views can be framed from inside the space.** Solve each
  concept's camera in the planned space from its measured lens and the scene's
  lines, and check that each standing point lies inside the space and the camera
  limits with the lens within 5 degrees. A view that cannot be framed gets a new
  framing from the author before any light gate can block on it.
- **How much of the gap is light.** Bake a grey preview map with every
  surface at sRGB 128 and the current fixtures, and draw the judged views in
  the engine and in a path tracer. Engine grey against path-traced grey says
  whether the engine's light path or the fixture plan makes the scene flat.
  Ratios within one surface, such as a floor's fall from beside the focal
  object to the front edge, depend little on albedo: if the grey frames are
  as flat as the textured ones, the light makes the flatness, not the
  materials. The concept's bands do not apply to a grey frame.
- **A scanned albedo under the chosen tone curve.** Put the swatch on the
  calibration board under the test light and compare its rendered lightness
  with the path-traced frame. A gap of more than half a stop means the colour
  path (the encoding, the tone curve or the exposure) is off, not the scan.
- **The author's time.** Each signed step takes minutes when shown as numbers
  and pictures, and costs hours of rework when skipped.
