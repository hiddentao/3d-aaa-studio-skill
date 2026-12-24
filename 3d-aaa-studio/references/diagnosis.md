# Read a picture, find the fault, prove the fix

[techniques](techniques.md) says what a scene needs. This reference is for
the moment after: the technique is on, the picture is drawn, and something
still looks wrong. It holds the faults that come back in scene after scene,
what causes each one, and the working habits that keep a fix from moving the
fault somewhere else.

Open it when a frame looks wrong and you cannot say why, before you accept a
picture, and before you call a rendering fix done.

**Start with the order of causes.** When the frame has a reference picture,
work through [finding the cause of a
mismatch](pipeline.md#finding-the-cause-of-a-mismatch) first and fix the
earliest cause that fails. For a flat frame use [what a flat render
means](pipeline.md#what-a-flat-render-means), and for a black surface use [no
black
surface](pipeline.md#no-black-surface-check-the-object-the-material-and-the-drawn-frame).
The tables below add faults that those sections do not hold.

A fix may add an item, a mark or wear only when the master picture or the
brief holds it, or the author agrees. A change to the sun, a lamp or a signed
place also goes to the author.

Sections:

- [Judge the picture before you name the
  fault](#judge-the-picture-before-you-name-the-fault)
- [Faults of light and air](#faults-of-light-and-air)
- [Faults of surfaces and buildings](#faults-of-surfaces-and-buildings)
- [Faults of ground and plants](#faults-of-ground-and-plants)
- [Faults of water](#faults-of-water)
- [Faults of cloth and furniture](#faults-of-cloth-and-furniture)
- [Faults of the lens and the final
  image](#faults-of-the-lens-and-the-final-image)
- [Fix the cause, not the picture](#fix-the-cause-not-the-picture)
- [When the capture is wrong, not the
  scene](#when-the-capture-is-wrong-not-the-scene)
- [Speed and quality](#speed-and-quality)
- [Work with builders and reviewers](#work-with-builders-and-reviewers)

## Judge the picture before you name the fault

1. **Put before and after side by side, from the same camera and moment.** A
   new picture alone often looks better, because it is the one you worked on.
2. **Enlarge the places where things meet:** edges, feet, corners, the
   waterline, the horizon. Faults there vanish when the picture is scaled down
   to fit a report.
3. **Walk round the item.** Look from the front, both sides, behind, above and
   at a low angle. An item approved from one side can fail from the next one.
   Whoever judges draws new views, with other sizes, angles and hours than the
   builder used.
4. **Look at every lighting state and at a moving clip.** Dusk and night are the
   easiest to forget. Two frames a short time apart show crawling, sliding and
   jumps that no single frame shows.
5. **Measure what you claim.** Say how many pixels differ, by how much and
   where. "Looks the same" has hidden faults that a difference picture shows
   in a second.
6. **Ask if physics explains it before you call it a fault.** A window that
   looks too dark may face a wall two metres away, and a pale patch on water
   may be a cloud's reflection. Calculate the expected brightness, or switch
   one source off and compare. A "fix" for a correct picture creates a real
   fault.
7. **Name the thing you see, not the cause you guess.** Write "a dark line along
   the post, three pixels wide, at noon only". A guessed cause in the report
   sends the next person to the wrong place. Add a cause only once a test shows
   it.

## Faults of light and air

An id such as W2 points to a row of [techniques](techniques.md), whose "It
fails when" cell and preparation hold the fix.

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Outdoor shade is nearly black | Only the sky lights it, and the sunlit ground gives nothing back | Add bounce from the sun (L2, L4). Raising the fill makes the shade flat instead |
| The scene is bright, yet every form is flat | The sun stands behind the camera, or the fill is as strong as the sun | Turn the sun to the side of the main view, cut the fill, then set the exposure |
| Things glow in a dark lane: wet stone, varnish, haze | Reflections and fog take the open sky's light in a place that sees no sky | Dim both by how much sky the place sees (R5, A5) |
| Light shines through a wall into a room | Light probes stand farther apart than the wall is thick | Closer probes, probes that store what they can see, a thicker wall in the bake, or separate volumes inside and outside |
| An object added after the bake sits in light that ignores it | The bake does not know it | A fixed object: thaw, add it and bake again. A movable one: light it from the probes and give it a live shadow |
| Cloud shade on the ground has straight edges or squares | The shade map is too coarse and is read without smoothing | A finer map and a soft filter; check it at a low sun, where each cell is stretched |
| A cloud's shade makes the ground brighter | The shade is applied to the wrong part of the light, or a reflection covers the ground | Draw the sun, the sky light and the reflection alone; only the sun may change |
| Shade falls on land and not on the sea, the plants or the haze | Each shader reads the sun for itself | See A8 |
| Sky and ground belong to different weather | They were tuned apart | See A1 and A10 |
| A leaf or a curtain glows after sunset with no lamp behind it | The light that passes through is a constant, or ignores shadows | Compute it from each light and its shadow. Leave the material's own amount alone |
| Fine dark stripes on lit surfaces | The shadow map shades its own caster | Raise the bias in small steps, or give the shadow map finer texels |
| A gap of light between a thing and its shadow | The bias is too large | Lower the bias, and add contact shadows (S3) |

## Faults of surfaces and buildings

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Buildings look flat-shaded, like painted boxes | A colour map and one roughness number; no depth at openings | Full map sets (M1); windows and doors set back in the wall; sills, cornices, plinths and a roof edge that stands out |
| A pale roof or wall turns pure white and reads as snow | The base colour is above its band for full sun | Bring the colour into its band; do not lower the exposure for one surface |
| Broken plaster looks burned | A soft dark rim round the hole | A thin, lit plaster edge with real thickness, and full stone behind it |
| A facade looks new although the place is old | The marks follow no cause | Streaks below sills and ledges, damp and splash at the base, lime where water runs, wear where hands reach |
| A stain hides the relief under it | A decal with its own colour covers the surface | See M7 |
| Boards of a door end in the air, or gaps show daylight | A generated or cut model has loose parts | Look at each near model alone from all sides before it enters the scene |
| A shutter, sign or shelf looks see-through | It is a single sheet with no thickness | Give it a thickness and a lit edge |
| Neighbouring rocks meet in a hard seam although their texture is the same | Each copy is turned, and its maps turn with it | For rocks that never move, lay the maps along the world's axes and join them by height (G3) |
| Relief looks inside out: joints stand up, bumps are dents | The normal map's green channel points the other way | Flip the green channel, and check with one light from above |
| Colours look washed out or too dark, or relief is wrong everywhere | A colour map is read as data, or a data map as colour | Colour maps as sRGB; normal, roughness, occlusion and height maps as linear |
| Two surfaces flicker against each other as the camera moves | They share one plane | See [coincident surfaces](pipeline.md#no-coincident-surfaces-or-z-fighting) |

## Faults of ground and plants

| What you see | Usual cause | What to do |
| --- | --- | --- |
| A hard line where a rock, wall or road meets the soil | Two materials meet with nothing between them | Join them to the ground (G2) and add grit, grass and small stones along the foot |
| Moss or turf at an edge looks like thin discs | Flat plates laid over the rim | Thick sods that curve over the edge, with roots, soil and hanging blades |
| Climbing plants look like flat stickers on the wall | All leaves lie in one plane, close to the wall | Leaves at several distances and angles from the wall, stems that can be seen, shoots that hang free, and a shadow on the wall behind |
| Small plants look like plastic | One model in one size and one colour, alone on bare soil | Two or three sizes, varied greens, damaged tips, and groups rather than single plants |
| Fallen leaves become streaks on a slope | The pattern is laid from above and stretches on steep ground | Lay it along the slope, or place real leaf cards |
| A distant crown goes thin | Fine needles and leaves average away in the small texture levels | Keep their cover in each level (P5), and check pines apart from broad leaves |
| Soft leaf edges let the bright background through | Blending on dense, back-lit foliage | Cut the edges in place of blending them, with multisampled coverage (F6) |
| A blended card in haze has the wrong tint | It takes the haze of what stands behind it | Fog it in its own shader at its own distance. A cut-out card may write depth; a blended one may not |
| Thin gaps or stripes where terrain blocks meet | Blocks of different detail do not share an edge | Match the edge vertices, or hang a strip of ground (a skirt) below each edge. Check the strip where a cliff could show it |

## Faults of water

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Shallow water looks like a swimming pool | The tint is made for deep water | Tie the colour to depth and make shallow water nearly clear |
| Water in a basin or stream looks inserted | No waterline on the things it touches | A dark, damp, slightly green band, and lime or silt above it |
| A jet or fall enters the water with no mark | The surface does not know about it | Rings and a little broken foam at each foot |
| White foam traces every shore | Foam at full opacity from depth alone | See W2 |
| An object's colour smears across the water beside it | A blurred screen-space reflection mixes in neighbouring pixels that the water cannot mirror | Reject those pixels, and fill the gap in the order of R4: local capture, then sky. Test objects of several heights |
| Light on the bed ignores shadows | The pattern is drawn on the water's surface | See W5 |
| A fall looks like a curtain | One unbroken sheet | See W8 |

## Faults of cloth and furniture

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Tables, chairs and pots float | Thin legs lose their shadow, or the thing stands a little too high | Contact shadows, a shadow map that resolves the legs, and a check of the lowest point against the ground |
| A bench faces the wall, or a table blocks the door | Placed by position with no thought of use | State who sits there and what they look at, then turn it |
| A flag on a moving pole lags or shakes | The simulation runs in fixed steps, and the pole moves in each frame | Move the pinned points in every frame and blend the cloth between its steps |
| Cloth stays torn or stretched after a jump | The solver took the jump for a real, very fast movement | Set the piece back to its rest shape when it moves farther than wind could carry it |
| Folds and pegs are huge on a small cloth | Detail in fixed sizes | Scale the detail with the piece |

## Faults of the lens and the final image

| What you see | Usual cause | What to do |
| --- | --- | --- |
| A bright or dark line round near, blurred things | The blur mixes near and far pixels at the edge | Handle near and far apart. Test on an even background and on a slanted edge |
| The same blur draws a dark line over even ground | The switch between sharp and blurred has a step in it | Look at a plain grey floor that crosses the switch; a garden hides it |
| A valley looks like a model | Strong blur in a wide view | See V4 |
| Blur stays round a thing that has stopped, or crosses a camera cut | Old movement is still stored | Clear the stored movement at a cut and at a jump |
| A bright halo where a roof meets the sky | Local exposure is too strong, or its blur crosses the edge | Lower its strength, or use a blur that keeps edges (F2) |
| Highlights on far or bumpy things sparkle in motion | Detail smaller than a pixel | Bake bumps into roughness (F7); edge smoothing does not cure it |

## Fix the cause, not the picture

1. **Fix the check before the fix.** For a scene, it is a named view, a place
   in it and a measured limit; for a script or shader, an automatic test. The
   old version must fail it, or it proves nothing about the fix.
2. **Vary the test object.** Use several sizes, heights, angles, distances
   and picture sizes. A fix tuned on one ball can leave the fault in place for
   every lower ball, and the test ball hides it.
3. **Be suspicious of a new constant.** When a fix needs a number tuned by
   eye, the rule behind it is often wrong. Look for a rule that holds for each
   case.
4. **Ask where the fault went.** A fix that halves the bright line may
   strengthen the dark line on the other side. Report both numbers, look at
   both in a normal scene, and say why the trade is right.
5. **Prove that off means off.** With a new setting off, every pixel must match
   the old version on the same device, with the clock and the random seed
   fixed. Compare two runs of the old version first, to know its own noise.
6. **Check a borrowed fix as hard as your own.** A repair that a reviewer
   proposes may have been measured on one case only.
7. **After three failed tries, stop guessing.** Draw the inputs as pictures:
   depth, normals, the shade term, the probe light. The wrong one is usually
   visible at once.
8. **Look for the same fault elsewhere.** The code or model that caused it has
   relatives. Search for them in the same change.

## When the capture is wrong, not the scene

- **Black frames on a busy computer.** The first draw waits for shaders, and
  a capture that does not wait stores black. Wait for the engine's ready
  signal, then for a drawn frame.
- **A time-out is not a picture difference.** Run that one test again alone
  before you open an investigation. If it times out alone too, find the cause.
- **Stale or missing assets.** The computer that draws holds other files than
  the one that built them. [Refresh the served
  assets](pipeline.md#refresh-the-served-assets-before-a-capture), pin their
  versions, and make a missing file stop the scene with an error.
- **A software renderer.** Confirm the graphics device first, as
  [parity](pipeline.md#stage-5-parity) says.
- **Small differences between graphics paths.** Two graphics interfaces do not
  round alike. Fix the allowed difference before you compare, and keep it
  below what an eye can see.

## Speed and quality

[Switch off only at run time](techniques.md#switch-off-only-at-run-time) says
how to reach the frame rate and keep the look. To know the cost:

- **Measure on a quiet computer.** Timings taken while other work runs are
  noise. Collect the changes, stop everything else, and time them once.
- **Count what a technique adds before the first frame.** Each new combination
  of material options may build another shader, and each build delays the
  start. Count them for the whole scene, not for one material.
- **Count what is drawn, not what is seen.** Hidden near versions of far
  objects often stay in the draw list. Compare the triangle count with the
  objects switched off.
- **Free what you remove.** Add and remove a piece a thousand times. A small
  leak shows only then.

## Work with builders and reviewers

[Adversarial
review](pipeline.md#adversarial-review-across-rounds-and-sub-agents) sets who
reviews and how. These habits make it work:

- **Give a reviewer the requirement and the picture, not your verdict.** A
  reviewer who is told that it is fine tends to agree.
- **Correct yourself in the record.** When a fault you reported turns out to
  be correct physics, say so to everybody who acted on it.
- **Send one list for each view, in order of what the eye meets first.** Name
  the place in the picture, what is wrong and what it should look like.
- **Take one area to the standard first.** In stage 3, once the placement and
  light sheets are signed, finish one group of neighbours under a preview
  bake. It sets the standard and shows the real cost. Then carry it to the
  rest.

