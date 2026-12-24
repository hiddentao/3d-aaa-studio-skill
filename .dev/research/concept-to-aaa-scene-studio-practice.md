# From concept art to a photoreal scene: what studios do

This file holds the studio practice, the published numbers and the sources
behind the skill's scene rules. It is for maintainers. An agent that uses the
skill does not need it: the rules are in the skill's own references.

All sources were read on 2026-12-01, which is the date to check a service
limit, a default value or an engine version against. Engines and studios appear
here as the source of a method or a number. For the engine in use, its own
documentation decides.

- Section 1: what studios do, stage by stage, with a source for every claim,
  and 30 common claims checked against those sources.
- Section 2: assumptions to test before the work depends on them.
- Section 3: the picture measures and their definitions.
- Appendix A: the sources.


## 1. What the industry does, by pipeline stage

Each practice carries a tag for its evidence: [primary] is the studio, engine maker, standards body or paper itself; [practitioner] is a named artist's breakdown, a trade write-up, a forum or a practitioner book; [secondary] is a third party's transcript, news report or collection of values from other sources; [vendor] is a seller that describes its own product, so its evidence is weak; [synthesis] is this file's own reasoning or arithmetic, with its risk stated; [measured] is a test run for this file. A number such as [S1] points to the source list in Appendix A. Each subsection gives the practices, the published numbers, the items that have no published number with a proposed target, and one consequence for any scene. Section 1.10 checks common claims against these sources.

### 1.1 Order of work, art direction and review gates

**What studios do**

- Every studio source follows the same order: a design blockout (blockmesh, greybox or whitebox) first; concept art painted on top of it or beside it; lighting started on the blockout; two or more art passes; a lighting pass; then polish. Each step ends with an approval by named people, not with a number. [synthesis] [S2][S3][S4]
- Naughty Dog (Uncharted 4): a designer delivers a "gray box" or "block mesh"; the art director and concept artists then give concept images "including color keys"; paintovers are made only where an establishing shot or a story beat needs precise direction. The lead environment artist keeps a first reference set of "10 or 15 images" that match the concept, then gathers more reference for each material. [primary] [S5]
- Naughty Dog cinematic spaces: brief, concept or storyboards, a rough block mesh, a previs camera, an "advanced block mesh" built for the approved cameras, a lighting pass from colour scripts, about "a month or two" of asset integration, then "weekly reviews to polish and optimizing until it's done". The creative director approves each step. The studio names three kinds of concept: mood art before any blockout, "production concept" painted over the gameplay block mesh, and lighting keys. [primary] [S2]
- Guerrilla (one Horizon Forbidden West quest): paper prototype and beat sheet, a "skeleton" block mesh, a "first playable" (all gameplay representative, external playtests start), then "Typically we have two art passes and then a lighting pass", then polish. The quest took four years; the game had 16 scheduled playtests. [primary] [S3][S6]
- CD Projekt Red, with an outsourcing studio: story, art and level-design briefs; a first environment pass on the greybox; draft lighting as "the ideal moment" for architectural changes; final environment and dressing; final lighting [practitioner] [S4]. CDPR reopens a task marked complete if it can be improved [primary] [S7]. Rockstar North builds a "previs" model of each space and walks it to set the composition; lighting then changes the result, but on "a good base" [secondary, a third-party transcript of a primary talk] [S8].
- Paintovers of in-engine screenshots are frequent: "We can do a couple hundred of these throughout production" (Ubisoft, where 2 to 3 assistants do "a daily follow up") [primary] [S9]; "I would paint dozens of these a week" (Eidos Montréal) [primary via secondary] [S10]. The Chinese Room renders the level-design blockout in Unreal from several cameras with provisional light and fog, then paints over the renders [primary] [S11]. Hytale needed about five in-game iterations against two drawn ones for one location [primary] [S12].
- Concept colour is not albedo. Naughty Dog's texture artists "can't just color pic from the image for local values because those surface values are altered by the light"; the studio built an albedo reference chart from photos taken with polarising filters in neutral light. [primary] [S5]
- A visual target is a frame that the team agrees to aim at. EA's Ian Milham paints over game-camera frames until "everybody agrees" and asks "If it looks like this when we're done, are we good?" [primary] [S1]. Ubisoft builds "benchmarks, in 3D or in Photoshop" [primary] [S9]. "Beauty corner" appears only in portfolios and a glossary [practitioner] [S13]; Meta's guide defines a visual target as a small near-final scene that later assets must match [practitioner] [S14].
- Sign-off is by named people. At Naughty Dog the creative director approves the camera pass, and the art director and leads review "almost every week or twice a week" [primary] [S2]. Guerrilla has a "creative board" of the game, art and narrative directors [primary] [S15][S3]. Bungie's art director held daily art reviews against a style guide [practitioner] [S16].
- Art lock is a late milestone after which a department makes no new content. A Maxis producer's tweet, relayed by a fan site, defines it: "Art Lock. This means all internal models/animations/VFX are checked in and open for testing." [primary, a producer's tweet through a fan site] [S17]. Locks come in stages, then content lock before certification [practitioner] [S18]. A Game Developer postmortem names late art lock as its first failure: art arrived "scant weeks before" certification [primary] [S19].
- Checks that need no taste run as tools. Unreal's Data Validation checks naming, "space and performance budgets" and dependencies on save and in CI [primary] [S20]. Unity's Material Validator flags albedo out of range [primary] [S21]. A THQ Nordic title passes every mesh through a Houdini check of polygon density, texel density and normals before import [practitioner] [S22].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Paintovers per production (Assassin's Creed Origins) | "a couple hundred" | [S9] | primary |
| Paintovers per week (Deus Ex: Human Revolution) | "dozens" | [S10] | primary via secondary |
| In-game against drawn iterations for one location (Hytale) | about 5 against 2 | [S12] | primary |
| Passes per quest (Horizon Forbidden West) | 2 art passes, then 1 lighting pass | [S3] | primary |
| Scheduled playtests (Horizon Forbidden West) | 16 | [S6] | primary |
| Review cadence, Naughty Dog cinematic environments | "almost every week or twice a week" | [S2] | primary |
| Asset integration window, Naughty Dog cinematic | "a month or two" | [S2] | primary |
| First reference set, one Naughty Dog lead artist | 10 or 15 images, then more per material | [S5] | primary |
| Art director's assistants for daily follow-up (Ubisoft) | 2 to 3 | [S9] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Exit criterion for a visual target, vertical slice or beauty corner | One signed target frame per lighting state, taken from gameplay cameras; a weekly side-by-side review against it; the approver's name recorded. The gate is Milham's question | None found |
| Standard attendees of an art review | No source goes beyond "art director plus discipline leads"; no target proposed | None stated |
| Formal material sign-off board | No primary source found; no target proposed | None stated |

**What follows for any scene:** paint the concept over renders of a true-size blockout from the judged cameras. A picture that breaks the space's geometry is mood art only, and nobody picks albedo from it [synthesis].

### 1.2 Blockout, metrics and room layout

**What studios do**

- Fix game-wide metrics before any kit: one door-frame size, and a narrowest walkable space of at least two character widths. Kit footprints are multiples of each other ("a 512x512x512 room will always tile nicely with a 256x256x256 hallway"), and designers snap at half the footprint. [primary] [S23]
- Build a kit in phases: proof 1 to 3 weeks with no textures, greybox 1 to 4 weeks, build-out a few months. Finish one piece visually before making variants. [primary] [S23]
- Light the blockout early. Naughty Dog lighting artists join "towards the mid-point of pre-production" and rough in sun, sky, fog and bounce on the block mesh [primary] [S24]. The Last of Us went from a grey blockout with lighting at 50% grey, to a value pass (walls and floors in separate greys), to a hue pass with flat colours sampled from the concept, then post effects [practitioner] [S25]. Robert Yang's GDC 2018 workshop orders graybox, global lights, then lights for the critical path. Yang turns light baking off while grayboxing "so that I don't get distracted"; that is one level designer's habit, not studio practice [practitioner] [S26].
- Check scale with a body in the scene. Artists move a humanoid model or mannequin through the blockout [practitioner] [S27][S28]. The Level Design Book lists a US door of 36 x 80 in, a minimum hall of twice the player's width and stairs of 30 to 35°, and warns "Don't follow real world scale" for spaces the player passes through quickly [practitioner] [S29].
- Remedy built Max Payne's third-person rooms at about twice real size, 150 to 200% (a 4 x 5 x 2.5 m bedroom became 8 x 10 x 4 m), but kept furniture close to real size, or characters look like children. The talk's example makes furniture "10-20 percent larger"; that is an acceptable amount, not a cap, and the effect "should be kept to a bare minimum". [primary] [S30]
- The same talk repeats an architecture-school rule of thumb about where people notice small things, because the gaze is usually downward: "one centimeter on the floor is ten on the wall is a meter in the ceiling". It is not a measured ratio and not Remedy's own finding. [practitioner, quoted in a primary talk] [S30]
- Test metrics at blockout, because a change after the art pass is costly. Build a developer-only test map of the game's modules and objects and playtest it ("Do doors feel too narrow or too short?"). [practitioner] [S29]
- Match a camera to the concept only to start the blockout. Artists use fSpy, overlay the concept on the engine view, and keep adjusting the camera as the blockout grows [practitioner] [S31][S28][S32]. Painted perspective is often wrong on purpose: a painter bent a wall for composition, and the 3D artist chose to "cheat in 3D too" [practitioner] [S33]. No source solves each prop's position from its pixel in the concept [synthesis].
- Lay a room out from its focal object. Citing Ching, The Level Design Book notes that "focal points create new centers within the spatial organization" [practitioner] [S34]. Size a working space from the published clearance for its activity: the object plus the room that people need to use it.
- Architecture publishes clearances as widths: an accessible route is at least 915 mm (36 in) and a turning circle 1,525 mm (60 in) [primary] [S35]. Circulation takes about 20% to 45% of a building's usable area; that is a building figure, not a room figure [unverified: the figures come from search excerpts, and the PDFs were not opened] [S36].
- Classical room ratios (Palladio: a circle and 1:1, √2:1, 4:3, 3:2, 5:3, 2:1) are context only. Do not tune a plain working building to them. [primary, through a scholarly source] [S37]

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Skyrim kit footprints | 512³ room tiles with a 256³ hallway; snap at half the footprint | [S23] | primary |
| Skyrim minimum walkable width; character height | two character widths; 128 units, about 6 ft | [S23] | primary |
| Kit phases | proof 1 to 3 weeks; greybox 1 to 4 weeks; build-out a few months | [S23] | primary |
| Skyrim kit team | 2 kit artists and 8 level designers made 7 kits and more than 400 cells in about 2.5 years | [S23] | primary |
| Third-person room scale (Max Payne) | about 2 times real (150 to 200%) | [S30] | primary |
| Furniture upscale (Max Payne) | 10 to 20% above real in the talk's example, "kept to a bare minimum" | [S30] | primary |
| Where small errors show (architecture rule of thumb quoted by Remedy) | 1 cm on the floor reads like 10 cm on a wall and 1 m on the ceiling | [S30] | practitioner (quoted in a primary talk) |
| Doors | US 36 x 80 in; Unreal 110 x 220 cm; UK internal 1,981 x 762 mm | [S29][S38] | practitioner; vendor |
| Adult chair seat and table | 460 mm and 760 mm (BS EN 1729 size 6) | [S39] | vendor |
| Accessible route; turning circle | 915 mm; 1,525 mm | [S35] | primary |
| Building circulation | about 20% to 45% of usable area | [S36] | unverified (search excerpts; PDFs not opened) |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Clear-floor share of a room | Do not use a share. State functional clearances as widths in metres: the working space round the focal object, camera paths, door swings, vehicle turning paths and lamp cones, each tested over the scene data | A zone that nobody listed is not tested |
| Distance bands for detail | Use bands relative to the space (focal object, enclosing surfaces, beyond) instead of fixed distances (claim 19 in section 1.10) | A scene with no clear enclosing surface, such as open water, needs its own bands |

**What follows for any scene:** take the reserved zones off the floor area first, then measure the depth that each side has left. A side with no depth left holds only flat, mounted items, and a side with much more depth than the others looks empty unless the plan gives it a job [synthesis].

### 1.3 Kits, trim sheets, asset tiers, texel density, UVs, decals and LODs

**What studios do**

- Kits pay off at scale, and texture memory is the main limit. Fallout 4 merged its old kits into one building kit of about 500 pieces; a simple room took 123 objects instead of 20, with far fewer unique pieces to model [primary] [S40]. Hero pieces are used a few times and standard pieces hundreds of times, so standard pieces come first; players notice repeated clutter before repeated architecture [primary] [S23]. Naughty Dog and Arkane model plain shapes, map them to shared tiling materials and break repeats with vertex blending, decals and broken variants, instead of giving every asset its own texture [primary, artist interviews] [S41][S42][S43].
- Insomniac's "Ultimate Trim" uses one trim layout for every material, strips each about twice the height of the one above, and 45-degree normal-map bevels on every strip edge, so any material swaps in without new UVs. Each material has a trim and a plain tileable version: "with those two combined we can cover any surface in the game." [primary] [S44]. A practitioner 1K sheet uses strips of 8, 16, 32, 64, 128, 256 and 448 px with an 8 px bevel [practitioner] [S45].
- Tiers follow camera distance, interaction, repetition and reach [synthesis]. CryEngine gives hero assets (main characters, cut-scene assets, vehicles, assets "generally up close") more texels, and background the player cannot reach fewer [primary] [S46]. Unreal's LOD groups act as tiers: props and architecture get 4 LODs at 50% triangles per step, HighDetail 6, Vista and Foliage 1 [primary] [S47].
- Texel density: "At Crytek we aim to have the majority of our assets fit within the region of 512 Texels per Meter (as was the case with our Crysis 3 and Ryse games)." [primary] [S46]. A Ubisoft artist gives 512 px/m with 2, 4 or 8 m modules as an example, with "No specific rule" across games [primary] [S48]. The figure 1,024 px/m comes from a tool manual, a portfolio scene, an Intel guide and an AI-3D vendor's blog, not from a studio [vendor; practitioner] [S49][S50][S51][S52].
- Engines enforce density with colour-coded debug views binned in factors of 2 (one mip): CryEngine's ramp runs from 0 to 2 times the target (presets 256, 512, 1,024), and Unreal's streaming view marks missing or extra mips [primary] [S46][S53]. One practitioner accepts "maybe 25% variation" [practitioner] [S54].
- Screen size sets the useful density. The GPU picks the mip from the screen-space rate of change of the texture coordinates, so it shows about one texel per screen pixel [primary] [S55]. Screen pixels per metre on a facing surface are H / (2 · d · tan(vfov / 2)), for render height H and distance d [synthesis]. A wider camera shows fewer screen pixels per metre at the same distance: a 72° vertical field shows about half the value of a 40° field, so compute the density for each camera that judges the surface [synthesis].
- Light-map UVs are a unique second set. Epic asks for about 4 texels of padding between charts because DXT works on 4 x 4 blocks (12.5% of UV space at a 32 x 32 map), contiguous charts, and always-dark faces in their own chart [primary] [S56]. Unity asks for charts "at least two full texels apart", with a pack margin of 4 px at an assumed 1,024 map and a default of 40 texels per metre [primary] [S57][S58]. Unreal sizes padding from the lowest light-map resolution the mesh will use [primary] [S59].
- Structured surfaces (planks, coursed stone, trims) are mapped at real-world scale onto tiling or trim materials, then varied with vertex-colour layers, decals and height blends [primary, several sources] [S44][S41][S43][S48]. A 2 x 2 m Megascans surface repeats six times along a 12 m wall, and users complained of visible repeats [primary, vendor metadata; practitioner] [S60][S61]. Stochastic tiling hides repeats on stochastic textures (moss, granite, sand, bark) but not on structured ones such as brick courses [primary] [S62]. World-aligned triplanar mapping ignores UVs but costs three projections and a blend seam [primary] [S63]. Per-plank random offset or tint has no primary source [practitioner, unverified].
- Layers and decals carry the variation. The Order: 1886 blends up to 4 runtime layers in the shader, usually by vertex colour [primary] [S64]. The Last of Us Part II builds almost every surface from a library of single-layer materials; "Border Blend" shapes each transition; height maps use a "maximum range of +/- 10cm" with 0.5 grey as neutral; a decal reads the surface below as a "virtual layer" [primary] [S65]. DOOM (2016) draws hand-placed decals in the forward pass from one 8K x 8K BC7 atlas, up to 4,000 per view frustum, "generally 1k or less visible" [primary] [S66]. Epic: projected decals suit flat surfaces; mesh decals follow edges and curves and cost fewer pixels and draw calls [primary] [S67].
- LODs switch by screen size (Unreal, Unity) or by distance together with object size (CryEngine), not by a fixed distance [primary] [S47][S68][S69]. Killzone Shadow Fall built offline shadow proxies with 60 to 80% fewer triangles for static level geometry and lights [primary] [S70]. Fortnite's impostors hold 12 x 12 = 144 frames in a 2,048 texture and draw 8 triangles against 72 for an 8-card billboard [primary] [S71].
- Every real edge has a bevel that catches a highlight. Insomniac fakes bevels in the normal map; its closing slide says there is "no excuse for having ugly low poly edges" [primary; practitioner] [S44][S72]. Face-weighted normals and "mid-poly" meshes with modelled bevels are the geometric option, at the cost of long thin triangles [practitioner] [S73][S74].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Crytek density for most assets | 512 texels/m (Crysis 3, Ryse); heroes higher, background lower | [S46] | primary |
| Density check step | factor 2 (one mip); CryEngine ramp 0 to 2 times the target | [S46][S53] | primary |
| Megascans surface scan | 2 x 2 m at 4,096 px/m | [S60] | primary (vendor metadata) |
| Screen px/m, 40° vertical, 1,440 px | 1,978 at 1 m; 989 at 2 m; 659 at 3 m; 330 at 6 m | formula above | synthesis |
| Distance for 1 texel per pixel, 40°, 1,440 px | 512 px/m at 3.9 m; 683 at 2.9 m; 1,024 at 1.9 m; 2,048 at 1.0 m | formula above | synthesis |
| Fallout 4 kits | 14 families; building kit about 500 pieces; a room 20 against 123 objects | [S40] | primary |
| CryEngine draw calls | at most 2,000 per view; each material at least 2 calls, 3 with shadows | [S69] | primary |
| CryEngine example frame | about 1.04 M triangles and 1,940 draw calls; decals 20,000 triangles and 80 calls | [S69] | primary |
| Unreal default LODs | 4 at 50% each (props, architecture); HighDetail 6; Vista 1 | [S47] | primary |
| Killzone Shadow Fall character LODs | 40,000 to 150 triangles over 7 LODs; switches at 2, 5, 10, 15, 20 and 30 m | [S75] | primary |
| Shadow proxies (Killzone Shadow Fall) | 60 to 80% fewer triangles | [S70] | primary |
| Fortnite impostor | 144 frames in 2,048 px; 8 triangles against 72 | [S71] | primary |
| DOOM 2016 decals | at most 4,000 per frustum; usually 1,000 or fewer visible; about 1,200 in a heavy scene; at most 256 per cluster (from Courrèges's frame study, not the id talk) | [S66] | primary; practitioner for the cluster limit |
| Light-map chart padding | about 4 texels (Epic); at least 2 (Unity); pack margin 4 px at 1,024 | [S56][S57] | primary |
| Unity light-map default density | 40 texels per metre | [S58] | primary |
| Unreal light-map density view | ideal 0.2, maximum 0.8 texels per cm | [S76] | practitioner |
| Runtime blend layers (The Order: 1886) | up to 4 | [S64] | primary |
| Blend height range (The Last of Us Part II) | ±10 cm, 0.5 grey neutral | [S65] | primary |
| Feature sampling | at least 2 pixels per feature | [S77] | vendor (technical note) |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Texel density by camera distance | At or above the screen's px/m at the nearest normal camera distance; checked in a texel-to-pixel debug view from the game cameras | Phones and high pixel ratios raise the render height; re-measure per device class |
| Density spread | At most 1.3 times between touching surfaces; at most 2 times across the space | Too strict may force bigger textures for little gain |
| Smallest readable feature | At least 3 texels and at least 2 screen px at the nearest normal distance | Compression and TAA blur below this |
| Bevel width | At least 2 screen px at the nearest normal distance: about 2 mm at 2 m, 3 mm at 3 m, 6 mm at 6 m (40°, 1,440 px) | Thin triangles cost GPU time; use normal-map bevels on trims instead |
| Detail normal tile | Detail density at least 4 times the base density; tile 0.5 m or smaller | Visible repeat of the detail map at grazing angles |
| Decal density per area | Count by purpose: one wear or grime decal for each contact zone (a door sill, a path edge, a wheel track, the foot of a post) | Over-dressing; noise round the focal object |
| Interior LODs and impostor distance | LOD0 plus one 50% LOD only for props of 5,000 triangles or more; switch by screen size; no impostors inside | Pop on slow camera moves; use a cross-fade |
| Triangle or texture budget per tier for static props | No target proposed | None stated |

**What follows for any scene:** compute the screen's pixels per metre for each judged camera at its nearest distance before raising a texture. At a 40° vertical field and 1,440 px, a surface at 683 px/m already meets screen density from 3 m away, and 1,024 px/m pays off only on what the camera comes within about 2 m of; a wider lens needs less [synthesis].

### 1.4 Materials: scan or procedural, maps, calibration and validation

**What studios do**

- Studios choose the source by surface class. Rock, stone, ground, bark and moss start from scans; concrete, plaster and weathered masonry from tileable scans; patterned man-made surfaces (tiles, brick bond, board layout, corrugated metal, trims) from procedural graphs, often fed by scans; hard-surface props from a base-material library painted over bakes; wear, dirt and wetness from procedural masks over scanned imperfection layers and decals; foliage from scanned atlases. [synthesis] [S78][S79][S80][S81][S82][S83][S84]
- Examples. DICE scanned ground, rock and trees for Battlefront, made the scans "intentionally generic and tilable", and made hard surfaces "created with traditional methods" [primary] [S78]. IO Interactive used Substance Designer for "anything with a pattern - corrugated metal, bricks, floor tiles" and shared a base-material library with outsourcers [practitioner] [S83]. At Remedy, "Tileable materials that weren't based on scans were mostly made procedurally" [practitioner] [S82]. Guerrilla used photogrammetry meshes for rocks in Horizon Forbidden West [primary, artist interview] [S85].
- Calibrated scans still get edited so they agree in one scene. Unity's Book of the Dead team "would often tweak the textures (mostly the albedo, tweaking the brightness/levels/curve and often tweaking the colors to unify them across the scene)" [primary] [S80]; Remedy "tweaked them to make sure they were cohesive and within acceptable PBR-ranges" [practitioner] [S82]. DICE: "finding and trusting true PBR values at times was a challenge" [primary] [S78].
- De-light every scan. Shoot in overcast light or shade ("overcast is best"), with a colour chart in every capture; convert RAW to 16-bit linear TIFF; white-balance on the 60% grey patch; take a cross-polarised reference for albedo; remove the remaining light with normal and AO masks or Unity's De-Lighting tool [primary] [S86][S78][S87]. Unreal defines base colour as the colour "photographed using a polarizing filter" [primary] [S88].
- Activision captured its own albedo with cross-polarisation and Spectralon (about 99% reflective) and built a base-material library from it. Albedo looks more saturated than the material does in life: "If you were to try to paint diffuse albedo as it appears, the material will look wrong once rendered." [primary] [S89]
- Albedo limits guard the extremes; they are not targets. Lagarde gives "50-240" sRGB, the DONTNOD chart 50 to 243, Adobe 30 (tolerant) or 50 (strict) to 240, Unity HDRP 0.012 to 0.9 linear and URP 0.01 to 0.90 [primary] [S90][S91][S92][S93][S94]. The sources disagree on charcoal: 0.04 [S90] against 0.02 [S88][S95].
- Real materials, measured: quarry-fresh grey granite reads L* 67.4 ± 3.5, Y 0.37 (0.32 to 0.42); the paper does not state whether specular is included, so the diffuse value is 0.33 to 0.37 [primary; the conversion is synthesis] [S96]. Granite in an old building is yellower and darker, ΔE 11 from quarry stone [primary] [S97][S98]. Sanded oak is Y 0.35 with specular (SCI), about 0.31 diffuse, with C* 21; the same oak after 24 months outdoors is Y 0.18 with specular, about 0.14 diffuse, with C* 4.6 [primary; the conversion is synthesis] [S99][S100]. That oak weathered outdoors in Prague, facing south at 45°, and part of its grey is dust and mould, so it is not an indoor floor [primary] [S99].
- No studio publishes a roughness table by material class: the DONTNOD chart shows only example photos along the roughness scale, and a public database gives coarse values such as brick 0.9 and concrete 0.5 [primary] [S91]; [secondary, a collection of values from other sources] [S95]. Activision measured gloss with a glossmeter at 20, 60 and 85°. Its gunmetal looked "chalky", nine stops dark in the highlight against an HDR photo, and was tuned to within one stop. Materials tuned under skybox-only light drifted towards less gloss. [primary] [S89]. As normal maps mip away, Activision moves their variance into gloss [primary] [S101].
- Wetness: Naughty Dog lerps base colour towards its square and roughness towards 0.1, and artists painted wetness masks "in nearly every scene" [primary] [S102]. Lagarde scales albedo by 1.0 (non-porous) down to 0.2 (porous) [primary] [S103].
- Detail and layers: DICE blurs the unique scan base and adds detail from an array of five tiling textures, faded out by the end of LOD0, and calls over-dense textures (about 10 texture pixels per screen pixel) a pitfall [primary] [S78]. HDRP has one detail map per material or layer, with strengths from 0 to 2; Layered Lit blends up to 4 layers by mask, vertex colour and height [primary] [S104][S105].
- Validators: Unity HDRP flags mean albedo below 0.012 or above 0.9, dielectric F0 outside 0.02 to 0.07 and metals outside 0.45 to 1.0 [primary] [S93]; URP ships presets such as worn asphalt 0.10 to 0.15, old concrete 0.17 to 0.30 and fresh snow 0.85 to 0.95 [primary] [S94]; Substance has validate nodes [primary] [S106]; Frostbite has validation view modes with no published thresholds [primary] [S107]. The two cited pages describe different checks of Unity's Material Validator: albedo, 50 to 243 sRGB for non-metals, and specular, 40 to 75 sRGB for non-metals [primary] [S21].
- Why materials read too dark: light left in the albedo; occlusion counted twice (Frostbite applies medium and large AO to indirect light only and takes the minimum of the AO terms "to prevent over-darkening"); a light map that already holds the surface colour, which squares the albedo (Blender's "Combined" bake includes material colours); light-map energy errors (Activision's maps were about 4 times too bright from a supersampling bug); sRGB shortcuts; exposure metered after albedo; and tonemapping [primary; the albedo-squared step is synthesis] [S107][S108][S89][S102].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Non-metal albedo limits | 50 to 240 sRGB (Lagarde 2011); 50 to 243 (DONTNOD 2014); 30 tolerant or 50 strict, to 240 (Adobe) | [S90][S91][S92] | primary |
| Engine albedo validators | 0.012 to 0.9 linear mean RGB (HDRP); 0.01 to 0.90 luminance (URP) | [S93][S94] | primary |
| F0, dielectric; metal | 0.02 to 0.07; 0.45 to 1.0 | [S93] | primary |
| Grey granite, quarry-fresh | L* 67.4 ± 3.5; Y 0.37 (0.32 to 0.42); the source does not say whether specular is included, so diffuse is 0.33 to 0.37 (sRGB about 156 to 164) | [S96] | primary (conversion synthesis) |
| Old concrete; grey plaster; clean cement (DONTNOD medians) | 0.24; 0.22; 0.46 linear | [S91] | primary |
| Oak, sanded | Y 0.35 with specular (SCI), about 0.31 diffuse; sRGB (185, 155, 124) with specular; C* 21 | [S99][S100] | primary (conversion synthesis) |
| Oak, 24 months outdoors (Prague, facing south at 45°) | Y 0.18 with specular (SCI), about 0.14 diffuse; sRGB (122, 116, 110) with specular; C* 4.6; the grey is partly dust and mould | [S99] | primary (conversion synthesis) |
| Varnished wood (DONTNOD) | Y 0.13, C* 29 | [S91] | primary |
| Charcoal | 0.02 to 0.04 linear (sources disagree) | [S90][S88][S95] | primary; secondary for [S95] |
| F0, brass; iron | (0.91, 0.78, 0.42); (0.53, 0.51, 0.49) or (0.56, 0.57, 0.58) | [S95][S88] | secondary [S95]; primary [S88] |
| Wet change | albedo times 0.2 to 1.0 by porosity, or squared; roughness to 0.1 | [S103][S102] | primary |
| Highlight tolerance (Activision) | within 1 stop; the "chalky" gunmetal was 9 stops off | [S89] | primary |
| Khronos PBR Neutral exact range | base colours sRGB 80 to 231 under grey analytic light | [S109] | primary |
| Colour error of a "very good" camera | mean ΔC00 3.43, maximum 5.84; about 1 is just noticeable | [S110] | vendor |
| Reference capture (DICE) | over 100,000 photos; over 2,000 assets | [S78] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Albedo of weathered outdoor granite | Mean 0.18 to 0.33 linear (sRGB about 118 to 156), C* below 8; joints, tide staining and lichen as separate masks | Granite with lichen may be greener and darker; no measurement was found |
| Albedo of a worn indoor oak floor | Mean Y 0.15 to 0.30, C* 6 to 18, a spread of 3 to 6 L* between boards | No measurement of old, oiled indoor oak was found; oil and age darken and yellow it |
| Roughness by material class | Ranges from adjacent measured classes, for example weathered granite 0.7 to 0.95 dry and 0.1 to 0.3 wet, worn oak floor 0.45 to 0.7 | Estimates only; check each against a cross-polarised photo of the real material |
| Detail tile size and blend strength | 1 to 2 texels per screen pixel at the closest common view; detail tile at least 4 times smaller than the base, at a ratio that is not a whole number; detail albedo within ±10 to 15% of neutral; fade out below 1 texel per pixel; at most 3 or 4 height-blended layers; keep a layer only if it changes RMS contrast at the play camera | Not validated; measure detail contrast with the layer on and off |
| Colour-error pass line | Split the test: (1) an unlit chart with tonemapping off or PBR Neutral, mean ΔE00 1 or less, maximum 2 or less; (2) a lit chart under a known grey light, grey patches within 1/3 stop of the expected EV, patches from sRGB 80 to 231 at mean ΔE00 3 or less, maximum 6 or less | Fresnel lifts dark patches by about 4%; leave out the black patch or correct for it |

**What follows for any scene:** if the light-map bake already holds the surface colour (a "combined" bake, or a diffuse bake with colour on) and the engine multiplies by base colour again, the scene renders with albedo squared, which looks dark, saturated and damp [synthesis].

### 1.5 Object selection, counts and placement

**What studios do**

- The room's people and history come first, then the props. Bethesda's lead set dresser dresses to the occupants' "preferences and personalities" [primary] [S111]. Naughty Dog asks "Who lived here?" and says "Nothing is random, and everything must have a purpose or a cause." [primary] [S112]. XCOM 2's artist wrote "WHO lived there" beside each room in the level list [primary] [S113].
- Smith and Worch's rules for placed storytelling: build a "discernible chain of events"; use objects that already carry meaning ("An anonymous rock wouldn't work as well."); tie each moment to the premise; do not show things the player can never do. A deliberate offset, such as "Offsetting a chair in front of that table a little bit.", is story, not noise. [primary] [S114]
- Story props can be layout decisions. A Naughty Dog designer put living plants in an apartment at the blockmesh stage as "one of the main signifiers that this space was currently occupied". [primary] [S115]
- "Story clusters" is not a studio term. Bethesda says "clutter sets" and "PackIns"; practitioners say "propping islands" and "clusters of related details". [primary; practitioner] [S111][S116][S117][S118]
- Dress big, then medium, then small. Practitioners split a scene into primary (architecture), secondary (medium props) and tertiary (clutter, decals) shapes and work largest first [practitioner] [S119][S27][S120]. Detail is uneven on purpose: "Some parts need to be noisy and contrast with other parts very calm." [primary] [S43]. Personal splits are 70/30 (rest against detail) and 80/20 (worn against less worn) [practitioner] [S121][S122]. The 60/30/10 rule is a decorating colour rule, not a form rule [vendor/weak] [S123].
- No studio publishes counts. Todd Howard: "We will not do enough clutter, and then we will over-clutter, and there's too much stuff everywhere and then we de-clutter. Every single day." [primary via secondary] [S124]. Starfield's item list ended about 20 times its first estimate [primary] [S111]. The only hard caps are technical: for live physics bodies in The Last of Us Part II, "anything up to around 1000 is generally okay" [primary] [S125]. A hero prop is rare: The Level Design Book's example is used "only once throughout the entire map" [practitioner] [S118].
- From concept to asset list: decide whether a concept is meant "to inspire" or to "solve a specific visual design problem", then list assets with priority and time; "Small rare details deserve less time." [practitioner] [S118]. Naughty Dog concepts almost every space [primary] [S126]; Shardbound's concept "wasn't something to precisely duplicate" [primary] [S127].
- Spend detail where the player looks. Arkane asks whether a detail "will really be essential" in a dark corner [primary] [S128]; Boss Key: "we don't reduce detail so much as focus it" [primary] [S129]; The Witness designs by subtraction [secondary] [S130].
- Ground loose props with physics. Bethesda drops them with "Run Havok Sim", which is "much faster and often more accurate than manually placing", then settles the whole area again and checks that nothing fell through shelves or tables [primary] [S131][S132]. Blender Studio checks contact points at the lowest subdivision level [practitioner] [S133].
- Rotate and offset by hand: "place one rock, then duplicate, shrink, rotate, and slightly offset... and repeat" [practitioner] [S118]; "Skewing and rotating everything a little bit helps a lot", with 4 or 5 different props per propping island [practitioner] [S117]. Smith and Worch tie an offset to an event, not to a random seed [primary] [S114].
- Check placement with footprints, tools and play. Guerrilla gives every procedurally placed asset a footprint [primary] [S134]. The sizes quoted for it (large trees 6 m apart, bushes 1 m) are unverified: the primary slides do not show them, and their only source, a translation, is offline [unverified] [S135]. Naughty Dog cleared clutter where rope physics ran and planned sightline blockers with designers [primary] [S125]. BeamNG's Level Validator finds floating objects and warns of false positives [primary, vendor tool] [S136]. "No screenshot can replace a playtest." [practitioner] [S34]
- Props shape the light. "A motivated light is a light source with a plausible fixture." [practitioner] [S137]; two similar sources frame what sits between them [practitioner] [S138]. Naughty Dog chose body-bag racks partly because they "cast interesting and broken shadows throughout the space" [primary] [S139]; Shardbound added trees "to frame the picture and bring some depth and shadows" [primary] [S127]; off-camera "flags" were "used constantly in Prince of Persia", where the camera was fixed on two axes [practitioner] [S140].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Starfield clutter item list | about 20 times the first estimate | [S111] | primary |
| Live physics bodies (The Last of Us Part II) | "up to around 1000 is generally okay" | [S125] | primary |
| Horizon procedural placement | more than 500 asset types; more than 100,000 objects in the scene | [S134] | primary |
| Horizon footprints | large trees 6 m apart; bushes 1 m (not in the primary slides; the only source, a translation, is offline) | [S135] | unverified |
| Hero prop frequency | once per map | [S118] | practitioner |
| Props per propping island | 4 to 5 different props | [S117] | practitioner |
| Rest against detail; worn against less worn | 70/30; 80/20 (personal rules) | [S121][S122] | practitioner |
| Rule of odds | matters only up to about 5 to 7 items; not found in any game studio source | [S141] | vendor/weak |
| Third-party floating and sunken thresholds | 2 cm and 3 cm (example) | [S142] | vendor/weak |
| Size of one pixel, 60° vertical, 1,080 px | 1.6 mm at 1.5 m; 3.2 mm at 3 m | arithmetic | synthesis |

A narrower camera has smaller pixels at the same distance and a wider one has larger ones, so a pixel tolerance must use the camera that judges each view [synthesis].

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Props per m², unique assets per space, clutter share | Every row in the placement table names the job of its side of the scene and its story reason | Becomes paperwork if nobody reviews it |
| How dressed a side of the scene should be (a wall, a street front, a bank) | No side without a large anchor; each side's dressed length within about 15 percentage points of the concept's, or a written reason for the cut | The AI concept overfills, so its share can be too high to copy |
| Floating and interpenetration tolerance | Zero props inside a reserve; a floating gap no larger than one pixel at the nearest judged camera distance (about 1 to 3 mm at 1080p, 1.5 to 3 m); hard props on hard floors not sunk; soft items (rope, sacks, cloth) may sink 5 to 10 mm | Depends on resolution and lens; items that lean on purpose need an explicit waiver |
| Rotation jitter in degrees | Every loose item is the output of a physics settle or has a stated contact (two points for a leaning ladder, a hook for a coat) | Settled poses can look accidental; keep the ones that tell a story |
| Composition from the cameras | From each camera stop, nothing between the camera and the focal point; each lit side shows at least one cast shadow from a prop | The shadow target can push props into a reserved zone; the zone wins |

**What follows for any scene:** cut in this order: (1) anything inside a reserved zone, (2) items that no judged camera sees, (3) small unique items that need their own model (replace them with a reusable set or a decal), (4) duplicates that read as copies from one camera. Keep each side's large anchor shape to the last, because it carries the silhouette that makes that side look dressed [synthesis].

### 1.6 Lighting: design, units, exposure, baked light, probes, shadows, contact and reflections

**What studios do**

- The key light is the master. A Naughty Dog lighting artist adds fills and bounce only "to compliment the key", and says too many lights give "muddy, confusing direction" [primary] [S24]. Light should never look unnatural, "e.g. a light coming from an unseen source" [primary] [S125].
- Interiors are harder than exteriors. Naughty Dog's Boon Cotter describes "weeks (or months)" of extra lights to fill dark corners, fake bounce and exaggerate contrast; senior artists add "fake invisible rim, fill and bounce lights"; Infinity Ward names over-lighting as the usual junior mistake and asks for "areas of rest"; Rockstar says realistic lighting is "all about the ratio of direct to indirect lighting and balancing from exposure". Set the ratios first and the exposure last; a Ready at Dawn artist keeps all post-processing off "except exposure" until the end. [primary] [S143]
- No constant ambient term, but motivated fill. Epic: "Avoid ambient lighting! Ambient lighting like the Ambient cubemap adds a constant ambient term to your level, which reduces contrast in indirectly lit areas." The same section wants dark areas not "completely black, but still have detail noticeable" [primary] [S144]. Naughty Dog bakes sky and sun GI as "a good baseline" and sculpts each area with hand-placed lights; it paints ambient shadows, mainly outdoors; in interiors it "would quite often block off the sun/sky" and use "area lights up and outside of our windows/doors" [primary] [S125]. Horizon uses "bake-only" lights to "paint with light" [primary] [S145]; faint fills get their specular turned off [practitioner] [S26]; black bounce cards remove unwanted bounce [primary] [S24].
- Some activities have a published lighting standard. One example, for tournament pool tables, asks for at least 520 lux on the bed and rails at every point, with a screen or reflector so the centre "does not receive noticeably more lighting" than the rails and corners; at least 50 lux in the rest of the venue; 5,000 lux is blinding in direct view; lamps hang at least 1.016 m (movable) or 1.65 m (fixed) above the bed [primary] [S146]. Such a standard sets minimums and not a ratio, so it is an illuminance check and not a picture target [synthesis]. Film uses key-to-fill ratios of 2:1, 4:1, 8:1 and 16:1 or more for soft, drama, noir and low key [practitioner] [S147][S148][S149].
- Use physical units from real bulbs: a decorative lamp gives 200 to 300 lm, a regular room's ceiling lamp 400 to 800 lm, a candle about 12.57 lm [primary] [S150]; incandescent 40, 60, 75 and 100 W bulbs give 450, 800, 1,100 and 1,600 lm [primary] [S151]. Frostbite measured a 625 lm bulb at 57 lux at 1 m (50 in game), treats point lights as "our reference lights for all intensity calibration", and chose physical units so a rig can move between scenes [primary] [S107]. Colour temperatures: candle flame 1,850 K, standard incandescent 2,400 K, "Soft white" LED or CFL 2,700 K, moonlight 4,100 to 4,150 K [practitioner] [S152].
- Exposure: with K = 12.5, L = 2^(EV100 − 3) cd/m² [primary] [S107][S153]. Interiors sit at EV100 4 to 7 in Unity's lighting guide [primary] [S154], and home interiors at 5 to 7 in the ANSI table [practitioner] [S153]; the two sources differ by one stop at the low end. Unreal's manual mode is "unaffected by the luminance in the scene", and HDRP's Fixed mode suits "a relatively uniform exposure" [primary] [S155][S156]. Frostbite and Activision meter the light before albedo, because metering after albedo exposes a dark room too bright [primary] [S107][S89].
- Light-map density in practice: Unity's default is 40 texels per metre (2.5 cm) and Enlighten indirect 2 per metre (50 cm) [primary] [S58]; Unreal's density view calls 0.2 texels per cm "ideal" [practitioner] [S76]; Battlefront used about 50 cm and Battlefront II about 25 cm texels for indirect maps [primary] [S157]. Epic puts resolution where the lighting is high-frequency and notes that baked AO "requires a fairly high lightmap resolution" [primary] [S144]; Frostbite's denoiser works best with "relatively consistent texel density over the scene" [primary] [S158].
- Directional light maps: The Last of Us stores one ambient colour plus one direction and colour per texel, fitted from an SH bake, and low-pass filters the direction where it jumps at shadow edges [primary; the filter detail is from a practitioner summary] [S159]. Call of Duty: Infinite Warfare stores ambient plus highlight direction in BC6H [primary] [S160]. The Order: 1886 stored 5 to 12 spherical-Gaussian lobes [primary/practitioner] [S161]. Unity's directional mode "uses twice as much texture memory as Non-directional mode" (2017.4 and 2018.4 manuals) [primary] [S162].
- Each object gets one source of indirect light, chosen by size and shape. Call of Duty uses light maps "fairly sparingly, on big, structural geometry only" and probes for the rest, with several probe samples per object [primary] [S160]. Unity: only "large and complex" objects belong in the light map; "Smaller and convex" objects should use probes, and they still write GI into the light map under them [primary] [S163][S164]. A Naughty Dog lighting artist's own rule of thumb: geometry larger than the hero gets a light map, and smaller geometry gets vertex-baked light [primary] [S24]. Quantum Break spaced probes 0.5 m apart near static geometry and 2 m and 8 m apart in open space [primary] [S165]; probes leak through thin walls unless the walls are thicker or the probes store visibility [primary] [S166][S160].
- Grounding needs several layers together: a key-light shadow that is sharp at the contact, indirect occlusion in the light map plus screen-space AO, and specular occlusion [synthesis] [S167][S168][S169]. GTAO costs 0.5 ms on PS4 at 1080p, has a multi-bounce fit against over-dark corners, and belongs on indirect light only [primary] [S168]. Unreal presents distance-field AO as "Shadowing for Movable Sky Lights" with "invasive limitations"; its UE 4.27 page offers it to ground movable meshes and says it also works with precomputed lighting. Unreal grounds static props through precomputed lighting [primary] [S170][S171]. The Last of Us has a closed-form sphere occlusion that is exact for spheres [primary] [S159].
- Reflections: blend parallax-corrected cubemaps on the GPU (four 128² cubemaps in 0.28 ms on PS3), one at the centre of each strongly reflective surface and one per area of distinct light [primary] [S172]. Unreal fades the cubemap into the light map's indirect diffuse by roughness, full at 0.3 and none below 0.1, to cut leaks in dark areas [primary] [S173]. Planar reflections render the scene twice: +23 ms in one demo, +1.67 ms with precomputed light [primary] [S174].
- Room shape and rebakes. Interreflection follows Sumpner: E_total = E_direct / (1 − ρ) [primary] [S175]; areas with no direct skylight "usually look dark and gloomy" [practitioner] [S176]. To avoid repeat bakes, one level designer turns light baking off while blocking out [practitioner] [S26]. Studios use preview bakes for the rig but not for contact detail [primary] [S144], use a GPU preview that cut feedback from "minutes to hours" to "seconds to minutes" [primary] [S158], keep direct light live and bake only shadowing and indirect light (stationary lights) [primary] [S177], and bake light groups as separate layers (Horizon baked sun bounce at 4 times of day) [primary] [S145].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Example of an activity standard: tournament pool table | at least 520 lux at every point of the bed; at least 50 lux in the rest of the venue | [S146] | primary |
| Key-to-fill ratios | 2:1 / 4:1 / 8:1 / 16:1 or more (1 / 2 / 3 / 4+ stops) | [S147][S148][S149] | practitioner |
| Lamp flux | decorative 200 to 300 lm; room ceiling 400 to 800 lm; candle 12.57 lm | [S150] | primary |
| Room illuminance | bedroom 150 to 300 lux; office 300 to 500; city street at night 30 | [S150] | primary |
| Incandescent 40 / 60 / 75 / 100 W | 450 / 800 / 1,100 / 1,600 lm | [S151] | primary |
| Frostbite measured bulbs | 625 lm gives 57 lux at 1 m (50 in game); 1,200 lm gives 122 lux (95) | [S107] | primary |
| EV100, interiors | 4 to 7 (Unity, interiors); 5 to 7 (ANSI, home interiors) | [S154][S153] | primary; practitioner |
| EV100 to luminance | L = 2^(EV − 3) cd/m² (K = 12.5) | [S107][S153] | primary |
| Colour temperature | candle 1,850 K; incandescent 2,400 K; soft white 2,550 to 2,700 K; moonlight 4,100 to 4,150 K | [S152] | practitioner |
| Light-map texel | Unity 2.5 cm; Unity Enlighten 50 cm; Battlefront 50 cm; Battlefront II 25 cm (about 4 times the data) | [S58][S157] | primary |
| Directional light-map texture memory (Unity) | twice non-directional: "uses twice as much texture memory" (2017.4 and 2018.4 manuals) | [S162] | primary |
| Probe spacing (Quantum Break) | 0.5 m near geometry; 2 m and 8 m further out | [S165] | primary |
| Probes per level (Call of Duty: Infinite Warfare) | about 100k, about 60 MB | [S160] | primary |
| Unreal volumetric light map | 4 x 4 x 4 cell bricks; 200 cm default cell | [S178] | primary; practitioner |
| HDRP shadow atlas | 4,096²; 4 directional cascades | [S179] | primary |
| Unreal contact shadow length | 0.1 of the screen in examples; off by default | [S167] | primary |
| GTAO | 0.5 ms on PS4 at 1080p; 96 effective directions per pixel | [S168] | primary |
| Cubemap mixing by roughness (Unreal) | full at 0.3; none below 0.1 | [S173] | primary |
| Planar reflection cost | +23 ms (dynamic demo); +1.67 ms (precomputed scene) | [S174] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Key-to-fill ratio for a game scene with a lit focal surface | Measured before tone mapping: focal surface 1.5 to 2 stops above middle grey; surfaces lit by a practical light 2 to 3 stops below it; the darkest areas between lights 5 to 6 stops below it, never zero | The bottom 2 stops can crush to black on phones and dim screens; check the darkest areas on the target display |
| Exposure | One fixed exposure for each lighting state, set from the focal surface, or auto exposure metered on that surface only | The result depends on the assumed albedo of the focal surface; measure it |
| Distance from a visible wall to its source | A motivated source within about 2 m of each wall area the camera sees, so the wall shows a pool of light and a gradient | More sources cost more; turn shadows off on the small fills |
| Bake layers | Each light group in its own layer, capped at 3 to 4; iterate at a quarter of the texel density, then bake full density once | Layers cost memory and decode time |
| Probe spacing for an interior | About 0.5 m near the focal object and the walls, wider in open space | Probe count and memory grow with the cube of the density |
| Interior shadow-map size | No target proposed; for scale, a 90° spot light with a 512 map gives 2 mm texels at 0.5 m and 8 mm at 2 m | None stated |

**What follows for any scene:** a point source's gradient falls at about 2.9/d stops per metre at distance d. A surface far from its only source is dim and has almost no gradient, so it looks flat: at 6 m the fall is about half a stop per metre [synthesis].

### 1.7 Composition, framing, colour and grade

**What studios do**

- Plan values before detail. Naughty Dog's Uncharted 2 slides: "ALWAYS START WITH GOOD VALUE PLAN, EVEN IF IT TAKES JUST 5 MINUTES". Each concept starts with "simple geometric shapes" and the "fewest values", with texture added "only after my colors and values are right". [primary] [S180]. No source names three values as a studio rule [synthesis].
- Check the read by squinting, blurring and greyscale. Shaver: "The things that are standing out are the things players will likely notice first" [primary] [S181]. Valve had an engine mode where artists "just see value" [primary] [S182]. Indivisible's world builder checked compositions in greyscale and darkened assets that were too bright [practitioner] [S183].
- Frame the goal. Shaver frames it and uses "pinching" so the player stands where the frame works [primary] [S181]. Rockstar's Bellard puts the weight near a third, avoids tangents, and builds foreground, midground and background layers; eye-tracking shows that eyes do not follow composition lines, and in task mode players look for meaning, such as doors and exits, more than for light [secondary, a third-party transcript of a primary talk] [S8]. This conflicts with Shaver's "Players are attracted to the light"; treat light as a strong cue, not a guarantee [synthesis].
- Build a readability order. Valve's Team Fortress 2 reads in three steps (team colour, silhouette, detail at chest height), with value contrast between ground, buildings and sky and simple forms behind characters [primary] [S182].
- Composition depends on how free the camera is. For free cameras, "The player never plays your screenshot."; where the layout constrains the camera, "Your layout is a lighting tool." [practitioner] [S34][S137]. Ong set beauty cameras early and checked that each had a foreground, midground and background [practitioner] [S27]. Where the cameras follow known paths, composition matters more than with a free camera [synthesis].
- Design colour. Naughty Dog supplies colour keys with the concepts and lights from "color scripts or reference pictures or movies" [primary] [S5][S2]. Uncharted 2: "COLOR NEEDS TO BE DESIGNED LIKE EVERYTHING ELSE"; the same model and textures with only the lighting changed "COMPLETELY ALTERED THE MOOD" [primary] [S180].
- Expose for the mid tones. Frostbite: "expose the scene such that the most interesting parts are in the mid tones", then tonemap the rest [primary] [S184]. Frostbite's meter constant K = 12.5 sits about half a stop under middle grey [primary] [S107]; Unreal's auto exposure meters towards middle grey [primary] [S155]. Sucker Punch found that, in the Infamous games, an exposure and albedo feedback loop made albedos too dark; for Ghost of Tsushima it built a diffuse colour reference chart and moved to a primarily illuminance-based exposure, using luminance only when highlights pass a threshold [primary] [S185].
- Fix the tone curve for the whole project and grade separately. Filmic tonemapping in games came from Naughty Dog [primary] [S186]. Unreal's Film settings (slope 0.88, toe 0.55, shoulder 0.26, black clip 0, white clip 0.04) should be set "project-wide" and "not changed dynamically or on a shot-by-shot basis", with Color Grading for artistic changes [primary] [S187]. Per-channel filmic curves shift hue (bright blue to cyan, orange to yellow), so Frostbite moved to a hue-preserving display mapper [primary] [S184]; ACES also skews hue and desaturates bright colours [primary] [S109][S188].
- Grade with a LUT, per area or lighting state. Legacy Frostbite and Sucker Punch grade 32³ sRGB LUTs in Photoshop; Frostbite HDR grades once in a 33³ PQ LUT in DaVinci Resolve, "grade once, output many"; CDPR used a custom .cube film LUT made in Nuke; Mirror's Edge interpolated RGB and luminance curves between areas; Sucker Punch added an artist white-balance control (Bradford adaptation) [primary] [S184][S185][S189][S190]. For mixed light, "The correct way to handle white balancing for HDRIs will be to do an automatic white balance at runtime as part of the game's postprocessing." [primary] [S191]
- Post-effect sliders have no common unit. Unity HDRP clamps vignette, grain and chromatic aberration to 0 to 1, default 0 [primary] [S192]; Unreal's chromatic aberration is "in percent" and its default vignette is 0.4 [primary; practitioner] [S193][S194]; the pmndrs library defaults vignette darkness and offset to 0.5 [primary] [S195].
- Bloom conserves energy only with the threshold off (Unreal −1, HDRP 0), and a normal eye perceives about 10% scattered light [primary] [S193][S196][S197].
- The same 18% card lands at different code values by tone curve: 35% of the sRGB range with ACES 2 at 100-nit SDR, 41% with Khronos PBR Neutral, 43% with Reinhard, 46% with no tone curve, 50% with three.js ACES Filmic and AgX [synthesis, from docs and source code] [S198][S199]. ARRI says mid-grey in video "isn't standardized" (40 to 50% in sources) [primary] [S200]. SDR is specified at 0.1 to 100 nits, but TVs show it at about 200 to 400 [primary] [S184].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| ACES 2 output of scene 0.18 | 10 nits on a 100-nit SDR display; 14.5 nits on a 1,000-nit display | [S198] | primary |
| Scene 0.18 after common web tone curves | 89/255 (ACES 2 SDR) to 128/255 (AgX): 35% to 50% of the range | [S198][S199] | synthesis |
| Meter constant K | 12.5 (ISO 2720 allows 10.6 to 13.4) | [S107] | primary |
| Mid-grey video signal | 40 to 50% in sources; ARRI LogC3 39% at EI 800, LogC4 28% | [S200] | primary |
| SDR range | 0.1 to 100 nits specified; TVs show 200 to 400 | [S184] | primary |
| Grading LUT size | 32³ sRGB (legacy Frostbite, Sucker Punch); 33³ PQ (Frostbite HDR) | [S184][S185] | primary |
| Unreal Film defaults | slope 0.88, toe 0.55, shoulder 0.26, black clip 0, white clip 0.04 | [S187] | primary |
| HDRP post intensities | vignette, grain, chromatic aberration, bloom 0 to 1, default 0; bloom scatter 0.7; threshold 0 | [S192] | primary |
| Unreal post units | grain 0 to 1; vignette 0 to 1, default 0.4; chromatic aberration in percent | [S193][S194] | primary; practitioner |
| pmndrs vignette defaults | darkness 0.5, offset 0.5 | [S195] | primary |
| Bloom threshold that conserves energy | Unreal −1; HDRP 0 | [S193][S196] | primary |
| Scattered light in the eye | about 10% perceived (physical up to 40%) | [S197] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Mid-grey code value | An 18% card under the focal surface's key light lands within ±1/3 stop of the chosen tone curve's mid-grey code (for example 89/255 with ACES 2 SDR, 105/255 with Khronos PBR Neutral) | The mood may want the scene darker; record a deliberate offset per lighting state |
| Value range per zone | Downscale the frame to 64 px wide, blur, convert to CIE L*, split at L* 33 and 66; pass if the focal surface is in the top band as one connected region and no other region larger than it, light sources and sky apart, is in the top band | The band edges are arbitrary; a bright opening or sky may sit in the top band |
| Focal share of the frame; focal contrast | In at least 80% of sampled player cameras, the focal object is the peak of a bottom-up saliency map | Bottom-up only; players in task mode follow meaning, so this cannot prove where they look |
| A "restrained" post range | Measure the output, not the slider: vignette corner falloff at most 0.5 stop on a flat grey frame; colour split at the frame corner at most 1 px at 1080p; grain RMS at mid-grey at most 2 sRGB code values | Taste choices; they make the effect measurable and engine-independent, not "correct" |
| Bloom amount | Photograph a bare bulb of the planned lamp type at the scene's exposure for that state; match the radius where luminance falls to 10% of the core within ±25%; keep the threshold off | A camera lens scatters differently from the eye; the photo sets one lens look |
| White point and saturation | One white point per lighting state, in kelvin or xy; a grey card lit only by the chosen neutral source reads a* and b* within ±3 | A scene may be warm or cold by design; pick the neutral source on purpose |

**What follows for any scene:** a generated concept has no grey card, so there is no mid-grey to match in it. Choose the tone curve, record the code value where it puts 0.18, and set exposure so an 18% card under the focal surface's key light lands within ±1/3 stop of that value [synthesis].

### 1.8 How studios judge "photoreal"

**What studios do**

- Shoot your own reference with charts. DICE visited the Battlefront film locations with a Canon 6D, a 24 mm lens, a tripod and a colour chart, and shot "over 100,000 photos" [primary] [S78]. Epic shot a ColorChecker plus grey and chrome balls to record the intensity and direction of light [primary] [S201]. Lagarde describes EA's method: wait for an overcast day, shoot RAW with a Macbeth chart, and calibrate exposure to the chart [primary] [S90]. Unity white-balances photogrammetry on the 60% grey patch [primary] [S86].
- Measure real light. Frostbite read sun and sky with a light meter in Stockholm: 113,600 lux at 1 pm and 39,800 lux at 6:30 pm [primary] [S107].
- Put charts in the engine. Unity HDRP ships a Color Checker tool with colour, greyscale (measured cross-polarised), middle-grey, reflection, stepped-luminance and material modes [primary] [S202].
- Meter the game like a camera. Activision built an in-game spot meter (EV), read it on in-game colour checkers against recorded real EVs, and showed HDR photos before tonemapping next to the render. The lit-to-shadow EV difference is "probably the most important ratio". The meter found light maps about 4 times too bright from a supersampling bug. [primary] [S89]
- Tune materials in a test level with several standard lighting environments. Activision tuned most materials in a sunny setting and checked them against overcast, sunset and night; early whiteboxes were judged by measurement [primary] [S89].
- Compare against a path-traced ground truth. CDPR's lighting art director compared HDR data from the game and from an external path tracer in Nuke, "regardless of colour, space, or exposure" [primary, vendor-hosted] [S189]. Activision matched a real Cornell box, then an Arnold render, then the game [primary] [S89].
- Step back or squint, and ask whether the broad image is plausible [primary] [S89].
- Lighting is the first cue. People judge reflectance more reliably under real-world lighting than under simple artificial lights [primary] [S203]. No source ranks a material cue, such as roughness, above lighting [synthesis].
- Blind tests are academic, not studio gates. Cornell (1986): with a simple box seen upside down through view cameras in a dark room, and the light source hidden, "9 out of 20 people, or 45 percent, selected the wrong answer" between a real box and a render [primary] [S204]. The viewing was so restricted that the result says little about a player who looks freely at a game frame [synthesis]. Untrained observers who judged faces reached d′ 1.45 to 1.73, with a strong bias to say "photo" (β about 2.46), and about 80% accuracy after short training [primary] [S205]. Twenty professional photographers and photo editors could not tell photoreal CG from photos [primary, abstract] [S206]. ITU-R BT.500: "at least 15 observers should be used"; with fewer, the study is "informal". BT.500 also says observers should not have been involved in developing the system under test, so the artists who built the scene are not valid observers [primary] [S207]. BT.500 is a television picture-quality method, so its use for a photoreal test is by analogy [synthesis].
- No games-industry source publishes a photoreal threshold [synthesis].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Cornell box blind test | 20 observers; 45% wrong (chance); upside-down view through view cameras, dark room, light source hidden | [S204] | primary |
| CG against photo, faces | d′ 1.45 to 1.73 untrained; bias β about 2.46; about 80% after training | [S205] | primary |
| Subjective test panel | at least 15 observers, or the result is "informal"; none involved in developing the system | [S207] | primary |
| Chance that 1 of k guessing observers "fails" | 87.5% for 3; 96.9% for 5 | binomial arithmetic | synthesis |
| Correct answers for p < 0.05 (one-sided, two choices) | 15 of 20; 26 of 40; 59 of 100 | binomial arithmetic | synthesis |
| Sun plus sky, Stockholm, July | 113,600 lux at 1 pm; 39,800 lux at 6:30 pm | [S107] | primary |
| Highlight match judged not noticeable (Activision) | within 1 stop | [S89] | primary |
| Reference capture (DICE) | over 100,000 photos; over 2,000 assets | [S78] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Photoreal threshold | Blind test of single images, up to 5 s each at game resolution: about 20 photos of comparable real places in the same light mixed with about 20 game frames; at least 15 human observers for a formal result; pass if pooled d′ is 0.5 or less and the upper bound of its 95% interval is 1.0 or less | Small teams cannot easily recruit 15 strangers; observers who know the game are biased; an AI classifier is a different test and must not stand in for people |
| Calibration in the scene | A grey card, a colour chart and roughness balls in the scene; physical light units; the same scene rendered offline in a path tracer and compared in HDR at the same exposure; a material test scene with one neutral grey light, EV read on the grey patches and the lit-to-shadow ratio checked before material tuning | A reference render in other units or at another exposure proves nothing |

**What follows for any scene:** when the reference is generated concept art and not a photograph, a blind test against it measures how well the scene matches its style, not realism [synthesis].

### 1.9 Delivering a baked-light scene in a browser (one delivery target)

**What studios do**

- Store baked radiance as HDR. Unity uses RGBM (0 to 34.49 linear), dLDR (0 to 2), BC6H or RGB9E5 by platform, and DXT5 at 8 bits per pixel on Unity Web; it reports that block compression makes RGBM look bad on some platforms [primary] [S208]. Unreal stores log luminance plus chroma and SH directionality in two halves of one texture, and its HQ maps are twice the LQ size [primary source code; practitioner] [S209][S210]. Frostbite stores RGB L1 SH at 4 bytes per texel (2.5 in low quality), so a 4096² map takes 64 MB [primary] [S157].
- Directional maps add storage. Unity's directional mode "uses twice as much texture memory as Non-directional mode" (2017.4 and 2018.4 manuals) [primary] [S162]; Bakery uses 2 to 4 maps by mode [primary] [S211]; Godot's SH maps have "larger file sizes" [primary] [S212]. PlayCanvas bakes at run time and claims this "is faster than downloading many lightmap textures" [primary] [S213]. glTF has no ratified light-map extension, so each web engine carries light maps its own way [primary] [S214].
- WebGPU sets hard limits: no 3-channel 8-bit format (an rgb8 map lands as rgba8unorm at 4 bytes); rgb9e5ufloat is the cheapest uncompressed HDR format on every device (4 bytes, filterable); BC6H needs a feature that desktops have and most phones lack; no WebGPU format is ASTC HDR; the default largest 2D texture is 8,192 and the largest buffer 256 MiB [primary] [S215]. Basis UASTC HDR 4x4 in KTX2 is 8 bits per pixel and transcodes to BC6H, or to RGB9E5 or half float where the GPU has neither BC6H nor ASTC HDR [primary] [S216]; three.js transcodes it since October 2024 [primary] [S217].
- Keep textures compressed on the GPU: 4 to 8 times less memory and upload time [practitioner] [S218]. A 2048² map takes 21.33 MiB of GPU memory as PNG, JPEG or WebP against 5.33 MiB as UASTC KTX2, both with mips; the slide's 4.00 MB for KTX2 leaves out the mips [practitioner, at a Khronos event] [S219].
- Ship binary beside a small manifest. Base64 adds 33%, and the glTF specification says data URLs "SHOULD NOT be used for binary resources larger than what would be reasonable to be embedded in JSON" [primary] [S214]; a glTF maintainer measured the embedded form 20 to 30% larger and slower to parse [practitioner] [S220]. In a test on a fast desktop at normal CPU speed, JSON.parse of an 84 MB file of base64 strings took 14 to 16 ms, and a second run gave the same result. Decoding 56 MB of base64 took 10 to 12 ms with Uint8Array.fromBase64, 82 to 95 ms with atob and a loop, and about 2 s with Uint8Array.from and a callback. The test script held several copies of the payload at once (text, parsed strings and decoded arrays); its memory readings were not controlled, so they show the pattern, not a size [measured]. The figures at a slowed CPU are single runs that varied by up to 2 times between runs, and a slowed CPU does not model a phone's memory bandwidth [measured].
- Decode in workers and transfer the buffers: a transfer is "a fast and efficient zero-copy operation" [primary] [S221]. The meshopt decoder runs at about 1 GB/s; Draco was 25 and 39 times slower in its author's tests, though Draco files are usually smaller [practitioner] [S222].
- Stream by level of detail. KTX2 stores mips smallest first, "to display a low resolution image quickly without waiting for the entire texture" [primary] [S223]; Babylon.js loads glTF LODs lowest first [primary] [S224]; Needle claims a "~90% smaller initial download" but does not apply this to light maps by default [vendor] [S225].
- Respect the human limits for waiting: 0.1 s feels instant, 1 s keeps the flow of thought, 10 s loses attention [primary] [S226]. NN/g: "Use a progress indicator for any action that takes longer than about 1.0 second"; if progress "moves quickly only to hang on the last percentage remaining, the user will become frustrated" [primary] [S227]. RAIL: work in chunks of 50 ms or less, answer input within 100 ms, and make a first load interactive in 5 s or less on a mid-range phone [primary] [S228]. Xbox certification fails a static screen over 20 s; that is a fail line, not a target [primary] [S229].
- Drive progress from counted items. With gzip or Brotli, Content-Length is the compressed size while a fetch stream yields decompressed bytes, so progress computed from the two can pass 100% [practitioner; primary] [S230][S231]. CSS animations on transform and opacity keep running while the main thread is busy [primary] [S232].
- Budget per device class. PlayCanvas gives 100 to 200 draw calls a frame as "a rough target for low end mobile devices" [primary] [S233]; a Quest 2 handles 80 to 600 draw calls and 750k to 1M triangles in a native app [primary] [S234]. A WebKit engineer (2023) gives iOS Safari pages "2-3 gb, it depends on the device model. This covers all memory, including GPU memory." That is a mailing-list answer, not Apple documentation, and device limits may have changed since [primary] [S235]; practitioners see kills at 300 to 400 MB on older iPhones, with reload loops and no webglcontextlost event [practitioner] [S236]. Apple, three.js and Babylon.js publish no WebGPU scene budgets [synthesis].
- Measure each stage. Mark each file's fetch, decode, transcode, upload and first frame with performance.mark and performance.measure [primary] [S237]; a PerformanceObserver on long-animation-frame reports every frame over 50 ms with its blocking scripts [primary] [S238]; WebGPU timestamp queries are rounded to 100 µs [primary] [S239]; performance.memory exists only in Chrome and Edge, so phone memory needs a real iPhone [primary] [S240].
- Ship only what is referenced. Unreal cooks only maps and what they reference, and can fail a cook that includes development-only assets [primary] [S241]; Unity ships everything in a Resources folder "even if they're not referenced by anything" [primary] [S242]; glTF Transform's prune and dedup remove unused and duplicate data [primary] [S243]; Vite copies the public folder into the build "as-is" [primary] [S244].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Base64 size overhead | +33% (measured 33.3%) | [S214]; test | primary; measured |
| JSON.parse of 84 MB of base64 strings | 14 to 16 ms at normal CPU speed (reproduced); 43 ms at 4 times and 86 ms at 6 times CPU slowdown, single runs that vary by up to 2 times | test | measured |
| Base64 decode of 56 MB | 10 to 12 ms (fromBase64); 82 to 95 ms (atob plus a loop); 2,073 ms (Uint8Array.from with a callback, one run) | test | measured |
| Uint8Array.fromBase64 in all major browsers | since September 2025 | [S245] | primary |
| Response-time limits | 0.1 s, 1 s, 10 s | [S226] | primary |
| Progress indicator; looped; percent-done | after about 1 s; 2 to 10 s; 10 s or more | [S227] | primary |
| Long task; long animation frame | over 50 ms | [S246][S238] | primary |
| INP "good" | 200 ms or less | [S246] | primary |
| First load, mid-range phone | 5 s or less; later loads under 2 s | [S228] | primary |
| Xbox fail lines | static screen over 20 s; loading over 2 min with no progress | [S229] | primary |
| Unity light maps on Web | DXT5, 8 bits per pixel | [S208] | primary |
| UASTC HDR 4x4; ASTC HDR 6x6 | 8 bits per pixel; 3.56 bits per pixel | [S216] | primary |
| rgb9e5ufloat | 4 bytes, filterable | [S215] | primary |
| WebGPU largest 2D texture; buffer | 8,192 (4,096 in compatibility mode); 256 MiB | [S215] | primary |
| 2048² map with mips in GPU memory | 21.33 MiB as rgba8unorm; 5.33 MiB in a 1-byte block format | [S215] | synthesis |
| Frostbite SH light map, 4096² | 64 MB (40 MB in low quality) | [S157] | primary |
| Draw calls, low-end phone | 100 to 200 a frame, "a rough target" | [S233] | primary |
| Quest 2; Quest 3 (native) | 80 to 600 draw calls and 750k to 1M triangles; 200 to 1,000 and 1.3M to 1.8M | [S234] | primary |
| One AR model on a phone | up to 100k triangles, textures up to 2048², 10 MB recommended, 15 MB maximum | [S247] | primary |
| One product model on the web | under 5 MB, 100k triangles or fewer | [S248] | primary |
| iOS Safari page cap; kills seen | 2 to 3 GB including GPU memory (2023 mailing-list answer); 0.3 to 1.2 GB | [S235][S236] | primary; practitioner |
| Unity Web heap | 2,048 MB recommended maximum | [S240] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Longest silent gap while loading | No more than 1 s without a visible change on any device; the indicator animated on the compositor; progress counted in manifest items | On a slow phone this may force finer splitting and all decode work into workers |
| GPU-resident bytes for one scene | 512 MiB or less on desktop; 256 MiB or less on a mid-range phone | iOS caps are not published; WebKit can kill a page with no warning event |
| Draw calls a frame | 1,000 or fewer on desktop; 200 or fewer on a phone | WebGPU costs less CPU per draw than WebGL, so these leave headroom |
| Triangles a frame | 3M or fewer on desktop; 750k or fewer on a phone | A Quest 2 figure is a native-app proxy, not a browser measure |
| Bytes before the first frame | 20 MB or less on desktop; 10 MB or less on a phone | First-frame assets must be low mips or low LODs |

**What follows for any browser scene:** a scene budget of 2 GB is at or above the whole-page memory that a WebKit engineer gives for iOS Safari, so it cannot work as a phone budget, and on a desktop it is too loose to catch a regression [synthesis].


### 1.10 Common claims, checked against the sources

Each row is a claim that circulates in guides to this work. The verdict uses four words: confirmed, partly (true with limits),
unsupported (no source states it) and wrong (a source contradicts it).

| # | Claim | Verdict | What the sources say |
| --- | --- | --- | --- |
| 1 | Epic says "Avoid ambient lighting!" and a good scene "should look flat and boring in the Unlit view mode" | Partly | Both quotes are exact. The first is about a constant ambient term (the ambient cubemap), not fill lights; the same section wants dark areas "not completely black". The second is about albedo: mid values near 0.5 let light show, dark values near 0.08 hide it |
| 2 | Never fix a brightness shortfall by raising the fill | Partly | Safe only if "fill" means a constant, unoccluded term. Motivated fill and bounce lights, shaped and without specular, are standard practice (Naughty Dog, Rockstar, Infinity Ward) |
| 3 | Naughty Dog bakes a GI baseline, paints ambient shadows, sculpts lights by hand, blocks the sky indoors and puts area lights outside windows | Confirmed | Lead level lighting artist, 2020: "quite often", not always; painting ambient shadows is described for exteriors |
| 4 | A light map that stores colour only cannot be bent by a normal map; store a direction | Confirmed, with limits | Only the directional part follows the normal map; direct light can stay live instead; directions break at shadow edges |
| 5 | Unreal treats distance-field AO as the default remedy for floating props | Unsupported (overstated) | No Epic page calls distance-field AO the default. Epic presents it as sky-light shadowing for movable meshes that also works with precomputed lighting; static props are grounded by precomputed lighting, plus contact shadows. No source contradicts the claim; it only goes further than the sources |
| 6 | A 3.6 cm light-map texel is a soft room | Partly | Dense for indirect light (Unity's default is 2.5 cm, Frostbite uses 25 to 50 cm); it blurs only baked shadow edges and contact bands under about 7 cm |
| 7 | An 18% grey patch should land at 43 to 52 IRE (source: a camera maker's FAQ) | Wrong as sourced | The FAQ gives no IRE for 18% grey; ARRI says mid-grey "isn't standardized" (40 to 50% in sources). In a game it depends on the tone curve: 35% to 50% of the sRGB range |
| 8 | A scene that reads at three values in blockout survives production | Partly | Studios check values early (Naughty Dog, Valve); no source names "three" or shows the read survives |
| 9 | Close with a blind test: at least one artist must fail to tell the render from the reference | Wrong | With three guessing artists, the chance that one "fails" is 87.5%. A formal test needs at least 15 observers (ITU-R BT.500), and BT.500 says observers should not have been involved in developing the system under test, so the artists who built the scene do not count. BT.500 is a television method, used here by analogy. An AI concept is not a photograph |
| 10 | Restrained post: grain 0.1 to 0.2, aberration 0.1 to 0.2, vignette 0.1 to 0.3 | Unsupported | Unitless engine slider values that mean different things in each engine; they do not transfer |
| 11 | Bloom so that the same share of pixels glows as in the picture | Unsupported | Bloom is a spread of light from each bright point (a point-spread function), not a pixel share |
| 12 | Albedo for a non-metal sits between 30 and 240 sRGB | Partly | 30 to 240 is Adobe's tolerant band; Lagarde gives 50 to 240 and later 50 to 243; Unity's validator uses 50 to 243 sRGB for non-metals |
| 13 | Uniform roughness is the strongest "game" signal | Unsupported | No source ranks roughness first; the primary sources put lighting first |
| 14 | Real scans first for every photoreal class; or generated and procedural first | Partly, both | Studios choose by class: scans for natural, irregular surfaces (stone, rock, bark, rough timber); procedural for patterned man-made layouts, often with scanned material inside; wear as procedural masks over scanned imperfection layers |
| 15 | A 2048 map over a 0.5 m detail tile (about 4,000 px/m) is where the micro shadows live | Unsupported | "Micro shadows" is a shading term from AO and light angle; at a 2 m camera such a map is sampled two to three mip levels down |
| 16 | A colour chart passes at a mean Delta E 2000 under 2 and a maximum under 5 | Unsupported | Stricter than a "very good" real camera; split it into a colour-pipeline test and a lit-material test |
| 17 | Cluster related items, repeat irregularly, keep negative space, put debris where it would fall (source: "Teardown Atlas") | Confirmed in substance | The source is an AI-written aggregator by its own statement; cite The Level Design Book and the studio talks instead |
| 18 | Keep 40 to 60% of the main route clear | Unsupported | No game or architecture source; published clearances are widths in metres |
| 19 | Per 100 m²: 4 to 8 hero props, 25 to 40 midground, 60 to 120 clutter, 6 to 10 story clusters | Unsupported | No studio publishes counts; "hero" props are rare by definition |
| 20 | Count silhouette events in the 0 to 5, 5 to 20 and beyond 20 m bands | Unsupported as stated | Detail does fall with distance, but fixed bands do not fit every space: nothing in a 12 m room is 20 m away, and a canyon starts there |
| 21 | Place objects by solving each one's place from its pixel in the concept | Partly | Matching a camera to the concept for blockout is common; no source solves each prop from its pixel, and a generated picture can contradict itself |
| 22 | A decoded map set is about 4, 17 and 67 MB at 512, 1024 and 2048 | Partly | Matches three uncompressed RGBA8 maps; four times too high for textures kept compressed on the GPU |
| 23 | No silent loader gap over about 1 s on desktop and 2 s on a phone | Partly | 1 s has a source (Nielsen); nothing supports a looser 2 s on phones |
| 24 | Never put a multi-megabyte payload in JSON or base64: the parse blocks the drawing thread | Partly | The rule is right, the reason is wrong: the parse is fast (14 to 16 ms for 84 MB on a fast desktop). Decoding is slow with atob loops (82 to 95 ms) and very slow with Uint8Array.from and a callback (about 2 s); Uint8Array.fromBase64 takes about 10 ms; the copies cost memory |
| 25 | A directional light map costs twice an rgb8 radiance | Partly | Unity's 2017.4 and 2018.4 manuals say directional mode "uses twice as much texture memory as Non-directional mode". That holds only when both use the same bytes a texel |
| 26 | 1,024 px/m at the closest play distance is the published starting figure; 512 mid, 1,024 hero, spread within 1.3 times (sources: a CryEngine page and an AI-3D vendor's blog) | Wrong (first part); partly (tiers); unsupported (1.3 times) | The only studio figure is Crytek's: 512 texels/m for most assets in Crysis 3 and Ryse, heroes higher. 1,024 comes from a tool manual, a portfolio scene and the vendor blog. Engines check density in steps of 2 (one mip). Density is fixed on the asset; distance sets the screen's pixels per metre |
| 27 | Props within 5 m get three LODs and a shadow proxy; 5 to 20 m two; beyond 20 m an impostor | Unsupported | Engines switch detail levels by screen size, or distance with object size; a fixed distance ignores the size of the object and the lens |
| 28 | 40 to 80 decals per 100 m², half grime, a third wear | Unsupported | No density per area is published; DOOM 2016 allows 4,000 decals per view and usually shows 1,000 or fewer |
| 29 | A tiled photograph shows as a patchwork on a curved surface; procedural material in object coordinates is right for planking, coursing and cloth | Partly | Repetition is real; studios map tiling and trim materials at real-world scale and break repeats with vertex-colour layers, height blends, decals or world-aligned projection, not runtime procedural materials |
| 30 | px/m = 2 / smallest readable feature | Partly | Matches the two-samples-per-feature rule, but ignores the screen: the GPU shows about one texel per screen pixel, and block compression needs 3 to 4 texels for a crisp edge |


## 2. Assumptions to test before the work depends on them

A scene plan rests on a few assumptions that cost much to discover late. Each
test takes at most half a day and needs no paid generation. All the pass lines
in this section are [synthesis].

### 2.1 The engine's lights and the path tracer agree in physical units

Live lights, baked light and a path-traced reference can share one unit only
if the falloff and the conversion agree. A cut-off range or an uncalibrated
unit breaks both.

*Test.* Put one point light of known output over a white, matte plane. Draw it
in the engine (tone curve off, fixed exposure) and in the path tracer, at five
distances inside the light's range.

*Pass.* One constant fits all five distances within 1/6 stop, and the falloff
exponent is 2 plus or minus 0.1 inside the range.

### 2.2 The concept's light is a target that real lights can reach

A generated or painted concept holds painted pools, glows and dark corners. It
can hold more or less local contrast than its lamps, sun or sky can give, and
two pictures of one view can differ by more than half a display stop. A fall
toward the picture's edge can be a painted vignette: fit the luminance against
the radial distance to see it.

*Test.* Collect 20 to 30 photographs of comparable places in the same light,
with a licence that permits the use. Set the region bands on half of them.
Then run the same tool over the other half, every concept view, a known flat
render and a path-traced frame of the planned lights. Mask the sky, doorways
and windows, because the brightest 5% of a frame follows them.

*Pass.* The bands hold at least 80% of the held-out photographs and every
concept view, and they refuse the flat render. If the concept sits outside the
photographs' range, take the bands from the photographs and record the
departure.

### 2.3 Each concept view can be framed inside the built space

A light gate can block only on matched framing. If no camera can stand where
the concept's camera stood, that view can be judged only by whole-frame
numbers, which mostly measure the framing.

*Test.* Solve each concept's camera from its lens and its straight lines, and
check that the standing point is inside the space and inside the play camera's
limits.

*Pass.* Every judged view has a standing point, with its lens within 5
degrees. If a view fails, the author picks a new framing first.

### 2.4 Which part of a gap is light and which is material

The two are linked: a bright, saturated floor raises the bounce of the whole
scene. Bake a grey preview with every surface at sRGB 128 and the planned
lights, and draw it in the engine and in the path tracer. Grey against grey
shows whether the engine's light path or the light plan makes the scene flat.
Ratios within one surface depend little on albedo, so if the grey frame is as
flat as the textured one, the light makes the flatness.

Then put a material swatch on the calibration board under the test light and
compare its lightness with the path-traced frame. A gap of more than 1/2 stop
means that the colour path (encoding, tone curve or exposure) is off, not the
material.

### 2.5 The frame time is a measurement

Frame intervals capped by the display's refresh rate hide the cost. Measure
GPU time with timestamp queries, or the frame time with the cap off, over five
runs, and report the median and the spread.


## 3. Picture measures

Each number has one definition. The skill's measuring script implements them,
and its golden set lets another implementation prove that it agrees.

| Measure | Definition |
| --- | --- |
| Working image | Resized with Lanczos to 1280 px wide, own aspect; sRGB decoded to linear; Y is Rec. 709 luminance; L*, a*, b* are CIELAB (D65) |
| Display stops | Powers of two (log2) in displayed luminance: the pixel decoded from sRGB, after the renderer's tone curve, grade and vignette. They are not scene light, and in the dark end they exaggerate scene ratios |
| L* percentiles, near-black, near-white | Percentiles of L*; share of pixels with L* < 10 and L* > 90 |
| Mid-band median L* | Median L* of the band from 20% to 80% of the frame height |
| Key-to-median ratio | Y blurred by a Gaussian of sigma 2% of the width; 95th percentile over the median, in display stops. Report only: it ignores where the light is, and a doorway or the sky can set it |
| Light spread | The same blurred Y (2% and 5%); 10th to 90th and 5th to 95th percentile ratios, in display stops |
| Shadow depth | 2% blurred Y; median over the 5th percentile, in display stops |
| Texture contrast | SD of log2(Y / Y blurred at 2%) over pixels whose blurred L* is 10 or more; the robust SD (1.4826 times the median absolute deviation) is reported |
| Light-source warm | L* > 70, C* > 15, hue 30 to 90 degrees. For concepts only: in renders it also catches lit warm materials, so a render's source share comes from the engine's emissive mask |
| Warm surface | L* 20 to 70, C* > 15, hue 30 to 90 degrees |
| Display stops against the focal surface | Median displayed luminance of a named region over that of the lit focal surface |
| Lens | Vanishing points of straight edges (RANSAC); focal length from two orthogonal horizontal points; checked on renders of known lens to about 5 degrees |

Three cautions apply [synthesis]:

- A concept is a reference for relative structure on matched framing only. The
  focal surface can have another colour in each concept view, which moves every
  number that is read against it.
- Gates use region measures on matched framing. On other framing, report and
  do not block.
- Each band needs a negative control that must fail (a known flat render) and
  a positive control that must pass (a path-traced frame of the planned
  lights, or a photograph of a comparable place).

## Appendix A. Sources

Section 1 cites these sources by number, in the order of first citation. The tag
is the evidence class. Where a link blocked automated clients or was down on
2026-12-01, the entry says so and gives an archived copy where one exists.

- [S1] Ian Milham (EA), Playmakers podcast, "Aligning game chi on Dead Space and Battlefield". <https://www.playmakerspodcast.com/episode/aligning-game-chi-on-deadspace-battlefield-with-ian-milham>; accessed 2026-12-01. [primary]
- [S2] Pangilinan and Nakata (Naughty Dog), "Cinematic Environment Production for Uncharted 4", GDC 2017, talk transcript and Q&A. <https://www.youtube.com/watch?v=bEIX-EQNZuQ>; <https://www.gdcvault.com/play/1024310/Art-Direction-Bootcamp-Cinematic-Environment>; accessed 2026-12-01. [primary]
- [S3] Blake Rubashow (Guerrilla Games, senior quest designer), "Knocking on Death's Door: Designing a New Bunker for Horizon Forbidden West", GDC 2022, transcript. <https://www.youtube.com/watch?v=KxcXUYx3eLQ>; accessed 2026-12-01. [primary]
- [S4] 80.lv, "Making Locations for Cyberpunk 2077" (Treehouse Ninjas creative director). <https://80.lv/articles/making-locations-for-cyberpunk-2077>; accessed 2026-12-01. [practitioner]
- [S5] Tate Mosesian (Naughty Dog), interview, GamesBeat, 2016, "How Uncharted 4's artists created their amazing landscapes". <https://gamesbeat.com/how-uncharted-4s-artists-created-their-amazing-landscapes/2/>; accessed 2026-12-01; blocks automated clients; no archived copy found; read from a search-engine copy of the same page. [primary]
- [S6] Daniel Wewerinke (Guerrilla Games), "Relic Ruins: Creating Environmental Puzzles", GDC 2024 slides. <https://www.guerrilla-games.com/media/Team/Daniel%20Wewerinke%20-%20GDC24%20-%20Relic%20Ruins%20-%20Creating%20Environmental%20Puzzles.pdf>; accessed 2026-12-01. [primary]
- [S7] 80.lv, "Interview: How Cyberpunk 2077's Night City Was Built Almost Entirely by Hand" (CD Projekt Red art directors). <https://80.lv/articles/interview-how-cyberpunk-2077-s-night-city-was-built-almost-entirely-by-hand>; accessed 2026-12-01. [primary]
- [S8] Miriam Bellard (Rockstar North), "Environment Design as Spatial Cinematography", GDC 2019; read through a published Chinese transcript. <https://gdcvault.com/play/1025736/Environment-Design-as-Spatial-Cinematography>; <http://www.gamelook.com.cn/2022/06/486184/>; accessed 2026-12-01. [secondary (third-party transcript of a primary talk; the talk was not watched)]
- [S9] Raphaël Lacoste (Ubisoft), interview, "Assassin's Creed: the origins of art", iamag. <https://www.iamag.co/assassins-creed-the-origins-of-art-exclusive-interview-with-artistic-director-raphael-lacoste/>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20231210050337/https://www.iamag.co/assassins-creed-the-origins-of-art-exclusive-interview-with-artistic-director-raphael-lacoste/>. [primary]
- [S10] Jacques-Belletête (Eidos Montréal, Deus Ex: Human Revolution art director), quoted from his blog on level-design.org. <https://level-design.org/?p=1665>; accessed 2026-12-01. [primary via secondary]
- [S11] Paradox forum, "Development Diary #4: Creating Vampiric Concepts in Unreal" (The Chinese Room, Bloodlines 2). <https://forum.paradoxplaza.com/forum/threads/development-diary-4-creating-vampiric-concepts-in-unreal.1606189/>; accessed 2026-12-01. [primary]
- [S12] Hytale blog, "The creation of a new point of interest for Adventure Mode", 2019. <https://hytale.com/news/2019/3/the-creation-of-a-new-point-of-interest-for-adventure-mode>; accessed 2026-12-01. [primary]
- [S13] Uses of "beauty corner": Jakob Gavelli, ArtStation portfolio; GDKeys production glossary. <https://jakobgavelli.artstation.com/projects/3ER2ag>; <https://gdkeys.com/game-development-process/>; accessed 2026-12-01. [practitioner]
- [S14] Meta, VR developer guide, "Art pre-production". <https://developers.meta.com/vr/design/art-preproduction/>; accessed 2026-12-01. [practitioner (platform guide)]
- [S15] noclip, "The Making of Horizon Zero Dawn" (documentary). <https://www.youtube.com/watch?v=h9tLcD1r-6w>; accessed 2026-12-01. [primary]
- [S16] VSQUAD, interview with Hermanrud, former Bungie art director, on AAA game art production leadership. <https://vsquad.art/blog/expert-interviews/aaa-game-art-production-leadership/>; accessed 2026-12-01. [practitioner]
- [S17] SimsVIP, a fan site, relaying a tweet by Maxis producer Graham Nardone on Art Lock (The Sims 4 Laundry Day Stuff), 19 October 2017; in the tweet, Art Lock comes after Alpha and before Beta. <https://simsvip.com/2017/10/19/heres-objects-coming-sims-4-laundry-day-stuff/>; accessed 2026-12-01. [primary (producer tweet, via fan site)]
- [S18] Game Dev Producer, "How to build a game development roadmap". <https://gamedevproducer.com/posts/how-to-build-a-game-development-roadmap/>; accessed 2026-12-01. [practitioner]
- [S19] Game Developer magazine, February 2011 (postmortem). <https://media.gdcvault.com/GD_Mag_Archives/GDM_February_2011.pdf>; accessed 2026-12-01. [primary]
- [S20] Epic Games, "Data Validation in Unreal Engine". <https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S21] Unity Manual, Material Validator: "validate" page (6000.2) and window reference (6000.3). <https://docs.unity3d.com/6000.2/Documentation/Manual/material-validator-validate.html>; <https://docs.unity3d.com/6000.3/Documentation/Manual/MaterialValidator.html>; accessed 2026-12-01. [primary]
- [S22] Raphael Garcia, technical artist portfolio, asset validation for Tides of Tomorrow (THQ Nordic). <https://raphaelgarcia.dev/project/tides-of-tomorrow/>; accessed 2026-12-01. [practitioner]
- [S23] Burgess and Purkeypile (Bethesda), "Skyrim's Modular Approach to Level Design", GDC 2013, transcript. <http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html>; accessed 2026-12-01. [primary]
- [S24] 80.lv, "Learning Lighting for Video Games", interview with Gabe Betancourt (Naughty Dog), 2017. <https://80.lv/articles/learning-lighting-for-video-games>; accessed 2026-12-01. The statements cited are the artist's own rules ("One rule of thumb I like to use"), not Naughty Dog policy. [primary (for the person)]
- [S25] Ding (Naughty Dog), "In-Game and Cinematic Lighting of The Last of Us", GDC 2014 (talk not opened), and a practitioner commentary on its slides. <https://gdcvault.com/play/1020475/In-Game-and-Cinematic-Lighting>; <https://www.youtube.com/watch?v=2OBTIFS0PdE>; accessed 2026-12-01. [practitioner (commentary; the primary talk was not opened)]
- [S26] Robert Yang, "GDC 2018: How To Light A Level, slides and transcript" (Level Design Workshop with David Shaver, Naughty Dog); an educator's own workshop talk, not a studio's practice. <https://www.blog.radiator.debacle.us/2018/03/gdc-2018-how-to-light-level-slides-and.html>; accessed 2026-12-01. [practitioner]
- [S27] Ong, "Abandoned Shinjuku Station: Modular Approach to Level Art", 80.lv. <https://80.lv/articles/005cg-001agt-abandoned-shinjuku-station-modular-approach-to-level-art>; accessed 2026-12-01. [practitioner]
- [S28] Vo, "Creating Abandoned Tram in Fall", 80.lv. <https://80.lv/articles/creating-abandoned-tram-in-fall-with-maya-substance-3d-unreal-engine>; accessed 2026-12-01. [practitioner]
- [S29] The Level Design Book, "Metrics". <https://book.leveldesignbook.com/process/blockout/metrics>; accessed 2026-12-01. [practitioner]
- [S30] Määttä (Remedy), "GDC 2002: Realistic Level Design in Max Payne", Game Developer. <https://www.gamedeveloper.com/design/gdc-2002-realistic-level-design-in-i-max-payne-i->; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20240621133212/https://www.gamedeveloper.com/design/gdc-2002-realistic-level-design-in-i-max-payne-i->. The "1 cm on the floor" line is an architecture-school rule of thumb that the talk repeats, not a Remedy finding. [primary; practitioner for the rule of thumb]
- [S31] Krivelis, "The Yard: 3D Environment Breakdown", 80.lv. <https://80.lv/articles/the-yard-3d-environment-breakdown>; accessed 2026-12-01. [practitioner]
- [S32] Bogaert, "A Stylized UE 5 Environment", 80.lv. <https://80.lv/articles/a-stylized-ue-5-environment-material-creation-particles-techniques>; accessed 2026-12-01. [practitioner]
- [S33] BlenderNation, "Behind the Scenes: Simon Stålenhag's Parking Lot Scene", 2020. <https://www.blendernation.com/2020/10/30/behind-the-scenes-simon-stalenhags-parking-lot-scene/>; accessed 2026-12-01. [practitioner]
- [S34] The Level Design Book, "Composition". <https://book.leveldesignbook.com/process/blockout/massing/composition>; accessed 2026-12-01. [practitioner]
- [S35] US Access Board, ADA guide chapter 3, "Clear floor or ground space and turning space"; 2010 ADA Standards 403.5.1 (code copy). <https://www.access-board.gov/ada/guides/chapter-3-clear-floor-or-ground-space-and-turning-space>; <https://www.corada.com/documents/2010ADAStandards/403-5-1>; accessed 2026-12-01. [primary (code copy; values from search excerpts)]
- [S36] GSA, "Circulation: Defining and Planning" (through WBDG); BOMA, "Livable Space: How Dense Is Too Dense". <https://www.wbdg.org/FFC/DOD/UFC/600SERIES/RESOURCES/Circulation_-_Defining_and_Planning.pdf>; <https://boma.org/wp-content/uploads/2024/08/LivableSpace_HowDenseIsTooDense.pdf>; accessed 2026-12-01. [unverified until the PDFs are opened (figures from search excerpts)]
- [S37] Nexus Network Journal (Springer), on Palladio's room proportions, Four Books I.XXI. <https://link.springer.com/article/10.1007/s00004-022-00592-1>; accessed 2026-12-01. [primary text through a scholarly source (search excerpt)]
- [S38] Howarth Timber, "UK Door Sizes". <https://www.howarth-timber.co.uk/help-advice/uk-door-sizes>; accessed 2026-12-01. [vendor]
- [S39] UK Educational Furniture, "How To Choose Classroom Table & Chair Heights" (BS EN 1729 sizes). <https://www.ukeducationalfurniture.co.uk/news/information/how-to-choose-classroom-table-and-chair-heights/>; accessed 2026-12-01. [vendor]
- [S40] Burgess and Purkeypile (Bethesda), "Fallout 4's Modular Level Design", GDC 2016, slides and video. <https://www.slideshare.net/slideshow/gdc-2016-modular-level-design-of-fallout-4/59770460>; <https://www.youtube.com/watch?v=QBAM27YbKZg>; <https://gdcvault.com/play/1023202/-Fallout-4-s-Modular>; accessed 2026-12-01. [primary]
- [S41] 80.lv interviews with Naughty Dog environment artists Anthony Vaccaro and Andrés Rodriguez (Uncharted 4). <https://80.lv/articles/environment-art-tips-from-anthony-vaccaro>; <https://80.lv/articles/andres-rodriguez-environment-art-interview>; accessed 2026-12-01. [primary (artist interviews)]
- [S42] Gasperin (Arkane), "Modular Design in Dishonored 2", 80.lv. <https://80.lv/articles/modular-design-in-dishonored-2>; accessed 2026-12-01. [primary (artist interview)]
- [S43] Gombart (Arkane), "Asset & Material Production in Dishonored 2", 80.lv. <https://80.lv/articles/asset-material-production-in-dishonored-2>; accessed 2026-12-01. [primary (artist interview)]
- [S44] Morten Olsen (Insomniac), "The Ultimate Trim: Texturing Techniques of Sunset Overdrive", GDC 2015, session and slides. <https://gdcvault.com/play/1022323/The-Ultimate-Trim-Texturing-Techniques>; <https://media.gdcvault.com/gdc2015/presentations/Olsen_Morten_TheUltimateTrim.pdf>; accessed 2026-12-01. [primary]
- [S45] Practitioner trim layouts: rbfx modular-assets (GitHub); Lazzaro, Ultimate Trim study, 80.lv. <https://github.com/rbfx/modular-assets>; <https://80.lv/articles/001agt-ultimate-trim-animated-forcefield-material-study>; accessed 2026-12-01. [practitioner]
- [S46] CryEngine 5 manual, "Texels Per Meter", and the CryEngine 3 version; the 512 texels-per-metre quote is on the first page (the CryEngine 3 page downloaded only in part and did not show it). <https://www.cryengine.com/docs/static/engines/cryengine-5/categories/23756816/pages/25535458>; <https://cryengine.com/docs/static/engines/cryengine-5/categories/23756816/pages/52199429>; <https://cryengine.com/docs/static/engines/cryengine-3/categories/1114113/pages/21267831>; accessed 2026-12-01. [primary]
- [S47] Epic Games, "Setting Up Automatic LOD Generation" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/WorkingWithContent/Types/StaticMeshes/HowTo/AutomaticLODGeneration/>; accessed 2026-12-01. [primary]
- [S48] Laurie Durand (Ubisoft, For Honor), "Environment Design for AAA Games", 80.lv. <https://80.lv/articles/environment-design-for-aaa-games-with-laurie-durand>; accessed 2026-12-01. [primary (artist interview)]
- [S49] Maxon, Cinema 4D manual, "Texel Density". <https://help.maxon.net/c4d/en-us/Content/html/Texel_Density.html>; accessed 2026-12-01. [vendor]
- [S50] Renault, "Building a Victorian Manor: modular elements, texel density, lighting", 80.lv. <https://80.lv/articles/building-a-victorian-manor-modular-elements-texel-density-lighting>; accessed 2026-12-01. [practitioner]
- [S51] Intel, "Modular Concepts for Game and Virtual Reality Assets". <https://www.intel.com/content/dam/develop/external/us/en/documents/modularityforgames.pdf>; accessed 2026-12-01. [practitioner]
- [S52] Tripo3D blog, "What is UV unwrapping" and "Smart mesh auto UV unwrap best practices". <https://www.tripo3d.ai/blog/what-is-uv-unwrapping>; <https://www.tripo3d.ai/blog/explore/smart-mesh-auto-uv-unwrap-best-practices>; accessed 2026-12-01. [vendor (weak: no sources, sells 3D generation)]
- [S53] Epic Games, "Building Texture Streaming Data in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/building-texture-streaming-data-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S54] Ian London, "Modular level kit geometry". <https://ianlondon.github.io/posts/modular-level-kit-geometry/>; accessed 2026-12-01. [practitioner]
- [S55] Khronos, Vulkan specification, chapter "Textures" (scale factor and LOD operation). <https://docs.vulkan.org/spec/latest/chapters/textures.html>; accessed 2026-12-01. [primary]
- [S56] Epic Games, UDK, "Unwrapping UVs for Lightmaps". <https://docs.unrealengine.com/udk/Three/LightMapUnwrapping.html>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20250803173811/https://docs.unrealengine.com/udk/Three/LightMapUnwrapping.html>. [primary]
- [S57] Unity Manual (6000.4), "Lightmap UVs settings reference" and "Lightmapping settings reference". <https://docs.unity3d.com/6000.4/Documentation/Manual/LightingGiUvs-Reference.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/Lightmaps-reference.html>; accessed 2026-12-01. [primary]
- [S58] Unity Scripting API, LightingSettings.lightmapResolution (2022.1 and 2022.3); Unity Manual, "Lighting Settings Asset" (2023.2); Unity Manual, "Enlighten" (2018.2). <https://docs.unity3d.com/2022.1/Documentation/ScriptReference/LightingSettings-lightmapResolution.html>; <https://docs.unity3d.com/2022.3/Documentation/ScriptReference/LightingSettings-lightmapResolution.html>; <https://docs.unity3d.com/2023.2/Documentation/Manual/class-LightingSettings.html>; <https://docs.unity3d.com/2018.2/Documentation/Manual/GI-Enlighten.html>; accessed 2026-12-01. [primary]
- [S59] Epic Games, "Generating Lightmap UVs in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/generating-lightmap-uvs-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S60] Megascans surface metadata: Fab listing and JSON schema. <https://www.fab.com/listings/fc44fa07-c010-42c4-bd86-44c8f794208f>; <https://gist.github.com/kamilwaheed/b324ed9637c7a6599650>; accessed 2026-12-01. [primary (vendor metadata)]
- [S61] Polycount, "Feedback for Megascans" thread. <https://polycount.com/discussion/175239/feedback-for-megascans>; accessed 2026-12-01. [practitioner]
- [S62] Heitz and Neyret, "High-Performance By-Example Noise using a Histogram-Preserving Blending Operator", HPG 2018. <https://dl.acm.org/doi/10.1145/3233304>; accessed 2026-12-01. [primary]
- [S63] Epic Games, "Texturing Material Functions" (WorldAlignedTexture, DetailTexturing). <https://dev.epicgames.com/documentation/unreal-engine/texturing-material-functions-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S64] Neubelt and Pettineo (Ready at Dawn), "Crafting a Next-Gen Material Pipeline for The Order: 1886", SIGGRAPH 2013, course notes and follow-up. <https://blog.selfshadow.com/publications/s2013-shading-course/rad/s2013_pbs_rad_notes.pdf>; <https://therealmjp.github.io/posts/siggraph-follow-up/>; accessed 2026-12-01. [primary]
- [S65] Brinck and Tang (Naughty Dog), "The Technical Art of The Last of Us Part II", SIGGRAPH 2020 Advances (slide and speaker-note text). <https://advances.realtimerendering.com/s2020/NaughtyDog_TechArt_TLOU2-final.pptx>; accessed 2026-12-01. [primary]
- [S66] Sousa and Geffroy (id Software), "The Devil is in the Details: idTech 666", SIGGRAPH 2016; read through a transcription, the Doom Wiki and a frame study. <https://advances.realtimerendering.com/s2016/Siggraph2016_idTech6.pdf>; <https://present5.com/the-devil-is-in-the-details-idtech-666/>; <https://doomwiki.org/wiki/Id_Tech_6>; <https://www.adriancourreges.com/blog/2016/09/09/doom-2016-graphics-study/>; accessed 2026-12-01. The Doom Wiki blocks automated clients; archived copy at <https://web.archive.org/web/20260720193139/https://www.doomwiki.org/wiki/Id_Tech_6>. The limit of 256 decals per cluster is from Courrèges's frame study, not the id talk. [primary (read through a transcription); practitioner for the cluster limit]
- [S67] Epic Games, "Using Mesh Decals" and "Decal Materials" in Unreal Engine. <https://dev.epicgames.com/documentation/en-us/unreal-engine/using-mesh-decals-in-unreal-engine>; <https://dev.epicgames.com/documentation/en-us/unreal-engine/decal-materials-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S68] Unity Manual (6000.4), "LOD Group". <https://docs.unity3d.com/6000.4/Documentation/Manual/class-LODGroup.html>; accessed 2026-12-01. [primary]
- [S69] CryEngine 3 manual, "Asset Performance Guidelines". <https://www.cryengine.com/docs/static/engines/cryengine-3/categories/1114113/pages/1310836>; accessed 2026-12-01. [primary]
- [S70] Guerrilla Games (Valient), "Taking Killzone Shadow Fall Image Quality into the Next Generation", GDC 2014. <https://www.guerrilla-games.com/media/News/Files/GDC2014_Valient_Killzone_Graphics.pdf>; accessed 2026-12-01. [primary]
- [S71] Epic Games, "Impostor Baker Plugin in Unreal Engine". <https://dev.epicgames.com/documentation/en-us/unreal-engine/impostor-baker-plugin-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S72] Radiator Blog, "Bevels in video games", 2017 (a summary of the Insomniac talk). <https://www.blog.radiator.debacle.us/2017/07/bevels-in-video-games.html>; accessed 2026-12-01. [practitioner]
- [S73] Polycount wiki, "Face weighted normals" and "Normal Map Modeling". <https://wiki.polycount.com/wiki/Face_weighted_normals>; <https://wiki.polycount.com/wiki/Normal_Map_Modeling>; accessed 2026-12-01. The first page was down on 2026-12-01; archived copy at <https://web.archive.org/web/20260113201021/http://wiki.polycount.com/wiki/Face_weighted_normals>. [practitioner]
- [S74] Resenberger-Loosmann, "Creating Assets within the Mid-Poly Workflow in UE5", 80.lv. <https://80.lv/articles/creating-assets-within-the-mid-poly-workflow-in-ue5>; accessed 2026-12-01. [practitioner]
- [S75] Guerrilla Games (Valient), "Killzone Shadow Fall Demo Postmortem", 2013. <https://www.guerrilla-games.com/media/News/Files/Valient_Killzone_Shadow_Fall_Demo_Postmortem.pdf>; accessed 2026-12-01. [primary]
- [S76] Unreal Engine forum, "Build lighting info: lightmap density rendering options" (editor defaults). <https://forums.unrealengine.com/t/build-lighting-info-lightmap-density-rendering-options/39195>; accessed 2026-12-01. [practitioner]
- [S77] Edmund Optics, application notes "Resolution" and "Sensors and Lenses". <https://www.edmundoptics.com/knowledge-center/application-notes/imaging/resolution/>; <https://www.edmundoptics.com/knowledge-center/application-notes/imaging/sensors-and-lenses/>; accessed 2026-12-01. [vendor (technical note)]
- [S78] Hamilton and Brown (EA DICE), "Photogrammetry and Star Wars Battlefront", GDC 2016, slides and notes. <https://ia600502.us.archive.org/9/items/GDC2016Brown2/GDC2016-Brown-2.pdf>; <https://www.slideshare.net/slideshow/photogrammetry-and-star-wars-battlefront/60185500>; <https://gdcvault.com/play/1023272/Photogrammetry-and-Star-Wars-Battlefront>; accessed 2026-12-01. [primary]
- [S79] Poznanski (The Astronauts), "Visual Revolution of The Vanishing of Ethan Carter", 2014. <https://www.theastronauts.com/2014/03/visual-revolution-vanishing-ethan-carter/>; accessed 2026-12-01. [primary]
- [S80] Heijmans (Unity), "Book of the Dead: Quixel, wind, scene building and content optimization tricks", 2018. <https://unity.com/blog/industry/book-of-the-dead-quixel-wind-scene-building-and-content-optimization-tricks>; accessed 2026-12-01. [primary]
- [S81] 80.lv, "Quixel's Rebirth: Making a Real-Time Photorealistic Cinematic", 2019. <https://80.lv/articles/003qxl-quixels-rebirth-making-a-real-time-photorealistic-cinematic>; accessed 2026-12-01. [practitioner and vendor (Quixel staff on their own library)]
- [S82] Adobe blog, "Remedy Entertainment's environment art technology and workflow in Alan Wake 2", 2024. <https://blog.adobe.com/en/publish/2024/08/07/remedy-entertainments-environment-art-technology-workflow-alan-wake-2>; accessed 2026-12-01. [practitioner, on a vendor's site]
- [S83] Adobe Substance magazine, "Mood and Realism in Hitman 3", 2021. <https://www.adobe.com/products/substance3d/magazine/mood-and-realism-in-hitman-3.html>; accessed 2026-12-01. [practitioner, on a vendor's site]
- [S84] 80.lv, "Stefan Groenewoud on Good Material Design", 2016. <https://80.lv/articles/stefan-groenewoud-on-good-material-design>; accessed 2026-12-01. [practitioner]
- [S85] 80.lv, "Working on Horizon Forbidden West as a Technical Artist", 2022. <https://80.lv/articles/working-on-horizon-zero-dawn-as-a-technical-artist>; accessed 2026-12-01. The address says "horizon-zero-dawn", but the article is about Forbidden West. [primary (artist interview)]
- [S86] Unity, "Unity Photogrammetry Workflow", 2017. <https://unity3d.com/files/solutions/photogrammetry/Unity-Photogrammetry-Workflow_2017-07_v2.pdf>; accessed 2026-12-01. [primary]
- [S87] Pavlov (Unity), "Book of the Dead: Photogrammetry assets, trees, VFX", 2018. <https://unity.com/blog/industry/book-of-the-dead-photogrammetry-assets-trees-vfx>; accessed 2026-12-01. [primary]
- [S88] Epic Games, "Physically Based Materials in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/physically-based-materials-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S89] Chan (Activision), "Real-World Measurements for Call of Duty: Advanced Warfare", SIGGRAPH 2015 course notes. <https://www.activision.com/cdn/research/Real_World_Measurements_for_Call_of_Duty_Advanced_Warfare.pdf>; accessed 2026-12-01. [primary]
- [S90] Sébastien Lagarde, "Feeding a physically based shading model", 2011. <https://seblagarde.wordpress.com/2011/08/17/feeding-a-physical-based-lighting-mode/>; accessed 2026-12-01. [primary]
- [S91] Lagarde, "DONTNOD physically based rendering chart for Unreal Engine 4", 2014, and its chart image. <https://seblagarde.wordpress.com/2014/04/14/dontnod-physically-based-rendering-chart-for-unreal-engine-4/>; accessed 2026-12-01. [primary]
- [S92] McDermott (Allegorithmic, now Adobe), "The PBR Guide, Part 2". <https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2>; accessed 2026-12-01. [practitioner (a tool maker's technical guide); primary for definitions]
- [S93] Unity HDRP source, PBRValidator.hlsl. <https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Runtime/Debug/PBRValidator.hlsl>; accessed 2026-12-01. [primary (source code)]
- [S94] Unity URP source, DebugDisplaySettingsMaterial.cs. <https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.universal/Runtime/Debug/DebugDisplaySettingsMaterial.cs>; accessed 2026-12-01. [primary (source code)]
- [S95] Physically Based database and its API. <https://physicallybased.info>; <https://api.physicallybased.info/materials>; accessed 2026-12-01. [secondary (a community collection of values from other sources; cite the original source for each value)]
- [S96] Freire-Lista et al., "Alpedrete granite (Spain)", Episodes, 2015, Table 3. The text read does not say whether the colour readings include specular. <https://doi.org/10.18814/epiiugs/2015/v38i2/006>; <https://digital.csic.es/bitstream/10261/118159/1/E_2015_38_1_106_Freire_Alpedrete.pdf>; accessed 2026-12-01; both refused automated clients on 2026-12-01 (empty reply, connection reset); read from a search-engine copy. [primary]
- [S97] Stone provenance study, Trinitarias Descalzas convent, Madrid (granite plinth against quarry stone). <https://dialnet.unirioja.es/descarga/articulo/6053533.pdf>; accessed 2026-12-01; down on 2026-12-01 (connection timeout); archived copy at <https://web.archive.org/web/20231114000359/https://dialnet.unirioja.es/descarga/articulo/6053533.pdf>. [primary]
- [S98] Sousa and Goncalves, "Color assessment of granitic rocks", Color Research and Application, 2011 (abstract only). <https://doi.org/10.1002/col.20681>; accessed 2026-12-01. [primary (abstract)]
- [S99] Kubovsky et al., "Surface Changes of Selected Hardwoods Due to Weather Conditions", Forests, 2018, Tables 4 to 6. Readings include specular (SCI); the samples weathered outdoors in Prague, facing south at 45°. <https://doi.org/10.3390/f9090557>; accessed 2026-12-01. [primary]
- [S100] Panek et al., "Colour Stabilization of Oak, Spruce, Larch and Douglas Fir Heartwood", Materials, 2018. <https://pmc.ncbi.nlm.nih.gov/articles/PMC6163790/>; accessed 2026-12-01. [primary]
- [S101] Chan (Sledgehammer, Activision), "Material Advances in Call of Duty: WWII", SIGGRAPH 2018 course notes. <https://advances.realtimerendering.com/s2018/MaterialAdvancesInWWII-course_notes.pdf>; accessed 2026-12-01. [primary]
- [S102] Brinck, Maximov and Jiang (Naughty Dog), "The Technical Art of Uncharted 4", SIGGRAPH 2016. <https://advances.realtimerendering.com/other/2016/naughty_dog/NaughtyDog_TechArt_Final.pdf>; accessed 2026-12-01. [primary]
- [S103] Lagarde, "Water drop 3b: Physically based wet surfaces", 2013. <https://seblagarde.wordpress.com/2013/04/14/water-drop-3b-physically-based-wet-surfaces/>; accessed 2026-12-01. [primary]
- [S104] Unity HDRP 17.7 manual, "Mask and detail maps". <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Mask-Map-and-Detail-Map.html>; accessed 2026-12-01. [primary]
- [S105] Unity HDRP manual, "Layered Lit Shader". <https://docs.unity3d.com/Packages/hdrp/manual/Layered-Lit-Shader.html>; accessed 2026-12-01. [primary]
- [S106] Adobe, Substance 3D Designer documentation, "PBR Utilities" nodes. <https://helpx.adobe.com/substance-3d-designer/substance-compositing-graphs/nodes-reference-for-substance-compositing-graphs/node-library/material-filters/pbr-utilities.html>; accessed 2026-12-01. [primary (documentation)]
- [S107] Lagarde and de Rousiers, "Moving Frostbite to Physically Based Rendering", SIGGRAPH 2014 course notes v3.2. <https://seblagarde.wordpress.com/wp-content/uploads/2015/07/course_notes_moving_frostbite_to_pbr_v32.pdf>; accessed 2026-12-01. [primary]
- [S108] Blender Manual, "Render Baking" and "Passes". <https://docs.blender.org/manual/en/latest/render/cycles/baking.html>; <https://docs.blender.org/manual/en/latest/render/layers/passes.html>; accessed 2026-12-01. [primary]
- [S109] Khronos, "Khronos PBR Neutral Tone Mapper Released", 2024; "Neutral Tone Mapping for PBR Color Accuracy", SIGGRAPH 2024 talk. <https://www.khronos.org/news/press/khronos-pbr-neutral-tone-mapper-released-for-true-to-life-color-rendering-of-3d-products>; <https://dl.acm.org/doi/fullHtml/10.1145/3641233.3664313>; accessed 2026-12-01. [primary]
- [S110] Imatest documentation, "Using Colorcheck". <https://docs.imatest.com/docs/colorcheck>; accessed 2026-12-01. A tool seller documenting its own product; the camera colour-error figures are its example. [vendor]
- [S111] Xbox Wire, "Starfield, Clutter, and the Story Behind Bethesda's Love of Junk" (Valenti, Wisnewski), 13 December 2023. <https://news.xbox.com/en-us/2023/12/13/starfield-clutter-and-the-story-behind-bethesdas-love-of-junk/>; accessed 2026-12-01. [primary]
- [S112] Rappler, interview with Erick Pangilinan, Naughty Dog art director. <https://www.rappler.com/technology/gaming/interview-naughty-dog-art-director-erick-pangilinan-tlou2/>; accessed 2026-12-01. [primary]
- [S113] Rodriguez, "Environment Storytelling in XCOM 2", 80.lv. <https://80.lv/articles/environment-storytelling-in-xcom-2>; accessed 2026-12-01. [primary]
- [S114] Smith and Worch, "What Happened Here? Environmental Storytelling", GDC 2010, speaker notes. <http://www.worch.com/files/gdc/What_Happened_Here_Web.txt>; accessed 2026-12-01. [primary]
- [S115] Ellis, "The Last of Us: Using Game Elements to Subvert Expectations", 80.lv. <https://80.lv/articles/the-last-of-us-using-game-elements-to-subvert-expectations>; accessed 2026-12-01. [primary]
- [S116] Bethesda, Starfield Creation Kit, "Clutter and Loot" (PackIns, Object Palettes). <https://starfield.creationkit.bethesda.net/Clutter_and_Loot>; accessed 2026-12-01. [primary]
- [S117] Hof, "Challenge update 3: Filling an empty space", ArtStation blog. <https://maartenhof.artstation.com/blog/6B4G/challenge-update-3-filling-an-empty-space-how-do-i-approach-this>; accessed 2026-12-01. [practitioner]
- [S118] The Level Design Book, "Environment Art". <https://book.leveldesignbook.com/process/env-art>; accessed 2026-12-01. [practitioner]
- [S119] Maribo, "Sci-Fi Environment Production", 80.lv. <https://80.lv/articles/sci-fi-environment-production-by-fredrik-maribo>; accessed 2026-12-01. [practitioner]
- [S120] 80.lv, "Gothic Temple Environment Breakdown". <https://80.lv/articles/gothic-temple-environment-breakdown>; accessed 2026-12-01. [practitioner]
- [S121] Nguyen, "Creating a Post-Apocalyptic Railway Station in Unreal Engine 5", 80.lv. <https://80.lv/articles/creating-a-post-apocalyptic-railway-station-in-unreal-engine-5>; accessed 2026-12-01. [practitioner]
- [S122] Wagner, "A Step-by-Step Guide on Recreating Venice City View in UE5", 80.lv. <https://80.lv/articles/a-step-by-step-guide-on-recreating-venice-city-view-in-ue5>; accessed 2026-12-01. [practitioner]
- [S123] Homes and Gardens, "60-30-10 rule". <https://homesandgardens.com/advice/60-30-10-rule>; accessed 2026-12-01. [vendor/weak (decor magazine, no origin given)]
- [S124] TweakTown, quoting Todd Howard (Bethesda) on the Lex Fridman podcast; the original video was not watched. <https://www.tweaktown.com/news/89740/bethesda-has-dedicated-clutter-team-that-adds-substance-and-style-to-worlds/index.html>; <https://www.youtube.com/watch?v=H9AAnV59ddE>; accessed 2026-12-01. [primary via secondary]
- [S125] 80.lv, "How Naughty Dog Created the Immersive World of The Last of Us Part II", 8 December 2020 (Mark Shoaf, lead level lighting artist, and other Naughty Dog artists); painted ambient shadows are described for exteriors. <https://80.lv/articles/how-naughty-dog-created-the-immersive-world-of-the-last-of-us-part-ii>; accessed 2026-12-01. [primary]
- [S126] Cook and Becker, "Art Directing The Last of Us Part II" (John Sweeney). <https://www.cookandbecker.com/en/article/250/art-directing-the-last-of-us-part-ii.html>; accessed 2026-12-01. [primary]
- [S127] Girardot, "Technical Challenges of Game Environment Production" (Shardbound), 80.lv. <https://80.lv/articles/technical-challenges-of-game-environment-production>; accessed 2026-12-01. [primary]
- [S128] Rosin (Arkane), "Environment Storytelling in Dishonored 2", 80.lv. <https://80.lv/articles/environment-storytelling-in-dishonored-2>; accessed 2026-12-01. [primary]
- [S129] Rife, "Key Factors in Environment Design of Lawbreakers", 80.lv. <https://80.lv/articles/key-factors-in-environment-design-of-lawbreakers>; accessed 2026-12-01. [primary]
- [S130] Game Developer, "The Witness artist reminds us to keep it simple, stupid". <https://www.gamedeveloper.com/design/-i-the-witness-i-artist-reminds-us-to-keep-it-simple-stupid>; accessed 2026-12-01. [secondary (news write-up of an artist's talk)]
- [S131] Bethesda, "Bethesda Tutorial Clutter", Creation Kit wiki (mirror). <https://ck.uesp.net/wiki/Bethesda_Tutorial_Clutter>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20240210115200/https://ck.uesp.net/wiki/Bethesda_Tutorial_Clutter>. [primary]
- [S132] Bethesda, Starfield Creation Kit, "Run Havok Sim". <https://starfield.creationkit.bethesda.net/Run_Havok_Sim>; accessed 2026-12-01. [primary]
- [S133] Blender Studio, "Sprite Fright: Set Dressing Tips". <https://studio.blender.org/blog/sprite-fright-set-dressing-tips/>; accessed 2026-12-01. [practitioner]
- [S134] Guerrilla Games, "GPU-Based Procedural Placement in Horizon Zero Dawn" (van Muijden, GDC 2017), page and slides. The slides give "500+ asset types" and "100.000+ objects in scene"; they show no footprint sizes. <https://www.guerrilla-games.com/read/gpu-based-procedural-placement-in-horizon-zero-dawn>; <https://www.guerrilla-games.com/media/News/Files/GDC2017_VanMuijden_GPUBasedProceduralPlacementInHorizonZeroDawn.pdf>; accessed 2026-12-01. [primary]
- [S135] CSDN blog, Chinese translation of the Horizon Zero Dawn procedural placement talk. <https://blog.csdn.net/u013412391/article/details/117395926>; down on 2026-12-01 (HTTP 521, the origin server is down); no archived copy found. It is the only source for the footprint sizes (large trees 6 m, bushes 1 m), which are therefore unverified. [practitioner (translation); unverified while offline]
- [S136] BeamNG documentation, "Level Validator". <https://docs.beamng.com/world_editor/windows/level_validator/>; accessed 2026-12-01. [primary (a vendor's tool documentation)]
- [S137] The Level Design Book, "Lighting". <https://book.leveldesignbook.com/process/lighting>; accessed 2026-12-01. [practitioner]
- [S138] The Level Design Book, "D6 lighting". <https://book.leveldesignbook.com/process/lighting/d6-lighting>; accessed 2026-12-01. [practitioner]
- [S139] Matthew Trevelyan Johns (Naughty Dog), "The Last of Us: Part II... The Super Stalker", ArtStation. <https://trevelyan.artstation.com/projects/68zx2N>; accessed 2026-12-01. [primary]
- [S140] Lafont, "Lighting Techniques For Different Times Of Day In Your Project", 80.lv. <https://80.lv/articles/breakdown-ue5-abandoned-observatory-cinematic-relighting-studies>; accessed 2026-12-01. [practitioner]
- [S141] Rule of odds in photography: Photography Icon; Fstoppers. <https://photographyicon.com/rule-of-odds/>; <https://fstoppers.com/landscapes/using-rule-odds-landscape-compositions-654779>; accessed 2026-12-01. [vendor/weak (blog); practitioner (photography)]
- [S142] Third-party and AI-agent placement checkers, for comparison only (Summer Engine, GodotIQ, blender-qc-audit, Crucible Grounds). <https://docs.summerengine.com/skills/verifying-scenes>; <https://godotiq.com/tools/spatial/>; <https://github.com/ELTIGA/blender-qc-audit>; <https://docs.cruciblegrounds.com/creator/validate-your-map/>; accessed 2026-12-01. [vendor/weak (unverified tools)]
- [S143] Goodson, "Asking The Legends: Lighting Art", interviews with Brian LeLeux (Rockstar), Tim Simpson, Andrew Prince (Infinity Ward), Guillaume Deschamps-Michel (Ready at Dawn) and Boon Cotter (Naughty Dog). <https://www.exp-points.com/asking-the-legends-of-lighting-art>; accessed 2026-12-01. [primary]
- [S144] Epic Games, "CPU Lightmass Global Illumination" (UE 4.27), and UDK "Lightmass". The quotes in section 1 are from the UE 4.27 page; the UDK page says "Avoid skylights!" instead. <https://docs.unrealengine.com/4.27/en-US/RenderingAndGraphics/Lightmass/>; <https://docs.unrealengine.com/udk/Three/Lightmass.html>; accessed 2026-12-01. The UE 4.27 page blocks automated clients; archived copy at <https://web.archive.org/web/20221209194657/https://docs.unrealengine.com/4.27/en-US/RenderingAndGraphics/Lightmass/>. [primary]
- [S145] 80.lv, "Horizon Zero Dawn: Interview With the Team" (Guerrilla), 2018. <https://80.lv/articles/horizon-zero-dawn-interview-with-the-team>; accessed 2026-12-01. [primary]
- [S146] World Pool-Billiard Association, "Recommended Equipment Specifications", item 15 "Lights". <https://wpapool.com/wp-content/uploads/2024/01/RECOMMENDED-EQUIPMENT-SPECIFICATIONS.pdf>; accessed 2026-12-01. [primary]
- [S147] R. Smith, "Lighting for Digital Film", chapter 6. <https://milnepublishing.geneseo.edu/lighting-for-digital-film/chapter/chapter-6-controlling-light-and-lighting-accessories/>; accessed 2026-12-01. [practitioner]
- [S148] HSM University, VIS-110 Lesson 5, "Direction and contrast". <https://www.hsmuniversity.org/us/course/vis-110-light-and-color/lesson-5-direction-and-contrast>; accessed 2026-12-01. [practitioner]
- [S149] Wandering DP, "Lighting Ratios in Cinematography". <https://wanderingdp.com/cinematography/cinematography-school-lighting-ratios-101/>; accessed 2026-12-01. [practitioner]
- [S150] Unity HDRP manual, "Understand physical light units" (versions 17.6 and 17.7). <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Physical-Light-Units.html>; <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Physical-Light-Units.html>; accessed 2026-12-01. [primary]
- [S151] US Department of Energy, FEMP, "Purchasing Energy-Efficient Light Bulbs", Table 2. <https://www.energy.gov/cmei/femp/purchasing-energy-efficient-light-bulbs>; accessed 2026-12-01. [primary]
- [S152] Wikipedia, "Color temperature" and "Architectural lighting design". <https://en.wikipedia.org/wiki/Color_temperature>; <https://en.wikipedia.org/wiki/Architectural_lighting_design>; accessed 2026-12-01. [practitioner]
- [S153] Wikipedia, "Exposure value" (Table 2, from ANSI PH2.7). <https://en.wikipedia.org/wiki/Exposure_value>; accessed 2026-12-01. [practitioner]
- [S154] Unity expert guide, "Create High-Quality Light Fixtures in Unity". <https://docs.unity3d.com/2019.2/Documentation/uploads/ExpertGuides/Create_High-Quality_Light_Fixtures_in_Unity.pdf>; accessed 2026-12-01. [primary]
- [S155] Epic Games, "Auto Exposure in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/auto-exposure-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S156] Unity HDRP manual, "Exposure". <https://docs.unity3d.com/Packages/hdrp/manual/Override-Exposure.html>; accessed 2026-12-01. [primary]
- [S157] O'Donnell (EA Frostbite), "Precomputed Global Illumination in Frostbite", GDC 2018. <https://media.contentapi.ea.com/content/dam/eacom/frostbite/files/gdc2018-precomputedgiobalilluminationinfrostbite.pdf>; accessed 2026-12-01. [primary]
- [S158] Apers, Edblom, de Rousiers and Hillaire, "Interactive Light Map and Irradiance Volume Preview in Frostbite", Ray Tracing Gems, chapter 23, 2019. <https://media.contentapi.ea.com/content/dam/eacom/frostbite/files/2019-ray-tracing-gems-chapter-23-apers-edblom-derousiers-hillaire.pdf>; accessed 2026-12-01. [primary]
- [S159] Iwanicki (Naughty Dog), "Lighting Technology of The Last of Us", SIGGRAPH 2013 (DOI 10.1145/2504459.2504484), notes copy and a Japanese summary. <https://www.academia.edu/36437526/Lighting_Technology_of_The_Last_Of_Us>; <https://hanecci.hatenadiary.org/entry/20130824/p1>; accessed 2026-12-01. The notes copy blocks automated clients and was not read; archived copy at <https://web.archive.org/web/20241121084506/https://www.academia.edu/36437526/Lighting_Technology_of_The_Last_Of_Us>. [primary (the summary is practitioner)]
- [S160] Iwanicki and Sloan, "Precomputed Lighting in Call Of Duty: Infinite Warfare", SIGGRAPH 2017 Advances. <https://www.advances.realtimerendering.com/s2017/Precomputed%20Lighting%20in%20CoD%20IW_20_PPS.pdf>; accessed 2026-12-01. [primary]
- [S161] Pettineo, "SG Series Part 5" (The Order: 1886 implementation). <https://therealmjp.github.io/posts/sg-series-part-5-approximating-radiance-and-irradiance-with-sgs/>; accessed 2026-12-01. [primary/practitioner (the author was the engineer)]
- [S162] Unity Manual 2018.4, "Directional Mode": "Directional mode uses twice as much texture memory as Non-directional mode"; the 2017.4 manual has the same sentence. The 7000.0 page first cited (now redirected) says only "The additional texture increases video memory requirements." <https://docs.unity3d.com/2018.4/Documentation/Manual/LightmappingDirectional.html>; <https://docs.unity3d.com/7000.0/Documentation/Manual/LightmappingDirectional.html>; accessed 2026-12-01. [primary]
- [S163] Unity Manual 6000.7, "Set up your scene and lights for baking". <https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/lightmapping>; accessed 2026-12-01. [primary]
- [S164] Unity blog, Jalnionis, "5 common lightmapping problems and tips to help you fix them", 2022. <https://unity.com/blog/engine-platform/5-common-lightmapping-problems-and-tips-to-help-you-fix-them>; accessed 2026-12-01. [primary]
- [S165] fxguide, "Time for destruction: the tech of Quantum Break" (Remedy), 2016, and the talk page. <https://www.fxguide.com/fxfeatured/time-for-destruction-the-tech-of-quantum-break/>; <http://wili.cc/research/quantum_break/>; accessed 2026-12-01. [primary]
- [S166] Unity Manual (URP), "Troubleshooting light leaks in Adaptive Probe Volumes". <https://docs.unity3d.com/6000.1/Documentation/Manual/urp/probevolumes-troubleshoot-light-leaks.html>; accessed 2026-12-01. [primary]
- [S167] Epic Games, "Contact Shadows in Unreal Engine" (UE 5.7). <https://dev.epicgames.com/documentation/en-us/unreal-engine/contact-shadows-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S168] Jimenez, Wu, Pesce and Jarabo (Activision), "Practical Realtime Strategies for Accurate Indirect Occlusion", TR-16-01 and SIGGRAPH 2016 slides. <https://www.activision.com/cdn/research/PracticalRealtimeStrategiesTRfinal.pdf>; <https://blog.selfshadow.com/publications/s2016-shading-course/activision/s2016_pbs_activision_occlusion.pdf>; accessed 2026-12-01. [primary]
- [S169] El Garawany (Naughty Dog), "Deferred Lighting in Uncharted 4", SIGGRAPH 2016 Advances (slide mirror). <https://en.ppt-online.org/1756420>; accessed 2026-12-01. [primary]
- [S170] Epic Games, "Distance Field Ambient Occlusion in Unreal Engine" (UE 5.7). <https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S171] Epic Games, "Using Distance Field Ambient Occlusion" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/MeshDistanceFields/HowTo/DFHT_2/>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20230325205651/https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/MeshDistanceFields/HowTo/DFHT_2/>. [primary]
- [S172] Lagarde and Zanuttini, "Local Image-based Lighting With Parallax-corrected Cubemap", SIGGRAPH 2012, and blog post. <https://dl.acm.org/doi/pdf/10.1145/2343045.2343094>; <https://seblagarde.wordpress.com/2012/09/29/image-based-lighting-approaches-and-parallax-corrected-cubemap/>; accessed 2026-12-01. [primary]
- [S173] Epic Games, "Reflection Environment" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/ReflectionEnvironment/>; accessed 2026-12-01. [primary]
- [S174] Epic Games, "Planar Reflections in Unreal Engine". <https://dev.epicgames.com/documentation/en-us/unreal-engine/planar-reflections-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S175] Ashdown, "The influence of color interreflections on lighting simulations", LEUKOS 2011 (Sumpner's principle). <https://www.thefreelibrary.com/The+influence+of+color+interreflections+on+lighting+simulations.-a0305663830>; accessed 2026-12-01. [primary]
- [S176] Dublin City Council, Appendix 16 "Sunlight and Daylight" (quotes BS 8206-2 and BR 209); Jacobs, "Daylighting", 2012. <https://consult.dublincity.ie/en/system/files/materials/5522/Appendix%2016%20-%20Sunlight%20and%20Daylight.pdf>; <https://www.jaloxa.eu/resources/presentations/msc2012/docs/DEEAL2_Jacobs-Daylighting-20121212.pdf>; accessed 2026-12-01. The room-depth rule is L/W + L/H ≤ 2/(1 − Rb), for rooms lit from one wall, with H the window-head height (Jacobs gives room height instead). The Dublin document's worked example (4 m wide, window head 2.4 m, Rb 0.5) says "approximately 5 m", but the formula gives 6.0 m; 5.0 m needs Rb 0.4. BS 8206-2 is superseded by BS EN 17037; neither standard was opened. [practitioner (secondary documents quoting the standard)]
- [S177] Epic Games, "Sky Light" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/LightTypes/SkyLight/>; accessed 2026-12-01. [primary]
- [S178] Epic Games, "Volumetric Lightmaps in Unreal Engine", and a forum thread on the 200 cm default. <https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-lightmaps-in-unreal-engine>; <https://forums.unrealengine.com/t/volumetric-lightmap-detail-cell-size-default-value-is-way-too-big/215988>; accessed 2026-12-01. [primary; the forum is practitioner]
- [S179] Unity HDRP 17.7 manual, "Control shadow resolution and quality". <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Shadows-in-HDRP.html>; accessed 2026-12-01. [primary]
- [S180] Ruppel (Naughty Dog), "Art Direction for Uncharted 2", GDC 2010 slides. <https://www.slideshare.net/slideshow/gdc-final-sliced/7097454>; accessed 2026-12-01. [primary]
- [S181] David Shaver (Naughty Dog), "Invisible Intuition", GDC 2018 slides and director's cut. <https://davidshaver.net/DShaver_Invisible_Intuition_GDC2018.pdf>; <https://www.davidshaver.net/DShaver_Invisible_Intuition_DirectorsCut.pdf>; accessed 2026-12-01. [primary]
- [S182] Mitchell, Francke and Eng (Valve), "Illustrative Rendering in Team Fortress 2", SIGGRAPH 2007, paper and talk. <https://dl.acm.org/doi/10.1145/1281500.1281666>; <https://www.youtube.com/watch?v=4xwQIyr60ew>; accessed 2026-12-01. [primary]
- [S183] ArtStation, Indivisible world-building breakdown by the lead world builder. <https://beezul.artstation.com/projects/48lyxn>; accessed 2026-12-01. [practitioner]
- [S184] Alex Fry (Frostbite), "High Dynamic Range Color Grading and Display in Frostbite", GDC 2017, slides and notes. <https://media.gdcvault.com/gdc2017/Presentations/Fry_Alex_HighDynamicRange.pdf>; <https://www.slideshare.net/slideshow/high-dynamic-range-color-grading-and-display-in-frostbite/72997674>; accessed 2026-12-01. [primary]
- [S185] Jasmin Patry (Sucker Punch), "Real-Time Samurai Cinema", SIGGRAPH 2021 Advances. <https://advances.realtimerendering.com/s2021/jpatry_advances2021/index.html>; accessed 2026-12-01. [primary]
- [S186] John Hable (Naughty Dog), "Uncharted 2: HDR Lighting", GDC 2010 slides. <https://www.slideshare.net/slideshow/lighting-shading-by-john-hable/12026883>; accessed 2026-12-01. [primary]
- [S187] Epic Games, "Color Grading and the Filmic Tonemapper in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/color-grading-and-the-filmic-tonemapper-in-unreal-engine?lang=en-US>; accessed 2026-12-01. [primary]
- [S188] model-viewer documentation, "Lighting & Environment: comparing tone mapping". <https://modelviewer.dev/examples/lightingandenv/>; accessed 2026-12-01. [primary (documentation)]
- [S189] Foundry, interview with Knapik (CD Projekt Red) on Cyberpunk 2077, Night City and Nuke; hosted by a vendor, the content is the studio's own account. <https://www.foundry.com/insights/film-tv/cyberpunk-2077-night-city-nuke>; accessed 2026-12-01. [primary (vendor-hosted)]
- [S190] DICE, "The Unique Lighting of Mirror's Edge", GDC 2009 slides. <https://www.slideshare.net/slideshow/henrikgdc09-compat/3128065>; accessed 2026-12-01. [primary]
- [S191] Lagarde, Lachambre and Jover (Unity), "An Artist-Friendly Workflow for Panoramic HDRI", SIGGRAPH 2016 course notes. <https://blog.selfshadow.com/publications/s2016-shading-course/unity/s2016_pbs_unity_hdri_notes.pdf>; accessed 2026-12-01. [primary]
- [S192] Unity Graphics repository, HDRP post-processing components (Vignette.cs, FilmGrain.cs, ChromaticAberration.cs). <https://github.com/Unity-Technologies/Graphics>; accessed 2026-12-01. [primary (source code)]
- [S193] Epic Games, Unreal Engine Python API, class PostProcessSettings (UE 5.3). <https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/PostProcessSettings?application_version=5.3>; accessed 2026-12-01. [primary]
- [S194] Unreal Engine forum, "Getting rid of banding in Movie Render Queue" (default vignette 0.4). <https://forums.unrealengine.com/t/getting-rid-of-banding-in-movie-render-queue/490356>; accessed 2026-12-01. [practitioner]
- [S195] pmndrs postprocessing source, VignetteEffect.js. <https://github.com/pmndrs/postprocessing/blob/main/src/effects/VignetteEffect.js>; accessed 2026-12-01. [primary (source code)]
- [S196] Unity HDRP 17.7 manual, "Bloom". <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Post-Processing-Bloom.html>; accessed 2026-12-01. [primary]
- [S197] Spencer, Shirley, Zimmerman and Greenberg, "Physically-Based Glare Effects for Digital Images", SIGGRAPH 1995. <https://papers.cumincad.org/data/works/att/0b96.content.pdf>; accessed 2026-12-01. [primary]
- [S198] ACES documentation, ACES 2 output transforms, technical details, "Tone mapping". <https://docs.acescentral.com/system-components/output-transforms/technical-details/tone-mapping/>; accessed 2026-12-01. [primary]
- [S199] three.js source, tonemapping_pars_fragment.glsl.js. <https://github.com/mrdoob/three.js/blob/dev/src/renderers/shaders/ShaderChunk/tonemapping_pars_fragment.glsl.js>; accessed 2026-12-01. [primary (source code)]
- [S200] ARRI, "Dynamic Range" white paper, 2022. <https://www.arri.com/resource/blob/295460/e10ff8a5b3abf26c33f8754379b57442/2022-09-28-arri-dynamic-range-whitepaper-data.pdf>; accessed 2026-12-01. [primary]
- [S201] Epic Games blog, "Imperfection for Perfection". <https://www.unrealengine.com/en-US/blog/imperfection-for-perfection>; accessed 2026-12-01. [primary]
- [S202] Unity HDRP 17.6 API, ColorCheckerTool.ColorCheckerModes. <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/api/Global%20Namespace.ColorCheckerTool.ColorCheckerModes.html>; accessed 2026-12-01. [primary]
- [S203] Fleming, Dror and Adelson, "Real-world illumination and the perception of surface reflectance properties", Journal of Vision, 2003. <https://jov.arvojournals.org/article.aspx?articleid=2121559>; accessed 2026-12-01. [primary]
- [S204] Meyer et al., "An Experimental Evaluation of Computer Graphics Imagery", ACM Transactions on Graphics, 1986. <https://www-users.cse.umn.edu/~gmeyer/papers/meyer-rushmeier-tog-1986.pdf>; accessed 2026-12-01. [primary]
- [S205] Holmes, Banks and Farid, "Assessing and Improving the Identification of Computer-Generated Portraits", ACM Transactions on Applied Perception, 2016. <https://doi.org/10.1145/2871714>; accessed 2026-12-01. [primary]
- [S206] Lehmuskallio et al., "Photorealistic computer-generated images are difficult to distinguish from digital photographs", 2019 (abstract). <https://journals.sagepub.com/doi/10.1177/1470357218759809>; accessed 2026-12-01. [primary (abstract)]
- [S207] ITU-R Recommendation BT.500-15 (2023), sections 2.5 and 2.5.1; a television picture-quality method. <https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.500-15-202305-I!!PDF-E.pdf>; accessed 2026-12-01. [primary]
- [S208] Unity Manual, "Lightmap data format". <https://docs.unity3d.com/Manual/Lightmaps-TechnicalInformation.html>; accessed 2026-12-01. [primary]
- [S209] Unreal Engine LightmapCommon.usf (Epic source, public mirror). <https://github.com/raysjoshua/UnrealEngine/blob/master/Engine/Shaders/LightmapCommon.usf>; accessed 2026-12-01. [primary (source code)]
- [S210] Unreal forum, "Lightmap RGBA Channels breakdown"; Rima, "Base USF shaders code flow"; qiutang98, "UE4.26 Lightmap from baking to rendering". <https://forums.unrealengine.com/t/lightmap-rgba-channels-breakdown/355923>; <https://ikrima.dev/ue4guide/graphics-development/render-architecture/base-usf-shaders-code-flow/>; <https://qiutang98.github.io/post/unreal/ue4.26-lightmap%E4%BB%8E%E7%83%98%E7%84%99%E5%88%B0%E6%B8%B2%E6%9F%93/>; accessed 2026-12-01. [practitioner]
- [S211] Bakery GPU Lightmapper manual, "Directional mode". <https://geom.io/bakery/wiki/index.php?title=Manual>; accessed 2026-12-01. [primary (tool manual)]
- [S212] Godot documentation, LightmapGI and "Using Lightmap global illumination". <https://docs.godotengine.org/en/stable/classes/class_lightmapgi.html>; <https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html>; accessed 2026-12-01. [primary]
- [S213] PlayCanvas, "Runtime Lightmaps", and API pages for Scene and Lightmapper. <https://developer.playcanvas.com/user-manual/graphics/lighting/runtime-lightmaps/>; <https://api.playcanvas.com/engine/classes/Scene.html>; <https://api.playcanvas.com/engine/classes/Lightmapper.html>; accessed 2026-12-01. [primary]
- [S214] Khronos, glTF 2.0 specification (URIs, data URLs, GLB) and the glTF extension registry. <https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html>; <https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc>; <https://raw.githubusercontent.com/KhronosGroup/glTF/main/extensions/README.md>; accessed 2026-12-01. [primary]
- [S215] W3C, WebGPU specification (texture formats, format features, default limits). <https://www.w3.org/TR/webgpu/>; accessed 2026-12-01. [primary]
- [S216] Basis Universal README and wiki ("UASTC HDR 4x4 Texture Specification", "UASTC HDR 6x6 Support Notes"). <https://github.com/BinomialLLC/basis_universal>; <https://github.com/BinomialLLC/basis_universal/wiki/UASTC-HDR-4x4-Texture-Specification>; <https://github.com/BinomialLLC/basis_universal/wiki/UASTC-HDR-6x6-Support-Notes>; accessed 2026-12-01. [primary]
- [S217] three.js pull request #29730 ("KTX2Loader: Support transcoding UASTC HDR to BC6H and RGBA16"), and docs for KTX2Loader and UltraHDRLoader. <https://github.com/mrdoob/three.js/pull/29730>; <https://threejs.org/docs/pages/KTX2Loader.html>; <https://threejs.org/docs/pages/UltraHDRLoader.html>; accessed 2026-12-01. [primary]
- [S218] McCurdy, "Choosing texture formats for WebGL and WebGPU applications", 2024. <https://www.donmccurdy.com/2024/02/11/web-texture-formats/>; accessed 2026-12-01. [practitioner]
- [S219] Limper, Chadwick and Vitsas, "Best Practices for Compressing glTF Textures", Khronos 3D on the Web 2026. <https://www.khronos.org/assets/uploads/developers/presentations/3D_on_the_Web_2026_-_Best_Practices_for_Compressing_glTF_Textures.pdf>; accessed 2026-12-01. Slide 10's 21.33 MB includes mips and its 4.00 MB for KTX2 does not; with mips on both sides the figures are 21.33 and 5.33 MiB. [practitioner (at a Khronos event)]
- [S220] KhronosGroup/glTF issue #1915, "Consider removing Base 64 / Data URIs". <https://github.com/KhronosGroup/glTF/issues/1915>; accessed 2026-12-01. [practitioner]
- [S221] MDN, "Transferable objects". <https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects>; accessed 2026-12-01. [primary]
- [S222] Kapoulkine, glTF pull requests #1830 and #1702 (EXT_meshopt_compression, decode timings). <https://github.com/KhronosGroup/glTF/pull/1830>; <https://github.com/KhronosGroup/glTF/pull/1702>; accessed 2026-12-01. [practitioner]
- [S223] Khronos, KTX 2.0 specification, section 3.13 "Mip Level Array". <https://registry.khronos.org/KTX/specs/2.0/ktxspec.v2.html>; accessed 2026-12-01. [primary]
- [S224] Babylon.js documentation, "Progressively Load .glTF Files". <https://doc.babylonjs.com/features/featuresDeepDive/importers/glTF/progressiveglTFLoad/>; accessed 2026-12-01. [primary]
- [S225] Needle Engine documentation, "gltf-progressive" and "Progressive Loading & Automatic LODs". <https://engine.needle.tools/docs/gltf-progressive/>; <https://engine.needle.tools/docs/how-to-guides/optimization/progressive-loading-and-lods.html>; accessed 2026-12-01. [vendor]
- [S226] Nielsen, "Response Time Limits" (1993, updated 2014). <https://www.nngroup.com/articles/response-times-3-important-limits/>; accessed 2026-12-01. [primary]
- [S227] Sherwin (NN/g), "Progress Indicators Make a Slow System Less Insufferable". <https://www.nngroup.com/articles/progress-indicators/>; accessed 2026-12-01. [primary]
- [S228] web.dev, "Measure performance with the RAIL model". <https://web.dev/articles/rail>; accessed 2026-12-01. [primary]
- [S229] Microsoft, Xbox Requirements XR-001, test 001-01, and FMA severities. <https://learn.microsoft.com/en-us/gaming/gdk/docs/store/policies/console/console-certification-requirements-and-tests?view=gdk-2610>; <https://docs.xbox.com/publishing/certification/fma/xr-001>; accessed 2026-12-01. [primary]
- [S230] Archibald, "Fetch streams are great, but not for measuring upload/download progress", 2025. <https://jakearchibald.com/2025/fetch-streams-not-for-progress/>; accessed 2026-12-01. [practitioner]
- [S231] WHATWG Fetch issue #1358 (encoded against decoded length; Resource Timing). <https://github.com/whatwg/fetch/issues/1358>; accessed 2026-12-01. [primary]
- [S232] web.dev, "Animations and performance". <https://web.dev/articles/animations-and-performance>; accessed 2026-12-01. [primary]
- [S233] PlayCanvas, "Optimization: General Guidelines" ("100-200 draw calls is a rough target for low end mobile devices"). <https://developer.playcanvas.com/user-manual/optimization/guidelines/>; accessed 2026-12-01. [primary]
- [S234] Meta, "Unity performance: draw calls and triangle counts on Meta Quest". <https://developers.meta.com/vr/documentation/unity/unity-perf/>; accessed 2026-12-01. [primary]
- [S235] Kinnunen (WebKit), webgl-dev-list, "Understanding 'GPU Process: WebGL' on Safari", 2023; a mailing-list answer, not Apple documentation. <https://groups.google.com/g/webgl-dev-list/c/gJ8qeoiiTuc>; accessed 2026-12-01. [primary]
- [S236] Practitioner reports of iOS Safari memory kills: WebKit bug 300782; Babylon.js forum, "IOS crashing issue (severe)"; Abratabia, "iOS Safari Gotchas for Web Games" (2026); Unity Discussions, "WebGL reloading and reloading iOS". <https://bugs.webkit.org/show_bug.cgi?id=300782>; <https://forum.babylonjs.com/t/ios-crashing-issue-severe/32981>; <https://www.abratabia.com/mobile-web-games/ios-safari-gotchas.php>; <https://discussions.unity.com/t/webgl-reloading-and-reloading-ios-help/752049/1>; accessed 2026-12-01. [practitioner]
- [S237] Chrome DevTools, "Performance features reference: View custom timings". <https://developer.chrome.com/docs/devtools/performance/reference>; accessed 2026-12-01. [primary]
- [S238] Chrome for Developers, "Long Animation Frames API", and the W3C draft. <https://developer.chrome.com/docs/web-platform/long-animation-frames>; <https://w3c.github.io/long-animation-frames/>; accessed 2026-12-01. [primary]
- [S239] Chrome for Developers, "What's New in WebGPU (Chrome 121)" and "WebGPU developer features". <https://developer.chrome.com/blog/new-in-webgpu-121>; <https://developer.chrome.com/docs/web-platform/webgpu/developer-features>; accessed 2026-12-01. [primary]
- [S240] Unity Manual, "Memory in Unity Web", "Web Player settings" and "Recommended Player settings to optimize your Web build". <https://docs.unity3d.com/6000.4/Documentation/Manual/webgl-memory.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/class-PlayerSettingsWebGL.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/web-optimization-player.html>; accessed 2026-12-01. [primary]
- [S241] Epic Games, "Cooking Content and Creating Chunks", "Asset Management" and "Cooking Content" (UE 5.7). <https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-and-creating-chunks-in-unreal-engine>; <https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-management-in-unreal-engine>; <https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-in-unreal-engine>; accessed 2026-12-01. [primary]
- [S242] Unity Manual, "Reducing the file size of a build" and "Introduction to runtime asset management". <https://docs.unity3d.com/6000.2/Documentation/Manual/ReducingFilesize.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/assets-managing-introduction.html>; accessed 2026-12-01. [primary]
- [S243] glTF Transform, CLI and the prune function. <https://gltf-transform.dev/cli>; <https://gltf-transform.dev/modules/functions/functions/prune>; accessed 2026-12-01. [primary]
- [S244] Vite, "Static Asset Handling: the public directory" and the publicDir option. <https://vite.dev/guide/assets>; <https://vite.dev/config/shared-options>; accessed 2026-12-01. [primary]
- [S245] MDN, Uint8Array.fromBase64; Can I use; Firefox 133 release notes; WebKit, Safari 18.2 features. <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/fromBase64>; <https://caniuse.com/mdn-javascript_builtins_uint8array_frombase64>; <https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/133>; <https://webkit.org/blog/16301/webkit-features-in-safari-18-2/>; accessed 2026-12-01. [primary]
- [S246] web.dev, "Are long JavaScript tasks delaying your Time to Interactive?". <https://web.dev/articles/long-tasks-devtools>; accessed 2026-12-01. [primary]
- [S247] Google ARCore, "Scene Viewer: file requirements". <https://developers.google.com/ar/develop/scene-viewer>; accessed 2026-12-01. [primary]
- [S248] Khronos 3D Commerce, "Real-time Asset Creation Guidelines", 2020. <https://www.khronos.org/assets/uploads/apis/3DCommerce-Realtime-sset-Creation-Guidelines_Jul20.pdf>; accessed 2026-12-01. [primary]
