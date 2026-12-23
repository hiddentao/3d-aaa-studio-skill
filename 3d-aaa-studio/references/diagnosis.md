# Read a picture, find the fault, prove the fix

[techniques](techniques.md) says what a scene needs. This reference is for
the moment after: the technique is on, the picture is drawn, and something
still looks wrong. It holds the faults that come back in scene after scene,
what causes each one, and the working habits that keep a fix from moving the
fault somewhere else.

Open it when a frame looks wrong and you cannot say why, before you accept a
picture, and before you call a rendering fix done.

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
- [When a black or old picture is not a
  fault](#when-a-black-or-old-picture-is-not-a-fault)
- [Speed and quality](#speed-and-quality)
- [Work with builders and reviewers](#work-with-builders-and-reviewers)

## Judge the picture before you name the fault

1. **Put before and after side by side, from the same camera and moment.** A
   new picture alone always looks better, because it is the one you worked on.
2. **Enlarge the places where things meet:** edges, feet, corners, the
   waterline, the horizon. Faults there vanish when the picture is scaled down
   to fit a report.
3. **Walk round the item.** Look from the front, both sides, behind, above and
   at a low angle. An item approved from one side fails from the next one.
4. **Look at every lighting state and at a moving clip.** Dusk and night fail
   most often. Two frames a short time apart show crawling, sliding and jumps
   that no single frame shows.
5. **Measure what you claim.** Say how many pixels differ, by how much and
   where. "Looks the same" has hidden faults that a difference picture shows
   in a second.
6. **Ask if physics explains it before you call it a fault.** A window that
   looks too dark may face a wall two metres away, and a pale patch on water
   may be a cloud's reflection. Calculate the expected brightness, or switch
   one source off and compare. A "fix" for a correct picture creates a real
   fault.
7. **Name the thing you see, not the cause you guess.** Write "a dark line
   along the post, three pixels wide, at noon only". A guessed cause in the
   report sends the next person to the wrong place.

## Faults of light and air

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Outdoor shade is nearly black | Only the sky lights it, and the sunlit ground gives nothing back | Add bounce from the sun (L2, L4). Raising the fill makes the shade flat instead |
| The scene is bright, yet every form is flat | The sun stands behind the camera, or the fill is as strong as the sun | Turn the sun to the side of the main view, cut the fill, then set the exposure |
| Things glow in a dark lane: wet stone, varnish, haze | Reflections and fog take the open sky's light in a place that sees no sky | Dim both by how much sky the place sees (R5, A5) |
| Light shines through a wall into a room | Light probes stand farther apart than the wall is thick | Closer probes, a thicker wall in the bake, or separate volumes inside and outside |
| An object added after the bake sits in light that ignores it | The bake does not know it | Bake again, or keep movable things small and give them contact shadows |
| Cloud shade on the ground has straight edges or squares | The shade map is too coarse and is read without smoothing | A finer map and a soft filter; check it at a low sun, where each cell is stretched |
| Shade under a cloud is lighter than the sunlit place | A light term was removed in the wrong order, or you see a reflection | Draw it with the shade off, then compare the two |
| Shade falls on land and not on the sea, the plants or the haze | Each shader reads the sun for itself | One shared sun shade that every lit thing reads |
| Sky and ground belong to different weather | They were tuned apart | One control for sun, sky, haze and exposure (A1, A10) |
| A leaf or a curtain glows after sunset | Light through thin things does not fade with the sun | Tie the amount to the sun's strength |

## Faults of surfaces and buildings

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Buildings look flat-shaded, like painted boxes | A colour map and one roughness number; no depth at openings | Full map sets (M1); windows and doors set back in the wall; sills, cornices, plinths and a roof edge that stands out |
| A pale roof or wall turns pure white and reads as snow | The base colour is above its band for full sun | Bring the colour into its band; do not lower the exposure for one surface |
| Broken plaster looks burned | A soft dark rim round the hole | A thin, lit plaster edge with real thickness, and full stone behind it |
| A facade looks new although the place is old | The marks follow no cause | Streaks below sills and ledges, damp and splash at the base, lime where water runs, wear where hands reach |
| A stain hides the relief under it | A decal with its own colour covers the surface | Change the wall's material there: darker and smoother, with the same relief |
| Boards of a door end in the air, or gaps show daylight | A generated or cut model has loose parts | Look at each near model alone from all sides before it enters the scene |
| A shutter, sign or shelf looks see-through | It is a single sheet with no thickness | Give it a thickness and a lit edge |
| Two repeats of a texture meet in a hard seam on a cliff or a boulder | Copies turn, and their maps turn with them | Lay the maps along the world's axes and join them by height (G3) |

## Faults of ground and plants

| What you see | Usual cause | What to do |
| --- | --- | --- |
| A hard line where a rock, wall or road meets the soil | Two materials meet with nothing between them | Join them to the ground (G2) and add grit, grass and small stones along the foot |
| Moss or turf at an edge looks like thin discs | Flat plates laid over the rim | Thick sods that curve over the edge, with roots, soil and hanging blades |
| Climbing plants look like flat stickers on the wall | All leaves lie in one plane, close to the wall | Leaves at several distances and angles from the wall, stems that can be seen, shoots that hang free, and a shadow on the wall behind |
| Plants look like plastic stars | One model in one size and one pale colour, alone on bare soil | Two or three sizes, darker and more varied greens, damaged tips, and groups rather than single plants |
| Fallen leaves become streaks on a slope | The pattern is laid from above and stretches on steep ground | Lay it along the slope, or place real leaf cards |
| A distant crown goes thin | Fine needles and leaves average away in the small texture levels | Keep their cover in each level (P5), and check pines apart from broad leaves |
| Soft leaf edges let the bright background through | Blending on dense, back-lit foliage | Cut the edges in place of blending them |
| A blended card in haze has the wrong tint | It takes the haze of what stands behind it | Let it write depth, or fog it at its own distance |
| Thin stripes in the ground where terrain blocks meet | Blocks of different detail do not share an edge | Close the gap below the surface, and look at a cut or a cliff, where the filler shows |

## Faults of water

| What you see | Usual cause | What to do |
| --- | --- | --- |
| Shallow water looks like a swimming pool | The tint is made for deep water | Tie the colour to depth and make shallow water nearly clear |
| Water in a basin or stream looks inserted | No waterline on the things it touches | A dark, damp, slightly green band, and lime or silt above it |
| A jet or fall enters the water with no mark | The surface does not know about it | Rings and a little broken foam at each foot |
| White foam traces every shore | Foam at full opacity from depth alone | Lower the opacity, break it up, and give still water almost none |
| A patch of an object's colour floats on the water behind it | A rough reflection is blurred by reading pixels that cannot be mirrored there | Test if the thing could be reflected at that place, and use the sky for the part that fails. Check things of several heights |
| Light on the bed ignores shadows | The pattern is drawn on the water's surface | Draw it on the bed, so that real shadows cut it |
| A fall looks like a curtain | One unbroken sheet | Gaps between strands, a curved lip, clear water at the top and mist at the foot |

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
| A valley looks like a model | Strong blur in a wide view | Open the lens for near subjects only |
| Blur stays round a thing that has stopped, or crosses a camera cut | Old movement is still stored | Clear the stored movement at a cut and at a jump |

## Fix the cause, not the picture

1. **Write the test that fails first.** Run it on the old version and see it
   fail there. A test that passes on the old version proves nothing about the
   fix.
2. **Vary the test object.** Use several sizes, heights, angles, distances
   and picture sizes. A fix tuned on one ball can leave the fault in place for
   every lower ball, and the test ball hides it.
3. **Be suspicious of a new constant.** When a fix needs a number tuned by
   eye, the rule behind it is often wrong. Look for a rule that holds for each
   case.
4. **Ask where the fault went.** A fix that halves the bright line may
   strengthen the dark line on the other side. Report both numbers, look at
   both in a normal scene, and say why the trade is right.
5. **Prove that off means off.** With the new option off, the picture must be
   the same, byte for byte. Otherwise every other scene changes too.
6. **Check a borrowed fix as hard as your own.** A repair proposed by a
   reviewer was measured on the reviewer's one case.
7. **After three failed tries, stop guessing.** Draw the inputs as pictures:
   depth, normals, the shade term, the probe light. The wrong one is usually
   visible at once.
8. **Look for the same fault elsewhere.** The code or model that caused it has
   relatives. Search for them in the same change.

## When a black or old picture is not a fault

- **Black frames on a busy computer.** The first draw waits for shaders, and
  a capture that does not wait stores black. Wait for the engine's ready
  signal, then for a drawn frame.
- **A time-out is not a picture difference.** Run that one test again alone
  before you open an investigation. If it times out alone too, find the cause.
- **Old-looking surfaces on another computer.** New models and textures are
  missing there, and the scene quietly fell back to older ones. Publish the
  assets, pin their versions, and make the scene stop with an error when one
  is missing.
- **Small differences between graphics paths.** Two graphics interfaces do not
  round alike. Fix the allowed difference before you compare, and keep it
  below what an eye can see.

## Speed and quality

- **Treat the frame rate as a target, not as a reason to delete a technique.**
  Keep the look and lower its cost: size, distance, count and update rate.
- **Measure on a quiet computer.** Timings taken while other work runs are
  noise. Collect the changes, stop everything else, and time them once.
- **Count what a technique adds before the first frame.** Each new combination
  of material options may build another shader, and each build delays the
  start. Count them for the whole scene, not for one material.
- **Count what is drawn, not what is seen.** Hidden near versions of far
  objects often stay in the draw list. Compare the triangle count with the
  objects switched off.
- **Free what you remove.** Add and remove a piece a thousand times. A leaked
  texture or mesh shows only then.
- **Give small devices the same scene.** Lower the cost of each technique by
  preset. Do not write a second, poorer look for them.

## Work with builders and reviewers

- **The builder does not approve the picture.** Someone who did not build it
  draws new views, with other sizes, angles and hours than the builder used.
- **Give a reviewer the claim and the picture, not your opinion.** A reviewer
  who is told that it is fine agrees.
- **Correct yourself in the record.** When a fault you reported turns out to
  be correct physics, say so to everybody who acted on it.
- **Send one list for each view, in order of what the eye meets first.** Name
  the place in the picture, what is wrong and what it should look like.
- **Finish one area completely before you spread.** One square or one room at
  final quality sets the standard, finds the missing engine features and shows
  the real cost. Then carry it to the rest.
- **Join engine changes before you store reference pictures.** Pictures drawn
  after each change are drawn again after the next one.
- **Check a sign, flag, statue or symbol before it enters the scene.** Know
  what it means and if its place and use are respectful, or use a plain
  invented design.
