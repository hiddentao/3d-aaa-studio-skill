# From concept art to an AAA photoreal scene: how studios do it, and an audit of our pipeline

Date: 1 December 2026. Scope: the skill repository
`hiddentao/3d-aaa-studio-skill` at commit `45200a3` (the primary
target), and the venue branch of an example game's repository, with its
assets repository, as they stood on 1 December 2026 (the evidence). The audit
changed nothing in either repository while it ran. The skill changes it
proposed are applied in the same change that adds this file.

The report has two audiences. Section 3 is for the skill. Anyone can use the
skill to make AAA objects, textures and scenes in any engine, so its rules are
general, and the example venue (a stone harbour boathouse with a pool table)
appears there only as evidence for a rule or as a worked example. Section 4 is
for the example game: the example venue's own fixes, files, numbers and the
owner's decisions. We first applied the skill edits of section 3 to a scratch
copy, to prove that they pass the skill's validator.

## How to read this report

- Section 1 is what studios do, stage by stage, with the numbers and a source
  for every claim. Section 1.10 checks 30 claims that our documents make
  today.
- Section 2 compares our practice, the industry's practice and our results on
  the example venue, view by view and problem by problem.
- Section 3 is the upgrade plan for the skill, in order of priority, with the
  files each item changes.
- Section 4 is the companion plan for the example game's repository: its
  process and `.dev` documents.
- Section 5 names the three highest-risk assumptions and a cheap test for
  each.
- Section 6 is the one-page executive summary.
- The appendices list the sources (A), the methods and files (B), and the
  adversarial review: what the reviewers attacked, and what we accepted (C).
  The complete change set for the skill is applied in the same change that
  adds this file.

Every claim from a source carries a tag. *Primary*: a talk, paper, engine
manual or interview by the people who did the work. *Practitioner*: a named
working artist or a practitioner book. *Synthesis*: this report's own
inference or proposal, with its risk stated. *Vendor*: marketing or a content
page, never the only support for a rule. We read all sources on 1 December
2026.

Every picture number comes from one script with fixed definitions (appendix
B): each image at 1280 px wide, sRGB decoded to linear light, Rec. 709
luminance and CIE L*. "Display stops" are powers of two in the linear
luminance of the final picture, after the tone curve and post effects, so they
are not scene light ratios. Comparisons "against the cloth" use the lit table
cloth in the same picture as the reference. The concepts paint the cloth at
different lightness (L* 46 to 68), so in two views those comparisons carry up
to 0.7 display stops of painted-cloth difference.

Six research helpers covered the stages: process and gates; geometry and
texture layout; materials; lighting; set dressing; and web delivery. One read
the project's commit history, one read the venue documents and code, and one
measured the concept pictures against the renders. Two writers drafted section
1 and the skill text. Then three adversarial reviewers, who wrote none of it,
attacked the draft; appendix C records what they found and what changed. The
venue session that worked on the example venue at the same time answered questions
and acted on several findings during the audit (section 2.5).


## 1. What the industry does, by pipeline stage

This section condenses six research files (A to F) into what studios do at each stage, from concept art to a baked-light scene in a browser. Each practice carries a tag for its evidence: [primary] is the studio, engine maker, standards body or paper itself; [practitioner] is a named artist's breakdown, a trade write-up, a forum or a practitioner book; [secondary] is a third party's transcript, news report or collection of values from other sources; [vendor] is a seller that describes its own product, so its evidence is weak; [synthesis] is the research team's own reasoning or arithmetic, with its risk stated; [measured] is a test the research team ran (file F). A number such as [S12] points to the source list in Appendix A. Each subsection gives the practices, the published numbers, the items that have no published number with the target the research proposes, and one consequence for our scene. Section 1.10 checks the claims in our own documents against these sources; this section does not repeat those verdicts.

### 1.1 Order of work, art direction and review gates

**What studios do**

- Every studio source follows the same order: a design blockout (blockmesh, greybox or whitebox) first; concept art painted on top of it or beside it; lighting started on the blockout; two or more art passes; a lighting pass; then polish. Each step ends with an approval by named people, not with a number. [synthesis] [S1][S2][S3]
- Naughty Dog (Uncharted 4): a designer delivers a "gray box" or "block mesh"; the art director and concept artists then give concept images "including color keys"; paintovers are made only where an establishing shot or a story beat needs precise direction. The lead environment artist keeps a first reference set of "10 or 15 images" that match the concept, then gathers more reference for each material. [primary] [S4]
- Naughty Dog cinematic spaces: brief, concept or storyboards, a rough block mesh, a previs camera, an "advanced block mesh" built for the approved cameras, a lighting pass from colour scripts, about "a month or two" of asset integration, then "weekly reviews to polish and optimizing until it's done". The creative director approves each step. The studio names three kinds of concept: mood art before any blockout, "production concept" painted over the gameplay block mesh, and lighting keys. [primary] [S1]
- Guerrilla (one Horizon Forbidden West quest): paper prototype and beat sheet, a "skeleton" block mesh, a "first playable" (all gameplay representative, external playtests start), then "Typically we have two art passes and then a lighting pass", then polish. The quest took four years; the game had 16 scheduled playtests. [primary] [S2][S5]
- CD Projekt Red, with an outsourcing studio: story, art and level-design briefs; a first environment pass on the greybox; draft lighting as "the ideal moment" for architectural changes; final environment and dressing; final lighting [practitioner] [S3]. CDPR reopens a task marked complete if it can be improved [primary] [S6]. Rockstar North builds a "previs" model of each space and walks it to set the composition; lighting then changes the result, but on "a good base" [secondary, a third-party transcript of a primary talk] [S7].
- Paintovers of in-engine screenshots are frequent: "We can do a couple hundred of these throughout production" (Ubisoft, where 2 to 3 assistants do "a daily follow up") [primary] [S8]; "I would paint dozens of these a week" (Eidos Montréal) [primary via secondary] [S9]. The Chinese Room renders the level-design blockout in Unreal from several cameras with provisional light and fog, then paints over the renders [primary] [S10]. Hytale needed about five in-game iterations against two drawn ones for one location [primary] [S11].
- Concept colour is not albedo. Naughty Dog's texture artists "can't just color pic from the image for local values because those surface values are altered by the light"; the studio built an albedo reference chart from photos taken with polarising filters in neutral light. [primary] [S4]
- A visual target is a frame that the team agrees to aim at. EA's Ian Milham paints over game-camera frames until "everybody agrees" and asks "If it looks like this when we're done, are we good?" [primary] [S12]. Ubisoft builds "benchmarks, in 3D or in Photoshop" [primary] [S8]. "Beauty corner" appears only in portfolios and a glossary [practitioner] [S13]; Meta's guide defines a visual target as a small near-final scene that later assets must match [practitioner] [S14].
- Sign-off is by named people. At Naughty Dog the creative director approves the camera pass, and the art director and leads review "almost every week or twice a week" [primary] [S1]. Guerrilla has a "creative board" of the game, art and narrative directors [primary] [S15][S2]. Bungie's art director held daily art reviews against a style guide [practitioner] [S16].
- Art lock is a late milestone after which a department makes no new content. A Maxis producer's tweet, relayed by a fan site, defines it: "Art Lock. This means all internal models/animations/VFX are checked in and open for testing." [primary, a producer's tweet through a fan site] [S17]. Locks come in stages, then content lock before certification [practitioner] [S18]. A Game Developer postmortem names late art lock as its first failure: art arrived "scant weeks before" certification [primary] [S19].
- Checks that need no taste run as tools. Unreal's Data Validation checks naming, "space and performance budgets" and dependencies on save and in CI [primary] [S20]. Unity's Material Validator flags albedo out of range [primary] [S21]. A THQ Nordic title passes every mesh through a Houdini check of polygon density, texel density and normals before import [practitioner] [S22].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Paintovers per production (Assassin's Creed Origins) | "a couple hundred" | [S8] | primary |
| Paintovers per week (Deus Ex: Human Revolution) | "dozens" | [S9] | primary via secondary |
| In-game against drawn iterations for one location (Hytale) | about 5 against 2 | [S11] | primary |
| Passes per quest (Horizon Forbidden West) | 2 art passes, then 1 lighting pass | [S2] | primary |
| Scheduled playtests (Horizon Forbidden West) | 16 | [S5] | primary |
| Review cadence, Naughty Dog cinematic environments | "almost every week or twice a week" | [S1] | primary |
| Asset integration window, Naughty Dog cinematic | "a month or two" | [S1] | primary |
| First reference set, one Naughty Dog lead artist | 10 or 15 images, then more per material | [S4] | primary |
| Art director's assistants for daily follow-up (Ubisoft) | 2 to 3 | [S8] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Exit criterion for a visual target, vertical slice or beauty corner | One signed target frame per lighting state, taken from gameplay cameras; a weekly side-by-side review against it; the approver's name recorded. The gate is Milham's question (file A) | None stated in file A |
| Standard attendees of an art review | No source goes beyond "art director plus discipline leads"; no target proposed | None stated |
| Formal material sign-off board | No primary source found (file C); no target proposed | None stated |

**For our scene:** studios paint the concept over renders of a true-size blockout from the player cameras, so an AI picture that breaks the room's geometry serves as mood art only, and nobody colour-picks albedo from it [synthesis, file A].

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
- Lay a room out from its focal object. Citing Ching, The Level Design Book notes that "focal points create new centers within the spatial organization" [practitioner] [S34]. A pool room is sized from the table plus one cue length on every side: Brunswick gives 13 x 16 ft for a 7 ft table (38 x 76 in) with a 58 in cue [primary, manufacturer; vendor] [S35].
- Architecture publishes clearances as widths: an accessible route is at least 915 mm (36 in) and a turning circle 1,525 mm (60 in) [primary] [S36]. Circulation takes about 20% to 45% of a building's usable area; that is a building figure, not a room figure [unverified: the figures come from search excerpts, and the PDFs were not opened] [S37].
- Classical room ratios (Palladio: a circle and 1:1, √2:1, 4:3, 3:2, 5:3, 2:1) are context only. Our plan ratio was 12.0 / 6.5 = 1.85 and is now 10.5 / 5.457 = 1.92, between 5:3 and 2:1; file E advises against tuning a vernacular boathouse to them. [primary, through a scholarly source] [S38]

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
| Doors | US 36 x 80 in; Unreal 110 x 220 cm; UK internal 1,981 x 762 mm | [S29][S39] | practitioner; vendor |
| Adult chair seat and table | 460 mm and 760 mm (BS EN 1729 size 6) | [S40] | vendor |
| Accessible route; turning circle | 915 mm; 1,525 mm | [S36] | primary |
| Building circulation | about 20% to 45% of usable area | [S37] | unverified (search excerpts; PDFs not opened) |
| Pool room, 7 ft table, 58 in cue | 13 x 16 ft | [S35] | primary, manufacturer |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Clear-floor share of a room | Do not use a share. State functional clearances as widths in metres: the cue-stroke reserve on every side of the table, camera paths, door swings, bays and lamp cones, each tested over the scene data (file E) | None stated in file E |
| Distance bands for detail inside a room | Use bands relative to the room (table, walls, outside) instead of 0 to 5, 5 to 20 and over 20 m (file E; claim 20 in section 1.10) | None stated in file E |

**For our scene:** the reserved play zone (6.03 x 5.11 m, 30.8 m²) took 39% of the old 12.0 x 6.5 m floor and takes 54% of the new 10.5 x 5.457 m floor. Outside the reserve, the old room's long walls left 0.0 m on the stove side and 1.39 m on the near side, so one side could hold nothing and the other looked empty; the new room leaves 0.0 and 0.35 m, and 2.99 m at the doorway end and 1.49 m at the landward end [synthesis; recomputed from the room spec in file I, because file E worked from a 12 x 7.4 m room given in its brief, which was wrong].

### 1.3 Kits, trim sheets, asset tiers, texel density, UVs, decals and LODs

**What studios do**

- Kits pay off at scale, and texture memory is the main limit. Fallout 4 merged its old kits into one building kit of about 500 pieces; a simple room took 123 objects instead of 20, with far fewer unique pieces to model [primary] [S41]. Hero pieces are used a few times and standard pieces hundreds of times, so standard pieces come first; players notice repeated clutter before repeated architecture [primary] [S23]. Naughty Dog and Arkane model plain shapes, map them to shared tiling materials and break repeats with vertex blending, decals and broken variants, instead of giving every asset its own texture [primary, artist interviews] [S42][S43][S44].
- Insomniac's "Ultimate Trim" uses one trim layout for every material, strips each about twice the height of the one above, and 45-degree normal-map bevels on every strip edge, so any material swaps in without new UVs. Each material has a trim and a plain tileable version: "with those two combined we can cover any surface in the game." [primary] [S45]. A practitioner 1K sheet uses strips of 8, 16, 32, 64, 128, 256 and 448 px with an 8 px bevel [practitioner] [S46].
- Tiers follow camera distance, interaction, repetition and reach [synthesis]. CryEngine gives hero assets (main characters, cut-scene assets, vehicles, assets "generally up close") more texels, and background the player cannot reach fewer [primary] [S47]. Unreal's LOD groups act as tiers: props and architecture get 4 LODs at 50% triangles per step, HighDetail 6, Vista and Foliage 1 [primary] [S48].
- Texel density: "At Crytek we aim to have the majority of our assets fit within the region of 512 Texels per Meter (as was the case with our Crysis 3 and Ryse games)." [primary] [S47]. A Ubisoft artist gives 512 px/m with 2, 4 or 8 m modules as an example, with "No specific rule" across games [primary] [S49]. The figure 1,024 px/m comes from a tool manual, a portfolio scene, an Intel guide and an AI-3D vendor's blog, not from a studio [vendor; practitioner] [S50][S51][S52][S53].
- Engines enforce density with colour-coded debug views binned in factors of 2 (one mip): CryEngine's ramp runs from 0 to 2 times the target (presets 256, 512, 1,024), and Unreal's streaming view marks missing or extra mips [primary] [S47][S54]. One practitioner accepts "maybe 25% variation" [practitioner] [S55].
- Screen size sets the useful density. The GPU picks the mip from the screen-space rate of change of the texture coordinates, so it shows about one texel per screen pixel [primary] [S56]. Screen pixels per metre on a facing surface are H / (2 · d · tan(vfov / 2)), for render height H and distance d [synthesis]. File B says the game's own cameras use a vertical field of 40 to 55°; that range describes the play camera, whose code default is 40° vertical (about 65° across at 16:9). The four judged comparison cameras use 39.1°, 72°, 62° and 70° vertical (master, aim-across, doors, reverse), so three of them are much wider and show fewer screen pixels per metre at the same distance: at 72°, about half the 40° value [synthesis, arithmetic from file B's formula].
- Light-map UVs are a unique second set. Epic asks for about 4 texels of padding between charts because DXT works on 4 x 4 blocks (12.5% of UV space at a 32 x 32 map), contiguous charts, and always-dark faces in their own chart [primary] [S57]. Unity asks for charts "at least two full texels apart", with a pack margin of 4 px at an assumed 1,024 map and a default of 40 texels per metre [primary] [S58][S59]. Unreal sizes padding from the lowest light-map resolution the mesh will use [primary] [S60].
- Structured surfaces (planks, coursed stone, trims) are mapped at real-world scale onto tiling or trim materials, then varied with vertex-colour layers, decals and height blends [primary, several sources] [S45][S42][S44][S49]. A 2 x 2 m Megascans surface repeats six times along a 12 m wall, and users complained of visible repeats [primary, vendor metadata; practitioner] [S61][S62]. Stochastic tiling hides repeats on stochastic textures (moss, granite, sand, bark) but not on structured ones such as brick courses [primary] [S63]. World-aligned triplanar mapping ignores UVs but costs three projections and a blend seam [primary] [S64]. Per-plank random offset or tint has no primary source [practitioner, unverified].
- Layers and decals carry the variation. The Order: 1886 blends up to 4 runtime layers in the shader, usually by vertex colour [primary] [S65]. The Last of Us Part II builds almost every surface from a library of single-layer materials; "Border Blend" shapes each transition; height maps use a "maximum range of +/- 10cm" with 0.5 grey as neutral; a decal reads the surface below as a "virtual layer" [primary] [S66]. DOOM (2016) draws hand-placed decals in the forward pass from one 8K x 8K BC7 atlas, up to 4,000 per view frustum, "generally 1k or less visible" [primary] [S67]. Epic: projected decals suit flat surfaces; mesh decals follow edges and curves and cost fewer pixels and draw calls [primary] [S68].
- LODs switch by screen size (Unreal, Unity) or by distance together with object size (CryEngine), not by a fixed distance [primary] [S48][S69][S70]. Killzone Shadow Fall built offline shadow proxies with 60 to 80% fewer triangles for static level geometry and lights [primary] [S71]. Fortnite's impostors hold 12 x 12 = 144 frames in a 2,048 texture and draw 8 triangles against 72 for an 8-card billboard [primary] [S72].
- Every real edge has a bevel that catches a highlight. Insomniac fakes bevels in the normal map; its closing slide says there is "no excuse for having ugly low poly edges" [primary; practitioner] [S45][S73]. Face-weighted normals and "mid-poly" meshes with modelled bevels are the geometric option, at the cost of long thin triangles [practitioner] [S74][S75].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Crytek density for most assets | 512 texels/m (Crysis 3, Ryse); heroes higher, background lower | [S47] | primary |
| Density check step | factor 2 (one mip); CryEngine ramp 0 to 2 times the target | [S47][S54] | primary |
| Megascans surface scan | 2 x 2 m at 4,096 px/m | [S61] | primary (vendor metadata) |
| Screen px/m, 40° vertical, 1,440 px | 1,978 at 1 m; 989 at 2 m; 659 at 3 m; 330 at 6 m | formula, file B | synthesis |
| Distance for 1 texel per pixel, 40°, 1,440 px | 512 px/m at 3.9 m; 683 at 2.9 m; 1,024 at 1.9 m; 2,048 at 1.0 m | formula, file B | synthesis |
| Fallout 4 kits | 14 families; building kit about 500 pieces; a room 20 against 123 objects | [S41] | primary |
| CryEngine draw calls | at most 2,000 per view; each material at least 2 calls, 3 with shadows | [S70] | primary |
| CryEngine example frame | about 1.04 M triangles and 1,940 draw calls; decals 20,000 triangles and 80 calls | [S70] | primary |
| Unreal default LODs | 4 at 50% each (props, architecture); HighDetail 6; Vista 1 | [S48] | primary |
| Killzone Shadow Fall character LODs | 40,000 to 150 triangles over 7 LODs; switches at 2, 5, 10, 15, 20 and 30 m | [S76] | primary |
| Shadow proxies (Killzone Shadow Fall) | 60 to 80% fewer triangles | [S71] | primary |
| Fortnite impostor | 144 frames in 2,048 px; 8 triangles against 72 | [S72] | primary |
| DOOM 2016 decals | at most 4,000 per frustum; usually 1,000 or fewer visible; about 1,200 in a heavy scene; at most 256 per cluster (from Courrèges's frame study, not the id talk) | [S67] | primary; practitioner for the cluster limit |
| Light-map chart padding | about 4 texels (Epic); at least 2 (Unity); pack margin 4 px at 1,024 | [S57][S58] | primary |
| Unity light-map default density | 40 texels per metre | [S59] | primary |
| Unreal light-map density view | ideal 0.2, maximum 0.8 texels per cm | [S77] | practitioner |
| Runtime blend layers (The Order: 1886) | up to 4 | [S65] | primary |
| Blend height range (The Last of Us Part II) | ±10 cm, 0.5 grey neutral | [S66] | primary |
| Feature sampling | at least 2 pixels per feature | [S78] | vendor (technical note) |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Texel density by camera distance | At or above the screen's px/m at the nearest normal camera distance; checked in a texel-to-pixel debug view from the game cameras | Phones and high pixel ratios raise the render height; re-measure per device class |
| Density spread | At most 1.3 times between touching surfaces; at most 2 times across the room | Too strict may force bigger textures for little gain |
| Smallest readable feature | At least 3 texels and at least 2 screen px at the nearest normal distance | Compression and TAA blur below this |
| Bevel width | At least 2 screen px at the nearest normal distance: about 2 mm at 2 m, 3 mm at 3 m, 6 mm at 6 m (40°, 1,440 px) | Thin triangles cost GPU time; use normal-map bevels on trims instead |
| Detail normal tile | Detail density at least 4 times the base density; tile 0.5 m or smaller | Visible repeat of the detail map at grazing angles |
| Decal density per area | Count by purpose: one wear or grime decal for each contact zone (door sill, under hooks, round the table legs, under the dinghy) | Over-dressing; noise round the play area |
| Interior LODs and impostor distance | LOD0 plus one 50% LOD only for props of 5,000 triangles or more; switch by screen size; no impostors inside | Pop on slow camera moves; use a cross-fade |
| Triangle or texture budget per tier for static props | No target proposed | None stated |

**For our scene:** at the 40° play camera and 1,440 px, walls at 683 px/m already meet screen density from 3 m away, and 1,024 px/m pays off only on surfaces the camera comes within about 2 m of (the table, rails, the floor by the table and props on or next to it); the wider judged cameras need less [synthesis, file B].

### 1.4 Materials: scan or procedural, maps, calibration and validation

**What studios do**

- Studios choose the source by surface class. Rock, stone, ground, bark and moss start from scans; concrete, plaster and weathered masonry from tileable scans; patterned man-made surfaces (tiles, brick bond, board layout, corrugated metal, trims) from procedural graphs, often fed by scans; hard-surface props from a base-material library painted over bakes; wear, dirt and wetness from procedural masks over scanned imperfection layers and decals; foliage from scanned atlases. [synthesis] [S79][S80][S81][S82][S83][S84][S85]
- Examples. DICE scanned ground, rock and trees for Battlefront, made the scans "intentionally generic and tilable", and made hard surfaces "created with traditional methods" [primary] [S79]. IO Interactive used Substance Designer for "anything with a pattern - corrugated metal, bricks, floor tiles" and shared a base-material library with outsourcers [practitioner] [S84]. At Remedy, "Tileable materials that weren't based on scans were mostly made procedurally" [practitioner] [S83]. Guerrilla used photogrammetry meshes for rocks in Horizon Forbidden West [primary, artist interview] [S86].
- Calibrated scans still get edited so they agree in one scene. Unity's Book of the Dead team "would often tweak the textures (mostly the albedo, tweaking the brightness/levels/curve and often tweaking the colors to unify them across the scene)" [primary] [S81]; Remedy "tweaked them to make sure they were cohesive and within acceptable PBR-ranges" [practitioner] [S83]. DICE: "finding and trusting true PBR values at times was a challenge" [primary] [S79].
- De-light every scan. Shoot in overcast light or shade ("overcast is best"), with a colour chart in every capture; convert RAW to 16-bit linear TIFF; white-balance on the 60% grey patch; take a cross-polarised reference for albedo; remove the remaining light with normal and AO masks or Unity's De-Lighting tool [primary] [S87][S79][S88]. Unreal defines base colour as the colour "photographed using a polarizing filter" [primary] [S89].
- Activision captured its own albedo with cross-polarisation and Spectralon (about 99% reflective) and built a base-material library from it. Albedo looks more saturated than the material does in life: "If you were to try to paint diffuse albedo as it appears, the material will look wrong once rendered." [primary] [S90]
- Albedo limits guard the extremes; they are not targets. Lagarde gives "50-240" sRGB, the DONTNOD chart 50 to 243, Adobe 30 (tolerant) or 50 (strict) to 240, Unity HDRP 0.012 to 0.9 linear and URP 0.01 to 0.90 [primary] [S91][S92][S93][S94][S95]. The sources disagree on charcoal: 0.04 [S91] against 0.02 [S89][S96].
- Real materials, measured: quarry-fresh grey granite reads L* 67.4 ± 3.5, Y 0.37 (0.32 to 0.42); the paper does not state whether specular is included, so the diffuse value is 0.33 to 0.37 [primary; the conversion is synthesis] [S97]. Granite in an old building is yellower and darker, ΔE 11 from quarry stone [primary] [S98][S99]. Sanded oak is Y 0.35 with specular (SCI), about 0.31 diffuse, with C* 21; the same oak after 24 months outdoors is Y 0.18 with specular, about 0.14 diffuse, with C* 4.6 [primary; the conversion is synthesis] [S100][S101]. That oak weathered outdoors in Prague, facing south at 45°, and part of its grey is dust and mould, so it is not an indoor floor [primary] [S100].
- No studio publishes a roughness table by material class: the DONTNOD chart shows only example photos along the roughness scale, and a public database gives coarse values such as brick 0.9 and concrete 0.5 [primary] [S92]; [secondary, a collection of values from other sources] [S96]. Activision measured gloss with a glossmeter at 20, 60 and 85°. Its gunmetal looked "chalky", nine stops dark in the highlight against an HDR photo, and was tuned to within one stop. Materials tuned under skybox-only light drifted towards less gloss. [primary] [S90]. As normal maps mip away, Activision moves their variance into gloss [primary] [S102].
- Wetness: Naughty Dog lerps base colour towards its square and roughness towards 0.1, and artists painted wetness masks "in nearly every scene" [primary] [S103]. Lagarde scales albedo by 1.0 (non-porous) down to 0.2 (porous) [primary] [S104].
- Detail and layers: DICE blurs the unique scan base and adds detail from an array of five tiling textures, faded out by the end of LOD0, and calls over-dense textures (about 10 texture pixels per screen pixel) a pitfall [primary] [S79]. HDRP has one detail map per material or layer, with strengths from 0 to 2; Layered Lit blends up to 4 layers by mask, vertex colour and height [primary] [S105][S106].
- Validators: Unity HDRP flags mean albedo below 0.012 or above 0.9, dielectric F0 outside 0.02 to 0.07 and metals outside 0.45 to 1.0 [primary] [S94]; URP ships presets such as worn asphalt 0.10 to 0.15, old concrete 0.17 to 0.30 and fresh snow 0.85 to 0.95 [primary] [S95]; Substance has validate nodes [primary] [S107]; Frostbite has validation view modes with no published thresholds [primary] [S108]. Files A and C cite different checks of Unity's Material Validator: albedo, 50 to 243 sRGB for non-metals (A), and specular, 40 to 75 sRGB for non-metals (C) [primary] [S21].
- Why materials read too dark: light left in the albedo; occlusion counted twice (Frostbite applies medium and large AO to indirect light only and takes the minimum of the AO terms "to prevent over-darkening"); a light map that already holds the surface colour, which squares the albedo (Blender's "Combined" bake includes material colours); light-map energy errors (Activision's maps were about 4 times too bright from a supersampling bug); sRGB shortcuts; exposure metered after albedo; and tonemapping [primary; the albedo-squared step is synthesis] [S108][S109][S90][S103].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Non-metal albedo limits | 50 to 240 sRGB (Lagarde 2011); 50 to 243 (DONTNOD 2014); 30 tolerant or 50 strict, to 240 (Adobe) | [S91][S92][S93] | primary |
| Engine albedo validators | 0.012 to 0.9 linear mean RGB (HDRP); 0.01 to 0.90 luminance (URP) | [S94][S95] | primary |
| F0, dielectric; metal | 0.02 to 0.07; 0.45 to 1.0 | [S94] | primary |
| Grey granite, quarry-fresh | L* 67.4 ± 3.5; Y 0.37 (0.32 to 0.42); the source does not say whether specular is included, so diffuse is 0.33 to 0.37 (sRGB about 156 to 164) | [S97] | primary (conversion synthesis) |
| Old concrete; grey plaster; clean cement (DONTNOD medians) | 0.24; 0.22; 0.46 linear | [S92] | primary |
| Oak, sanded | Y 0.35 with specular (SCI), about 0.31 diffuse; sRGB (185, 155, 124) with specular; C* 21 | [S100][S101] | primary (conversion synthesis) |
| Oak, 24 months outdoors (Prague, facing south at 45°) | Y 0.18 with specular (SCI), about 0.14 diffuse; sRGB (122, 116, 110) with specular; C* 4.6; the grey is partly dust and mould | [S100] | primary (conversion synthesis) |
| Varnished wood (DONTNOD) | Y 0.13, C* 29 | [S92] | primary |
| Charcoal | 0.02 to 0.04 linear (sources disagree) | [S91][S89][S96] | primary; secondary for [S96] |
| F0, brass; iron | (0.91, 0.78, 0.42); (0.53, 0.51, 0.49) or (0.56, 0.57, 0.58) | [S96][S89] | secondary [S96]; primary [S89] |
| Wet change | albedo times 0.2 to 1.0 by porosity, or squared; roughness to 0.1 | [S104][S103] | primary |
| Highlight tolerance (Activision) | within 1 stop; the "chalky" gunmetal was 9 stops off | [S90] | primary |
| Khronos PBR Neutral exact range | base colours sRGB 80 to 231 under grey analytic light | [S110] | primary |
| Colour error of a "very good" camera | mean ΔC00 3.43, maximum 5.84; about 1 is just noticeable | [S111] | vendor |
| Reference capture (DICE) | over 100,000 photos; over 2,000 assets | [S79] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Albedo of weathered harbour granite | Mean 0.18 to 0.33 linear (sRGB about 118 to 156), C* below 8; joints, tide staining and lichen as separate masks | Cornish granite with lichen may be greener and darker; nobody has measured it |
| Albedo of a worn boathouse oak floor | Mean Y 0.15 to 0.30, C* 6 to 18, a spread of 3 to 6 L* between boards | Nobody has measured old, oiled indoor oak; oil and age darken and yellow it |
| Roughness by material class | Ranges from adjacent measured classes, for example weathered granite 0.7 to 0.95 dry and 0.1 to 0.3 wet, worn oak floor 0.45 to 0.7 | Estimates only; check each against a cross-polarised photo of the real material |
| Detail tile size and blend strength | 1 to 2 texels per screen pixel at the closest common view; detail tile at least 4 times smaller than the base, at a ratio that is not a whole number; detail albedo within ±10 to 15% of neutral; fade out below 1 texel per pixel; at most 3 or 4 height-blended layers; keep a layer only if it changes RMS contrast at the play camera | Not validated; measure detail contrast with the layer on and off |
| Colour-error pass line | Split the test: (1) an unlit chart with tonemapping off or PBR Neutral, mean ΔE00 1 or less, maximum 2 or less; (2) a lit chart under a known grey light, grey patches within 1/3 stop of the expected EV, patches from sRGB 80 to 231 at mean ΔE00 3 or less, maximum 6 or less | Fresnel lifts dark patches by about 4%; leave out the black patch or correct for it |

**For our scene:** if the light-map bake already holds the surface colour (a Blender "Combined" bake, or a Diffuse bake with "Color" on) and the engine multiplies by base colour again, the room renders with albedo squared, which looks dark, saturated and damp [synthesis, file C].

### 1.5 Object selection, counts and placement

**What studios do**

- The room's people and history come first, then the props. Bethesda's lead set dresser dresses to the occupants' "preferences and personalities" [primary] [S112]. Naughty Dog asks "Who lived here?" and says "Nothing is random, and everything must have a purpose or a cause." [primary] [S113]. XCOM 2's artist wrote "WHO lived there" beside each room in the level list [primary] [S114].
- Smith and Worch's rules for placed storytelling: build a "discernible chain of events"; use objects that already carry meaning ("An anonymous rock wouldn't work as well."); tie each moment to the premise; do not show things the player can never do. A deliberate offset, such as "Offsetting a chair in front of that table a little bit.", is story, not noise. [primary] [S115]
- Story props can be layout decisions. A Naughty Dog designer put living plants in an apartment at the blockmesh stage as "one of the main signifiers that this space was currently occupied". [primary] [S116]
- "Story clusters" is not a studio term. Bethesda says "clutter sets" and "PackIns"; practitioners say "propping islands" and "clusters of related details". [primary; practitioner] [S112][S117][S118][S119]
- Dress big, then medium, then small. Practitioners split a scene into primary (architecture), secondary (medium props) and tertiary (clutter, decals) shapes and work largest first [practitioner] [S120][S27][S121]. Detail is uneven on purpose: "Some parts need to be noisy and contrast with other parts very calm." [primary] [S44]. Personal splits are 70/30 (rest against detail) and 80/20 (worn against less worn) [practitioner] [S122][S123]. The 60/30/10 rule is a decorating colour rule, not a form rule [vendor/weak] [S124].
- No studio publishes counts. Todd Howard: "We will not do enough clutter, and then we will over-clutter, and there's too much stuff everywhere and then we de-clutter. Every single day." [primary via secondary] [S125]. Starfield's item list ended about 20 times its first estimate [primary] [S112]. The only hard caps are technical: for live physics bodies in The Last of Us Part II, "anything up to around 1000 is generally okay" [primary] [S126]. A hero prop is rare: The Level Design Book's example is used "only once throughout the entire map" [practitioner] [S119].
- From concept to asset list: decide whether a concept is meant "to inspire" or to "solve a specific visual design problem", then list assets with priority and time; "Small rare details deserve less time." [practitioner] [S119]. Naughty Dog concepts almost every space [primary] [S127]; Shardbound's concept "wasn't something to precisely duplicate" [primary] [S128].
- Spend detail where the player looks. Arkane asks whether a detail "will really be essential" in a dark corner [primary] [S129]; Boss Key: "we don't reduce detail so much as focus it" [primary] [S130]; The Witness designs by subtraction [secondary] [S131].
- Ground loose props with physics. Bethesda drops them with "Run Havok Sim", which is "much faster and often more accurate than manually placing", then settles the whole area again and checks that nothing fell through shelves or tables [primary] [S132][S133]. Blender Studio checks contact points at the lowest subdivision level [practitioner] [S134].
- Rotate and offset by hand: "place one rock, then duplicate, shrink, rotate, and slightly offset... and repeat" [practitioner] [S119]; "Skewing and rotating everything a little bit helps a lot", with 4 or 5 different props per propping island [practitioner] [S118]. Smith and Worch tie an offset to an event, not to a random seed [primary] [S115].
- Check placement with footprints, tools and play. Guerrilla gives every procedurally placed asset a footprint [primary] [S135]. The sizes quoted for it (large trees 6 m apart, bushes 1 m) are unverified: the primary slides do not show them, and their only source, a translation, is offline [unverified] [S136]. Naughty Dog cleared clutter where rope physics ran and planned sightline blockers with designers [primary] [S126]. BeamNG's Level Validator finds floating objects and warns of false positives [primary, vendor tool] [S137]. "No screenshot can replace a playtest." [practitioner] [S34]
- Props shape the light. "A motivated light is a light source with a plausible fixture." [practitioner] [S138]; two similar sources frame what sits between them [practitioner] [S139]. Naughty Dog chose body-bag racks partly because they "cast interesting and broken shadows throughout the space" [primary] [S140]; Shardbound added trees "to frame the picture and bring some depth and shadows" [primary] [S128]; off-camera "flags" were "used constantly in Prince of Persia", where the camera was fixed on two axes [practitioner] [S141].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Starfield clutter item list | about 20 times the first estimate | [S112] | primary |
| Live physics bodies (The Last of Us Part II) | "up to around 1000 is generally okay" | [S126] | primary |
| Horizon procedural placement | more than 500 asset types; more than 100,000 objects in the scene | [S135] | primary |
| Horizon footprints | large trees 6 m apart; bushes 1 m (not in the primary slides; the only source, a translation, is offline) | [S136] | unverified |
| Hero prop frequency | once per map | [S119] | practitioner |
| Props per propping island | 4 to 5 different props | [S118] | practitioner |
| Rest against detail; worn against less worn | 70/30; 80/20 (personal rules) | [S122][S123] | practitioner |
| Rule of odds | matters only up to about 5 to 7 items; not found in any game studio source | [S142] | vendor/weak |
| Third-party floating and sunken thresholds | 2 cm and 3 cm (example) | [S143] | vendor/weak |
| Size of one pixel, 60° vertical, 1,080 px | 1.5 mm at 1.5 m; 2.9 mm at 3 m | arithmetic, file E | synthesis |
| Our density | about 40 props over 78 m² (old room) = 0.51 per m²; over 57.3 m² (new room) = 0.70 per m² | arithmetic on the room spec | synthesis |

File E computed the pixel size at a 60° field. At the same distance the 40° play camera has smaller pixels and the 70° and 72° judged cameras have larger ones, so a pixel tolerance must use the camera that judges each view [synthesis].

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Props per m², unique assets per room, clutter share | Every row in the placement table names its wall's job and its story reason | Becomes paperwork if nobody reviews it |
| How dressed a wall should be | No wall without a large anchor; each wall's dressed length within about 15 percentage points of the concept's, or a written reason for the cut | The AI concept overfills, so its share can be too high to copy |
| Floating and interpenetration tolerance | Zero props inside a reserve; a floating gap no larger than one pixel at the nearest judged camera distance (about 1 to 3 mm at 1080p, 1.5 to 3 m); hard props on hard floors not sunk; soft items (rope coils, sacks, oilskins) may sink 5 to 10 mm | Depends on resolution and lens; items that lean on purpose need an explicit waiver |
| Rotation jitter in degrees | Every loose item is the output of a physics settle or has a stated contact (two points for a leaning oar, a hook for an oilskin) | Settled poses can look accidental; keep the ones that tell a story |
| Composition from the cameras | From each camera stop, nothing between the camera and the cue ball; each wall shows at least one cast shadow from a prop | The shadow target can push props into lamp cones; the cone reserve wins |

**For our scene:** cut in this order: (1) anything inside a reserved zone, (2) items that no judged camera sees, (3) small unique items that need their own model (replace them with a reusable set or a decal), (4) duplicates that read as copies from one camera; keep each wall's large anchor shape to the last, because it carries the silhouette that makes a wall look dressed [synthesis, file E].

### 1.6 Lighting: design, units, exposure, baked light, probes, shadows, contact and reflections

**What studios do**

- The key light is the master. A Naughty Dog lighting artist adds fills and bounce only "to compliment the key", and says too many lights give "muddy, confusing direction" [primary] [S24]. Light should never look unnatural, "e.g. a light coming from an unseen source" [primary] [S126].
- Interiors are harder than exteriors. Naughty Dog's Boon Cotter describes "weeks (or months)" of extra lights to fill dark corners, fake bounce and exaggerate contrast; senior artists add "fake invisible rim, fill and bounce lights"; Infinity Ward names over-lighting as the usual junior mistake and asks for "areas of rest"; Rockstar says realistic lighting is "all about the ratio of direct to indirect lighting and balancing from exposure". Set the ratios first and the exposure last; a Ready at Dawn artist keeps all post-processing off "except exposure" until the end. [primary] [S144]
- No constant ambient term, but motivated fill. Epic: "Avoid ambient lighting! Ambient lighting like the Ambient cubemap adds a constant ambient term to your level, which reduces contrast in indirectly lit areas." The same section wants dark areas not "completely black, but still have detail noticeable" [primary] [S145]. Naughty Dog bakes sky and sun GI as "a good baseline" and sculpts each area with hand-placed lights; it paints ambient shadows, mainly outdoors; in interiors it "would quite often block off the sun/sky" and use "area lights up and outside of our windows/doors" [primary] [S126]. Horizon uses "bake-only" lights to "paint with light" [primary] [S146]; faint fills get their specular turned off [practitioner] [S26]; black bounce cards remove unwanted bounce [primary] [S24].
- The pool standard for sanctioned tournament tables asks for at least 520 lux on the bed and rails at every point, with a screen or reflector so the centre "does not receive noticeably more lighting" than the rails and corners; at least 50 lux in the rest of the venue; 5,000 lux is blinding in direct view; lamps hang at least 1.016 m (movable) or 1.65 m (fixed) above the bed [primary] [S147]. That implies about 10:1 (3.3 stops) table to room only if both minimums are met exactly; the standard sets no ratio [synthesis]. Film uses key-to-fill ratios of 2:1, 4:1, 8:1 and 16:1 or more for soft, drama, noir and low key [practitioner] [S148][S149][S150].
- Use physical units from real bulbs: a decorative lamp gives 200 to 300 lm, a regular room's ceiling lamp 400 to 800 lm, a candle about 12.57 lm [primary] [S151]; incandescent 40, 60, 75 and 100 W bulbs give 450, 800, 1,100 and 1,600 lm [primary] [S152]. Frostbite measured a 625 lm bulb at 57 lux at 1 m (50 in game), treats point lights as "our reference lights for all intensity calibration", and chose physical units so a rig can move between scenes [primary] [S108]. Colour temperatures: candle flame 1,850 K, standard incandescent 2,400 K, "Soft white" LED or CFL 2,700 K, moonlight 4,100 to 4,150 K [practitioner] [S153].
- Exposure: with K = 12.5, L = 2^(EV100 − 3) cd/m² [primary] [S108][S154]. Interiors sit at EV100 4 to 7 in Unity's lighting guide [primary] [S155], and home interiors at 5 to 7 in the ANSI table [practitioner] [S154]; the two sources differ by one stop at the low end. Unreal's manual mode is "unaffected by the luminance in the scene", and HDRP's Fixed mode suits "a relatively uniform exposure" [primary] [S156][S157]. Frostbite and Activision meter the light before albedo, because metering after albedo exposes a dark room too bright [primary] [S108][S90].
- Light-map density in practice: Unity's default is 40 texels per metre (2.5 cm) and Enlighten indirect 2 per metre (50 cm) [primary] [S59]; Unreal's density view calls 0.2 texels per cm "ideal" [practitioner] [S77]; Battlefront used about 50 cm and Battlefront II about 25 cm texels for indirect maps [primary] [S158]. Epic puts resolution where the lighting is high-frequency and notes that baked AO "requires a fairly high lightmap resolution" [primary] [S145]; Frostbite's denoiser works best with "relatively consistent texel density over the scene" [primary] [S159].
- Directional light maps: The Last of Us stores one ambient colour plus one direction and colour per texel, fitted from an SH bake, and low-pass filters the direction where it jumps at shadow edges [primary; the filter detail is from a practitioner summary] [S160]. Call of Duty: Infinite Warfare stores ambient plus highlight direction in BC6H [primary] [S161]. The Order: 1886 stored 5 to 12 spherical-Gaussian lobes [primary/practitioner] [S162]. Unity's directional mode "uses twice as much texture memory as Non-directional mode" (2017.4 and 2018.4 manuals) [primary] [S163].
- Each object gets one source of indirect light, chosen by size and shape. Call of Duty uses light maps "fairly sparingly, on big, structural geometry only" and probes for the rest, with several probe samples per object [primary] [S161]. Unity: only "large and complex" objects belong in the light map; "Smaller and convex" objects should use probes, and they still write GI into the light map under them [primary] [S164][S165]. A Naughty Dog lighting artist's own rule of thumb: geometry larger than the hero gets a light map, and smaller geometry gets vertex-baked light [primary] [S24]. Quantum Break spaced probes 0.5 m apart near static geometry and 2 m and 8 m apart in open space [primary] [S166]; probes leak through thin walls unless the walls are thicker or the probes store visibility [primary] [S167][S161].
- Grounding needs several layers together: a key-light shadow that is sharp at the contact, indirect occlusion in the light map plus screen-space AO, and specular occlusion [synthesis] [S168][S169][S170]. GTAO costs 0.5 ms on PS4 at 1080p, has a multi-bounce fit against over-dark corners, and belongs on indirect light only [primary] [S169]. Unreal presents distance-field AO as "Shadowing for Movable Sky Lights" with "invasive limitations"; its UE 4.27 page offers it to ground movable meshes and says it also works with precomputed lighting. Unreal grounds static props through precomputed lighting [primary] [S171][S172]. The Last of Us has a closed-form sphere occlusion that is exact for spheres [primary] [S160].
- Reflections: blend parallax-corrected cubemaps on the GPU (four 128² cubemaps in 0.28 ms on PS3), one at the centre of each strongly reflective surface and one per area of distinct light [primary] [S173]. Unreal fades the cubemap into the light map's indirect diffuse by roughness, full at 0.3 and none below 0.1, to cut leaks in dark areas [primary] [S174]. Planar reflections render the scene twice: +23 ms in one demo, +1.67 ms with precomputed light [primary] [S175].
- Room shape and rebakes. Interreflection follows Sumpner: E_total = E_direct / (1 − ρ) [primary] [S176]; areas with no direct skylight "usually look dark and gloomy" [practitioner] [S177]. To avoid repeat bakes, one level designer turns light baking off while blocking out [practitioner] [S26]. Studios use preview bakes for the rig but not for contact detail [primary] [S145], use a GPU preview that cut feedback from "minutes to hours" to "seconds to minutes" [primary] [S159], keep direct light live and bake only shadowing and indirect light (stationary lights) [primary] [S178], and bake light groups as separate layers (Horizon baked sun bounce at 4 times of day) [primary] [S146].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Pool bed and rails, minimum | 520 lux at every point | [S147] | primary |
| Rest of a pool venue, minimum | 50 lux | [S147] | primary |
| Blinding light at the table | 5,000 lux, direct view | [S147] | primary |
| Lamp height above the bed | at least 1.016 m movable; at least 1.65 m fixed | [S147] | primary |
| Table to room, implied | about 10:1, 3.3 stops, only if both minimums are met exactly; the standard sets no ratio | [S147] | synthesis |
| Key-to-fill ratios | 2:1 / 4:1 / 8:1 / 16:1 or more (1 / 2 / 3 / 4+ stops) | [S148][S149][S150] | practitioner |
| Lamp flux | decorative 200 to 300 lm; room ceiling 400 to 800 lm; candle 12.57 lm | [S151] | primary |
| Room illuminance | bedroom 150 to 300 lux; office 300 to 500; city street at night 30 | [S151] | primary |
| Incandescent 40 / 60 / 75 / 100 W | 450 / 800 / 1,100 / 1,600 lm | [S152] | primary |
| Frostbite measured bulbs | 625 lm gives 57 lux at 1 m (50 in game); 1,200 lm gives 122 lux (95) | [S108] | primary |
| EV100, interiors | 4 to 7 (Unity, interiors); 5 to 7 (ANSI, home interiors) | [S155][S154] | primary; practitioner |
| EV100 to luminance | L = 2^(EV − 3) cd/m² (K = 12.5) | [S108][S154] | primary |
| Colour temperature | candle 1,850 K; incandescent 2,400 K; soft white 2,550 to 2,700 K; moonlight 4,100 to 4,150 K | [S153] | practitioner |
| Light-map texel | Unity 2.5 cm; Unity Enlighten 50 cm; Battlefront 50 cm; Battlefront II 25 cm (about 4 times the data) | [S59][S158] | primary |
| Directional light-map texture memory (Unity) | twice non-directional: "uses twice as much texture memory" (2017.4 and 2018.4 manuals) | [S163] | primary |
| Probe spacing (Quantum Break) | 0.5 m near geometry; 2 m and 8 m further out | [S166] | primary |
| Probes per level (Call of Duty: Infinite Warfare) | about 100k, about 60 MB | [S161] | primary |
| Unreal volumetric light map | 4 x 4 x 4 cell bricks; 200 cm default cell | [S179] | primary; practitioner |
| HDRP shadow atlas | 4,096²; 4 directional cascades | [S180] | primary |
| Unreal contact shadow length | 0.1 of the screen in examples; off by default | [S168] | primary |
| GTAO | 0.5 ms on PS4 at 1080p; 96 effective directions per pixel | [S169] | primary |
| Cubemap mixing by roughness (Unreal) | full at 0.3; none below 0.1 | [S174] | primary |
| Planar reflection cost | +23 ms (dynamic demo); +1.67 ms (precomputed scene) | [S175] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Key-to-fill or table-to-room ratio for a game interior | Measured before tone mapping: table bed 1.5 to 2 stops above middle grey; walls lit by a practical 2 to 3 stops below the bed; corners and ceiling between fixtures 5 to 6 stops below the bed, never zero | The bottom 2 stops can crush to black on phones and dim screens; check the corners on the target display |
| Exposure for a pool room | One fixed exposure per look, set from the table (near EV100 6 puts felt at 520 lux about 1.6 stops over middle grey), or auto exposure metered on the table only | Felt albedo (0.15) and stone albedo (0.3) are assumptions; measure them |
| Distance from a visible wall to its source | A motivated source within about 2 m of each wall area the camera sees, so the wall shows a pool and a gradient | More sources cost more; turn shadows off on the small fills |
| Bake layers | Each room light group in its own layer, capped at 3 to 4; iterate at a quarter of the texel density, then bake full density once | Layers cost memory and decode time in the browser |
| Probe spacing for an interior | About 0.5 m near the table and walls, about 3,000 probes for this room | None stated in file D |
| Interior shadow-map size | No target proposed; for scale, a 90° spot light with a 512 map gives 2 mm texels at 0.5 m and 8 mm at 2 m | None stated |

**For our scene:** a point source's gradient falls at about 2.9/d stops per metre. In the old room, lit from over the table, the end walls (6.0 m away) got about 2.5 stops less direct light than the stove wall (2.557 m) and 1.2 stops less than the near wall (3.943 m), with the flattest gradient (about half a stop per metre); the near wall, 1.4 m deeper than the stove side, sat further into that flat zone, which fits what the team saw. The new near wall at 2.9 m and landward wall at 4.5 m move both closer to the steep part [synthesis; recomputed from file D's rule with the room spec in file I, because file D's brief gave a 12 x 7.4 m room, which was wrong].

### 1.7 Composition, framing, colour and grade

**What studios do**

- Plan values before detail. Naughty Dog's Uncharted 2 slides: "ALWAYS START WITH GOOD VALUE PLAN, EVEN IF IT TAKES JUST 5 MINUTES". Each concept starts with "simple geometric shapes" and the "fewest values", with texture added "only after my colors and values are right". [primary] [S181]. No source names three values as a studio rule [synthesis].
- Check the read by squinting, blurring and greyscale. Shaver: "The things that are standing out are the things players will likely notice first" [primary] [S182]. Valve had an engine mode where artists "just see value" [primary] [S183]. Indivisible's world builder checked compositions in greyscale and darkened assets that were too bright [practitioner] [S184].
- Frame the goal. Shaver frames it and uses "pinching" so the player stands where the frame works [primary] [S182]. Rockstar's Bellard puts the weight near a third, avoids tangents, and builds foreground, midground and background layers; eye-tracking shows that eyes do not follow composition lines, and in task mode players look for meaning, such as doors and exits, more than for light [secondary, a third-party transcript of a primary talk] [S7]. This conflicts with Shaver's "Players are attracted to the light"; file A treats light as a strong cue, not a guarantee [synthesis].
- Build a readability order. Valve's Team Fortress 2 reads in three steps (team colour, silhouette, detail at chest height), with value contrast between ground, buildings and sky and simple forms behind characters [primary] [S183].
- Composition depends on how free the camera is. For free cameras, "The player never plays your screenshot."; where the layout constrains the camera, "Your layout is a lighting tool." [practitioner] [S34][S138]. Ong set beauty cameras early and checked that each had a foreground, midground and background [practitioner] [S27]. A pool game's cameras orbit one table on known paths, so composition matters more than in a shooter [synthesis, file E].
- Design colour. Naughty Dog supplies colour keys with the concepts and lights from "color scripts or reference pictures or movies" [primary] [S4][S1]. Uncharted 2: "COLOR NEEDS TO BE DESIGNED LIKE EVERYTHING ELSE"; the same model and textures with only the lighting changed "COMPLETELY ALTERED THE MOOD" [primary] [S181].
- Expose for the mid tones. Frostbite: "expose the scene such that the most interesting parts are in the mid tones", then tonemap the rest [primary] [S185]. Frostbite's meter constant K = 12.5 sits about half a stop under middle grey [primary] [S108]; Unreal's auto exposure meters towards middle grey [primary] [S156]. Sucker Punch found that, in the Infamous games, an exposure and albedo feedback loop made albedos too dark; for Ghost of Tsushima it built a diffuse colour reference chart and moved to a primarily illuminance-based exposure, using luminance only when highlights pass a threshold [primary] [S186].
- Fix the tone curve for the whole project and grade separately. Filmic tonemapping in games came from Naughty Dog [primary] [S187]. Unreal's Film settings (slope 0.88, toe 0.55, shoulder 0.26, black clip 0, white clip 0.04) should be set "project-wide" and "not changed dynamically or on a shot-by-shot basis", with Color Grading for artistic changes [primary] [S188]. Per-channel filmic curves shift hue (bright blue to cyan, orange to yellow), so Frostbite moved to a hue-preserving display mapper [primary] [S185]; ACES also skews hue and desaturates bright colours [primary] [S110][S189].
- Grade with a LUT, per area or lighting state. Legacy Frostbite and Sucker Punch grade 32³ sRGB LUTs in Photoshop; Frostbite HDR grades once in a 33³ PQ LUT in DaVinci Resolve, "grade once, output many"; CDPR used a custom .cube film LUT made in Nuke; Mirror's Edge interpolated RGB and luminance curves between areas; Sucker Punch added an artist white-balance control (Bradford adaptation) [primary] [S185][S186][S190][S191]. For mixed light, "The correct way to handle white balancing for HDRIs will be to do an automatic white balance at runtime as part of the game's postprocessing." [primary] [S192]
- Post-effect sliders have no common unit. Unity HDRP clamps vignette, grain and chromatic aberration to 0 to 1, default 0 [primary] [S193]; Unreal's chromatic aberration is "in percent" and its default vignette is 0.4 [primary; practitioner] [S194][S195]; the pmndrs library defaults vignette darkness and offset to 0.5 [primary] [S196].
- Bloom conserves energy only with the threshold off (Unreal −1, HDRP 0), and a normal eye perceives about 10% scattered light [primary] [S194][S197][S198].
- The same 18% card lands at different code values by tone curve: 35% of the sRGB range with ACES 2 at 100-nit SDR, 41% with Khronos PBR Neutral, 43% with Reinhard, 46% with no tone curve, 50% with three.js ACES Filmic and AgX [synthesis, from docs and source code] [S199][S200]. ARRI says mid-grey in video "isn't standardized" (40 to 50% in sources) [primary] [S201]. SDR is specified at 0.1 to 100 nits, but TVs show it at about 200 to 400 [primary] [S185].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| ACES 2 output of scene 0.18 | 10 nits on a 100-nit SDR display; 14.5 nits on a 1,000-nit display | [S199] | primary |
| Scene 0.18 after common web tone curves | 89/255 (ACES 2 SDR) to 128/255 (AgX): 35% to 50% of the range | [S199][S200] | synthesis |
| Meter constant K | 12.5 (ISO 2720 allows 10.6 to 13.4) | [S108] | primary |
| Mid-grey video signal | 40 to 50% in sources; ARRI LogC3 39% at EI 800, LogC4 28% | [S201] | primary |
| SDR range | 0.1 to 100 nits specified; TVs show 200 to 400 | [S185] | primary |
| Grading LUT size | 32³ sRGB (legacy Frostbite, Sucker Punch); 33³ PQ (Frostbite HDR) | [S185][S186] | primary |
| Unreal Film defaults | slope 0.88, toe 0.55, shoulder 0.26, black clip 0, white clip 0.04 | [S188] | primary |
| HDRP post intensities | vignette, grain, chromatic aberration, bloom 0 to 1, default 0; bloom scatter 0.7; threshold 0 | [S193] | primary |
| Unreal post units | grain 0 to 1; vignette 0 to 1, default 0.4; chromatic aberration in percent | [S194][S195] | primary; practitioner |
| pmndrs vignette defaults | darkness 0.5, offset 0.5 | [S196] | primary |
| Bloom threshold that conserves energy | Unreal −1; HDRP 0 | [S194][S197] | primary |
| Scattered light in the eye | about 10% perceived (physical up to 40%) | [S198] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Mid-grey code value | An 18% card under the table key lands within ±1/3 stop of the chosen tone curve's mid-grey code (for example 89/255 with ACES 2 SDR, 105/255 with Khronos PBR Neutral) | The mood may want the room darker; record a deliberate offset per lighting state |
| Value range per zone | Downscale the frame to 64 px wide, blur, convert to CIE L*, split at L* 33 and 66; pass if the table bed is in the top band as one connected region and no non-emitter region larger than the table is in the top band | The band edges are arbitrary; the open doors at dusk may sit in the top band |
| Focal share of the frame; focal contrast | In at least 80% of sampled player cameras, the table is the peak of a bottom-up saliency map | Bottom-up only; players in task mode follow meaning, so this cannot prove where they look |
| A "restrained" post range | Measure the output, not the slider: vignette corner falloff at most 0.5 stop on a flat grey frame; colour split at the frame corner at most 1 px at 1080p; grain RMS at mid-grey at most 2 sRGB code values | Taste choices; they make the effect measurable and engine-independent, not "correct" |
| Bloom amount | Photograph a bare bulb of the pendant type at the game's exposure for that state; match the radius where luminance falls to 10% of the core within ±25%; keep the threshold off | A camera lens scatters differently from the eye; the photo sets one lens look |
| White point and saturation | One white point per lighting state, in kelvin or xy; a grey card lit only by the chosen neutral source reads a* and b* within ±3 | A warm room is the point of this scene; pick the neutral source on purpose |

**For our scene:** an AI concept has no grey card, so there is no mid-grey to match in it; the research says to choose the tone curve, record the code value where it puts 0.18, and set exposure so an 18% card under the table's key light lands within ±1/3 stop of that value [synthesis, file A].

### 1.8 How studios judge "photoreal"

**What studios do**

- Shoot your own reference with charts. DICE visited the Battlefront film locations with a Canon 6D, a 24 mm lens, a tripod and a colour chart, and shot "over 100,000 photos" [primary] [S79]. Epic shot a ColorChecker plus grey and chrome balls to record the intensity and direction of light [primary] [S202]. Lagarde describes EA's method: wait for an overcast day, shoot RAW with a Macbeth chart, and calibrate exposure to the chart [primary] [S91]. Unity white-balances photogrammetry on the 60% grey patch [primary] [S87].
- Measure real light. Frostbite read sun and sky with a light meter in Stockholm: 113,600 lux at 1 pm and 39,800 lux at 6:30 pm [primary] [S108].
- Put charts in the engine. Unity HDRP ships a Color Checker tool with colour, greyscale (measured cross-polarised), middle-grey, reflection, stepped-luminance and material modes [primary] [S203].
- Meter the game like a camera. Activision built an in-game spot meter (EV), read it on in-game colour checkers against recorded real EVs, and showed HDR photos before tonemapping next to the render. The lit-to-shadow EV difference is "probably the most important ratio". The meter found light maps about 4 times too bright from a supersampling bug. [primary] [S90]
- Tune materials in a test level with several standard lighting environments. Activision tuned most materials in a sunny setting and checked them against overcast, sunset and night; early whiteboxes were judged by measurement [primary] [S90].
- Compare against a path-traced ground truth. CDPR's lighting art director compared HDR data from the game and from an external path tracer in Nuke, "regardless of colour, space, or exposure" [primary, vendor-hosted] [S190]. Activision matched a real Cornell box, then an Arnold render, then the game [primary] [S90].
- Step back or squint, and ask whether the broad image is plausible [primary] [S90].
- Lighting is the first cue. People judge reflectance more reliably under real-world lighting than under simple artificial lights [primary] [S204]. No source ranks a material cue, such as roughness, above lighting [synthesis, file C].
- Blind tests are academic, not studio gates. Cornell (1986): with a simple box seen upside down through view cameras in a dark room, and the light source hidden, "9 out of 20 people, or 45 percent, selected the wrong answer" between a real box and a render [primary] [S205]. The viewing was so restricted that the result says little about a player who looks freely at a game frame [synthesis]. Untrained observers who judged faces reached d′ 1.45 to 1.73, with a strong bias to say "photo" (β about 2.46), and about 80% accuracy after short training [primary] [S206]. Twenty professional photographers and photo editors could not tell photoreal CG from photos [primary, abstract] [S207]. ITU-R BT.500: "at least 15 observers should be used"; with fewer, the study is "informal". BT.500 also says observers should not have been involved in developing the system under test, so the artists who built the scene are not valid observers [primary] [S208]. BT.500 is a television picture-quality method, so its use for a photoreal test is by analogy [synthesis].
- No games-industry source publishes a photoreal threshold [synthesis, file A].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Cornell box blind test | 20 observers; 45% wrong (chance); upside-down view through view cameras, dark room, light source hidden | [S205] | primary |
| CG against photo, faces | d′ 1.45 to 1.73 untrained; bias β about 2.46; about 80% after training | [S206] | primary |
| Subjective test panel | at least 15 observers, or the result is "informal"; none involved in developing the system | [S208] | primary |
| Chance that 1 of k guessing observers "fails" | 87.5% for 3; 96.9% for 5 | binomial, file A | synthesis |
| Correct answers for p < 0.05 (one-sided, two choices) | 15 of 20; 26 of 40; 59 of 100 | binomial, file A | synthesis |
| Sun plus sky, Stockholm, July | 113,600 lux at 1 pm; 39,800 lux at 6:30 pm | [S108] | primary |
| Highlight match judged not noticeable (Activision) | within 1 stop | [S90] | primary |
| Reference capture (DICE) | over 100,000 photos; over 2,000 assets | [S79] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Photoreal threshold | Blind test of single images, up to 5 s each at game resolution: about 20 photos of comparable real rooms (pubs, boathouses, billiard rooms at dusk) mixed with about 20 game frames; at least 15 human observers for a formal result; pass if pooled d′ is 0.5 or less and the upper bound of its 95% interval is 1.0 or less | Small teams cannot easily recruit 15 strangers; observers who know the game are biased; an AI classifier is a different test and must not stand in for people |
| Calibration in the scene | A grey card, a colour chart and roughness balls in the scene; physical light units; the same scene rendered offline in a path tracer and compared in HDR at the same exposure (file A); a material test scene with one neutral grey light, EV read on the grey patches and the lit-to-shadow ratio checked before material tuning (file C) | None stated in files A and C |

**For our scene:** our reference is AI concept art, not a photograph, so a blind test against it measures how well we match its style, not realism [synthesis, file A].

### 1.9 Delivering a baked-light scene in a browser

**What studios do**

- Store baked radiance as HDR. Unity uses RGBM (0 to 34.49 linear), dLDR (0 to 2), BC6H or RGB9E5 by platform, and DXT5 at 8 bits per pixel on Unity Web; it reports that block compression makes RGBM look bad on some platforms [primary] [S209]. Unreal stores log luminance plus chroma and SH directionality in two halves of one texture, and its HQ maps are twice the LQ size [primary source code; practitioner] [S210][S211]. Frostbite stores RGB L1 SH at 4 bytes per texel (2.5 in low quality), so a 4096² map takes 64 MB [primary] [S158].
- Directional maps add storage. Unity's directional mode "uses twice as much texture memory as Non-directional mode" (2017.4 and 2018.4 manuals) [primary] [S163]; Bakery uses 2 to 4 maps by mode [primary] [S212]; Godot's SH maps have "larger file sizes" [primary] [S213]. PlayCanvas bakes at run time and claims this "is faster than downloading many lightmap textures" [primary] [S214]. glTF has no ratified light-map extension, so each web engine carries light maps its own way [primary] [S215].
- WebGPU sets hard limits: no 3-channel 8-bit format (an rgb8 map lands as rgba8unorm at 4 bytes); rgb9e5ufloat is the cheapest uncompressed HDR format on every device (4 bytes, filterable); BC6H needs a feature that desktops have and most phones lack; no WebGPU format is ASTC HDR; the default largest 2D texture is 8,192 and the largest buffer 256 MiB [primary] [S216]. Basis UASTC HDR 4x4 in KTX2 is 8 bits per pixel and transcodes to BC6H, or to RGB9E5 or half float where the GPU has neither BC6H nor ASTC HDR [primary] [S217]; three.js transcodes it since October 2024 [primary] [S218].
- Keep textures compressed on the GPU: 4 to 8 times less memory and upload time [practitioner] [S219]. A 2048² map takes 21.33 MiB of GPU memory as PNG, JPEG or WebP against 5.33 MiB as UASTC KTX2, both with mips; the slide's 4.00 MB for KTX2 leaves out the mips [practitioner, at a Khronos event] [S220].
- Ship binary beside a small manifest. Base64 adds 33%, and the glTF specification says data URLs "SHOULD NOT be used for binary resources larger than what would be reasonable to be embedded in JSON" [primary] [S215]; a glTF maintainer measured the embedded form 20 to 30% larger and slower to parse [practitioner] [S221]. In the research team's test on a fast desktop at normal CPU speed, JSON.parse of an 84 MB file of base64 strings took 14 to 16 ms, and a re-run gave the same result. Decoding 56 MB of base64 took 10 to 12 ms with Uint8Array.fromBase64, 82 to 95 ms with atob and a loop, and about 2 s with Uint8Array.from and a callback. The test script held several copies of the payload at once (text, parsed strings and decoded arrays); its memory readings were not controlled, so they show the pattern, not a size [measured, file F]. The figures at a slowed CPU are single runs that varied by up to 2 times between runs, and a slowed CPU does not model a phone's memory bandwidth [measured, the source review's re-run].
- Decode in workers and transfer the buffers: a transfer is "a fast and efficient zero-copy operation" [primary] [S222]. The meshopt decoder runs at about 1 GB/s; Draco was 25 and 39 times slower in its author's tests, though Draco files are usually smaller [practitioner] [S223].
- Stream by level of detail. KTX2 stores mips smallest first, "to display a low resolution image quickly without waiting for the entire texture" [primary] [S224]; Babylon.js loads glTF LODs lowest first [primary] [S225]; Needle claims a "~90% smaller initial download" but does not apply this to light maps by default [vendor] [S226].
- Respect the human limits for waiting: 0.1 s feels instant, 1 s keeps the flow of thought, 10 s loses attention [primary] [S227]. NN/g: "Use a progress indicator for any action that takes longer than about 1.0 second"; if progress "moves quickly only to hang on the last percentage remaining, the user will become frustrated" [primary] [S228]. RAIL: work in chunks of 50 ms or less, answer input within 100 ms, and make a first load interactive in 5 s or less on a mid-range phone [primary] [S229]. Xbox certification fails a static screen over 20 s; that is a fail line, not a target [primary] [S230].
- Drive progress from counted items. With gzip or Brotli, Content-Length is the compressed size while a fetch stream yields decompressed bytes, so progress computed from the two can pass 100% [practitioner; primary] [S231][S232]. CSS animations on transform and opacity keep running while the main thread is busy [primary] [S233].
- Budget per device class. PlayCanvas gives 100 to 200 draw calls a frame as "a rough target for low end mobile devices" [primary] [S234]; a Quest 2 handles 80 to 600 draw calls and 750k to 1M triangles in a native app [primary] [S235]. A WebKit engineer (2023) gives iOS Safari pages "2-3 gb, it depends on the device model. This covers all memory, including GPU memory." That is a mailing-list answer, not Apple documentation, and device limits may have changed since [primary] [S236]; practitioners see kills at 300 to 400 MB on older iPhones, with reload loops and no webglcontextlost event [practitioner] [S237]. Apple, three.js and Babylon.js publish no WebGPU scene budgets [synthesis].
- Measure each stage. Mark each file's fetch, decode, transcode, upload and first frame with performance.mark and performance.measure [primary] [S238]; a PerformanceObserver on long-animation-frame reports every frame over 50 ms with its blocking scripts [primary] [S239]; WebGPU timestamp queries are rounded to 100 µs [primary] [S240]; performance.memory exists only in Chrome and Edge, so phone memory needs a real iPhone [primary] [S241].
- Ship only what is referenced. Unreal cooks only maps and what they reference, and can fail a cook that includes development-only assets [primary] [S242]; Unity ships everything in a Resources folder "even if they're not referenced by anything" [primary] [S243]; glTF Transform's prune and dedup remove unused and duplicate data [primary] [S244]; Vite copies the public folder into the build "as-is" [primary] [S245].

**Numbers that matter**

| Number | Value | Source | Tag |
| --- | --- | --- | --- |
| Base64 size overhead | +33% (measured 33.3%) | [S215]; file F | primary; measured |
| JSON.parse of 84 MB of base64 strings | 14 to 16 ms at normal CPU speed (reproduced); 43 ms at 4 times and 86 ms at 6 times CPU slowdown, single runs that vary by up to 2 times | file F; re-run | measured |
| Base64 decode of 56 MB | 10 to 12 ms (fromBase64); 82 to 95 ms (atob plus a loop); 2,073 ms (Uint8Array.from with a callback, one run) | file F; re-run | measured |
| Uint8Array.fromBase64 in all major browsers | since September 2025 | [S246] | primary |
| Response-time limits | 0.1 s, 1 s, 10 s | [S227] | primary |
| Progress indicator; looped; percent-done | after about 1 s; 2 to 10 s; 10 s or more | [S228] | primary |
| Long task; long animation frame | over 50 ms | [S247][S239] | primary |
| INP "good" | 200 ms or less | [S247] | primary |
| First load, mid-range phone | 5 s or less; later loads under 2 s | [S229] | primary |
| Xbox fail lines | static screen over 20 s; loading over 2 min with no progress | [S230] | primary |
| Unity light maps on Web | DXT5, 8 bits per pixel | [S209] | primary |
| UASTC HDR 4x4; ASTC HDR 6x6 | 8 bits per pixel; 3.56 bits per pixel | [S217] | primary |
| rgb9e5ufloat | 4 bytes, filterable | [S216] | primary |
| WebGPU largest 2D texture; buffer | 8,192 (4,096 in compatibility mode); 256 MiB | [S216] | primary |
| 2048² map with mips in GPU memory | 21.33 MiB as rgba8unorm; 5.33 MiB in a 1-byte block format | [S216] | synthesis |
| Frostbite SH light map, 4096² | 64 MB (40 MB in low quality) | [S158] | primary |
| Draw calls, low-end phone | 100 to 200 a frame, "a rough target" | [S234] | primary |
| Quest 2; Quest 3 (native) | 80 to 600 draw calls and 750k to 1M triangles; 200 to 1,000 and 1.3M to 1.8M | [S235] | primary |
| One AR model on a phone | up to 100k triangles, textures up to 2048², 10 MB recommended, 15 MB maximum | [S248] | primary |
| One product model on the web | under 5 MB, 100k triangles or fewer | [S249] | primary |
| iOS Safari page cap; kills seen | 2 to 3 GB including GPU memory (2023 mailing-list answer); 0.3 to 1.2 GB | [S236][S237] | primary; practitioner |
| Unity Web heap | 2,048 MB recommended maximum | [S241] | primary |

**No published number**

| Item | Proposed target [synthesis] | Risk |
| --- | --- | --- |
| Longest silent gap while loading | No more than 1 s without a visible change on any device; the indicator animated on the compositor; progress counted in manifest items | On a slow phone this may force finer splitting and all decode work into workers |
| GPU-resident bytes for the venue | 512 MiB or less on desktop; 256 MiB or less on a mid-range phone | iOS caps are not published; WebKit can kill a page with no warning event |
| Draw calls a frame | 1,000 or fewer on desktop; 200 or fewer on a phone | WebGPU costs less CPU per draw than WebGL, so these leave headroom |
| Triangles a frame | 3M or fewer on desktop; 750k or fewer on a phone | A Quest 2 figure is a native-app proxy, not a browser measure |
| Bytes before the first venue frame | 20 MB or less on desktop; 10 MB or less on a phone | First-frame assets must be low mips or low LODs |

**For our scene:** a 2 GB scene budget is at or above the whole-page memory cap that a WebKit engineer gives for iOS Safari, so it cannot work as a phone budget, and on a desktop it is too loose to catch a regression such as the old 84 MB JSON and its decode [synthesis, file F].


### 1.10 The claims in our documents, checked against the sources

Each row is a claim that the skill, the venue pipeline or the project research
makes today. The verdict uses four words: confirmed, partly (true with limits),
unsupported (no source states it) and wrong (a source contradicts it). The
letter names the research file in the appendix that holds the sources.

| # | Claim in our documents | Verdict | What the sources say | File |
| --- | --- | --- | --- | --- |
| 1 | Epic says "Avoid ambient lighting!" and a good scene "should look flat and boring in the Unlit view mode" | Partly | Both quotes are exact. The first is about a constant ambient term (the ambient cubemap), not fill lights; the same section wants dark areas "not completely black". The second is about albedo: mid values near 0.5 let light show, dark values near 0.08 hide it | D |
| 2 | Never fix a brightness shortfall by raising the fill | Partly | Safe only if "fill" means a constant, unoccluded term. Motivated fill and bounce lights, shaped and without specular, are standard practice (Naughty Dog, Rockstar, Infinity Ward) | D |
| 3 | Naughty Dog bakes a GI baseline, paints ambient shadows, sculpts lights by hand, blocks the sky indoors and puts area lights outside windows | Confirmed | Lead level lighting artist, 2020: "quite often", not always; painting ambient shadows is described for exteriors | D |
| 4 | A light map that stores colour only cannot be bent by a normal map; store a direction | Confirmed, with limits | Only the directional part follows the normal map; direct light can stay live instead; directions break at shadow edges | D |
| 5 | Unreal treats distance-field AO as the default remedy for floating props | Unsupported (overstated) | No Epic page calls distance-field AO the default. Epic presents it as sky-light shadowing for movable meshes that also works with precomputed lighting; static props are grounded by precomputed lighting, plus contact shadows. No source contradicts the claim; it only goes further than the sources | D |
| 6 | A 3.6 cm light-map texel is a soft room | Partly | Dense for indirect light (Unity's default is 2.5 cm, Frostbite uses 25 to 50 cm); it blurs only baked shadow edges and contact bands under about 7 cm | D |
| 7 | An 18% grey patch should land at 43 to 52 IRE (source: a camera maker's FAQ) | Wrong as sourced | The FAQ gives no IRE for 18% grey; ARRI says mid-grey "isn't standardized" (40 to 50% in sources). In a game it depends on the tone curve: 35% to 50% of the sRGB range | A |
| 8 | A scene that reads at three values in blockout survives production | Partly | Studios check values early (Naughty Dog, Valve); no source names "three" or shows the read survives | A |
| 9 | Close with a blind test: at least one artist must fail to tell the render from the reference | Wrong | With three guessing artists, the chance that one "fails" is 87.5%. A formal test needs at least 15 observers (ITU-R BT.500), and BT.500 says observers should not have been involved in developing the system under test, so the artists who built the scene do not count. BT.500 is a television method, used here by analogy. An AI concept is not a photograph | A |
| 10 | Restrained post: grain 0.1 to 0.2, aberration 0.1 to 0.2, vignette 0.1 to 0.3 | Unsupported | Unitless engine slider values that mean different things in each engine; they do not transfer | A |
| 11 | Bloom so that the same share of pixels glows as in the picture | Unsupported | Bloom is a spread of light from each bright point (a point-spread function), not a pixel share | A |
| 12 | Albedo for a non-metal sits between 30 and 240 sRGB | Partly | 30 to 240 is Adobe's tolerant band; Lagarde gives 50 to 240 and later 50 to 243; Unity's validator uses 50 to 243 sRGB for non-metals | A, C |
| 13 | Uniform roughness is the strongest "game" signal | Unsupported | No source ranks roughness first; the primary sources put lighting first | C |
| 14 | Real scans first for every photoreal class; or generated and procedural first | Partly, both | Studios choose by class: scans for natural, irregular surfaces (stone, rock, bark, rough timber); procedural for patterned man-made layouts, often with scanned material inside; wear as procedural masks over scanned imperfection layers | C |
| 15 | A 2048 map over a 0.5 m detail tile (about 4,000 px/m) is where the micro shadows live | Unsupported | "Micro shadows" is a shading term from AO and light angle; at a 2 m camera such a map is sampled two to three mip levels down | C |
| 16 | A colour chart passes at a mean Delta E 2000 under 2 and a maximum under 5 | Unsupported | Stricter than a "very good" real camera; split it into a colour-pipeline test and a lit-material test | C |
| 17 | Cluster related items, repeat irregularly, keep negative space, put debris where it would fall (source: "Teardown Atlas") | Confirmed in substance | The source is an AI-written aggregator by its own statement; cite The Level Design Book and the studio talks instead | E |
| 18 | Keep 40 to 60% of the main route clear | Unsupported | No game or architecture source; published clearances are widths in metres | E |
| 19 | Per 100 m²: 4 to 8 hero props, 25 to 40 midground, 60 to 120 clutter, 6 to 10 story clusters | Unsupported | No studio publishes counts; "hero" props are rare by definition | E |
| 20 | Count silhouette events in the 0 to 5, 5 to 20 and beyond 20 m bands | Unsupported as stated | Detail does fall with distance, but these bands do not fit a 12 m room | E |
| 21 | Place objects by solving each one's place from its pixel in the concept | Partly | Matching a camera to the concept for blockout is common; solving props from pixels is not found, and our concept contradicts itself | E |
| 22 | A decoded map set is about 4, 17 and 67 MB at 512, 1024 and 2048 | Partly | Matches three uncompressed RGBA8 maps; four times too high for textures kept compressed on the GPU | F |
| 23 | No silent loader gap over about 1 s on desktop and 2 s on a phone | Partly | 1 s has a source (Nielsen); nothing supports a looser 2 s on phones | F |
| 24 | Never put a multi-megabyte payload in JSON or base64: the parse blocks the drawing thread | Partly | The rule is right, the reason is wrong: the parse is fast (14 to 16 ms for 84 MB on a fast desktop). Decoding is slow with atob loops (82 to 95 ms) and very slow with Uint8Array.from and a callback (about 2 s); Uint8Array.fromBase64 takes about 10 ms; the copies cost memory | F |
| 25 | A directional light map costs twice an rgb8 radiance | Partly | Unity's 2017.4 and 2018.4 manuals say directional mode "uses twice as much texture memory as Non-directional mode". That holds only when both use the same bytes a texel | F |
| 26 | 1,024 px/m at the closest play distance is the published starting figure; 512 mid, 1,024 hero, spread within 1.3 times (sources: a CryEngine page and an AI-3D vendor's blog) | Wrong (first part); partly (tiers); unsupported (1.3 times) | The only studio figure is Crytek's: 512 texels/m for most assets in Crysis 3 and Ryse, heroes higher. 1,024 comes from a tool manual, a portfolio scene and the vendor blog. Engines check density in steps of 2 (one mip). Density is fixed on the asset; distance sets the screen's pixels per metre | B |
| 27 | Props within 5 m get three LODs and a shadow proxy; 5 to 20 m two; beyond 20 m an impostor | Unsupported | Engines switch detail levels by screen size, or distance with object size; nothing inside a 12 m room is 20 m away | B |
| 28 | 40 to 80 decals per 100 m², half grime, a third wear | Unsupported | No density per area is published; DOOM 2016 allows 4,000 decals per view and usually shows 1,000 or fewer | B |
| 29 | A tiled photograph shows as a patchwork on a curved surface; procedural material in object coordinates is right for planking, coursing and cloth | Partly | Repetition is real; studios map tiling and trim materials at real-world scale and break repeats with vertex-colour layers, height blends, decals or world-aligned projection, not runtime procedural materials | B |
| 30 | px/m = 2 / smallest readable feature | Partly | Matches the two-samples-per-feature rule, but ignores the screen: the GPU shows about one texel per screen pixel, and block compression needs 3 to 4 texels for a crisp edge | B |


## 2. Our practice, the industry's practice and our results

This section compares three things for each stage: what the skill and the
venue pipeline tell an agent to do, what studios do (section 1), and what the
example venue shows. Evidence for our results comes from the commit
history (G), the venue documents and code (I), the picture measurements (H)
and the venue session's own answers on 1 December. Letters in brackets name
the research file in the appendix. Light comparisons are in display stops:
powers of two in displayed luminance, after the tone curve and grade, not in
scene light (appendix B.1).

### 2.1 What already matches the industry

Keep these. Each one has evidence that it worked here, and a studio source
that does the same thing.

| Practice in our pipeline | Studio practice it matches | Evidence that it worked here |
| --- | --- | --- |
| The concept is art direction, not geometry; a camera fit tests a picture before it is trusted | Artists match a camera to the concept for the blockout only, and "cheat where the painting cheats" [E] | The fit proved in hours that the AI room could not be built (192 px RMS; stove wall 5.60 m drawn against 12.00 m) and stopped a rebuild to the picture [G] |
| Match targets are repaints of renders of our own scene | Art directors paint over in-engine frames: "a couple hundred" at Ubisoft, "dozens a week" at Eidos Montreal; EA paints over game-camera frames until "everybody agrees" [A] | The content check rejected three repaints that invented a clock, rope coils and a table 1.5% off [G] |
| A builder never passes its own work; a reviewer who did not build it attacks it | Named directors and leads review weekly (Naughty Dog) or daily (Bungie, Ubisoft) [A] | Independent reviews stopped a bake from an older room, found seven props at a quarter to a half of their built density and found the weak sharpness gate [G] |
| An itemised inventory per view, fixed in a loop | Paintover punch lists; Bethesda "under-, over- and de-clutter every single day" [A, E] | It named the missing cue rack, chalkboard and oilskins, though it read renders from 29 November [G, I] |
| Reserved zones with a test over the scene data | Guerrilla gives every placed asset a footprint; Skyrim fixes minimum widths [E] | A bay-footprint test exists and passes, but it has no recorded failing control, so it is not yet evidence; the furniture line has no test [I] |
| A directional light map, a probe grid and one light regime per object | The Last of Us stores ambient plus one direction per texel; Call of Duty stores ambient plus highlight direction; Unity's rule is light map for large concave objects, probes for small convex ones [D] | The relief on the walls shades under the bake [G] |
| Scripted room builds and scripted bakes | Studios rebuild from source; Frostbite moved bakes to a fast GPU preview [D] | Ten rebakes in one day cost no credits [G] |
| Split a number into its causes, and check what it measures, before changing anything | No studio source names it; it is standard engineering | A lantern glow change was reverted when the halo read 62.4 before and 62.3 after; a ray cast showed that the "roof" box measured the oars and the stone, not the roof [G] |
| Numeric bug tests with a control case that must fail | Validators that run on save and in CI [A] | Cushion comb, pocket hairlines and the direction test each have a failing control [G, I] |
| Ship only what the manifest names; delete what a rebuild replaced | Cook only referenced assets; fail CI on orphans [F] | 52 stale maps and a superseded screen folder were removed [G] |
| Split large payloads into a small manifest plus binary parts | The glTF and KTX2 model [F] | The light map is split into 422 bytes of JSON plus two binary files, committed in the assets; the game does not yet point at it. Its first effect was a loader that dropped the map silently and invalidated eight captures (appendix B.3); the loader now throws [I] |
| Detail falls off with distance (near, middle and far bands) | Arkane and Boss Key spend detail where the player looks [E] | The plan's detail bands use cards and impostors for the far shore [I] |

### 2.2 The gaps, stage by stage

Each row names the gap, the evidence and what the player sees. Section 3 and
section 4 give the fix and its gate.

| Stage | Our practice today | What studios do | Our result | What the player sees |
| --- | --- | --- | --- | --- |
| Order of work | AI concept set first (88 pictures), then the room, then materials and light at the same time; targets painted over early renders and then used as numeric match gates | A designer's true-size blockout first; concept painted over renders of it; light on the grey blockout, then a value pass, then a hue pass, before final materials [A] | The room's depth was fixed after 59 hours, 11 shipped light-map versions and about 9 stone passes; four targets painted from renders made before the light map and post chain became pixel gates that never passed [G] | A room that was lit, textured and judged three times over |
| Design sign-off | The author check (Stage 1a) was added on 1 December, after the faults it prevents | Each phase ends with a named director's approval [A] | The plan stated, and the build followed, a room about 12 x 6.5 m with about 1 m for a bench beyond the furniture line on the near side (built at 1.386 m), and two sight screens; the plan was merged by the owner on 27 November. The 9.75 m gig was the owner's recorded decision of 28 November, replaced by the 5 m dinghy on the owner's instruction. The screens were placed once by the plan and once, on 1 December, against the recorded decision. None of these numbers was shown as a drawing or checked against the concept [G, I] | An off-centre table and an under-dressed side |
| Measurement | Three warm-share formulas, two edge formulas, scripts rewritten each session in a temporary folder, renders compared at different sizes and dates | Objective checks run in validators (albedo range, texel density, budgets); judgement is a person against a signed frame [A] | "43 times too little warm light" and "2 to 20 times too warm" on the same day; the stone was softened on a render measured at 1278 px against 1600 [G] | Fixes aimed at the wrong cause |
| Light design | Agents tuned the fill (12 values by 10:25 on 1 December) and the light map's hand-set multiplier (13 values over a 120-fold range); no light is calibrated; two shadowless spots at the table shades throw spill at the long walls with no visible source; the near wall, the far end of the stove wall and the corners beside the stove have no lamp | Key light from visible fixtures; motivated fill, shaped and without specular; physical units; a fixed exposure; Rockstar sets "the ratio of direct to indirect" first [D] | The lit cloth does not move with the fill or the map: its L* stays between 48.7 and 49.5 across fill 0.18 to 0.45, map on or off. The map carries the floor: beside the table in the 10:20 frame the floor reads -2.47 display stops with the map and -4.62 without it, so the map gives about 77% of its displayed luminance and the fill and live lamps about 23% [G, I, H] | A flat room with bright corners |
| Shadows and contact | The engine's contact shadows follow the sun only, and this venue has no sun; screen-space AO is on (a 17 cm reach); only the storm lantern's and the bays' objects cast live shadows | Runtime shadows from each wall lamp; contact shadows; screen-space AO on the indirect term only; specular occlusion [D] | Owner: "the corners are too well lit ... we miss out on shadows cast by the various objects on the wall" | Objects that look stuck on |
| Baking | Full bakes while the room and props still change; no record of what a map was baked on | Freeze the shell before production bakes; iterate on preview bakes; keep direct light live or bake light groups as layers [D] | 11 shipped versions in 13.5 hours (nine new radiance bakes, one direction-only bake and one recompose); four forced by geometry or prop changes; a twelfth after the shrink. A render at 09:10 on 1 December showed stripes from a map drawn on changed UVs [G, H] | Stripes and blotches on walls and floor |
| Materials | Route changed from "generated first" to scans (the stone from 29 November 13:09, the rule on 1 December); the stone's hue matched to the painted target, and the last scan "lifted for the room light" | Scans calibrated against a chart; albedo never colour-picked from concept art, because "those surface values are altered by the light" (Naughty Dog); validators flag albedo outside about 50 to 243 sRGB [A, C] | Stone base colour changed eight times, two of them a tooling revert and its reinstall. The owner called the stone "far too dark" at about 09:00 on 1 December, in a frame where the back wall sat 0.9 display stops darker than the concept's against the cloth. The four stone variants are one scan copied four times [G, H, I] | Dark, unreal walls; repeats |
| UVs for scans | Room UVs authored per stone, board and door part | Tiling materials on real-world-scale UVs or world-aligned projection [B] | A runtime swap of scanned maps read as "horizontal planks on the walls and stripes on the joinery" and was reverted [I] | The scan upgrade blocked |
| Cameras and framing | Three of four judged cameras use 94 to 105 degrees across; the master uses about 65 | Cameras are chosen at the blockout and the concept is painted over those cameras [A] | Whole-frame numbers compare different framings; the reverse view shows a long empty floor the concept does not have [H] | A wide-angle room that reads empty |
| Set dressing | Concept object counts and unsourced density numbers as targets | Decide who uses the room and what happened there; dress big to small; one anchor per wall; physics-settle loose items; clearances in metres [E] | Cue rack, chalkboard and oilskins missing; after the shrink the long walls leave 0.002 and 0.343 m beside the cue space [E, I] | Bare walls |
| Review cadence | The owner catches faults when they look | Weekly reviews against a signed target frame [A] | The owner corrected 15 items, including depth order, the shade over the bed and the screens [G] | Visible faults that no gate saw first |
| Gates | The concept gate has never passed; the CI references were re-baselined three times in 26 hours, and the look's reference changed four times in three days; a direction test passed with half the atlas wrong | Validators run on save and in CI; thresholds fixed before measuring [A] | No record of a look gate ever blocking a merge [I] | Regressions that slip |
| Delivery | One 80 MiB base64 JSON light map; now 48 MiB of raw 8-bit radiance and 12 MiB of direction; a 2,048 MiB texture ceiling | Binary payloads; compressed GPU textures (UASTC HDR to BC6H, with RGB9E5 as a phone fallback); budgets per device class [F] | A loading stall was reported but never timed; the 2,048 MiB ceiling is a request, not measured use, and lies above the 2,016 MiB at which a tablet tab was seen to die [F, I] | A loading bar that stops (reported, not timed); a phone that reloads the page (a risk, not seen with this scene) |
| Documents | 37 contradictions between documents and code; evidence kept in a temporary folder | Not covered by the sources | An agent re-placed the sight screens against a recorded decision; Phase 0's output file was never written [G, I] | Old faults that come back |

### 2.3 View by view: the concept against the render

All numbers come from one script with fixed definitions (file H; its
measurement data stay in the audit's working folder, not published): every
image at 1280 px wide, linear luminance and CIE L*. Light ratios are in
display stops: powers of two in displayed luminance, after the tone curve and
grade. They are not scene light, and in the dark end
they exaggerate scene ratios. "Display stops against the cloth" use the lit
table cloth in the same picture as the reference. The cloth is not the same
colour in every concept (L* 46 to 68), and in the renders it is graded on its
own. So cloth-referenced numbers in aim-across and doors carry up to 0.7
display stops of painted-cloth difference (appendix B.1). Unless named, the
renders are the 08:43 set on 1 December (old room, old light map, fill 0.45).
The 10:20 capture is the first valid frame of the smaller room. The low-fill
captures of 09:40 to 09:45 were drawn without the light map and show only the
live lamps and the fill. Appendix B.3 lists every capture with the bytes it
uploaded to the GPU, which is the objective test of a loaded map.

**Across the four views.**

| Measure | master concept / render | aim-across | reverse | doors |
| --- | --- | --- | --- | --- |
| Horizontal lens, degrees (concept measured from vanishing points, about 5 degrees error) | 79 to 83 / 65 | 77 to 82 / 105 | 76 to 84 / 103 | 55 to 80 (unresolved) / 95 |
| Key-to-median ratio, display stops (the brightest 5% over the median, texture blurred out; report only, see reading 2) | 2.02 / 1.12 | 2.16 / 1.15 | 2.05 / 1.20 | 1.73 / 1.32 |
| Mid-band median L* | 26.7 / 35.0 | 36.9 / 35.3 | 22.7 / 31.8 | 32.5 / 29.2 |
| Near-black share (L* < 10) | 16.3% / 14.7% | 11.8% / 13.4% | 16.3% / 12.3% | 11.8% / 10.4% |
| Light-source warm (lamp cores, fire, lit niches) [note 1] | 0.25% / 1.42% | 3.71% / 1.05% | 0.10% / 0.61% | 1.22% / 0.00% |
| Warm surface (orange wood, floor) | 14.4% / 45.8% | 30.2% / 30.7% | 9.7% / 31.4% | 39.1% / 38.2% |
| Texture contrast, robust SD in display stops [note 2] | 0.81 / 0.94 | 0.56 / 0.89 | 0.73 / 1.00 | 0.92 / 0.69 |

Note 1. In the master and reverse renders most of this share is lit wood, not
sources: the door frames make most of now-master's 1.42%. On the concepts the
class catches what it should (niches, fire, shades). For a gate, take the
renders' source share from the engine's emissive mask; the colour thresholds
are for concepts only [H].

Note 2. The concepts are JPEGs reduced 4.3 times with Lanczos; the renders are
native and pass RCAS sharpening (0.3), so part of the renders' higher texture
contrast may come from resampling and sharpening. The doors render is 958 px
wide, upscaled 1.34 times, so its texture number reads low [H].

The 10:20 master of the smaller room scores a key-to-median ratio of 0.89
display stops and a mid-band median of 45.1, so it is flatter and brighter
than the 08:43 frame. Two other things changed with the room: the camera
(closer to the stove wall, turned 17 degrees against 12) and the light map's
multiplier (18 to 30). The aim view at 10:22 shows the same: a mid-band median
of 46.2 against the concept's 36.9, and a ratio of 1.00. In the 10:20 master
every floor sample, under the table included, sits within 0.12 display stops
of the lit cloth. With the same room, camera and fill, turning the light map
on lifts the floor by 2.2 to 2.6 display stops and the back wall by 2.8. It
also fills the table's contact shadow (-2.5 display stops without the map,
-0.1 with it). Beside the table the map gives about 77% of the floor's
displayed luminance, and the fill and the live lamps about 23%. So the fill is
not the lever. The main lever is the ratio of the map's even bounce to the
live direct light, which the map's hand-set multiplier scales. The two
shadowless spill spots in the bake add 5 to 19% of the map light on the walls
and roof (light notes), and the rest is the registry lamps' bounce. Nobody
recorded the floor's share of each. Before any light changes, V0 measures how
much of the floor the bounce carries and whether the whole table occludes in
the bake.

Three readings, each with the views where it holds:

1. **The light is flat, in two different ways.** In master and reverse the
   mid-tones are lifted: the median L* is 34.9 against 23.5 and 34.6 against
   21.1, 11 to 14 above the concept, while the 5th percentile is within 0.7 L*
   and the 95th is level or higher (62.5 against 61.2; 59.0 against 51.2). In
   aim-across and doors the mid-tones match (mid-band 35.3 against 36.9; 29.2
   against 32.5), but the brightest 5% is 18 L* short (95th percentile 60.5
   against 78.4; 51.3 against 69.6). The sources and the lit exterior do not
   glow. Cutting the ambient would darken those two views without giving
   back the highlights they lack. The 08:43 renders score 0.4 to 1.1 display stops
   lower on the key-to-median ratio than their concepts; the 29 November target
   renders of aim-across and doors, made before the light map, score above
   theirs (2.21 against 2.16; 2.35 against 1.73).
2. **The framing is not the concept's.** Framing alone moves whole-frame
   spread measures by about 0.4 display stops, as much as the light gap. The
   key-to-median ratio is the 95th-to-50th percentile ratio. In three of the
   four concepts its 95th percentile falls on the doorway or the lit niches,
   which the renders do not frame. With the exterior masked, the master
   concept falls from 2.02 to 1.55 display stops. Use it only on matched
   framing with openings masked, and pair it with a measure that knows place,
   such as floor falloff from region boxes. Matched surfaces against the cloth
   are fairer, within the cloth's limits above.
3. **Too much warm surface in two views, too few warm sources.** Warm surface
   is about three times the concept's in master and reverse (45.8% against
   14.4%; 31.4% against 9.7%), and equal in aim-across and doors. Where the
   concept has glowing sources (aim-across), the render shows 3.5 times
   fewer; the doors render has none (note 1). The two old "warm share" figures
   that disagreed (43 times too little, 2 to 20 times too much) each measured
   one of these classes on a different set of renders, and both reproduce
   exactly.

**Master.** Concept: a lit room with a dark foreground; render: an even wash.

| Rank | Class | Gap the player sees | Evidence |
| --- | --- | --- | --- |
| 1 | Light | The floor does not fall off. It is the largest bright area, lit to the bottom edge | Floor beside the table 0.0 display stops from the cloth and 0.0 at the front edge; concept -1.3 and -3.0 |
| 2 | Light | No source glows: the bays are flat blue-grey panels, the shades opaque black with a grey disc, the fire dim in a black box, the doorway a dark sliver | Bays -1.25 display stops against the concept's +0.5; shade median L* 1.1 against 29 with a bulb at 89; fire p95 L* 46 against 72; doorway +0.5 in the concept |
| 3 | Light | The table casts no shadow on the floor | Seen; present only in the no-map captures |
| 4 | Material | The stone reads as olive camouflage, not coursed grey rubble | Concept L* 28 to 36, C* 4 to 5, stones 20 to 40 px; render C* 7.6, hue 68, no readable stones |
| 5 | Material | The floor is wide pink-orange planks, 1.4 display stops too bright and too saturated | Concept L* 15 to 31, C* 10 to 20; render L* 46 to 49, C* 25 to 27 |
| 6 | Material or light | The table is near-black brown; the concept's is honey oak with a glossy rail | Apron L* 9, C* 9 against C* 22 in shadow; the apron moves with the fill, so both albedo and light fit (section 2.4, problem 4) |
| 7 | Geometry | Shallow frames round flat panels where the concept has deep lit bays; four tall timber panels read as doors | Seen |
| 8 | Content | Missing: second chair, ball rack, harbour boats and lamp; extra: about ten oars where the concept has two pairs | Seen |
| 9 | Composition | The render is 15 degrees narrower, turned 12 degrees right, and is 55% back wall | Measured |

**Aim-across.** A different shot: the concept is a low play view along the
rail with the cloth at 25.6% of the frame; the render stands at the corner
pocket with a 105-degree lens and the cloth at 8.3%.

- *Light.* The brightest band is the white ceiling, level with the cloth; in
  the concept the top of the frame is the dark boat hull at -4.8 display
  stops. The floor brightens toward the camera (+0.4 display stops against the
  concept's -2.4). The niches glow at +1.1 display stops in the concept and are
  dim panels (-0.7) in the render. The concept's cloth is 0.66 display stops
  brighter than the render's, so part of each gap here is the painted cloth.
- *Materials.* The concept's cloth is vivid green (C* 56) and the render's dull
  teal (C* 23), but the concepts disagree among themselves (master and reverse
  are teal). The concept's walls here are smooth warm plaster with stone only on
  the chimney; the render's are olive stone everywhere. The floor has a third of
  the concept's fine contrast; the rail is matte where the concept's is glossy.
- *Content.* Missing: the doorway view, the cue rack and scoreboard. Extra: the
  rope ring, lifebuoy and lantern on the left wall.

**Reverse.** The render faces a wall about 90 degrees from the concept's. The
concept looks across at the long wall (chalkboard, window, four oilskins); the
render looks down the room's length at the doors.

- *Light.* Outdoors is darker than indoors: the concept's doorway is +1.7
  display stops over the cloth, the render's -1.3. The render's floor is its
  brightest surface and brightens with distance (+0.6 to +1.0 display stops);
  the walls are 1.4 display stops too bright.
- *Materials.* Concept: warm grey coursed sandstone with soft relief. Render:
  olive-brown blotches. Concept floor: dark, narrow planks (L* 19 to 31).
  Render: light tan, wide planks (L* 51 to 57).
- *Content.* Missing: the oilskins, chalkboard, window, second chair and ball
  rack. The bench and the hanging boat are in both.

**Doors.** Inside and outside are reversed. In the concept the quay is 1.7
display stops above the room's floor; in the render it is 1.6 display stops
below it, a swing of 3.3. The concept stands 1 to 2 m inside the doors with
the opening at 58% of the width; the render stands 4.85 m back with the opening
at 28%. The exterior has no light sources in the render (the concept has street
lamps, 15 to 20 lit windows and warm reflections), a flat navy sky (L* 42
against 61), dark grey setts against warm-lit ones, and light pine door leaves
where the concept's are dark varnished red-brown.

**The apparent quality gap.** The concepts look like photographs because
their light has structure: one or two bright pools, glowing sources, a falloff
toward the camera and the corners, and dark contact under every object. Their
materials are calm at the scale the camera sees (coursed stone, narrow
weathered boards), and their exteriors are brighter than their interiors. The
renders have the right objects in roughly the right places. But their light is
either an even wash (master and reverse) or short of its highlights
(aim-across and doors), and their sources do not glow. Their surfaces are
busier and more saturated (part of the busier texture may come from
resampling and sharpening, note 2), and their wider lenses push the subject
away. We expect the light to be the largest part of the difference, but no
measure has yet split it from the materials; the grey-pass test in section 5
checks it. The framing accounts for a large part of what the numbers report.

### 2.4 The six problems, traced to their causes

**1. A room size that no one checked against the concept or showed as a drawing.**

- *What happened.* The plan, merged by the owner on 27 November, gave the
  room as about 12 m long and 6.5 m wide inside, with about 1 m beyond the
  furniture line on the near side for the bench. The build followed it: the
  near wall stood 3.943 m from the table centre against 2.557 m on the stove
  side, 1.386 m beyond the line where the plan said about 1 m. No one checked
  these numbers against the concept or showed them as a drawing. The owner
  shrank the room on 1 December after 59 hours, 11 shipped light-map versions
  and about 9 stone passes [G, I].
- *Why it hurt.* Outside the cue reserve the long walls left 0.0 m on the
  stove side (by design: the bays sit recessed on the line) and 1.386 m on the
  near side. One side could hold nothing deep, and the other looked empty [I].
- *Where it stands.* The room is now 10.5 by 5.457 m. From the table centre the
  walls stand at 2.557, 2.9, 6.0 and 4.5 m. The long walls are 0.002 m and
  0.343 m beyond the cue line (the 6.03 by 5.11 m clear floor), so nothing
  deeper than a picture or a peg rail fits on them [I]. After the shrink, nine
  objects and the storm lantern's two lights stood outside the new walls in
  the code, and the probe-grid box still used the old walls [I]. The roof
  ridge appears to be centred on the table instead of the room. This comes
  from the code and is not yet checked in Blender [I].
- *What studios do.* Size the room from the play metrics in the blockout,
  check scale with a mannequin, lay out from the focal object outward, and get
  each phase signed off [A, E].

**2. Flat light: the baked bounce outweighs the direct light.**

- *What happened.* Agents tuned the fill (the engine's built-in room
  environment) 12 times by 10:25 on 1 December; a 13th value (0.25) is in the
  working copy [G]. It was raised three times. Other changes undid two of the
  raises (the 0.62 raise when the light map was wired, and the 0.45 raise when
  the room shrank); nobody reverted them as errors. On 1 December the fill went
  0.34 to 0.45 to 0.36, and to 0.42 after the smaller room's bake [I]. Agents
  chose the values by whole-frame mean L* [venue session's answer]. Over the
  same morning the light map's hand-set multiplier went from 18 (08:43) to 30
  (10:20), while the new bake's own scale fell from 0.372 to 0.286, so the map
  drew about 28% stronger [I].
- *Why it hurt.* The table rig alone sets the lit cloth. Across fill 0.18 to
  0.45, with the light map on or off, its L* stays between 48.7 and 49.5, a
  spread of 0.05 display stops [H]. The fill does reach the dark table body
  (problem 4). The map carries the floor. Beside the table in the 10:20 frame
  the floor reads -2.47 display stops with the map and -4.62 without it, at the
  same room, camera and fill. So the map gives about 77% of its displayed
  luminance, and the fill and live lamps about 23%. The 08:43 room shows the
  same (-2.50 with the map at fill 0.45, -4.95 without it at fill 0.36) [H].
  The map holds the indirect light of every registry lamp, scaled by the
  hand-set multiplier. That bounce is even by nature and outweighs the direct
  light on the floor, so it fills the table's contact shadow (-2.5 display
  stops without the map, -0.1 with it). The multiplier did not inflate that
  bounce. Against its physical value (pi over the map's scale squared) it ran
  at about 38% on 29 November (8.6 against 22.7), about 79% on the morning of
  1 December (18) and about 78% at 10:20 (30 against 38.4) [I, derived]. The
  venue session then pinned it at the physical value with a test (34.38 at
  scale 0.3023) and rebaked. The cloth and the back wall matched the concept
  (L* 48.9 against 47.2; 25.6 against 24.5). But the floor beside the table
  read 51.5 against the concept's 30.1, and the map still added 3.4 display
  stops there (1.1 at the front edge, 5.0 on the fireplace stone) [venue
  session, about 11:25]. With albedos inside measured bands (granite 0.20,
  floor 0.11 linear), that bounce is what physics gives for this fixture
  layout. Two levers are left: where the light goes (the table shades'
  cut-off, the room lamps, the pale roof lining), and a plain record that the
  concept paints a darker floor than this light can give (risk 2)
  [synthesis].
- *The spill spots.* Two shadowless spots sit at the table shades and throw a
  130-degree spill at the long walls. The shades as modelled are opaque, so
  nothing visible motivates that spill. The light notes credit the spots with
  5 to 19% of the map light on the walls and roof; a trial bake with both at
  0 W moved the master bay from 71.2 to 66.6 (8-bit display values). The rest
  of the map is the registry lamps' bounce. Turning the spots off will not by
  itself restore the falloff [I].
- *The fixtures.* The near wall has no lamp. The landward wall has the storm
  lantern, a shadowed live lamp. The far end of the stove wall and the corners
  beside the stove have none [I].
- *What is not yet known.* The first valid frame of the smaller room (10:20)
  is flatter than the 08:43 frame (key-to-median ratio 0.89 against 1.12
  display stops; median L* 41.8 against the concept's 23.5). But the map
  multiplier and the camera changed at the same time, so nobody has yet
  measured the effect of the room's size [H]. In the two low-fill captures of
  09:40 to 09:45, a loader change silently rejected the map, so they show only
  the live lamps and the fill. The loader now throws for an unsupported
  version (venue session, 1 December).
- *What studios do.* Rockstar sets the ratio of direct to indirect light
  first [D]. Epic warns against a constant, unoccluded ambient term, not
  against fill: dark areas should be "not completely black". Studios add
  motivated fill and bounce lights with a believable direction and no
  specular [D]. This report adds an inference that no studio states: a wall
  the camera sees shows a pool and a gradient only when a source is near it,
  within about 2 m [synthesis].

**3. Stone judged against moving references and moving light.**

- *What happened.* An image model (Nano Banana Pro) generated the first stone,
  and pixel steps derived its maps. From 29 November 13:09 the stone came from
  scans [G]. Its base colour changed eight times: two of the changes were a tooling
  revert and its reinstall, and five were on scanned stone. Its contrast went
  up and down; its colour went cool, then warm, then "too warm" [G]. The change
  driven by the painted target matched the hue and kept the lightness (the
  wall crop read 35.2 against the target's 33.8). The last change brightened
  the stone: the Megascans scan was "lifted for the room light" [G].
- *The owner's verdict.* The owner called the stone "far too dark in color" at
  about 09:00 on 1 December. This is in the venue session's transcript, not in
  a repository file. The scene then was the 08:43 state (the old room, the map
  loaded). There the back wall measured -2.38 display stops from the cloth
  against the concept's -1.50, about 0.9 display stops dark. In the 10:20
  frame it reads -1.14, 0.4 display stops brighter than the concept [H]. A
  grey card on the wall in the 08:43 setup would tell whether the light or the
  albedo made the stone dark. The softer scan reads as a mid grey-brown with
  strong mottling in the 10:20 capture. But no one has judged it on a
  calibration board, so its albedo and the light still cannot be told apart
  [H].
- *Why it hurt.* The pipeline's rule "measure each surface's colour against the
  target picture" sets albedo from painted, lit pixels. Naughty Dog says
  artists "can't just color pic from the image for local values because those
  surface values are altered by the light" [A]. Sucker Punch found that
  exposure and albedo, tuned against each other, drove albedos too dark, and
  fixed it with a diffuse colour chart and exposure set from illuminance [A].
  Our stone was judged against references that disagreed by 3.2 times on the
  same surface (a photograph at 120.9 and a repaint at 38.3) [G]. Lifting the
  last scan "for the room light" is the same trade of albedo for light. The
  stove surround shows it too: its base colour was darkened by a curve until
  its crop read 58.7 against the painted target's 51.0. That is an albedo
  change to match a painted target, which section 3 now forbids. The shrink
  rebuild then lost it [G].
- *What studios do.* Scan or photograph with a chart, keep albedo in a
  validated range, and fix how dark a surface reads with light and exposure,
  not with its albedo [A, C].

**4. A table that reads too dark.**

- *What happened.* The table body renders dark brown where the concept shows
  honey oak. The rail carried `metalness: 1` on varnished wood until
  1 December; its normal scale of 0.35 is still set [G].
- *Why it hurt.* The table rig alone sets the lit cloth, but not the dark
  body. Halving the fill (0.36 to 0.18, no map) took the apron from L*
  6.2 to 2.5 while the cloth moved 0.01 display stops. In the 10:20 frame the
  apron sits 1.45 display stops darker than the concept's against the cloth
  (-4.44 against -2.99) [H]. Both the albedo and the light fit these numbers.
  The table's reflection probe captures the fill, against the rule that the
  table is lit by its own rig alone [I]. The rig's values are labelled candela
  with a stated unit conversion, but they are uncalibrated; the plan's bed
  target is 950 lux mean and 640 lux minimum. The built tone curve is ACES at
  exposure 1.15, not the planned PBR Neutral at EV100 8.7 [I]. In the 10:20
  frame the lit cloth stands 0.54 display stops above the frame's median,
  against 2.02 in the concept. The table does not stand out from the room
  [H].
- *The check.* Read the mean linear base colour of the table body's maps
  against honey oak, and render the apron with the fill at 0 and at twice its
  value.
- *What studios do.* Physical light units with a fixed exposure set from the
  focal surface [D]. The WPA sets at least 520 lux on the bed and at least
  50 lux in the room; together these allow up to about 10 to 1 [synthesis].

**5. Missing wall furniture.**

- *What happened.* Missing in the 08:43 renders: the cue rack, the chalkboard,
  the oilskins (reverse view), the second chair and the ball rack. The bays
  are empty by the owner's rule [H, I]. The 1 December inventory used
  29 November renders, so it also listed the fire, which has since been
  added [G].
- *Why it hurt.* The concept is an AI picture. It carries far more objects than
  any build (about 50 outdoor objects in the doors view against 5) and shows
  walls the room cannot hold. After the shrink, the long walls leave no depth
  outside the cue space [E, I].
- *What studios do.* Write who uses the room and what happened there, give
  each wall a job and one large anchor, then medium and small items in
  clusters, with clearances in metres [E].

**6. A loader stall from one huge baked-light JSON.**

- *What happened.* The light map shipped as one 83.9 MB (80 MiB) JSON with
  base64 radiance and direction. Someone reported that the loading bar
  stopped, but nobody timed the stall [G, I].
- *Why it hurt.* The parse is fast: 16 ms on a fast desktop and 86 ms with the
  CPU slowed six times. The project's decoder (atob plus a byte loop) costs
  about 0.1 s on a desktop and 0.6 s with the CPU slowed six times [F]. The
  per-texel loops, a hash loop over the whole direction string and the GPU
  upload are the other candidates, and the loops remain after the split. The
  split holds 48 MiB of raw 8-bit radiance and 12 MiB of direction. The loader
  still widens the radiance to four bytes a texel in a JavaScript loop [venue
  session]. The split is committed in the assets, but the game does not yet
  point at it [I].
- *What studios do.* Keep the payload binary, transcode in a worker and keep
  it compressed on the GPU: UASTC HDR in KTX2 becomes BC6H on desktop, with
  RGB9E5 as the fallback where no compressed HDR format exists [F].


### 2.5 What the project's own history teaches

File G reads the commit history from 28 November 22:32 to 1 December 09:49.
In that window the game has 199 commits, 87 of them without a message body;
the assets have 62 commits up to the audited assets commit, 25 without a
body. (The game's whole history, from 24 November, is 379 commits.) So most
of the reasons for each change live in the venue documents and the light
notes.

**The ten costliest repeated pitfalls, ranked.**

| Rank | Pitfall | Evidence | Root cause | Earliest stage that catches it |
| --- | --- | --- | --- | --- |
| 1 | Baking before the scene is frozen | 11 shipped versions in 13.5 hours on 29 November (nine new radiance bakes, one direction-only bake and one recompose); four forced by geometry or prop changes; a twelfth after the shrink; the map's hand-set multiplier took 13 values | Room, props and light design not frozen before the full bake; the map records no source | End of placement, before the production bake |
| 2 | Rebuilds that revert finished work | The 29 November plinth rebuild reverted 13 maps; the 1 December shrink rebuilt from the 28 November script and dropped the fitted bays (6,936 to 282 triangles each), the stove surround (11,702 to 360), the plinth (the stove is still placed 0.28 m up, so it likely floats; not yet checked in a frame), the larger window, the door pivots and the wear layer | Work lived in files the build script does not read; no check compares a rebuild with the room it replaces | The build tooling |
| 3 | Early paintovers used as numeric match gates, and the reference changed four times | Four targets painted on 29 November from renders made before the light map and post chain, then used as pixel gates that never passed; the look's reference changed four times in three days | Paintovers of early frames, which studios use as guides, treated as pass or fail targets before the scene had the concept's light | The order of work |
| 4 | Plan numbers that no one checked against the concept or showed as a drawing | The plan, merged 27 November, gave a room about 12 x 6.5 m with about 1 m for a bench on the near side; the build set 1.386 m (59 hours, 11 shipped light-map versions and about 9 stone passes until the shrink). The 9.75 m gig was the owner's recorded decision of 28 November, replaced by the 5 m dinghy on the owner's instruction. The plan specified sight screens until 29 November 01:21; they were placed once by the plan and once, on 1 December, against the recorded decision | No signed drawing or design table checked against the concept | The author's design check |
| 5 | Raising the fill to fix darkness | 12 fill values by 10:25 on 1 December (a 13th in the working copy); three raises (0.28 to 0.62, 0.38 to 0.55, 0.34 to 0.45), two of them undone by other changes (the light map's wiring and the shrink) | Darkness measured against references that disagreed (a photograph's stone at 120.9 against a repaint's 38.3) and against stale renders; the fill is the easiest knob, though the map's bounce, not the fill, carries most of the floor | The light design stage |
| 6 | Metrics without one definition, and stale or mis-sized captures | Three warm-share formulas; one concept read 3.19%, 3.81% and 6.01%; Phase 0 measured 29 November renders; a 1278 px render drove the stone change; a "roof" box measured the oars; 1 December captures drawn with the map silently rejected | Scripts rewritten per session in a temporary folder; no metric contract; nothing ties a capture to the current build | The measurement tooling |
| 7 | The stone judged against moving references and moving light | Eight base-colour revisions, two of them a tooling revert and its reinstall and five on scanned stone; contrast up, then down; colour cool, warm, "too warm"; route generated, then scanned from 29 November 13:09; the last scan "lifted for the room light" | No route chosen at design time; judged against painted detail in moving light; albedo traded for light | The author's design check, then a material board |
| 8 | Shipping a lower-detail file than the one built, and silent fallbacks | Seven props at a quarter to a half of their built density; the slipway's coarsest level because a roughness of 1.3 failed the engine and the game silently loaded another level; the rail at metalness 1 | The registry never checked against the builds; fallbacks broke the fail-loud rule | Placement |
| 9 | Placement and recorded decisions broken, then caught by the owner | Screens re-placed against a decision; the slate board in front of the barometer; a rope coil in the trophy bay; cottages over water; the shade across the bed | Decisions in prose no test reads; placement checked by eye in one frame | Placement |
| 10 | Gates that cannot fail, and bands that move | A direction test passed with half the atlas wrong; the concept gate never passed; the CI references re-baselined three times in 26 hours; "within 4%" to "within 24%" for one kind of check | Gates written to pass the current build; thresholds set after measuring | Gate design |

**What worked, and should be kept.**

- Checking what a number measures, and reverting on numbers. A lantern glow
  change was reverted when the halo read 62.4 before and 62.3 after; a ray
  cast showed that the "roof" box measured the oars and the stone, not the
  roof.
- Changing one variable at a time (the cushion comb and the sill shimmer were
  each named by a one-variable test).
- Numeric bug tests with a control that must fail (comb 0.0195 to about 0.012;
  pocket hairlines 21 to 0).
- Independent reviewers. Every independent review found real faults, and so
  did the owner; the builders' own assertions passed broken work.
- The camera fit, which proved in hours that the concept room could not be
  built.
- Scripted, deterministic builds and captures (0.000% difference over 10 loads;
  a local CI run matched CI to four decimals).
- Before-and-after numbers kept in the light notes, which made the overwrites
  visible.

**Seen during this audit.** Working with the session that builds the venue
turned three findings into fixes on the same morning and stopped one wasted
bake. The loader now throws on an unknown light-map version instead of drawing
without it. The venue session is fixing the shrink's fallout (nine objects and
two lights outside the new walls, a probe grid on the old walls, a ridge that
appears off-centre, identical stone variants) with a new test that every
placed object lies inside the room. It is restoring the room from the
pre-shrink build, with a gate that fails a room commit if any part's triangle
count or map list drops. The bake was stopped before it ran on the reverted
room. The bake scene also kept its own copy of every placement, still on the
old near wall, so the smaller room's first bake had four props about 1 m
outside the building.

Later that morning the venue session pinned the light map at its physical
strength with a test (34.38 at scale 0.3023). It rebaked with the bake scene
matched to the registry and the spill spots at zero. The cloth and the back
wall then matched the concept (L* 48.9 against 47.2; 25.6 against 24.5). But
the floor beside the table still read 51.5 against 30.1, and the map added 3.4
display stops there. The session's first answer was to scale the floor and
stone base colours by 0.32 and 0.22 to match the painted floor. That is the
trade of albedo for lit pixels that this report warns against. After the audit
pointed to the measured bands, the session reverted those two scalings
(granite now 0.20 linear, inside the weathered band; the floor keeps its
measured scan at 0.11). It toned the joinery to the varnished-oak band (0.13),
and it recorded the concept's darker floor and stone as a decision for the
owner: the painted room against physics. Each of these steps follows a rule of
the plan: decompose, bind the bake to its sources, fail loudly, keep albedo
physical, check the whole list after any rebuild, and put a trade the physics
forces to the owner.


## 3. The upgrade plan for the skill repository

Priorities: P1 changes the next scene's look or stops the costliest churn; P2
removes wrong or unsourced rules; P3 is housekeeping and delivery. Every item
says what it fixes, how it is measured and the pass threshold. Every rule is
written for any project, and numbers from the example venue appear only as worked
examples. Section 3.3 maps each item to the files it changes; the change set
passed the skill's validator on a scratch copy and is applied to the skill in
the same change as this file. The validator checks format (lines,
links, dashes, line counts), so we added a content check too (S8).

### 3.1 The items

**Changes that improve the look (P1)**

| # | Change | What it fixes (evidence) | How it is measured | Pass threshold |
| --- | --- | --- | --- | --- |
| S14 | **Every visible source glows from its real output.** A fixture's emissive luminance comes from its light's output and the fixed exposure (a diffuser's luminance is about its flux over pi times its area). Shades are translucent, with a visible bulb where the concept shows one. Bloom is one small, threshold-free spread, the same for every scene, not tuned per shot | No render shows a glowing source: bays -1.25 stops against the concept's +0.5; shade median L* 1.1 against 29 with a bulb at 89 (H). A pool with no visible source breaks the skill's own rule | Region probe on each fixture core and lit niche, in stops against the focal surface | Where the concept shows them: shade glass and lit niches at or above the focal surface; bulb cores at L* 85 or more [synthesis from H] |
| S3 | **Rewrite the light rules.** No constant, unoccluded ambient term; motivated fill allowed (a believable source, a direction, shaped, no specular). Light from fixtures in physical units (lumens, Kelvin), through one tested conversion shared by live and baked lights. One fixed exposure per lighting state, set from the focal surface. The light-map strength pinned to its physical value. Each wall area the light plan marks as lit gets a motivated source close enough for the gradient the plan asks for (about 2.9 / d stops per metre at distance d); areas marked dark get none. Static shadows of wall objects are baked into their light group at about 0.75 cm a texel on the lit patches; runtime shadows stay for what moves. Openings show the outside in the same units and exposure. Split any number into its sources before changing a light. Correct the distance-field AO sentence | The fill took 12 values by 10:25 on 1 December, and two of its three raises were undone by other changes; the light map's hand-set multiplier took 13 values over a 120-fold range; the map's even bounce gives about 77% of the floor's displayed luminance beside the table, while the lit cloth does not move with the fill or the map; no wall-object shadows; the doorway darker than the room (G; I; H) | A decomposition table (each light group, each bake pass, the fill, emission) recorded before any light change; a unit test of the conversion (one light over a white plane, engine against path tracer, five distances); the map-strength test; each lit wall's measured fall against the plan | Every light change cites its decomposition; the conversion within 1/4 stop at all five distances; map strength within 5% of physical; each lit wall's fall within 0.5 stop of the plan; 0 fixtureless lights in the bake; doorway sky at least 1 stop above the interior floor where the concept shows a brighter outside [synthesis from H] |
| S16 | **One colour pipeline, chosen by test.** Choose the tone curve once with an unlit chart; fix the exposure from the focal surface; keep the grade, vignette and bloom neutral during light work; measure light ratios on a linear capture with tone mapping and post off (or record the inverse curve used) | Light numbers were measured through a tone curve, a grade, a split tone and a vignette; planned PBR Neutral at EV100 8.7 against built ACES at 1.15 (I) | Chart test; capture metadata | Unlit chart mean Delta E00 at most 1 and maximum at most 2 [C]; every light judgement names its capture mode |
| S2 | **The light pass runs on the lit mock-up (S1a), as a preview bake.** First every surface at sRGB 128 (linear 0.21) to judge the light alone; then the value pass, each surface class at its planned albedo (the mock-up's flat values); then a hue pass. Quarter-density preview bakes, the planned fixtures in physical units, the fixed exposure | Flat light found only after materials were built; a shader switch alone keeps the coloured bounce in the map (G; D) | Region probe from each judged camera, in stops against the focal surface (lit wall, darkest corner, floor beside the focal object and at the front, the shadow under the focal object; the whole-frame key-to-median ratio is reported, not gated), on matched framing (S7); the activity's own lighting standard as an illuminance check in a unit test (for a pool table: the bed at least 520 lux at every diamond and pocket, the room at least 50 lux) | Each region within 0.5 stop of the concept's region value [synthesis]; the band is adopted only after it passes every concept view (positive control) and fails the known flat renders (negative control); the illuminance check passes |
| S6 | **Calibrate the materials.** Albedo from a measured reference inside a class band (research C's table), never colour-picked from concept art or a repaint; non-metals at 50 to 243 sRGB where no band exists. The route by surface class: scans for natural, irregular surfaces; procedural for patterned, man-made layouts, often with scanned material inside; wear as procedural masks over scanned imperfections; a project may record its own order. A calibration board (grey card, chart, the scene's swatches) under one neutral test light of known illuminance, as a debug object. A path-traced reference frame from the master camera. Tiling scans on real-scale UVs or world-aligned projection. Glossy focal surfaces get a reflection source that captures the lights, not the fill | Stone base colour changed eight times (two of them a tooling revert and its reinstall), the last scan was "lifted for the room light", and the owner called the stone "far too dark"; orange floor; dark table and matte rail; a scan swap failed on per-stone UVs; contradictory route rules (G; I; H) | An albedo check over every source base-colour map; board readings; a texel-to-pixel debug view | 0 out-of-band albedos; grey patches within 1/3 stop of the value predicted from the test light and exposure; chart patches between sRGB 80 and 231 at mean Delta E00 at most 3, maximum at most 6 [C]; tiling density within a factor of 1.4 (half a mip) of its record; at least one texel per screen pixel on the focal object at the nearest play camera [B] |
| S7 | **Judged cameras match the concept's framing, or comparisons use matched regions.** Fit each concept to its judged camera; record lens and heading | Framing moves whole-frame numbers by about 0.4 stops, as much as the light gap; three judged lenses at 94 to 105 degrees against the concepts' 77 to 84 (H) | The camera fit of each concept against its judged camera | Lens within 5 degrees and heading within 5 degrees; otherwise only region-matched measures may block |

**Changes that stop the churn (P1)**

| # | Change | What it fixes (evidence) | How it is measured | Pass threshold |
| --- | --- | --- | --- | --- |
| S1 | **Order of work, gating only the costly steps.** Mood and colour-key art first (a few pictures, never geometry); a true-size blockout with the judged cameras and the mock-up review (S1a); the lit grey pass (S2), value and hue passes; materials; models and dressing; freeze; production bake; parity; final targets; verification. Passes overlap where studios overlap them (light is blocked in while the space is solved). **A choice for the author:** studios paint production concept over the lit blockout. The skill's rule is "a target painted before parity is not a target" (the owner's decision of 1 December). Option (a), recommended: the paintover of the lit grey pass is a light and colour key only, adds no content, and content parity is still judged by the inventory; the final target is painted after parity. Option (b): keep the current order unchanged | Design numbers and targets decided after the work that depended on them: room depth fixed after 59 h and 11 shipped light-map versions; early paintovers used as pixel gates that never passed (G) | The stage log | 0 paid generation runs, 0 production bakes and 0 final targets before their inputs are signed |
| S1a | **The lit mock-up review: one signed sheet** (owner's addition, 1 December; merged with the blockout and the skill's author design check). Applies to any scene with a shell (a room, a street) or with items whose sizes or places the author has not yet confirmed at true size. The mock-up reads the one placement registry and is drawn from the engine's own judged cameras and from above: the shell at true size, every inventory item as a proxy at its real size, place and facing, with flat values for its class's planned albedo and roughness (no textures), so light behaves as it will; items absent by the author's decision listed as "by design" rows, not drawn; a human-height figure; the focal object at true size; the planned fixtures in physical units with their shadows, a preview bake, the reflection probes and the fixed exposure (owner's addition, 1 December: the mock-up tests the lighting, shadows and reflections, not only the layout); and the zones other things own (the focal object's working space, camera paths and limits, a hanging fixture's drop, player bays, door swings). The inventory comes from the mood pictures; the gate bars only final pictures and paid runs. The author reviews layout and light together: pools and falloff, contact and cast shadows, reflections on glossy proxies, and the view through each opening. The agent iterates until the author signs one sheet: the dimension table, the placement table, the light plan and the lens and heading of each judged camera. The signed placement table is a file a test reads | Plan numbers that no one checked against the concept or showed as a drawing, found wrong after the work: a room about 12 x 6.5 m with the near wall 1.386 m beyond the furniture line (59 h and 11 shipped light-map versions before the shrink); a 9.75 m gig, the owner's recorded decision of 28 November, replaced by the 5 m dinghy; sight screens placed once by the plan and once, on 1 December, against the recorded decision (G; I). Studio support: Bethesda proves a kit without textures before its greybox (a modular-kit source, B); Naughty Dog lights the block mesh early and The Chinese Room paints concepts over its imported blockout (A); mannequins for scale (E) | A placement test that compares the scene with the signed table; the stage log | 0 final pictures, paid runs or production bakes before the signature; 0 placed items that differ from the signed table by more than 1 cm or 1 degree without a recorded author decision; 0 "by design" rows present in the scene |
| S15 | **A scene shell rebuilds from one command, and every rebuild is diffed.** Committed sources only; a structural diff (materials, meshes, triangles per named part, texture cap, bounds of named parts) runs on every rebuild | Two rebuilds reverted finished work; the second dropped the fitted bays (6,936 to 282 triangles), the stove surround, the plinth, the larger window, the door pivots and the wear layer (G) | The structural diff | 0 unexplained losses; the rebuild reproduces the shipped file's hashes |
| S5 | **Bake discipline.** Freeze the shell and the light-mapped props before a production bake; preview bakes are unlimited. The production bake records the hashes of its geometry and of its light geometry (position, cone, shadow flag, group); each group's intensity and colour is a scale applied at load. A bake, capture or collision scene reads every placement from the one registry, never its own coordinates. Even light-map density | 11 shipped versions in 13.5 h (nine new radiance bakes, one direction-only bake and one recompose); four forced by geometry or prop changes; a twelfth after the shrink; stale-bake stripes; the bake scene kept its own placements on the old wall line after a resize; props at 8.3 texels/m beside a room at 32 (G; I) | Hash check in the loader; a placement comparison test; density ratios | 0 production bakes made invalid by a later shell or prop change; 0 hash mismatches drawn; 0 copied placements more than 1 cm from the registry; neighbouring light-map densities within a factor of 2 |
| S4 | **One metric contract and a golden set.** Fixed definitions (working width, L* percentiles, near-black share, the key-to-median ratio and light spread in display stops (reported, not gated), texture contrast, warm-surface share, region display stops against the focal surface; the light-source share comes from the engine's emissive mask in renders and from colour thresholds only in concept pictures); the skill ships about ten golden images with their expected values; any implementation in any language must reproduce them; a capture records the tool version, its size and the build's hashes, and a stale or mis-sized capture is refused | Three warm-share formulas and two edge formulas; the stone softened on a mis-sized render; dark captures measured while the light map was silently rejected (G; H) | The golden set; negative controls | Golden values reproduced within 1%; each negative control fails; a size mismatch or stale capture stops the tool |

**Rules to correct or remove (P2)**

| # | Change | What it fixes | How it is measured | Pass threshold |
| --- | --- | --- | --- | --- |
| S8 | Replace or relabel the unsourced numbers (section 1.10, rows 7 to 30); delete the rules the new items contradict: "Take the palette from the photo ... drive the materials' colours from those samples"; "a missing item before a tone" in the loop order (framing first, then light, then content, then materials, then post, as the skill's own "Finding the cause of a mismatch" orders it); "texel density at least 8 pixels per centimetre"; merge the three threshold tables into one with a Source column | 30 claims checked; 17 unsupported or wrong in whole or part (section 1.10) | A content check: a list of removed claims that must not appear; a Source tag on every threshold row | 0 removed claims found; every primary or practitioner tag names a source that states the number; every synthesis tag states its derivation and risk |
| S9 | Every gate ships with a negative control that must fail; thresholds are fixed before measuring; a re-baseline needs a recorded reason and numbers | A direction test passed with half the atlas wrong; CI references re-baselined three times in 26 hours, and the look's reference changed four times in three days (G) | Each gate's record | Every gate has a failing negative control and a passing positive control (a path-traced frame or a photograph) on record; a look gate has blocked at least one deliberate negative-control change |
| S10 | Fail loudly on missing or mismatched baked data | A loader drew without the light map, and the dark frames were measured and acted on (1 December) | A test that removes the file and one that changes its format | The scene refuses to report ready in both cases |

**Housekeeping and delivery (P3)**

| # | Change | What it fixes | How it is measured | Pass threshold |
| --- | --- | --- | --- | --- |
| S11 | For a browser target: repack the light-map atlas before choosing a codec; then compressed HDR (UASTC HDR in KTX2, BC6H on desktop, RGB9E5 where nothing else exists); budgets per device class; the longest silent loader gap at most 1 s (Nielsen) | A 48 MiB raw radiance map at 18.61% atlas coverage; the stall was never timed, and base64 decode, not parse, is a candidate for it; no source for a 2 s phone gap (F; I) | Atlas coverage; loader timeline; GPU-resident bytes per device class | Atlas coverage at least 60% [synthesis]; longest silent gap at most 1.0 s on a desktop cold start; GPU-resident bytes under each device class's budget (research F proposes about 512 MiB on desktop and 256 MiB on phones for one scene) [synthesis] |
| S12 | Renumber AGENTS.md (rules 11 to 15 repeat); replace the skill's old folder name in AGENTS.md and CONTRIBUTING.md; make README.md and AGENTS.md state the same rules as SKILL.md; extend the validator | AGENTS.md and README contradict the skill on the material route; the old folder name | Validator checks: AGENTS rule numbers run 1 to N; no stale folder name; every threshold row has a Source tag; the content check of S8 | Validator passes with the new checks |
| S13 | Keep SKILL.md within the specification's 500 lines after the edits; each reference over 100 lines starts with a list of its sections | SKILL.md is 455 lines and these items add rules | Validator | SKILL.md at most 500 lines |

### 3.2 What stays

These rules already match studio practice and the project's evidence. The
plan keeps them and cites them: the concept as art direction, not geometry;
the camera fit as a test of a picture; targets painted from renders of the
scene; builders never pass their own work; the itemised inventory and its
loop; reserved zones with a test; front-to-back order and transform checks;
the directional light map with one regime per object; asset hygiene and the
shipped manifest; progressive loading in counted parts; "Finding the cause of
a mismatch" and its order; and "a gate that has never failed is not a
gate".


### 3.3 Where the changes live

The change set of section 3.1 is applied to the skill in the same change
that adds this file. Before that, it was applied to a scratch copy of the
skill at commit `45200a3`, where it passed the skill's own validator, with
seven new checks, and the repository's Blender self-test. The table maps each
item to the files it changes.

`pipeline.md` is the scene reference, `SKILL.md` the skill's main file; AGENTS
and README rules are numbered alike, 1 to 37.

| Item | Files | What the skill now says |
| --- | --- | --- |
| S1 | `pipeline.md`, `SKILL.md`, `scenes.md`, AGENTS 16 and 17, README 16 and 17 | "The order of work", seven stages: 0 mood art and cameras (a few mood and colour-key pictures, never geometry); 1 the lit mock-up review; 2 materials; 3 models and dressing; 4 freeze and production bake; 5 parity; 6 final targets and verification. Passes overlap; only paid generation runs, production bakes and final targets wait for signed inputs; the stage log records those signatures. Option (a) is the rule, in Stage 1 "The light and colour key": the paintover of the lit mock-up is a light and colour key only, adds no content, is not a target, and content parity is still judged by the inventory; the final target is painted after parity, for finish only (Stage 6). Nothing calls a repaint the target before parity. "A target painted before parity is a record of the shortfall" is kept |
| S1a | `pipeline.md` Stage 1, `SKILL.md`, AGENTS 18, README 18 | One signed sheet that merges the mock-up review, the blockout, the author design check and, by the owner's last change, the light review, for "a scene with a shell, or with items whose sizes or places the author has not confirmed at true size" (no item count). The mock-up reads the one placement registry and is drawn by the engine from every judged camera and from above: proxies at true size with their class's planned albedo and roughness as flat values and no textures; `by design` rows for items the author ruled out (not drawn); a human figure; the planned fixtures in lumens and Kelvin with their shadows, a quarter-density preview bake, the reflection probes and a fixed exposure; and the zones other things own (the focal object's working space, camera paths and limits, a hanging fixture's drop, player bays, door swings). The inventory may come from the mood pictures. The author reviews layout and light together (pools and falloff, contact and cast shadows, reflections on glossy proxies, the view through each opening). The sheet holds the dimension table, the light plan, the placement table and each camera's lens and heading; the signed placement table is a file the placement test reads. Pass: 0 final pictures, paid runs or production bakes before the signature; 0 placements more than 1 cm or 1 degree from the table without a recorded author decision; 0 `by design` items present. Cited: Bethesda's modular-kit proof without textures (Burgess, GDC 2013), Naughty Dog, The Chinese Room, mannequins |
| S2 | `pipeline.md` Stage 1 "The light pass on the mock-up", AGENTS 19, README 19 | No separate stage: the light pass runs on the lit mock-up. First every surface at sRGB 128 (linear 0.21), baked, not a shader switch, to judge the light alone; then a value pass that re-bakes at the planned albedos; then a hue pass. Gate, before the sheet is signed: region values (lit wall, darkest corner, floor beside the focal object and at the front, pool headroom) within 0.5 stop of the concept's, against the focal surface, on matched framing, read on the value pass; the band adopted only after every concept view passes and the known flat renders fail; the activity's lighting standard as an illuminance unit test. The 3.3-stop ratio, the 20% ambient share, the 1-stop wall fall and the "every wall within 2 m" rule are gone |
| S3 | `pipeline.md` "The light rules" (11 rules), `SKILL.md`, AGENTS 20, README 20 | No constant unoccluded ambient term (Epic quoted only with research D's words); motivated fill; one tested live-to-baked conversion (a light over a white plane, engine against path tracer, five distances, within 1/4 stop); light-map strength within 5% of physical; sources where the light plan marks lit, close enough for its gradient, none where it marks dark; static wall-object shadows baked at about 0.75 cm a texel on lit patches, runtime only for what moves; openings in the same units and exposure; the source decomposition (each light group, each bake pass, the fill, emission); the directional map; the grounding stack with the distance-field sentence corrected; one regime per prop |
| S4 | `measure_frame.py` 2.1.0, new `tools/golden/` (10 pictures and `golden.json`), `pipeline.md` "Measure by one contract", `SKILL.md`, AGENTS 25, README 25 | Fixed definitions plus a golden set any implementation must reproduce within 1%. The script adds region stops against a `focal-surface` box, a `focal-object` box for the framing guard, display and linear capture modes, and the hash of every build input in each report; `--check` refuses a changed picture or build input |
| S5 | `pipeline.md` Stage 4, AGENTS 31 and 32, README 31 and 32 | Preview bakes unlimited; the bake hashes the geometry and the light geometry (position, cone, shadow flag, group); intensity and colour are scales at load; every bake, capture or collision scene reads the registry; gate rows for invalidated bakes, placement copies, bake sources, light-map density |
| S6 | `pipeline.md` Stage 2, `SKILL.md`, AGENTS 23, README 23 | Route by surface class, and "a project may record its own order"; albedo from a measured reference inside its class band, checked over every source base-colour map; calibration board as a debug object under a neutral test light of known illuminance (grey within 1/3 stop of the prediction, chart sRGB 80 to 231 at mean dE00 3 or less, maximum 6 or less); tiling density within 1.4 times; at least one texel per screen pixel on the focal object; glossy focal surfaces get a reflection source that captures the lights, not the fill |
| S7 | `pipeline.md` Stage 0 and "Compare like with like", AGENTS 24, README 24 | Fit each concept to its judged camera; lens and heading within 5 degrees, otherwise only region-matched measures block. The script's 25% focal-share check stays as a coarse guard |
| S8 | `pipeline.md`, `tools/validate.mjs` | Deleted: "Take the palette from the photo", the old loop order (now framing, light, content, materials, post, in the pipeline, `SKILL.md`, AGENTS 27 and README 27), and "8 px/cm". The gates table has a Basis column that gives each synthesis row its derivation and its risk. The validator's content check greps for 22 removed claims, each with its reason |
| S9 | `pipeline.md` "Gates and thresholds" | Every gate has a failing control; a look gate is trusted only after it has blocked a deliberate negative-control change |
| S10 | `pipeline.md` Stage 4, AGENTS 33 | Unchanged from the first draft: a missing or mismatched bake stops the scene, tested by removing the file and changing its format |
| S11 | `pipeline.md` "Delivery to a browser", AGENTS 35, README 35 | Scoped to browser targets; repack the light-map atlas first (at least 60% coverage); UASTC HDR to BC6H, RGB9E5 where nothing else exists; budgets per device class, with research F's 512 MiB desktop and 256 MiB phone as synthesis proposals for one scene; no silent gap over 1 s |
| S12 | `AGENTS.md`, `CONTRIBUTING.md`, `README.md`, `tools/selftest.sh`, `tools/validate.mjs` | AGENTS rules run 1 to 36; the old folder name is gone; README's rules are AGENTS' rules in the same order and its prose matches the skill; the validator gains seven checks |
| S13 | all references over 100 lines; `tools/validate.mjs` | No split of the scene reference; studio craft moved to a new reference, `craft.md`. `SKILL.md` is 440 lines (limit 500). Each reference over 100 lines (`setup`, `concept`, `scenes`, `pictures`, `generation`, `blender`, `pipeline`) opens with a list of its sections, and the validator checks it |
| S14 | `pipeline.md` "Every visible source glows from its real output", AGENTS 21, README 21 | Emissive luminance from the light's output and the exposure (a diffuser at about its flux over pi times its area); translucent shades with a visible bulb where the concept shows one; one threshold-free bloom for every scene. Gate: shade glass and lit niches at or above the focal surface, bulb cores at L* 85 or more, where the concept shows them |
| S15 | `pipeline.md` "One command rebuilds the scene, and every rebuild is diffed", AGENTS 30, README 30 | Committed sources only; a structural diff of materials, meshes, triangles per named part, texture cap and named bounds on every rebuild; 0 unexplained losses; the rebuild reproduces the shipped hashes |
| S16 | `pipeline.md` "One colour pipeline, chosen by test", AGENTS 22, README 22 | Tone curve chosen once with an unlit chart (mean dE00 1 or less, maximum 2 or less); exposure from the focal surface; grade, vignette and bloom neutral during light work; light ratios on a linear capture; every light judgement names its capture mode |

The gates table had 48 rows after the first pass (8 primary, 1 practitioner,
39 synthesis); the final pass below added 14 more, each tagged.

A final coverage pass checked the skill against every general recommendation
in this report: 253 items in all. 123 were already stated, 130 were added, and
9 were left out on purpose with a reason (for example, the wall-to-table ratios
that the region bands replaced, and the classical room ratios, which are
context only). Most of the additions sit in a new reference, `craft.md`: the
studio practice of section 1 that a scene builder can act on (kits, trims,
decals, LODs, light-map UVs, texel density from screen pixels, set dressing,
physical light units and probes, reflections, colour and grade, judging
photoreal, delivery), the cheap tests of section 5 and the frame-time
measurement. The scene reference gained the shadow under the focal object as a
measured region, the key-to-median ratio as report-only, a squint and
greyscale read check, a positive control for every look gate, display stops,
emissive masks, the lens measured from vanishing points, a log of GPU uploads
per capture, and a list of what does not help (AGENTS and README rule 37).


## 4. The companion plan for the example game's repository

These changes put the skill's rules into the game's own process, code and
`.dev` documents. The order follows the venue's state on 1 December. The room
has just shrunk and is being restored from the pre-shrink build, a new bake is
running, and the venue session has paused the fill until a light-structure
measure exists. Each item says what it fixes, how it is measured and the pass
threshold. "Test" means a check in the repository that runs in CI; "gate" means
a check a person or reviewer runs and records in the plan. Items marked
**owner decision** change a recorded decision and need the owner's answer.

### 4.1 Now, in this order (V1 and V0 can run at the same time; V2 runs in parallel)

| # | Change | What it fixes | Measure | Pass |
| --- | --- | --- | --- | --- |
| V1 | **One signed sheet: design numbers, a lit mock-up and framing** (the owner's mock-up review, merged with the design table; the mock-up also tests the light, shadows and reflections). In its venue plan: the distance from the table centre to each wall (2.557, 2.9, 6.0 and 4.5 m), wall head, ridge and pitch, every opening (the 2.00 x 1.40 m window included), every hero size, and the depth each wall leaves outside the cue reserve (0.002, 0.343, 2.985 and 1.486 m). A mock-up drawn from the registry and the judged cameras and from above: proxies for every item the concept shows that the room lacks or that the shrink displaced (cue rack, chalkboard, oilskins, the second chair, wall lamps, the lantern on its new wall); the trophies and sight screens as "by design" rows; the cue reserve, the camera limits, the lamp drop and the bays drawn as zones; the proxies at their class's planned albedo and roughness; the planned fixtures in physical units with a preview bake, the reflection probes and the fixed exposure, so the owner judges the pools, falloff, shadows and reflections on the same sheet (V3's light design work happens here). The owner marks it up; the light plan and the lens and heading of each judged camera are chosen on the same sheet (risk 3). Renders stay in the assets folder; the plan holds the tables and the signature. For the next venue, the whole room starts as this sheet | Plan numbers that no one checked against the concept or showed as a drawing, then reversed (the room depth, the boat); 37 contradictions, 8 of them sizes; screens re-placed on 1 December against a recorded decision; the shrink left four items outside the walls and the long walls with no depth (G; I) | Registry tests that read the signed table: every placed object's bounding box inside the inner wall planes (wall-mounted items may touch within 1 cm); no anchor inside the cue reserve unless listed as wall-mounted; every placement within 1 cm and 1 degree of the table; no "by design" row present; a text check for old sizes in `.dev` | The owner's signature before any new model, picture or production bake; 0 violations of each test; 0 stale sizes |
| V0 | **Measure how much of the floor the map's bounce carries, before changing a light** (about 2 hours, no credits). Recompose the current map from its stored passes: pass A only (the registry lamps' indirect light), pass B only (the two shadowless spill spots), and both, each at the multiplier's physical value (pinned with a test on 1 December: 34.38 at scale 0.3023), and pass A split by light group (table rig, room lamps, window, fire). Draw the master each time and once with the map off; region-probe the floor beside the table, at the front edge and under the table. Check that the bake occludes with the whole table body, not only the cloth plane. Turning the spill spots off will not by itself restore the falloff | Beside the table the map gives about 77% of the floor's displayed luminance and fills the table's shadow (-2.5 display stops without the map, -0.1 with it); the multiplier ran at 18 on the morning of 1 December and 30 at 10:20, both about 79% of its physical value; at the physical value with albedos in measured bands the map still added 3.4 display stops to the floor beside the table (venue session, about 11:25); the light notes say pass B gives only 10% of the near wall's and 19% of the stove wall's map light, and the floor share was never measured (H; the light notes) | Region probe per recomposition | Each pass's share of the floor recorded; whole-table occlusion confirmed in the bake; one part named as carrying at least 1 display stop of the floor's lost falloff, or the test recorded as inconclusive with its numbers |
| V5 | **Restore what the shrink lost, with a structural diff.** The approved 2.00 x 1.40 m window, the 1 cm stone grid (venue session's node comparison, 1 December), the fitted bays, stove surround, hearth step, plinth and door leaves from the pre-shrink room, the wear maps from the version-2 files, four real stone variants, and the Megascans scans in the assets' licence list (the venue session started this on 1 December) | Two rebuilds reverted finished work; the stove still placed 0.28 m up on a missing plinth (likely floating; not yet checked in a frame); identical "variants"; licence gaps (G; I) | A structural diff of the rebuilt room against the pre-shrink room: materials, meshes, triangles per named part, texture cap, bounds; a licence check over every source map | 0 unexplained losses; every source map has a licence row; the four variants are crops at least half a tile apart in the scan |
| V3 | **Light the room from its fixtures, in physical units.** In this order: (a) choose the tone curve by an unlit chart test, fix the exposure from the bed, and keep the venue grade, vignette and bloom neutral during light work; measure on a linear capture with post off; (b) one tested conversion from physical units to the engine's units, shared by the live lights and the bake, and the map strength pinned to its physical value; (c) a grey preview bake at sRGB 128 to set the light design, then the value pass at the planned albedos; (d) remove pass B, or replace it with lights that have visible fixtures and cast shadows in the bake; (e) the table probe and the bed take no fill; (f) a motivated source for each wall area the light plan marks as lit: today the near wall, the far end of the stove wall and the corners beside the stove have no lamp (candidates: the window and a wall lamp by the oilskins); the landward wall keeps the storm lantern, back inside the new wall; the bays keep their strips; their static shadows baked at about 0.75 cm a texel on the lit patches; (g) every visible fixture glows from its real output (shade glass, bulb, bay strips, fire); (h) the dusk sky and the quay in the same units and exposure as the room | The fill and the map's hand-set multiplier used as the room's light (12 and 13 values); the map's even bounce gives about 77% of the floor's displayed luminance beside the table; no glowing sources; no wall-object shadows; an even floor; the doorway darker than the room. The lit cloth is set by the table rig alone: halving the fill moved it 0.7% in displayed luminance (G; H; I) | The light gate (appendix B.2) and the region probe on matched framing; a unit test of the conversion (one light over a white plane, engine against Cycles, five distances); the WPA check from the registry in physical units; the bed's luminance with the fill at 0 and at its set value | Each probed region within 0.5 stop of the concept's (floor beside the table about -1.3 stops against the cloth and about -3.0 at the front edge in the master; back wall about -1.5; reverse walls about -2.4); the floor falls at least 1.0 stop from beside the table to the front edge, and under the table sits at least 1.0 stop below the floor beside it; shade glass and bays at or above the cloth, bulb cores at L* 85 or more; the doorway sky at least 1 stop above the interior floor in the reverse and doors views; the conversion within 1/4 stop; the bed at least 520 lux at every diamond and pocket and the room at least 50 lux; the bed's luminance changes under 1% with the fill (this passes today on the measured range) [synthesis from D and H] |
| V4 | **Bind every bake to its sources.** The light-map metadata records the hashes of the room's light-map UV set, each light-mapped prop and the light geometry (positions, cones, shadow flags, groups); each group's intensity and colour is a scale applied at load. The loader throws on a mismatch, as it now does on an unknown version. The bake scene reads every placement from the venue registry, not its own coordinates. Preview bakes at a quarter of the density are unlimited; the production bake runs once the room, props and light geometry are frozen | Stale-bake stripes; 11 shipped light-map versions in 13.5 hours, four forced by geometry or prop changes; dark captures measured while the map was silently rejected; the bake scene placed four props on the old near wall, about 1 m outside the new room (G; the bake scene script) | Browser tests with a map of a changed room hash and one of an unknown version; a test comparing every bake-scene placement with the registry | Both negative controls stop the scene with an error; 0 placements more than 1 cm apart; 0 production bakes made invalid by a later change; neighbouring light-map densities within a factor of 2 |
| V2 | **One metric contract** (in parallel with the above). Port the light gate's definitions into the game's look-measuring tool and pass the skill's golden image set; retire the Python copy and the per-session scripts. Every capture's JSON records the room, light-map and registry hashes and the renderer, and the tool refuses a stale capture or a size mismatch. Region boxes live in a checked-in JSON and pass a ray-cast label check | Three warm formulas; a 43 times claim measured on 29 November renders; a reverse render at the wrong size drove the stone change; a "roof" box that measured the oars (G) | The golden set; a negative control per metric | Golden values within 1%; every negative control fails; 0 captures accepted with a stale hash |

### 4.2 Next, to bring the room to its concept

| # | Change | What it fixes | Measure | Pass |
| --- | --- | --- | --- | --- |
| V6 | **Calibrate the materials and the table's surfaces.** An albedo check over every source base-colour map against the class bands (section 1.4), 50 to 243 sRGB otherwise. A calibration board (grey card, chart, the room's swatches) under one neutral test light of known illuminance, as a debug object that does not ship. A Cycles render of the master camera with the same fixtures and exposure as the physical reference. The rail and apron roughness from a varnished-wood reference; a table reflection probe that captures the lamps, not the fill; a box-projected room probe or screen reflections for the floor; a texel-to-pixel debug view from the nearest play camera | Eight stone colours and a "far too dark" verdict; an orange floor 1.4 stops too bright; a near-black table (apron L* 9); a matte rail where the concept's is glossy; the table atlas at 873 px/m (G; H; I) | The albedo check in the asset build; board readings; engine against Cycles by region; the debug view | 0 out-of-band albedos; board grey patches within 1/3 stop of the predicted value, chart patches mean Delta E00 at most 3, maximum at most 6; walls and floor within 1/2 stop of the Cycles frame [synthesis]; a specular streak along the near rail in the aim view (peak L* at least 80) [synthesis]; at least one texel per screen pixel on the rail and apron at the High preset |
| V8 | **Dress the walls from a written story.** One paragraph on who uses the boathouse and what each wall is for. Each wall gets one anchor (the oars over the stove, the oilskin rail and window on the near wall, the cue rack and chalkboard flat on the landward wall, the doors and the slipway view). Loose items are physics-settled in Blender. A list of removed items (the sight screens) that a registry test refuses | Missing cue rack, chalkboard and oilskins; screens re-placed on 1 December against a recorded decision; floating and turned items (E; G) | Inventory per judged view; registry tests; contact check | 0 rows missing against the signed mock-up; 0 removed items present; every grounded object within 1 pixel of contact at the nearest judged camera (about 2 to 3 mm at 1.5 to 3 m) [E, synthesis] |
| V7 | **Targets. Owner decision.** All four targets show the old room and the old light. The framing comes from the V1 sheet (risk 3). Then, under option (a) of S1, repaint the lit grey pass of each view as a light and colour key with no new content; after parity (V8 and the region gates of V3 pass), repaint the final target for finish only, with the content check, and have the owner sign it | Early paintovers used as pixel gates that never passed; three judged lenses at 94 to 105 degrees against the concepts' 77 to 84 (G; H) | Camera fit; content check; the owner's signature | Lens and heading within 5 degrees or an owner-chosen framing; fit within 4 px RMS at 2000 px; new edges outside the table under 3%; one signed final target per judged view |
| V9 | **Gates that can fail, and stay put.** Look gates run on a GPU runner with WebGPU (the device lane or a self-hosted runner); SwiftShader stays for regression only. Every look test gets a negative control on record; thresholds sit in the render comparison tool's configuration before a measurement; a re-accept needs a plan entry with the numbers. Promote aim-across and reverse to gates once their targets are signed. Fix the light-count test to the decided light list | A direction test that passed with half the atlas wrong; CI references re-baselined three times in 26 hours; no look gate has ever blocked a merge (G; I) | The gate records | Every gate has a failing negative control and a passing positive control (a Cycles frame or a photograph) on record; a look gate has blocked at least one deliberate negative-control pull request; 0 unexplained re-accepts |

### 4.3 Then, for delivery

| # | Change | What it fixes | Measure | Pass |
| --- | --- | --- | --- | --- |
| V10 | **Repack, then compress the light map.** Repack the atlas from 18.61% coverage to at least 60%, with density set by what each patch holds (the same texels then fit in 2048 square, a quarter of the bytes on every device); then encode the radiance as UASTC HDR in KTX2 (BC6H on desktop; RGB9E5 where nothing else exists) and the direction as an 8-bit KTX2 texture; transcode in the worker. An HDR map also removes the per-bake scale, a calibration gain | 48 MiB raw radiance; the loader still widens it in a JavaScript loop; the scale changed with every bake (F; G; venue session) | Atlas coverage; bytes on disk and on the GPU; the loader timeline | Coverage at least 60% [synthesis]; radiance at most 8 bits a texel on desktop GPUs; longest silent gap on a desktop cold start at most 1.0 s |
| V11 | **Budgets per device class. Owner decision.** The recorded decision keeps a 2 GB scene budget, quality first, until the assets are final and pushed. New fact: a tablet tab died at 2,016 MiB, and iOS tabs are reported killed at 0.3 to 1.2 GB. Option A: set GPU-resident budgets per device class now; research F proposes about 512 MiB for the venue on desktop and about 256 MiB on phones [synthesis], and the engine's own presets already cap phones and tablets at 1,008 MiB. Option B: wait, as decided | A request above the measured tablet crash point (F; I) | A browser test that reads the engine's texture memory per preset | Under the preset's budget on every device class, once the owner chooses |

### 4.4 The `.dev` documents

Update the research first, then the plan, then the implementation guide, as
the project's own rule says.

1. **The game's research note on venue art and rendering**: it holds
   four of the contradictions (the "generated first" route, the 2048 texture
   ceiling, the light-map format and the ambient rule). Correct them, and
   record the studio sources of section 1.
2. **Its research notes on photoreal fidelity and on concept to 3D**:
   re-source or relabel every row section 1.10 marks as
   wrong or unsupported; replace the vendor sources (a monitor maker for Delta
   E, an AI-3D company's blog for texel density, a camera maker's FAQ for the
   grey card, an AI-written site for set dressing) with the primary ones in
   appendix A.
3. **Its venue plan**: the one signed sheet of V1 (design table,
   mock-up and framing); fix the 37 contradictions in one pass, starting with the
   room size, the looks, the ambient rule, the fill on the bed, the tone curve
   and exposure, the material route and the budget. Put two items to the owner:
   the venue's own grade, which breaks the recorded rule that no venue adds a
   grade, white balance or look table (contradiction 14); and the table rig,
   which changes for every venue at once if it moves to physical units, since
   the table must be lit identically everywhere.
4. **Its AAA upgrade plan**: retire the "43 times" and "3.9 times" lines
   as measured on stale renders with a different formula; record the shrink's
   fallout and its fixes; replace Phase 1's "lift the exposure" with V3; point
   Phase 0's output at a committed measurement file.
5. **Its venue pipeline guide**: the new stage order of S1 with
   the mock-up review; the replaced rules of S8; the bake binding of S5 and
   V4; the fail-loud rule for baked data; the metric contract; and the current
   facts for "Known gaps" and "about TIME minutes".
6. **Evidence.** The project forbids evidence folders under `.dev`, and a
   temporary folder loses the evidence it holds. Keep the measurement data a
   decision rests on as JSON beside the tool that made it, and
   cite it from the plan with its hash.


## 5. The three highest-risk assumptions, and how to test them cheaply

Each assumption carries a large part of the plan. If it is wrong, the plan
spends effort on the wrong lever. Each test costs at most half a day and no
credits.

### Risk 1. The engine's lights and the path tracer agree in physical units

**The assumption.** V3, V6 and S3 assume the engine's live lights, the baked
light and a Cycles reference can share one physical unit, so a lamp set in
lumens gives the same light in all three. Today the engine works in inch
units. Its "candela" values carry a stated unit conversion but are
uncalibrated (the plan's 859 cd became 3000), and its lights have an 8 m range
cut-off [I].

**Why it matters.** If the falloff is windowed or the units do not convert, no
single conversion exists: the WPA check, the Cycles reference and the pinned
map strength all fail, and tuning by eye comes back.

**The cheap test (half a day).** Put one point light of known output over a
white, matte plane. Draw it in the engine (tone curve off, fixed exposure) and
in Cycles, at five distances inside the light's range.

**Pass.** One constant fits all five distances within 1/6 stop, and the
falloff exponent is 2 plus or minus 0.1 inside the range. A fail means the
engine needs a change to its light units or range before V3 (a) and (b).

### Risk 2. The concept's light is a target a lit room can reach

**The assumption.** The region bands of S2 and V3 come from the concept
pictures. But the concepts are AI paintings: their pools, glows and dark
corners are painted, not lit. They may hold more or less local contrast than
real lamps can give while the table stays evenly lit. Three facts already
call for caution. The two concepts of the master camera differ by 0.63
display stops on the key-to-median ratio. The concepts paint different cloths
(L* 46 to 68). The concept's fall of -3.0 display stops toward the bottom
edge may include a painted vignette, and the render adds its own (0.3). To
settle that, fit the concept's ceiling and floor luminance against radial
distance and compare the fit with the engine's vignette curve.

**Why it matters.** If the bands are wrong, the light gate pushes the room
toward a look no light rig can reach, and the fill knob comes back.

**The cheap test (about two hours).**

1. Collect 20 to 30 photographs of comparable rooms at dusk: pub games rooms,
   boathouses, billiard halls with table lamps. Use licensed or the owner's own
   pictures, for measurement only.
2. Set the bands on half of the photographs.
3. Run the same tool over the other half, the four concepts, the 08:43 and
   10:20 renders, and a Cycles render of the frozen room with the planned
   fixtures in physical units.

**Pass.** The bands hold at least 80% of the held-out photographs and every
concept view, and fail the 08:43 and 10:20 renders. Measure every picture with
its openings (doorways, windows, lit niches) masked, because the brightest 5%
of a frame follows them. A Cycles frame of the planned fixtures falls inside
the bands. If the concepts sit outside the photographs' range, take the bands
from the photographs and record the departure. If the Cycles render cannot
reach the bands with any plausible fixture plan, the bands are wrong for this
room.

### Risk 3. The concept views can be framed from inside the smaller room

**The assumption.** The light gates block only on matched framing (S7). That
assumes each concept's camera can stand inside the new 10.5 x 5.457 m room,
within the orbit limit, without fading a wall (the owner's rule). The concepts
imply 77 to 84 degrees across, and the master was already moved inside the
new near wall.

**Why it matters.** If no camera in the room can frame a concept, its gate can
never block. That view then stays judged by whole-frame numbers, which mostly
measure the framing.

**The cheap test (one to two hours).** Solve each concept's camera in the new
room from the measured lens and the room's lines, and check that each standing
point lies inside the walls and the orbit limit.

**Pass.** Every judged view has a standing point inside the room and the orbit
limit with its lens within 5 degrees. A fail means the owner picks a new
framing for that view before any light gate can block.

### Also watch

- **What flattens the floor.** The data point to the light map's even bounce.
  Beside the table the map gives about 77% of the floor's displayed luminance.
  With the map at its physical strength and albedos inside measured bands, it
  still adds 3.4 display stops there. V0 runs first: in about two hours it
  bakes each light group apart and checks whether the whole table occludes. If
  the bounce comes mostly from the table rig, the shades' cut-off is the lever;
  if it comes from the roof lining, its albedo is.
- **How much of the gap is light: the grey-pass test.** We expect the light
  to be the largest part of the gap, but no measure has split it from the
  materials, and the two are linked (a bright, saturated floor raises the
  bake's bounce). The test takes about two hours and no credits. Bake a grey
  preview map with every room surface at sRGB 128 and the current fixtures,
  and draw the master and reverse views in the engine and in Cycles (or turn
  the map off in both). Engine grey against Cycles grey says whether the
  engine's light path or the fixture plan makes the room flat. Ratios within
  one surface, such as the floor's fall from beside the table to the front
  edge and the shadow under the table, depend little on albedo: if the grey
  frames are as flat as the textured ones, the light makes the flatness, not
  the materials [synthesis]. The concept bands do not apply to a grey frame,
  and the lifted mid-tones it tests are seen in master and reverse only.
- **The frame rate.** Baking the wall-object shadows keeps the live shadow
  count where it is. The project's own targets are a GPU time of at most 12 ms
  and a 95th-percentile frame time of at most 16.7 ms [I]. There is no
  baseline yet. One headless run gave 55.5 frames a second; six runs of
  near-identical scenes range from 45 to 60. In all but one run the 95th
  percentile is 33.3 ms, two refresh intervals. These are browser frame
  intervals capped by the display refresh, not GPU time. Measure the GPU pass
  time with timestamp queries, or the frame time with the frame-rate cap off,
  over five runs, and report the median and the spread (appendix C.2, M17).
- **Scanned albedo under the chosen tone curve.** Put the stone swatch on the
  calibration board under the test light and compare its rendered lightness
  with the Cycles frame. A gap of more than 1/2 stop means the colour path
  (encoding, tone curve or exposure) is off, not the scan.
- **The owner's time.** The plan adds signed steps (the mock-up, the design
  table, the framing, the final targets). Each takes minutes when shown as
  numbers and pictures, and costs hours of rework when skipped.


## 6. Executive summary

Studios work in a common order with overlapping passes: a true-size grey
blockout with the real cameras, light on it, concept art painted over its
renders, then materials and dressing, and the final bake last. Named people sign
the costly steps; validators check what needs no taste. Our skill has most of
these rules, in another order, with measurements that disagree. On the
example venue this cost three rounds of lighting, eight stone colours, eleven
light-map versions in 13.5 hours and two rebuilds that lost work. The light is
still flat: against the lit cloth the floor reads 0.0 display stops where the
concept has -1.3 to -3.0, the table casts no shadow, and the bays do not glow.

Each item gives the rule for the skill (any project, any engine), then what it
means for the example game.

**Five changes that buy the most photorealism for the effort**

1. **Put the bounce where the concept has it (hours to a day).** *Skill:* bake
   at the physical strength with measured albedos; bake light groups apart;
   shades cut their own beam; no light without a fixture. *Game:* the bounce
   still adds 3.4 display stops beside the table; next, the shades' cut-off and
   the roof lining; a darker painted floor is the owner's decision, not an
   albedo. (S3, S5; V0, V3)
2. **Make every visible source glow from its real output (hours).** *Skill:*
   emissive luminance from the light's output and the exposure; one small
   bloom. *Game:* the shades, bays and fire. (S14; V3 g)
3. **One tone curve and one exposure, the outside in the same units (a day).**
   *Skill:* tone curve chosen by a chart test, exposure from the focal surface.
   *Game:* the doorway then reads brighter than the room, as in the concept.
   (S16; V3 a, h)
4. **Light from fixtures, static shadows baked (days).** *Skill:* a source for
   each area the light plan marks as lit, dark where it says dark. *Game:* the
   window, a wall lamp, the lantern and the bays; wall-object shadows baked at
   about 0.75 cm a texel. (S3; V3 f)
5. **Calibrate materials before judging them (days).** *Skill:* albedo from
   measured references, never from concept art; a calibration board; a
   path-traced reference. *Game:* floor, stone, table body, a varnished rail.
   (S6; V6)

We expect light to be the largest part of the gap; the grey-pass test in
section 5 checks it.

**Three changes that stop the churn**

1. **A lit, low-fidelity 3D mock-up, signed by the author before final
   pictures, paid models or production bakes.** Proxies at true size and planned
   albedo, the planned lights, a preview bake; layout, light, shadows and
   reflections reviewed on one sheet that a placement test reads. It would have
   caught the room depth, the boat size and the screens in minutes. (S1a; V1)
2. **Freeze, bake once, bind the bake to its sources, rebuild from one
   command.** Stops stale bakes, drifting placement copies and rebuilds that
   lose work. (S5, S15; V4, V5)
3. **One metric contract with golden images, on matched framing.** Three
   formulas and mis-sized captures sent two days of work the wrong way.
   (S4, S7; V2)

**Five changes that would not help**

1. **More polygons or larger textures everywhere.** Flat light stays flat;
   raise density only where the closest camera resolves it.
2. **Repainting targets before parity, or redrawing the concept.** AI concepts
   do not converge, and an early target records the flatness.
3. **Tuning the fill, the map strength, the exposure or post sliders to hit a
   mean.** Here the fill took 12 values and the map 13.
4. **Chasing the concept's object count.** Dress each wall from a written story
   and one anchor instead.
5. **Small blind tests and whole-frame scores across framings.** One artist's
   miss is chance; a whole-frame score mostly measures the framing.


## Appendix A. Sources

Section 1 cites these sources by number, in the order of first citation. Every source was accessed on 2026-12-01. The tag is the evidence class that the research file gave the source; where the source review (Appendix C.3) changed a tag, the entry shows the new one. Where a link blocked automated clients or was down at the review's link check on 2026-12-01, the entry says so and gives an archived copy where one exists. The letters name the research files that cite it: A process, review gates, composition and grade; B geometry and texture layout; C materials; D lighting; E set dressing and placement; F web delivery.

- [S1] Pangilinan and Nakata (Naughty Dog), "Cinematic Environment Production for Uncharted 4", GDC 2017, talk transcript and Q&A. <https://www.youtube.com/watch?v=bEIX-EQNZuQ>; <https://www.gdcvault.com/play/1024310/Art-Direction-Bootcamp-Cinematic-Environment>; accessed 2026-12-01. [primary] (file A)
- [S2] Blake Rubashow (Guerrilla Games, senior quest designer), "Knocking on Death's Door: Designing a New Bunker for Horizon Forbidden West", GDC 2022, transcript. <https://www.youtube.com/watch?v=KxcXUYx3eLQ>; accessed 2026-12-01. [primary] (file A)
- [S3] 80.lv, "Making Locations for Cyberpunk 2077" (Treehouse Ninjas creative director). <https://80.lv/articles/making-locations-for-cyberpunk-2077>; accessed 2026-12-01. [practitioner] (file A)
- [S4] Tate Mosesian (Naughty Dog), interview, GamesBeat, 2016, "How Uncharted 4's artists created their amazing landscapes". <https://gamesbeat.com/how-uncharted-4s-artists-created-their-amazing-landscapes/2/>; accessed 2026-12-01; blocks automated clients; no archived copy found; the review read a search-engine copy of the same page. [primary] (file A)
- [S5] Daniel Wewerinke (Guerrilla Games), "Relic Ruins: Creating Environmental Puzzles", GDC 2024 slides. <https://www.guerrilla-games.com/media/Team/Daniel%20Wewerinke%20-%20GDC24%20-%20Relic%20Ruins%20-%20Creating%20Environmental%20Puzzles.pdf>; accessed 2026-12-01. [primary] (file A)
- [S6] 80.lv, "Interview: How Cyberpunk 2077's Night City Was Built Almost Entirely by Hand" (CD Projekt Red art directors). <https://80.lv/articles/interview-how-cyberpunk-2077-s-night-city-was-built-almost-entirely-by-hand>; accessed 2026-12-01. [primary] (file A)
- [S7] Miriam Bellard (Rockstar North), "Environment Design as Spatial Cinematography", GDC 2019; read through a published Chinese transcript. <https://gdcvault.com/play/1025736/Environment-Design-as-Spatial-Cinematography>; <http://www.gamelook.com.cn/2022/06/486184/>; accessed 2026-12-01. [secondary (third-party transcript of a primary talk; the talk was not watched)] (file A)
- [S8] Raphaël Lacoste (Ubisoft), interview, "Assassin's Creed: the origins of art", iamag. <https://www.iamag.co/assassins-creed-the-origins-of-art-exclusive-interview-with-artistic-director-raphael-lacoste/>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20231210050337/https://www.iamag.co/assassins-creed-the-origins-of-art-exclusive-interview-with-artistic-director-raphael-lacoste/>. [primary] (file A)
- [S9] Jacques-Belletête (Eidos Montréal, Deus Ex: Human Revolution art director), quoted from his blog on level-design.org. <https://level-design.org/?p=1665>; accessed 2026-12-01. [primary via secondary] (file A)
- [S10] Paradox forum, "Development Diary #4: Creating Vampiric Concepts in Unreal" (The Chinese Room, Bloodlines 2). <https://forum.paradoxplaza.com/forum/threads/development-diary-4-creating-vampiric-concepts-in-unreal.1606189/>; accessed 2026-12-01. [primary] (file A)
- [S11] Hytale blog, "The creation of a new point of interest for Adventure Mode", 2019. <https://hytale.com/news/2019/3/the-creation-of-a-new-point-of-interest-for-adventure-mode>; accessed 2026-12-01. [primary] (file A)
- [S12] Ian Milham (EA), Playmakers podcast, "Aligning game chi on Dead Space and Battlefield". <https://www.playmakerspodcast.com/episode/aligning-game-chi-on-deadspace-battlefield-with-ian-milham>; accessed 2026-12-01. [primary] (file A)
- [S13] Uses of "beauty corner": Jakob Gavelli, ArtStation portfolio; GDKeys production glossary. <https://jakobgavelli.artstation.com/projects/3ER2ag>; <https://gdkeys.com/game-development-process/>; accessed 2026-12-01. [practitioner] (file A)
- [S14] Meta, VR developer guide, "Art pre-production". <https://developers.meta.com/vr/design/art-preproduction/>; accessed 2026-12-01. [practitioner (platform guide)] (file A)
- [S15] noclip, "The Making of Horizon Zero Dawn" (documentary). <https://www.youtube.com/watch?v=h9tLcD1r-6w>; accessed 2026-12-01. [primary] (file A)
- [S16] VSQUAD, interview with Hermanrud, former Bungie art director, on AAA game art production leadership. <https://vsquad.art/blog/expert-interviews/aaa-game-art-production-leadership/>; accessed 2026-12-01. [practitioner] (file A)
- [S17] SimsVIP, a fan site, relaying a tweet by Maxis producer Graham Nardone on Art Lock (The Sims 4 Laundry Day Stuff), 19 October 2017; in the tweet, Art Lock comes after Alpha and before Beta. <https://simsvip.com/2017/10/19/heres-objects-coming-sims-4-laundry-day-stuff/>; accessed 2026-12-01. [primary (producer tweet, via fan site)] (file A)
- [S18] Game Dev Producer, "How to build a game development roadmap". <https://gamedevproducer.com/posts/how-to-build-a-game-development-roadmap/>; accessed 2026-12-01. [practitioner] (file A)
- [S19] Game Developer magazine, February 2011 (postmortem). <https://media.gdcvault.com/GD_Mag_Archives/GDM_February_2011.pdf>; accessed 2026-12-01. [primary] (file A)
- [S20] Epic Games, "Data Validation in Unreal Engine". <https://dev.epicgames.com/documentation/en-us/unreal-engine/data-validation-in-unreal-engine>; accessed 2026-12-01. [primary] (file A, E)
- [S21] Unity Manual, Material Validator: "validate" page (6000.2) and window reference (6000.3). <https://docs.unity3d.com/6000.2/Documentation/Manual/material-validator-validate.html>; <https://docs.unity3d.com/6000.3/Documentation/Manual/MaterialValidator.html>; accessed 2026-12-01. [primary] (file A, C)
- [S22] Raphael Garcia, technical artist portfolio, asset validation for Tides of Tomorrow (THQ Nordic). <https://raphaelgarcia.dev/project/tides-of-tomorrow/>; accessed 2026-12-01. [practitioner] (file A)
- [S23] Burgess and Purkeypile (Bethesda), "Skyrim's Modular Approach to Level Design", GDC 2013, transcript. <http://blog.joelburgess.com/2013/04/skyrims-modular-level-design-gdc-2013.html>; accessed 2026-12-01. [primary] (file B, E)
- [S24] 80.lv, "Learning Lighting for Video Games", interview with Gabe Betancourt (Naughty Dog), 2017. <https://80.lv/articles/learning-lighting-for-video-games>; accessed 2026-12-01. The statements cited are the artist's own rules ("One rule of thumb I like to use"), not Naughty Dog policy. [primary (for the person)] (file A, D)
- [S25] Ding (Naughty Dog), "In-Game and Cinematic Lighting of The Last of Us", GDC 2014 (talk not opened), and a practitioner commentary on its slides. <https://gdcvault.com/play/1020475/In-Game-and-Cinematic-Lighting>; <https://www.youtube.com/watch?v=2OBTIFS0PdE>; accessed 2026-12-01. [practitioner (commentary; the primary talk was not opened)] (file A)
- [S26] Robert Yang, "GDC 2018: How To Light A Level, slides and transcript" (Level Design Workshop with David Shaver, Naughty Dog); an educator's own workshop talk, not a studio's practice. <https://www.blog.radiator.debacle.us/2018/03/gdc-2018-how-to-light-level-slides-and.html>; accessed 2026-12-01. [practitioner] (file D)
- [S27] Ong, "Abandoned Shinjuku Station: Modular Approach to Level Art", 80.lv. <https://80.lv/articles/005cg-001agt-abandoned-shinjuku-station-modular-approach-to-level-art>; accessed 2026-12-01. [practitioner] (file E)
- [S28] Vo, "Creating Abandoned Tram in Fall", 80.lv. <https://80.lv/articles/creating-abandoned-tram-in-fall-with-maya-substance-3d-unreal-engine>; accessed 2026-12-01. [practitioner] (file E)
- [S29] The Level Design Book, "Metrics". <https://book.leveldesignbook.com/process/blockout/metrics>; accessed 2026-12-01. [practitioner] (file E)
- [S30] Määttä (Remedy), "GDC 2002: Realistic Level Design in Max Payne", Game Developer. <https://www.gamedeveloper.com/design/gdc-2002-realistic-level-design-in-i-max-payne-i->; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20240621133212/https://www.gamedeveloper.com/design/gdc-2002-realistic-level-design-in-i-max-payne-i->. The "1 cm on the floor" line is an architecture-school rule of thumb that the talk repeats, not a Remedy finding. [primary; practitioner for the rule of thumb] (file E)
- [S31] Krivelis, "The Yard: 3D Environment Breakdown", 80.lv. <https://80.lv/articles/the-yard-3d-environment-breakdown>; accessed 2026-12-01. [practitioner] (file E)
- [S32] Bogaert, "A Stylized UE 5 Environment", 80.lv. <https://80.lv/articles/a-stylized-ue-5-environment-material-creation-particles-techniques>; accessed 2026-12-01. [practitioner] (file E)
- [S33] BlenderNation, "Behind the Scenes: Simon Stålenhag's Parking Lot Scene", 2020. <https://www.blendernation.com/2020/10/30/behind-the-scenes-simon-stalenhags-parking-lot-scene/>; accessed 2026-12-01. [practitioner] (file E)
- [S34] The Level Design Book, "Composition". <https://book.leveldesignbook.com/process/blockout/massing/composition>; accessed 2026-12-01. [practitioner] (file E)
- [S35] Brunswick Billiards, "Pool Table Room Size Guide". <https://www.brunswickbilliards.com/blogs/buying-guides-inspiration/room-size-requirements>; accessed 2026-12-01. [primary (manufacturer); vendor] (file E)
- [S36] US Access Board, ADA guide chapter 3, "Clear floor or ground space and turning space"; 2010 ADA Standards 403.5.1 (code copy). <https://www.access-board.gov/ada/guides/chapter-3-clear-floor-or-ground-space-and-turning-space>; <https://www.corada.com/documents/2010ADAStandards/403-5-1>; accessed 2026-12-01. [primary (code copy; values from search excerpts)] (file E)
- [S37] GSA, "Circulation: Defining and Planning" (through WBDG); BOMA, "Livable Space: How Dense Is Too Dense". <https://www.wbdg.org/FFC/DOD/UFC/600SERIES/RESOURCES/Circulation_-_Defining_and_Planning.pdf>; <https://boma.org/wp-content/uploads/2024/08/LivableSpace_HowDenseIsTooDense.pdf>; accessed 2026-12-01. [unverified until the PDFs are opened (figures from search excerpts)] (file E)
- [S38] Nexus Network Journal (Springer), on Palladio's room proportions, Four Books I.XXI. <https://link.springer.com/article/10.1007/s00004-022-00592-1>; accessed 2026-12-01. [primary text through a scholarly source (search excerpt)] (file E)
- [S39] Howarth Timber, "UK Door Sizes". <https://www.howarth-timber.co.uk/help-advice/uk-door-sizes>; accessed 2026-12-01. [vendor] (file E)
- [S40] UK Educational Furniture, "How To Choose Classroom Table & Chair Heights" (BS EN 1729 sizes). <https://www.ukeducationalfurniture.co.uk/news/information/how-to-choose-classroom-table-and-chair-heights/>; accessed 2026-12-01. [vendor] (file E)
- [S41] Burgess and Purkeypile (Bethesda), "Fallout 4's Modular Level Design", GDC 2016, slides and video. <https://www.slideshare.net/slideshow/gdc-2016-modular-level-design-of-fallout-4/59770460>; <https://www.youtube.com/watch?v=QBAM27YbKZg>; <https://gdcvault.com/play/1023202/-Fallout-4-s-Modular>; accessed 2026-12-01. [primary] (file B)
- [S42] 80.lv interviews with Naughty Dog environment artists Anthony Vaccaro and Andrés Rodriguez (Uncharted 4). <https://80.lv/articles/environment-art-tips-from-anthony-vaccaro>; <https://80.lv/articles/andres-rodriguez-environment-art-interview>; accessed 2026-12-01. [primary (artist interviews)] (file B)
- [S43] Gasperin (Arkane), "Modular Design in Dishonored 2", 80.lv. <https://80.lv/articles/modular-design-in-dishonored-2>; accessed 2026-12-01. [primary (artist interview)] (file B)
- [S44] Gombart (Arkane), "Asset & Material Production in Dishonored 2", 80.lv. <https://80.lv/articles/asset-material-production-in-dishonored-2>; accessed 2026-12-01. [primary (artist interview)] (file B, E)
- [S45] Morten Olsen (Insomniac), "The Ultimate Trim: Texturing Techniques of Sunset Overdrive", GDC 2015, session and slides. <https://gdcvault.com/play/1022323/The-Ultimate-Trim-Texturing-Techniques>; <https://media.gdcvault.com/gdc2015/presentations/Olsen_Morten_TheUltimateTrim.pdf>; accessed 2026-12-01. [primary] (file B)
- [S46] Practitioner trim layouts: rbfx modular-assets (GitHub); Lazzaro, Ultimate Trim study, 80.lv. <https://github.com/rbfx/modular-assets>; <https://80.lv/articles/001agt-ultimate-trim-animated-forcefield-material-study>; accessed 2026-12-01. [practitioner] (file B)
- [S47] CryEngine 5 manual, "Texels Per Meter", and the CryEngine 3 version; the 512 texels-per-metre quote is on the first page (the CryEngine 3 page downloaded only in part and did not show it). <https://www.cryengine.com/docs/static/engines/cryengine-5/categories/23756816/pages/25535458>; <https://cryengine.com/docs/static/engines/cryengine-5/categories/23756816/pages/52199429>; <https://cryengine.com/docs/static/engines/cryengine-3/categories/1114113/pages/21267831>; accessed 2026-12-01. [primary] (file B)
- [S48] Epic Games, "Setting Up Automatic LOD Generation" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/WorkingWithContent/Types/StaticMeshes/HowTo/AutomaticLODGeneration/>; accessed 2026-12-01. [primary] (file B)
- [S49] Laurie Durand (Ubisoft, For Honor), "Environment Design for AAA Games", 80.lv. <https://80.lv/articles/environment-design-for-aaa-games-with-laurie-durand>; accessed 2026-12-01. [primary (artist interview)] (file B)
- [S50] Maxon, Cinema 4D manual, "Texel Density". <https://help.maxon.net/c4d/en-us/Content/html/Texel_Density.html>; accessed 2026-12-01. [vendor] (file B)
- [S51] Renault, "Building a Victorian Manor: modular elements, texel density, lighting", 80.lv. <https://80.lv/articles/building-a-victorian-manor-modular-elements-texel-density-lighting>; accessed 2026-12-01. [practitioner] (file B)
- [S52] Intel, "Modular Concepts for Game and Virtual Reality Assets". <https://www.intel.com/content/dam/develop/external/us/en/documents/modularityforgames.pdf>; accessed 2026-12-01. [practitioner] (file C)
- [S53] Tripo3D blog, "What is UV unwrapping" and "Smart mesh auto UV unwrap best practices". <https://www.tripo3d.ai/blog/what-is-uv-unwrapping>; <https://www.tripo3d.ai/blog/explore/smart-mesh-auto-uv-unwrap-best-practices>; accessed 2026-12-01. [vendor (weak: no sources, sells 3D generation)] (file B)
- [S54] Epic Games, "Building Texture Streaming Data in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/building-texture-streaming-data-in-unreal-engine>; accessed 2026-12-01. [primary] (file B)
- [S55] Ian London, "Modular level kit geometry". <https://ianlondon.github.io/posts/modular-level-kit-geometry/>; accessed 2026-12-01. [practitioner] (file B)
- [S56] Khronos, Vulkan specification, chapter "Textures" (scale factor and LOD operation). <https://docs.vulkan.org/spec/latest/chapters/textures.html>; accessed 2026-12-01. [primary] (file B)
- [S57] Epic Games, UDK, "Unwrapping UVs for Lightmaps". <https://docs.unrealengine.com/udk/Three/LightMapUnwrapping.html>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20250803173811/https://docs.unrealengine.com/udk/Three/LightMapUnwrapping.html>. [primary] (file B)
- [S58] Unity Manual (6000.4), "Lightmap UVs settings reference" and "Lightmapping settings reference". <https://docs.unity3d.com/6000.4/Documentation/Manual/LightingGiUvs-Reference.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/Lightmaps-reference.html>; accessed 2026-12-01. [primary] (file B)
- [S59] Unity Scripting API, LightingSettings.lightmapResolution (2022.1 and 2022.3); Unity Manual, "Lighting Settings Asset" (2023.2); Unity Manual, "Enlighten" (2018.2). <https://docs.unity3d.com/2022.1/Documentation/ScriptReference/LightingSettings-lightmapResolution.html>; <https://docs.unity3d.com/2022.3/Documentation/ScriptReference/LightingSettings-lightmapResolution.html>; <https://docs.unity3d.com/2023.2/Documentation/Manual/class-LightingSettings.html>; <https://docs.unity3d.com/2018.2/Documentation/Manual/GI-Enlighten.html>; accessed 2026-12-01. [primary] (file B, D, F)
- [S60] Epic Games, "Generating Lightmap UVs in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/generating-lightmap-uvs-in-unreal-engine>; accessed 2026-12-01. [primary] (file B)
- [S61] Megascans surface metadata: Fab listing and JSON schema. <https://www.fab.com/listings/fc44fa07-c010-42c4-bd86-44c8f794208f>; <https://gist.github.com/kamilwaheed/b324ed9637c7a6599650>; accessed 2026-12-01. [primary (vendor metadata)] (file B)
- [S62] Polycount, "Feedback for Megascans" thread. <https://polycount.com/discussion/175239/feedback-for-megascans>; accessed 2026-12-01. [practitioner] (file B)
- [S63] Heitz and Neyret, "High-Performance By-Example Noise using a Histogram-Preserving Blending Operator", HPG 2018. <https://dl.acm.org/doi/10.1145/3233304>; accessed 2026-12-01. [primary] (file B)
- [S64] Epic Games, "Texturing Material Functions" (WorldAlignedTexture, DetailTexturing). <https://dev.epicgames.com/documentation/unreal-engine/texturing-material-functions-in-unreal-engine>; accessed 2026-12-01. [primary] (file B)
- [S65] Neubelt and Pettineo (Ready at Dawn), "Crafting a Next-Gen Material Pipeline for The Order: 1886", SIGGRAPH 2013, course notes and follow-up. <https://blog.selfshadow.com/publications/s2013-shading-course/rad/s2013_pbs_rad_notes.pdf>; <https://therealmjp.github.io/posts/siggraph-follow-up/>; accessed 2026-12-01. [primary] (file B)
- [S66] Brinck and Tang (Naughty Dog), "The Technical Art of The Last of Us Part II", SIGGRAPH 2020 Advances (slide and speaker-note text). <https://advances.realtimerendering.com/s2020/NaughtyDog_TechArt_TLOU2-final.pptx>; accessed 2026-12-01. [primary] (file B)
- [S67] Sousa and Geffroy (id Software), "The Devil is in the Details: idTech 666", SIGGRAPH 2016; read through a transcription, the Doom Wiki and a frame study. <https://advances.realtimerendering.com/s2016/Siggraph2016_idTech6.pdf>; <https://present5.com/the-devil-is-in-the-details-idtech-666/>; <https://doomwiki.org/wiki/Id_Tech_6>; <https://www.adriancourreges.com/blog/2016/09/09/doom-2016-graphics-study/>; accessed 2026-12-01. The Doom Wiki blocks automated clients; archived copy at <https://web.archive.org/web/20260720193139/https://www.doomwiki.org/wiki/Id_Tech_6>. The limit of 256 decals per cluster is from Courrèges's frame study, not the id talk. [primary (read through a transcription); practitioner for the cluster limit] (file B)
- [S68] Epic Games, "Using Mesh Decals" and "Decal Materials" in Unreal Engine. <https://dev.epicgames.com/documentation/en-us/unreal-engine/using-mesh-decals-in-unreal-engine>; <https://dev.epicgames.com/documentation/en-us/unreal-engine/decal-materials-in-unreal-engine>; accessed 2026-12-01. [primary] (file B)
- [S69] Unity Manual (6000.4), "LOD Group". <https://docs.unity3d.com/6000.4/Documentation/Manual/class-LODGroup.html>; accessed 2026-12-01. [primary] (file B)
- [S70] CryEngine 3 manual, "Asset Performance Guidelines". <https://www.cryengine.com/docs/static/engines/cryengine-3/categories/1114113/pages/1310836>; accessed 2026-12-01. [primary] (file B)
- [S71] Guerrilla Games (Valient), "Taking Killzone Shadow Fall Image Quality into the Next Generation", GDC 2014. <https://www.guerrilla-games.com/media/News/Files/GDC2014_Valient_Killzone_Graphics.pdf>; accessed 2026-12-01. [primary] (file B)
- [S72] Epic Games, "Impostor Baker Plugin in Unreal Engine". <https://dev.epicgames.com/documentation/en-us/unreal-engine/impostor-baker-plugin-in-unreal-engine>; accessed 2026-12-01. [primary] (file B)
- [S73] Radiator Blog, "Bevels in video games", 2017 (a summary of the Insomniac talk). <https://www.blog.radiator.debacle.us/2017/07/bevels-in-video-games.html>; accessed 2026-12-01. [practitioner] (file B)
- [S74] Polycount wiki, "Face weighted normals" and "Normal Map Modeling". <https://wiki.polycount.com/wiki/Face_weighted_normals>; <https://wiki.polycount.com/wiki/Normal_Map_Modeling>; accessed 2026-12-01. The first page was down on 2026-12-01; archived copy at <https://web.archive.org/web/20260113201021/http://wiki.polycount.com/wiki/Face_weighted_normals>. [practitioner] (file B)
- [S75] Resenberger-Loosmann, "Creating Assets within the Mid-Poly Workflow in UE5", 80.lv. <https://80.lv/articles/creating-assets-within-the-mid-poly-workflow-in-ue5>; accessed 2026-12-01. [practitioner] (file B)
- [S76] Guerrilla Games (Valient), "Killzone Shadow Fall Demo Postmortem", 2013. <https://www.guerrilla-games.com/media/News/Files/Valient_Killzone_Shadow_Fall_Demo_Postmortem.pdf>; accessed 2026-12-01. [primary] (file B)
- [S77] Unreal Engine forum, "Build lighting info: lightmap density rendering options" (editor defaults). <https://forums.unrealengine.com/t/build-lighting-info-lightmap-density-rendering-options/39195>; accessed 2026-12-01. [practitioner] (file B, D)
- [S78] Edmund Optics, application notes "Resolution" and "Sensors and Lenses". <https://www.edmundoptics.com/knowledge-center/application-notes/imaging/resolution/>; <https://www.edmundoptics.com/knowledge-center/application-notes/imaging/sensors-and-lenses/>; accessed 2026-12-01. [vendor (technical note)] (file B)
- [S79] Hamilton and Brown (EA DICE), "Photogrammetry and Star Wars Battlefront", GDC 2016, slides and notes. <https://ia600502.us.archive.org/9/items/GDC2016Brown2/GDC2016-Brown-2.pdf>; <https://www.slideshare.net/slideshow/photogrammetry-and-star-wars-battlefront/60185500>; <https://gdcvault.com/play/1023272/Photogrammetry-and-Star-Wars-Battlefront>; accessed 2026-12-01. [primary] (file A, C)
- [S80] Poznanski (The Astronauts), "Visual Revolution of The Vanishing of Ethan Carter", 2014. <https://www.theastronauts.com/2014/03/visual-revolution-vanishing-ethan-carter/>; accessed 2026-12-01. [primary] (file C)
- [S81] Heijmans (Unity), "Book of the Dead: Quixel, wind, scene building and content optimization tricks", 2018. <https://unity.com/blog/industry/book-of-the-dead-quixel-wind-scene-building-and-content-optimization-tricks>; accessed 2026-12-01. [primary] (file C)
- [S82] 80.lv, "Quixel's Rebirth: Making a Real-Time Photorealistic Cinematic", 2019. <https://80.lv/articles/003qxl-quixels-rebirth-making-a-real-time-photorealistic-cinematic>; accessed 2026-12-01. [practitioner and vendor (Quixel staff on their own library)] (file C)
- [S83] Adobe blog, "Remedy Entertainment's environment art technology and workflow in Alan Wake 2", 2024. <https://blog.adobe.com/en/publish/2024/08/07/remedy-entertainments-environment-art-technology-workflow-alan-wake-2>; accessed 2026-12-01. [practitioner, on a vendor's site] (file C)
- [S84] Adobe Substance magazine, "Mood and Realism in Hitman 3", 2021. <https://www.adobe.com/products/substance3d/magazine/mood-and-realism-in-hitman-3.html>; accessed 2026-12-01. [practitioner, on a vendor's site] (file C)
- [S85] 80.lv, "Stefan Groenewoud on Good Material Design", 2016. <https://80.lv/articles/stefan-groenewoud-on-good-material-design>; accessed 2026-12-01. [practitioner] (file C)
- [S86] 80.lv, "Working on Horizon Forbidden West as a Technical Artist", 2022. <https://80.lv/articles/working-on-horizon-zero-dawn-as-a-technical-artist>; accessed 2026-12-01. The address says "horizon-zero-dawn", but the article is about Forbidden West. [primary (artist interview)] (file C)
- [S87] Unity, "Unity Photogrammetry Workflow", 2017. <https://unity3d.com/files/solutions/photogrammetry/Unity-Photogrammetry-Workflow_2017-07_v2.pdf>; accessed 2026-12-01. [primary] (file A, C)
- [S88] Pavlov (Unity), "Book of the Dead: Photogrammetry assets, trees, VFX", 2018. <https://unity.com/blog/industry/book-of-the-dead-photogrammetry-assets-trees-vfx>; accessed 2026-12-01. [primary] (file C)
- [S89] Epic Games, "Physically Based Materials in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/physically-based-materials-in-unreal-engine>; accessed 2026-12-01. [primary] (file C)
- [S90] Chan (Activision), "Real-World Measurements for Call of Duty: Advanced Warfare", SIGGRAPH 2015 course notes. <https://www.activision.com/cdn/research/Real_World_Measurements_for_Call_of_Duty_Advanced_Warfare.pdf>; accessed 2026-12-01. [primary] (file C)
- [S91] Sébastien Lagarde, "Feeding a physically based shading model", 2011. <https://seblagarde.wordpress.com/2011/08/17/feeding-a-physical-based-lighting-mode/>; accessed 2026-12-01. [primary] (file A, C)
- [S92] Lagarde, "DONTNOD physically based rendering chart for Unreal Engine 4", 2014, and its chart image. <https://seblagarde.wordpress.com/2014/04/14/dontnod-physically-based-rendering-chart-for-unreal-engine-4/>; accessed 2026-12-01. [primary] (file C)
- [S93] McDermott (Allegorithmic, now Adobe), "The PBR Guide, Part 2". <https://www.adobe.com/learn/substance-3d-designer/web/the-pbr-guide-part-2>; accessed 2026-12-01. [practitioner in A (a tool maker's technical guide, not marketing); primary for definitions in C] (file A, C)
- [S94] Unity HDRP source, PBRValidator.hlsl. <https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.high-definition/Runtime/Debug/PBRValidator.hlsl>; accessed 2026-12-01. [primary (source code)] (file C)
- [S95] Unity URP source, DebugDisplaySettingsMaterial.cs. <https://github.com/Unity-Technologies/Graphics/blob/master/Packages/com.unity.render-pipelines.universal/Runtime/Debug/DebugDisplaySettingsMaterial.cs>; accessed 2026-12-01. [primary (source code)] (file C)
- [S96] Physically Based database and its API. <https://physicallybased.info>; <https://api.physicallybased.info/materials>; accessed 2026-12-01. [secondary (a community collection of values from other sources; cite the original source for each value)] (file C)
- [S97] Freire-Lista et al., "Alpedrete granite (Spain)", Episodes, 2015, Table 3. The text read does not say whether the colour readings include specular. <https://doi.org/10.18814/epiiugs/2015/v38i2/006>; <https://digital.csic.es/bitstream/10261/118159/1/E_2015_38_1_106_Freire_Alpedrete.pdf>; accessed 2026-12-01; both refused automated clients on 2026-12-01 (empty reply, connection reset); the review read a search-engine copy. [primary] (file C)
- [S98] Stone provenance study, Trinitarias Descalzas convent, Madrid (granite plinth against quarry stone). <https://dialnet.unirioja.es/descarga/articulo/6053533.pdf>; accessed 2026-12-01; down on 2026-12-01 (connection timeout); archived copy at <https://web.archive.org/web/20231114000359/https://dialnet.unirioja.es/descarga/articulo/6053533.pdf>. [primary] (file C)
- [S99] Sousa and Goncalves, "Color assessment of granitic rocks", Color Research and Application, 2011 (abstract only). <https://doi.org/10.1002/col.20681>; accessed 2026-12-01. [primary (abstract)] (file C)
- [S100] Kubovsky et al., "Surface Changes of Selected Hardwoods Due to Weather Conditions", Forests, 2018, Tables 4 to 6. Readings include specular (SCI); the samples weathered outdoors in Prague, facing south at 45°. <https://doi.org/10.3390/f9090557>; accessed 2026-12-01. [primary] (file C)
- [S101] Panek et al., "Colour Stabilization of Oak, Spruce, Larch and Douglas Fir Heartwood", Materials, 2018. <https://pmc.ncbi.nlm.nih.gov/articles/PMC6163790/>; accessed 2026-12-01. [primary] (file C)
- [S102] Chan (Sledgehammer, Activision), "Material Advances in Call of Duty: WWII", SIGGRAPH 2018 course notes. <https://advances.realtimerendering.com/s2018/MaterialAdvancesInWWII-course_notes.pdf>; accessed 2026-12-01. [primary] (file C)
- [S103] Brinck, Maximov and Jiang (Naughty Dog), "The Technical Art of Uncharted 4", SIGGRAPH 2016. <https://advances.realtimerendering.com/other/2016/naughty_dog/NaughtyDog_TechArt_Final.pdf>; accessed 2026-12-01. [primary] (file C)
- [S104] Lagarde, "Water drop 3b: Physically based wet surfaces", 2013. <https://seblagarde.wordpress.com/2013/04/14/water-drop-3b-physically-based-wet-surfaces/>; accessed 2026-12-01. [primary] (file C)
- [S105] Unity HDRP 17.7 manual, "Mask and detail maps". <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Mask-Map-and-Detail-Map.html>; accessed 2026-12-01. [primary] (file C)
- [S106] Unity HDRP manual, "Layered Lit Shader". <https://docs.unity3d.com/Packages/hdrp/manual/Layered-Lit-Shader.html>; accessed 2026-12-01. [primary] (file C)
- [S107] Adobe, Substance 3D Designer documentation, "PBR Utilities" nodes. <https://helpx.adobe.com/substance-3d-designer/substance-compositing-graphs/nodes-reference-for-substance-compositing-graphs/node-library/material-filters/pbr-utilities.html>; accessed 2026-12-01. [primary (documentation)] (file C)
- [S108] Lagarde and de Rousiers, "Moving Frostbite to Physically Based Rendering", SIGGRAPH 2014 course notes v3.2. <https://seblagarde.wordpress.com/wp-content/uploads/2015/07/course_notes_moving_frostbite_to_pbr_v32.pdf>; accessed 2026-12-01. [primary] (file A, C, D)
- [S109] Blender Manual, "Render Baking" and "Passes". <https://docs.blender.org/manual/en/latest/render/cycles/baking.html>; <https://docs.blender.org/manual/en/latest/render/layers/passes.html>; accessed 2026-12-01. [primary] (file C)
- [S110] Khronos, "Khronos PBR Neutral Tone Mapper Released", 2024; "Neutral Tone Mapping for PBR Color Accuracy", SIGGRAPH 2024 talk. <https://www.khronos.org/news/press/khronos-pbr-neutral-tone-mapper-released-for-true-to-life-color-rendering-of-3d-products>; <https://dl.acm.org/doi/fullHtml/10.1145/3641233.3664313>; accessed 2026-12-01. [primary] (file C)
- [S111] Imatest documentation, "Using Colorcheck". <https://docs.imatest.com/docs/colorcheck>; accessed 2026-12-01. A tool seller documenting its own product; the camera colour-error figures are its example. [vendor] (file C)
- [S112] Xbox Wire, "Starfield, Clutter, and the Story Behind Bethesda's Love of Junk" (Valenti, Wisnewski), 13 December 2023. <https://news.xbox.com/en-us/2023/12/13/starfield-clutter-and-the-story-behind-bethesdas-love-of-junk/>; accessed 2026-12-01. [primary] (file E)
- [S113] Rappler, interview with Erick Pangilinan, Naughty Dog art director. <https://www.rappler.com/technology/gaming/interview-naughty-dog-art-director-erick-pangilinan-tlou2/>; accessed 2026-12-01. [primary] (file E)
- [S114] Rodriguez, "Environment Storytelling in XCOM 2", 80.lv. <https://80.lv/articles/environment-storytelling-in-xcom-2>; accessed 2026-12-01. [primary] (file E)
- [S115] Smith and Worch, "What Happened Here? Environmental Storytelling", GDC 2010, speaker notes. <http://www.worch.com/files/gdc/What_Happened_Here_Web.txt>; accessed 2026-12-01. [primary] (file E)
- [S116] Ellis, "The Last of Us: Using Game Elements to Subvert Expectations", 80.lv. <https://80.lv/articles/the-last-of-us-using-game-elements-to-subvert-expectations>; accessed 2026-12-01. [primary] (file E)
- [S117] Bethesda, Starfield Creation Kit, "Clutter and Loot" (PackIns, Object Palettes). <https://starfield.creationkit.bethesda.net/Clutter_and_Loot>; accessed 2026-12-01. [primary] (file E)
- [S118] Hof, "Challenge update 3: Filling an empty space", ArtStation blog. <https://maartenhof.artstation.com/blog/6B4G/challenge-update-3-filling-an-empty-space-how-do-i-approach-this>; accessed 2026-12-01. [practitioner] (file E)
- [S119] The Level Design Book, "Environment Art". <https://book.leveldesignbook.com/process/env-art>; accessed 2026-12-01. [practitioner] (file A, E)
- [S120] Maribo, "Sci-Fi Environment Production", 80.lv. <https://80.lv/articles/sci-fi-environment-production-by-fredrik-maribo>; accessed 2026-12-01. [practitioner] (file E)
- [S121] 80.lv, "Gothic Temple Environment Breakdown". <https://80.lv/articles/gothic-temple-environment-breakdown>; accessed 2026-12-01. [practitioner] (file E)
- [S122] Nguyen, "Creating a Post-Apocalyptic Railway Station in Unreal Engine 5", 80.lv. <https://80.lv/articles/creating-a-post-apocalyptic-railway-station-in-unreal-engine-5>; accessed 2026-12-01. [practitioner] (file E)
- [S123] Wagner, "A Step-by-Step Guide on Recreating Venice City View in UE5", 80.lv. <https://80.lv/articles/a-step-by-step-guide-on-recreating-venice-city-view-in-ue5>; accessed 2026-12-01. [practitioner] (file E)
- [S124] Homes and Gardens, "60-30-10 rule". <https://homesandgardens.com/advice/60-30-10-rule>; accessed 2026-12-01. [vendor/weak (decor magazine, no origin given)] (file E)
- [S125] TweakTown, quoting Todd Howard (Bethesda) on the Lex Fridman podcast; the original video was not watched. <https://www.tweaktown.com/news/89740/bethesda-has-dedicated-clutter-team-that-adds-substance-and-style-to-worlds/index.html>; <https://www.youtube.com/watch?v=H9AAnV59ddE>; accessed 2026-12-01. [primary via secondary] (file E)
- [S126] 80.lv, "How Naughty Dog Created the Immersive World of The Last of Us Part II", 8 December 2020 (Mark Shoaf, lead level lighting artist, and other Naughty Dog artists); painted ambient shadows are described for exteriors. <https://80.lv/articles/how-naughty-dog-created-the-immersive-world-of-the-last-of-us-part-ii>; accessed 2026-12-01. [primary] (file D, E)
- [S127] Cook and Becker, "Art Directing The Last of Us Part II" (John Sweeney). <https://www.cookandbecker.com/en/article/250/art-directing-the-last-of-us-part-ii.html>; accessed 2026-12-01. [primary] (file E)
- [S128] Girardot, "Technical Challenges of Game Environment Production" (Shardbound), 80.lv. <https://80.lv/articles/technical-challenges-of-game-environment-production>; accessed 2026-12-01. [primary] (file E)
- [S129] Rosin (Arkane), "Environment Storytelling in Dishonored 2", 80.lv. <https://80.lv/articles/environment-storytelling-in-dishonored-2>; accessed 2026-12-01. [primary] (file E)
- [S130] Rife, "Key Factors in Environment Design of Lawbreakers", 80.lv. <https://80.lv/articles/key-factors-in-environment-design-of-lawbreakers>; accessed 2026-12-01. [primary] (file E)
- [S131] Game Developer, "The Witness artist reminds us to keep it simple, stupid". <https://www.gamedeveloper.com/design/-i-the-witness-i-artist-reminds-us-to-keep-it-simple-stupid>; accessed 2026-12-01. [secondary (news write-up of an artist's talk)] (file E)
- [S132] Bethesda, "Bethesda Tutorial Clutter", Creation Kit wiki (mirror). <https://ck.uesp.net/wiki/Bethesda_Tutorial_Clutter>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20240210115200/https://ck.uesp.net/wiki/Bethesda_Tutorial_Clutter>. [primary] (file E)
- [S133] Bethesda, Starfield Creation Kit, "Run Havok Sim". <https://starfield.creationkit.bethesda.net/Run_Havok_Sim>; accessed 2026-12-01. [primary] (file E)
- [S134] Blender Studio, "Sprite Fright: Set Dressing Tips". <https://studio.blender.org/blog/sprite-fright-set-dressing-tips/>; accessed 2026-12-01. [practitioner] (file E)
- [S135] Guerrilla Games, "GPU-Based Procedural Placement in Horizon Zero Dawn" (van Muijden, GDC 2017), page and slides. The slides give "500+ asset types" and "100.000+ objects in scene"; they show no footprint sizes. <https://www.guerrilla-games.com/read/gpu-based-procedural-placement-in-horizon-zero-dawn>; <https://www.guerrilla-games.com/media/News/Files/GDC2017_VanMuijden_GPUBasedProceduralPlacementInHorizonZeroDawn.pdf>; accessed 2026-12-01. [primary] (file E)
- [S136] CSDN blog, Chinese translation of the Horizon Zero Dawn procedural placement talk. <https://blog.csdn.net/u013412391/article/details/117395926>; down on 2026-12-01 (HTTP 521, the origin server is down); no archived copy found. It is the only source for the footprint sizes (large trees 6 m, bushes 1 m), which are therefore unverified. [practitioner (translation); unverified while offline] (file E)
- [S137] BeamNG documentation, "Level Validator". <https://docs.beamng.com/world_editor/windows/level_validator/>; accessed 2026-12-01. [primary (a vendor's tool documentation)] (file E)
- [S138] The Level Design Book, "Lighting". <https://book.leveldesignbook.com/process/lighting>; accessed 2026-12-01. [practitioner] (file E)
- [S139] The Level Design Book, "D6 lighting". <https://book.leveldesignbook.com/process/lighting/d6-lighting>; accessed 2026-12-01. [practitioner] (file E)
- [S140] Matthew Trevelyan Johns (Naughty Dog), "The Last of Us: Part II... The Super Stalker", ArtStation. <https://trevelyan.artstation.com/projects/68zx2N>; accessed 2026-12-01. [primary] (file E)
- [S141] Lafont, "Lighting Techniques For Different Times Of Day In Your Project", 80.lv. <https://80.lv/articles/breakdown-ue5-abandoned-observatory-cinematic-relighting-studies>; accessed 2026-12-01. [practitioner] (file E)
- [S142] Rule of odds in photography: Photography Icon; Fstoppers. <https://photographyicon.com/rule-of-odds/>; <https://fstoppers.com/landscapes/using-rule-odds-landscape-compositions-654779>; accessed 2026-12-01. [vendor/weak (blog); practitioner (photography)] (file E)
- [S143] Third-party and AI-agent placement checkers, for comparison only (Summer Engine, GodotIQ, blender-qc-audit, Crucible Grounds). <https://docs.summerengine.com/skills/verifying-scenes>; <https://godotiq.com/tools/spatial/>; <https://github.com/ELTIGA/blender-qc-audit>; <https://docs.cruciblegrounds.com/creator/validate-your-map/>; accessed 2026-12-01. [vendor/weak (unverified tools)] (file E)
- [S144] Goodson, "Asking The Legends: Lighting Art", interviews with Brian LeLeux (Rockstar), Tim Simpson, Andrew Prince (Infinity Ward), Guillaume Deschamps-Michel (Ready at Dawn) and Boon Cotter (Naughty Dog). <https://www.exp-points.com/asking-the-legends-of-lighting-art>; accessed 2026-12-01. [primary] (file D)
- [S145] Epic Games, "CPU Lightmass Global Illumination" (UE 4.27), and UDK "Lightmass". The quotes in section 1 are from the UE 4.27 page; the UDK page says "Avoid skylights!" instead. <https://docs.unrealengine.com/4.27/en-US/RenderingAndGraphics/Lightmass/>; <https://docs.unrealengine.com/udk/Three/Lightmass.html>; accessed 2026-12-01. The UE 4.27 page blocks automated clients; archived copy at <https://web.archive.org/web/20221209194657/https://docs.unrealengine.com/4.27/en-US/RenderingAndGraphics/Lightmass/>. [primary] (file D)
- [S146] 80.lv, "Horizon Zero Dawn: Interview With the Team" (Guerrilla), 2018. <https://80.lv/articles/horizon-zero-dawn-interview-with-the-team>; accessed 2026-12-01. [primary] (file D)
- [S147] World Pool-Billiard Association, "Recommended Equipment Specifications", item 15 "Lights". <https://wpapool.com/wp-content/uploads/2024/01/RECOMMENDED-EQUIPMENT-SPECIFICATIONS.pdf>; accessed 2026-12-01. [primary] (file D)
- [S148] R. Smith, "Lighting for Digital Film", chapter 6. <https://milnepublishing.geneseo.edu/lighting-for-digital-film/chapter/chapter-6-controlling-light-and-lighting-accessories/>; accessed 2026-12-01. [practitioner] (file D)
- [S149] HSM University, VIS-110 Lesson 5, "Direction and contrast". <https://www.hsmuniversity.org/us/course/vis-110-light-and-color/lesson-5-direction-and-contrast>; accessed 2026-12-01. [practitioner] (file D)
- [S150] Wandering DP, "Lighting Ratios in Cinematography". <https://wanderingdp.com/cinematography/cinematography-school-lighting-ratios-101/>; accessed 2026-12-01. [practitioner] (file D)
- [S151] Unity HDRP manual, "Understand physical light units" (versions 17.6 and 17.7). <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Physical-Light-Units.html>; <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Physical-Light-Units.html>; accessed 2026-12-01. [primary] (file A, D)
- [S152] US Department of Energy, FEMP, "Purchasing Energy-Efficient Light Bulbs", Table 2. <https://www.energy.gov/cmei/femp/purchasing-energy-efficient-light-bulbs>; accessed 2026-12-01. [primary] (file D)
- [S153] Wikipedia, "Color temperature" and "Architectural lighting design". <https://en.wikipedia.org/wiki/Color_temperature>; <https://en.wikipedia.org/wiki/Architectural_lighting_design>; accessed 2026-12-01. [practitioner] (file D)
- [S154] Wikipedia, "Exposure value" (Table 2, from ANSI PH2.7). <https://en.wikipedia.org/wiki/Exposure_value>; accessed 2026-12-01. [practitioner] (file D)
- [S155] Unity expert guide, "Create High-Quality Light Fixtures in Unity". <https://docs.unity3d.com/2019.2/Documentation/uploads/ExpertGuides/Create_High-Quality_Light_Fixtures_in_Unity.pdf>; accessed 2026-12-01. [primary] (file A)
- [S156] Epic Games, "Auto Exposure in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/auto-exposure-in-unreal-engine>; accessed 2026-12-01. [primary] (file A, D)
- [S157] Unity HDRP manual, "Exposure". <https://docs.unity3d.com/Packages/hdrp/manual/Override-Exposure.html>; accessed 2026-12-01. [primary] (file D)
- [S158] O'Donnell (EA Frostbite), "Precomputed Global Illumination in Frostbite", GDC 2018. <https://media.contentapi.ea.com/content/dam/eacom/frostbite/files/gdc2018-precomputedgiobalilluminationinfrostbite.pdf>; accessed 2026-12-01. [primary] (file D, F)
- [S159] Apers, Edblom, de Rousiers and Hillaire, "Interactive Light Map and Irradiance Volume Preview in Frostbite", Ray Tracing Gems, chapter 23, 2019. <https://media.contentapi.ea.com/content/dam/eacom/frostbite/files/2019-ray-tracing-gems-chapter-23-apers-edblom-derousiers-hillaire.pdf>; accessed 2026-12-01. [primary] (file D)
- [S160] Iwanicki (Naughty Dog), "Lighting Technology of The Last of Us", SIGGRAPH 2013 (DOI 10.1145/2504459.2504484), notes copy and a Japanese summary. <https://www.academia.edu/36437526/Lighting_Technology_of_The_Last_Of_Us>; <https://hanecci.hatenadiary.org/entry/20130824/p1>; accessed 2026-12-01. The notes copy blocks automated clients and was not read by the review; archived copy at <https://web.archive.org/web/20241121084506/https://www.academia.edu/36437526/Lighting_Technology_of_The_Last_Of_Us>. [primary (the summary is practitioner)] (file D)
- [S161] Iwanicki and Sloan, "Precomputed Lighting in Call Of Duty: Infinite Warfare", SIGGRAPH 2017 Advances. <https://www.advances.realtimerendering.com/s2017/Precomputed%20Lighting%20in%20CoD%20IW_20_PPS.pdf>; accessed 2026-12-01. [primary] (file D)
- [S162] Pettineo, "SG Series Part 5" (The Order: 1886 implementation). <https://therealmjp.github.io/posts/sg-series-part-5-approximating-radiance-and-irradiance-with-sgs/>; accessed 2026-12-01. [primary/practitioner (the author was the engineer)] (file D)
- [S163] Unity Manual 2018.4, "Directional Mode": "Directional mode uses twice as much texture memory as Non-directional mode"; the 2017.4 manual has the same sentence. The 7000.0 page first cited (now redirected) says only "The additional texture increases video memory requirements." <https://docs.unity3d.com/2018.4/Documentation/Manual/LightmappingDirectional.html>; <https://docs.unity3d.com/7000.0/Documentation/Manual/LightmappingDirectional.html>; accessed 2026-12-01. [primary] (file D, F)
- [S164] Unity Manual 6000.7, "Set up your scene and lights for baking". <https://docs.unity.com/en-us/engine/6000.7/manual/lighting-overview/direct-and-indirect-lighting/lightmapping/baking-before-runtime/lightmapping>; accessed 2026-12-01. [primary] (file D)
- [S165] Unity blog, Jalnionis, "5 common lightmapping problems and tips to help you fix them", 2022. <https://unity.com/blog/engine-platform/5-common-lightmapping-problems-and-tips-to-help-you-fix-them>; accessed 2026-12-01. [primary] (file D)
- [S166] fxguide, "Time for destruction: the tech of Quantum Break" (Remedy), 2016, and the talk page. <https://www.fxguide.com/fxfeatured/time-for-destruction-the-tech-of-quantum-break/>; <http://wili.cc/research/quantum_break/>; accessed 2026-12-01. [primary] (file D)
- [S167] Unity Manual (URP), "Troubleshooting light leaks in Adaptive Probe Volumes". <https://docs.unity3d.com/6000.1/Documentation/Manual/urp/probevolumes-troubleshoot-light-leaks.html>; accessed 2026-12-01. [primary] (file D)
- [S168] Epic Games, "Contact Shadows in Unreal Engine" (UE 5.7). <https://dev.epicgames.com/documentation/en-us/unreal-engine/contact-shadows-in-unreal-engine>; accessed 2026-12-01. [primary] (file D)
- [S169] Jimenez, Wu, Pesce and Jarabo (Activision), "Practical Realtime Strategies for Accurate Indirect Occlusion", TR-16-01 and SIGGRAPH 2016 slides. <https://www.activision.com/cdn/research/PracticalRealtimeStrategiesTRfinal.pdf>; <https://blog.selfshadow.com/publications/s2016-shading-course/activision/s2016_pbs_activision_occlusion.pdf>; accessed 2026-12-01. [primary] (file D)
- [S170] El Garawany (Naughty Dog), "Deferred Lighting in Uncharted 4", SIGGRAPH 2016 Advances (slide mirror). <https://en.ppt-online.org/1756420>; accessed 2026-12-01. [primary] (file D)
- [S171] Epic Games, "Distance Field Ambient Occlusion in Unreal Engine" (UE 5.7). <https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine>; accessed 2026-12-01. [primary] (file D)
- [S172] Epic Games, "Using Distance Field Ambient Occlusion" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/MeshDistanceFields/HowTo/DFHT_2/>; accessed 2026-12-01; blocks automated clients; archived copy at <https://web.archive.org/web/20230325205651/https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/MeshDistanceFields/HowTo/DFHT_2/>. [primary] (file D)
- [S173] Lagarde and Zanuttini, "Local Image-based Lighting With Parallax-corrected Cubemap", SIGGRAPH 2012, and blog post. <https://dl.acm.org/doi/pdf/10.1145/2343045.2343094>; <https://seblagarde.wordpress.com/2012/09/29/image-based-lighting-approaches-and-parallax-corrected-cubemap/>; accessed 2026-12-01. [primary] (file D)
- [S174] Epic Games, "Reflection Environment" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/ReflectionEnvironment/>; accessed 2026-12-01. [primary] (file D)
- [S175] Epic Games, "Planar Reflections in Unreal Engine". <https://dev.epicgames.com/documentation/en-us/unreal-engine/planar-reflections-in-unreal-engine>; accessed 2026-12-01. [primary] (file D)
- [S176] Ashdown, "The influence of color interreflections on lighting simulations", LEUKOS 2011 (Sumpner's principle). <https://www.thefreelibrary.com/The+influence+of+color+interreflections+on+lighting+simulations.-a0305663830>; accessed 2026-12-01. [primary] (file D)
- [S177] Dublin City Council, Appendix 16 "Sunlight and Daylight" (quotes BS 8206-2 and BR 209); Jacobs, "Daylighting", 2012. <https://consult.dublincity.ie/en/system/files/materials/5522/Appendix%2016%20-%20Sunlight%20and%20Daylight.pdf>; <https://www.jaloxa.eu/resources/presentations/msc2012/docs/DEEAL2_Jacobs-Daylighting-20121212.pdf>; accessed 2026-12-01. The room-depth rule is L/W + L/H ≤ 2/(1 − Rb), for rooms lit from one wall, with H the window-head height (Jacobs gives room height instead). The Dublin document's worked example (4 m wide, window head 2.4 m, Rb 0.5) says "approximately 5 m", but the formula gives 6.0 m; 5.0 m needs Rb 0.4. BS 8206-2 is superseded by BS EN 17037; the review did not open either standard. [practitioner (secondary documents quoting the standard)] (file D)
- [S178] Epic Games, "Sky Light" (UE 4.27). <https://docs.unrealengine.com/4.27/en-US/BuildingWorlds/LightingAndShadows/LightTypes/SkyLight/>; accessed 2026-12-01. [primary] (file D)
- [S179] Epic Games, "Volumetric Lightmaps in Unreal Engine", and a forum thread on the 200 cm default. <https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-lightmaps-in-unreal-engine>; <https://forums.unrealengine.com/t/volumetric-lightmap-detail-cell-size-default-value-is-way-too-big/215988>; accessed 2026-12-01. [primary; the forum is practitioner] (file D)
- [S180] Unity HDRP 17.7 manual, "Control shadow resolution and quality". <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Shadows-in-HDRP.html>; accessed 2026-12-01. [primary] (file D)
- [S181] Ruppel (Naughty Dog), "Art Direction for Uncharted 2", GDC 2010 slides. <https://www.slideshare.net/slideshow/gdc-final-sliced/7097454>; accessed 2026-12-01. [primary] (file A)
- [S182] David Shaver (Naughty Dog), "Invisible Intuition", GDC 2018 slides and director's cut. <https://davidshaver.net/DShaver_Invisible_Intuition_GDC2018.pdf>; <https://www.davidshaver.net/DShaver_Invisible_Intuition_DirectorsCut.pdf>; accessed 2026-12-01. [primary] (file A)
- [S183] Mitchell, Francke and Eng (Valve), "Illustrative Rendering in Team Fortress 2", SIGGRAPH 2007, paper and talk. <https://dl.acm.org/doi/10.1145/1281500.1281666>; <https://www.youtube.com/watch?v=4xwQIyr60ew>; accessed 2026-12-01. [primary] (file A)
- [S184] ArtStation, Indivisible world-building breakdown by the lead world builder. <https://beezul.artstation.com/projects/48lyxn>; accessed 2026-12-01. [practitioner] (file A)
- [S185] Alex Fry (Frostbite), "High Dynamic Range Color Grading and Display in Frostbite", GDC 2017, slides and notes. <https://media.gdcvault.com/gdc2017/Presentations/Fry_Alex_HighDynamicRange.pdf>; <https://www.slideshare.net/slideshow/high-dynamic-range-color-grading-and-display-in-frostbite/72997674>; accessed 2026-12-01. [primary] (file A)
- [S186] Jasmin Patry (Sucker Punch), "Real-Time Samurai Cinema", SIGGRAPH 2021 Advances. <https://advances.realtimerendering.com/s2021/jpatry_advances2021/index.html>; accessed 2026-12-01. [primary] (file A)
- [S187] John Hable (Naughty Dog), "Uncharted 2: HDR Lighting", GDC 2010 slides. <https://www.slideshare.net/slideshow/lighting-shading-by-john-hable/12026883>; accessed 2026-12-01. [primary] (file A)
- [S188] Epic Games, "Color Grading and the Filmic Tonemapper in Unreal Engine". <https://dev.epicgames.com/documentation/unreal-engine/color-grading-and-the-filmic-tonemapper-in-unreal-engine?lang=en-US>; accessed 2026-12-01. [primary] (file A)
- [S189] model-viewer documentation, "Lighting & Environment: comparing tone mapping". <https://modelviewer.dev/examples/lightingandenv/>; accessed 2026-12-01. [primary (documentation)] (file C)
- [S190] Foundry, interview with Knapik (CD Projekt Red) on Cyberpunk 2077, Night City and Nuke; hosted by a vendor, the content is the studio's own account. <https://www.foundry.com/insights/film-tv/cyberpunk-2077-night-city-nuke>; accessed 2026-12-01. [primary (vendor-hosted)] (file A)
- [S191] DICE, "The Unique Lighting of Mirror's Edge", GDC 2009 slides. <https://www.slideshare.net/slideshow/henrikgdc09-compat/3128065>; accessed 2026-12-01. [primary] (file A)
- [S192] Lagarde, Lachambre and Jover (Unity), "An Artist-Friendly Workflow for Panoramic HDRI", SIGGRAPH 2016 course notes. <https://blog.selfshadow.com/publications/s2016-shading-course/unity/s2016_pbs_unity_hdri_notes.pdf>; accessed 2026-12-01. [primary] (file A)
- [S193] Unity Graphics repository, HDRP post-processing components (Vignette.cs, FilmGrain.cs, ChromaticAberration.cs). <https://github.com/Unity-Technologies/Graphics>; accessed 2026-12-01. [primary (source code)] (file A)
- [S194] Epic Games, Unreal Engine Python API, class PostProcessSettings (UE 5.3). <https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/PostProcessSettings?application_version=5.3>; accessed 2026-12-01. [primary] (file A)
- [S195] Unreal Engine forum, "Getting rid of banding in Movie Render Queue" (default vignette 0.4). <https://forums.unrealengine.com/t/getting-rid-of-banding-in-movie-render-queue/490356>; accessed 2026-12-01. [practitioner] (file A)
- [S196] pmndrs postprocessing source, VignetteEffect.js. <https://github.com/pmndrs/postprocessing/blob/main/src/effects/VignetteEffect.js>; accessed 2026-12-01. [primary (source code)] (file A)
- [S197] Unity HDRP 17.7 manual, "Bloom". <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.7/manual/Post-Processing-Bloom.html>; accessed 2026-12-01. [primary] (file A)
- [S198] Spencer, Shirley, Zimmerman and Greenberg, "Physically-Based Glare Effects for Digital Images", SIGGRAPH 1995. <https://papers.cumincad.org/data/works/att/0b96.content.pdf>; accessed 2026-12-01. [primary] (file A)
- [S199] ACES documentation, ACES 2 output transforms, technical details, "Tone mapping". <https://docs.acescentral.com/system-components/output-transforms/technical-details/tone-mapping/>; accessed 2026-12-01. [primary] (file A)
- [S200] three.js source, tonemapping_pars_fragment.glsl.js. <https://github.com/mrdoob/three.js/blob/dev/src/renderers/shaders/ShaderChunk/tonemapping_pars_fragment.glsl.js>; accessed 2026-12-01. [primary (source code)] (file A)
- [S201] ARRI, "Dynamic Range" white paper, 2022. <https://www.arri.com/resource/blob/295460/e10ff8a5b3abf26c33f8754379b57442/2022-09-28-arri-dynamic-range-whitepaper-data.pdf>; accessed 2026-12-01. [primary] (file A)
- [S202] Epic Games blog, "Imperfection for Perfection". <https://www.unrealengine.com/en-US/blog/imperfection-for-perfection>; accessed 2026-12-01. [primary] (file A)
- [S203] Unity HDRP 17.6 API, ColorCheckerTool.ColorCheckerModes. <https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/api/Global%20Namespace.ColorCheckerTool.ColorCheckerModes.html>; accessed 2026-12-01. [primary] (file A)
- [S204] Fleming, Dror and Adelson, "Real-world illumination and the perception of surface reflectance properties", Journal of Vision, 2003. <https://jov.arvojournals.org/article.aspx?articleid=2121559>; accessed 2026-12-01. [primary] (file C)
- [S205] Meyer et al., "An Experimental Evaluation of Computer Graphics Imagery", ACM Transactions on Graphics, 1986. <https://www-users.cse.umn.edu/~gmeyer/papers/meyer-rushmeier-tog-1986.pdf>; accessed 2026-12-01. [primary] (file A)
- [S206] Holmes, Banks and Farid, "Assessing and Improving the Identification of Computer-Generated Portraits", ACM Transactions on Applied Perception, 2016. <https://doi.org/10.1145/2871714>; accessed 2026-12-01. [primary] (file A)
- [S207] Lehmuskallio et al., "Photorealistic computer-generated images are difficult to distinguish from digital photographs", 2019 (abstract). <https://journals.sagepub.com/doi/10.1177/1470357218759809>; accessed 2026-12-01. [primary (abstract)] (file A)
- [S208] ITU-R Recommendation BT.500-15 (2023), sections 2.5 and 2.5.1; a television picture-quality method. <https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.500-15-202305-I!!PDF-E.pdf>; accessed 2026-12-01. [primary] (file A)
- [S209] Unity Manual, "Lightmap data format". <https://docs.unity3d.com/Manual/Lightmaps-TechnicalInformation.html>; accessed 2026-12-01. [primary] (file F)
- [S210] Unreal Engine LightmapCommon.usf (Epic source, public mirror). <https://github.com/raysjoshua/UnrealEngine/blob/master/Engine/Shaders/LightmapCommon.usf>; accessed 2026-12-01. [primary (source code)] (file F)
- [S211] Unreal forum, "Lightmap RGBA Channels breakdown"; Rima, "Base USF shaders code flow"; qiutang98, "UE4.26 Lightmap from baking to rendering". <https://forums.unrealengine.com/t/lightmap-rgba-channels-breakdown/355923>; <https://ikrima.dev/ue4guide/graphics-development/render-architecture/base-usf-shaders-code-flow/>; <https://qiutang98.github.io/post/unreal/ue4.26-lightmap%E4%BB%8E%E7%83%98%E7%84%99%E5%88%B0%E6%B8%B2%E6%9F%93/>; accessed 2026-12-01. [practitioner] (file F)
- [S212] Bakery GPU Lightmapper manual, "Directional mode". <https://geom.io/bakery/wiki/index.php?title=Manual>; accessed 2026-12-01. [primary (tool manual)] (file F)
- [S213] Godot documentation, LightmapGI and "Using Lightmap global illumination". <https://docs.godotengine.org/en/stable/classes/class_lightmapgi.html>; <https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_lightmap_gi.html>; accessed 2026-12-01. [primary] (file F)
- [S214] PlayCanvas, "Runtime Lightmaps", and API pages for Scene and Lightmapper. <https://developer.playcanvas.com/user-manual/graphics/lighting/runtime-lightmaps/>; <https://api.playcanvas.com/engine/classes/Scene.html>; <https://api.playcanvas.com/engine/classes/Lightmapper.html>; accessed 2026-12-01. [primary] (file F)
- [S215] Khronos, glTF 2.0 specification (URIs, data URLs, GLB) and the glTF extension registry. <https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html>; <https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc>; <https://raw.githubusercontent.com/KhronosGroup/glTF/main/extensions/README.md>; accessed 2026-12-01. [primary] (file F)
- [S216] W3C, WebGPU specification (texture formats, format features, default limits). <https://www.w3.org/TR/webgpu/>; accessed 2026-12-01. [primary] (file F)
- [S217] Basis Universal README and wiki ("UASTC HDR 4x4 Texture Specification", "UASTC HDR 6x6 Support Notes"). <https://github.com/BinomialLLC/basis_universal>; <https://github.com/BinomialLLC/basis_universal/wiki/UASTC-HDR-4x4-Texture-Specification>; <https://github.com/BinomialLLC/basis_universal/wiki/UASTC-HDR-6x6-Support-Notes>; accessed 2026-12-01. [primary] (file F)
- [S218] three.js pull request #29730 ("KTX2Loader: Support transcoding UASTC HDR to BC6H and RGBA16"), and docs for KTX2Loader and UltraHDRLoader. <https://github.com/mrdoob/three.js/pull/29730>; <https://threejs.org/docs/pages/KTX2Loader.html>; <https://threejs.org/docs/pages/UltraHDRLoader.html>; accessed 2026-12-01. [primary] (file F)
- [S219] McCurdy, "Choosing texture formats for WebGL and WebGPU applications", 2024. <https://www.donmccurdy.com/2024/02/11/web-texture-formats/>; accessed 2026-12-01. [practitioner] (file F)
- [S220] Limper, Chadwick and Vitsas, "Best Practices for Compressing glTF Textures", Khronos 3D on the Web 2026. <https://www.khronos.org/assets/uploads/developers/presentations/3D_on_the_Web_2026_-_Best_Practices_for_Compressing_glTF_Textures.pdf>; accessed 2026-12-01. Slide 10's 21.33 MB includes mips and its 4.00 MB for KTX2 does not; with mips on both sides the figures are 21.33 and 5.33 MiB. [practitioner (at a Khronos event)] (file F)
- [S221] KhronosGroup/glTF issue #1915, "Consider removing Base 64 / Data URIs". <https://github.com/KhronosGroup/glTF/issues/1915>; accessed 2026-12-01. [practitioner] (file F)
- [S222] MDN, "Transferable objects". <https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects>; accessed 2026-12-01. [primary] (file F)
- [S223] Kapoulkine, glTF pull requests #1830 and #1702 (EXT_meshopt_compression, decode timings). <https://github.com/KhronosGroup/glTF/pull/1830>; <https://github.com/KhronosGroup/glTF/pull/1702>; accessed 2026-12-01. [practitioner] (file F)
- [S224] Khronos, KTX 2.0 specification, section 3.13 "Mip Level Array". <https://registry.khronos.org/KTX/specs/2.0/ktxspec.v2.html>; accessed 2026-12-01. [primary] (file F)
- [S225] Babylon.js documentation, "Progressively Load .glTF Files". <https://doc.babylonjs.com/features/featuresDeepDive/importers/glTF/progressiveglTFLoad/>; accessed 2026-12-01. [primary] (file F)
- [S226] Needle Engine documentation, "gltf-progressive" and "Progressive Loading & Automatic LODs". <https://engine.needle.tools/docs/gltf-progressive/>; <https://engine.needle.tools/docs/how-to-guides/optimization/progressive-loading-and-lods.html>; accessed 2026-12-01. [vendor] (file F)
- [S227] Nielsen, "Response Time Limits" (1993, updated 2014). <https://www.nngroup.com/articles/response-times-3-important-limits/>; accessed 2026-12-01. [primary] (file F)
- [S228] Sherwin (NN/g), "Progress Indicators Make a Slow System Less Insufferable". <https://www.nngroup.com/articles/progress-indicators/>; accessed 2026-12-01. [primary] (file F)
- [S229] web.dev, "Measure performance with the RAIL model". <https://web.dev/articles/rail>; accessed 2026-12-01. [primary] (file F)
- [S230] Microsoft, Xbox Requirements XR-001, test 001-01, and FMA severities. <https://learn.microsoft.com/en-us/gaming/gdk/docs/store/policies/console/console-certification-requirements-and-tests?view=gdk-2610>; <https://docs.xbox.com/publishing/certification/fma/xr-001>; accessed 2026-12-01. [primary] (file F)
- [S231] Archibald, "Fetch streams are great, but not for measuring upload/download progress", 2025. <https://jakearchibald.com/2025/fetch-streams-not-for-progress/>; accessed 2026-12-01. [practitioner] (file F)
- [S232] WHATWG Fetch issue #1358 (encoded against decoded length; Resource Timing). <https://github.com/whatwg/fetch/issues/1358>; accessed 2026-12-01. [primary] (file F)
- [S233] web.dev, "Animations and performance". <https://web.dev/articles/animations-and-performance>; accessed 2026-12-01. [primary] (file F)
- [S234] PlayCanvas, "Optimization: General Guidelines" ("100-200 draw calls is a rough target for low end mobile devices"). <https://developer.playcanvas.com/user-manual/optimization/guidelines/>; accessed 2026-12-01. [primary] (file F)
- [S235] Meta, "Unity performance: draw calls and triangle counts on Meta Quest". <https://developers.meta.com/vr/documentation/unity/unity-perf/>; accessed 2026-12-01. [primary] (file F)
- [S236] Kinnunen (WebKit), webgl-dev-list, "Understanding 'GPU Process: WebGL' on Safari", 2023; a mailing-list answer, not Apple documentation. <https://groups.google.com/g/webgl-dev-list/c/gJ8qeoiiTuc>; accessed 2026-12-01. [primary] (file F)
- [S237] Practitioner reports of iOS Safari memory kills: WebKit bug 300782; Babylon.js forum, "IOS crashing issue (severe)"; Abratabia, "iOS Safari Gotchas for Web Games" (2026); Unity Discussions, "WebGL reloading and reloading iOS". <https://bugs.webkit.org/show_bug.cgi?id=300782>; <https://forum.babylonjs.com/t/ios-crashing-issue-severe/32981>; <https://www.abratabia.com/mobile-web-games/ios-safari-gotchas.php>; <https://discussions.unity.com/t/webgl-reloading-and-reloading-ios-help/752049/1>; accessed 2026-12-01. [practitioner] (file F)
- [S238] Chrome DevTools, "Performance features reference: View custom timings". <https://developer.chrome.com/docs/devtools/performance/reference>; accessed 2026-12-01. [primary] (file F)
- [S239] Chrome for Developers, "Long Animation Frames API", and the W3C draft. <https://developer.chrome.com/docs/web-platform/long-animation-frames>; <https://w3c.github.io/long-animation-frames/>; accessed 2026-12-01. [primary] (file F)
- [S240] Chrome for Developers, "What's New in WebGPU (Chrome 121)" and "WebGPU developer features". <https://developer.chrome.com/blog/new-in-webgpu-121>; <https://developer.chrome.com/docs/web-platform/webgpu/developer-features>; accessed 2026-12-01. [primary] (file F)
- [S241] Unity Manual, "Memory in Unity Web", "Web Player settings" and "Recommended Player settings to optimize your Web build". <https://docs.unity3d.com/6000.4/Documentation/Manual/webgl-memory.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/class-PlayerSettingsWebGL.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/web-optimization-player.html>; accessed 2026-12-01. [primary] (file F)
- [S242] Epic Games, "Cooking Content and Creating Chunks", "Asset Management" and "Cooking Content" (UE 5.7). <https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-and-creating-chunks-in-unreal-engine>; <https://dev.epicgames.com/documentation/en-us/unreal-engine/asset-management-in-unreal-engine>; <https://dev.epicgames.com/documentation/en-us/unreal-engine/cooking-content-in-unreal-engine>; accessed 2026-12-01. [primary] (file F)
- [S243] Unity Manual, "Reducing the file size of a build" and "Introduction to runtime asset management". <https://docs.unity3d.com/6000.2/Documentation/Manual/ReducingFilesize.html>; <https://docs.unity3d.com/6000.4/Documentation/Manual/assets-managing-introduction.html>; accessed 2026-12-01. [primary] (file F)
- [S244] glTF Transform, CLI and the prune function. <https://gltf-transform.dev/cli>; <https://gltf-transform.dev/modules/functions/functions/prune>; accessed 2026-12-01. [primary] (file F)
- [S245] Vite, "Static Asset Handling: the public directory" and the publicDir option. <https://vite.dev/guide/assets>; <https://vite.dev/config/shared-options>; accessed 2026-12-01. [primary] (file F)
- [S246] MDN, Uint8Array.fromBase64; Can I use; Firefox 133 release notes; WebKit, Safari 18.2 features. <https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/fromBase64>; <https://caniuse.com/mdn-javascript_builtins_uint8array_frombase64>; <https://developer.mozilla.org/en-US/docs/Mozilla/Firefox/Releases/133>; <https://webkit.org/blog/16301/webkit-features-in-safari-18-2/>; accessed 2026-12-01. [primary] (file F)
- [S247] web.dev, "Are long JavaScript tasks delaying your Time to Interactive?". <https://web.dev/articles/long-tasks-devtools>; accessed 2026-12-01. [primary] (file F)
- [S248] Google ARCore, "Scene Viewer: file requirements". <https://developers.google.com/ar/develop/scene-viewer>; accessed 2026-12-01. [primary] (file F)
- [S249] Khronos 3D Commerce, "Real-time Asset Creation Guidelines", 2020. <https://www.khronos.org/assets/uploads/apis/3DCommerce-Realtime-sset-Creation-Guidelines_Jul20.pdf>; accessed 2026-12-01. [primary] (file F)


## Appendix B. Methods, definitions and files

### B.1 Picture metrics

Each number has one definition, used for every picture in this report.

| Metric | Definition |
| --- | --- |
| Working image | Resized with Lanczos to 1280 px wide, own aspect; sRGB decoded to linear; Y is Rec. 709 luminance; L*, a*, b* are CIELAB (D65) |
| Display stops | Powers of two (log2) in displayed luminance: the painted or rendered pixel decoded from sRGB, after the renderer's tone curve, grade and vignette. Not scene light. In the dark end they exaggerate scene ratios: with no light map, halving the fill (0.36 to 0.18) moved the floor 1.57 display stops, where halving one linear term can move it at most 1 |
| L* percentiles, near-black, near-white | Percentiles of L*; share of pixels with L* < 10 and L* > 90 |
| Mid-band median L* | Median L* of the band from 20% to 80% of the frame height |
| Key-to-median ratio (called pool headroom in earlier drafts) | Y blurred by a Gaussian of sigma 2% of the width; 95th percentile over the median, in display stops. Report only: it ignores where the light is. In three of the four concepts its 95th percentile falls on the doorway or the lit niches; with the exterior masked, the master concept falls from 2.02 to 1.55 |
| Light spread | The same blurred Y (2% and 5%); 10th to 90th and 5th to 95th percentile ratios, in display stops |
| Shadow depth | 2% blurred Y; median over the 5th percentile, in display stops |
| Texture contrast | SD of log2(Y / Y blurred at 2%) over pixels whose blurred L* is 10 or more; the robust SD (1.4826 times the median absolute deviation) is reported |
| Light-source warm | L* > 70, C* > 15, hue 30 to 90 degrees. For concepts only: in renders it also catches lit wood, so a render's source share comes from the engine's emissive mask |
| Warm surface | L* 20 to 70, C* > 15, hue 30 to 90 degrees |
| Display stops against the cloth | Median displayed luminance of a named region box over the lit cloth's, in display stops (the sky in the doors view) |
| Lens | Vanishing points of straight edges (RANSAC); focal length from two orthogonal horizontal points; checked on renders of known lens to about 5 degrees |

Notes on the reference surface and the concepts:

- The cloth is not the same colour in every concept: L* 47 and C* 21 in
  master, L* 46 and C* 17 in reverse, L* 57 and C* 56 in aim-across, L* 68 and
  C* 76 in doors. In the renders it is graded on its own (a hue-keyed felt
  grade, ACES, a contrast curve, a vignette and sharpening). Cloth-referenced
  numbers in aim-across and doors carry up to 0.7 display stops of
  painted-cloth difference; in aim-across the concept's cloth is 0.66 display
  stops brighter than the render's.
- A painted concept is a reference for relative structure on matched framing
  only. The two concepts of the master camera (master-a and night) differ by
  0.63 display stops on the key-to-median ratio. The concept's fall of -3.0
  display stops toward the bottom edge may include a painted vignette, and the
  render adds its own (0.3). To settle that, fit the concept's ceiling and
  floor luminance against radial distance and compare the fit with the
  engine's vignette curve.

File H keeps the old project definitions beside these only to show why they
disagreed: "Lab warm" (L* > 60, b* > 10, a* > 0), "RGB warm" (R > 150,
R >= G + 15, G >= B + 5) and two edge formulas.

### B.2 The light gate

The gate was one script in the audit's working folder (not published), and it
needed no change to either repository. The same measures now ship as the
skill's measuring script and golden set.

The cloth boxes are fractions of the frame around a patch of lit cloth;
without them the script skips the cloth check. Re-check the render box
whenever the camera moves. The proposed bands [synthesis], set from the four
concepts and the renders of 1 December, are: key-to-median ratio 1.5 to 2.5
display stops (about 1.3 for a night shot); mid-band median L* within 6 of the
concept's; near-black at most 25%; cloth over the frame's median 1.6 to 2.6
display stops.

- **Untested: no frame has passed it.** Every frame inside the
  key-to-median band so far is invalid or was made before the light map
  (fill036 1.75, tune1 1.78, newroom2 2.08; the 29 November aim, reverse and
  doors renders 2.21, 1.51 and 2.35). No render has passed all four checks.
- **The key-to-median band is report-only.** Its lower bound of 1.5 was set by
  the doorway in the master concept, which scores 1.55 with the exterior
  masked. The reference itself is uncertain by at least the 0.6-stop spread
  between the two concepts of the master camera (2.02 and 1.39). The script
  still counts this check in its verdict; read a fail there as a report, not a
  block.
- **Gates use region measures on matched framing** (the region probe of V3).
  On other framing, report, do not block.
- **Controls.** Each band needs a negative control that must fail (the 08:43
  and 10:20 renders) and a positive control that must pass (a Cycles frame of
  the planned fixtures, or a photograph of a comparable room).

Results on the master:

| Frame | Key-to-median | Mid-band L* | Near-black | Cloth to room | Gate |
| --- | --- | --- | --- | --- | --- |
| Concept r9-boat-master-a | 2.02 | 26.7 | 16.3% | 2.02 | (reference) |
| now-master, 08:43, old room | 1.12 | 35.0 | 14.7% | 1.06 | fail |
| master-mapped, 10:20, smaller room | 0.89 | 45.1 | 14.3% | 0.54 | fail |
| master-fill036, 09:45, no light map | 1.75 | 10.6 | 50.2% | 3.96 | fail |

### B.3 Captures and their state

The bytes each capture uploaded to the GPU, from its own log, are the
objective test of "map loaded": in the same room the light map adds 128 MiB
(982.6 against 854.5 in the old room; 741.5 against 613.5 in the smaller one).

| Capture | Time | Room | Light map | Uploaded to the GPU, MiB | Fill | Valid for light judgements |
| --- | --- | --- | --- | --- | --- | --- |
| now-master, now-aim-across, now-reverse | 08:43 | old | version 1, loaded | 982.6 | 0.45 | yes |
| doors-waterwest | 08:57 | old | version 1, loaded | 982.6 | 0.45 | yes |
| master-softstone2 | 09:10 | old | stale for the new stone UVs | 783.0 (791 objects against 817; not comparable) | 0.45 | no: stripes |
| master-fill036, master-fill018 | 09:40 to 09:45 | old | rejected silently | 854.5 | 0.36 and 0.18 | no: live lamps and fill only |
| master-newroom | 10:12 | smaller | rejected silently | 613.5 | not recorded | no |
| master-newroom2, master-tune1 | 10:13 to 10:16 | smaller | rejected silently | 613.5 | 0.42 | no |
| master-day | 10:14 | smaller | rejected silently; byte-identical to master-tune1 | 613.5 | not recorded | no |
| master-final-s, aim-final-s | 10:15, 10:16 | smaller | rejected silently | 613.5 | not recorded | no. File G (7.2) used master-final-s as its "no stripes after the new bake" control, but the frame has no map |
| master-mapped | about 10:20 | smaller, with parts lost in the rebuild | version 2, loaded | 741.5 | 0.42 | yes, for light; the room was being restored |
| aim-mapped | 10:22 | smaller, with parts lost in the rebuild | version 2, loaded | 741.5 | 0.42 | yes: mid-band median 46.2 against the concept's 36.9, key-to-median 1.00; the aim view also got brighter and flatter |
| the target renders | 29 November | earlier state | earlier | not logged | earlier | no: before the light map and post chain |

### B.4 Files in the audit's working folder

These stay in the audit's working folder and are not published.

- Figures: side-by-side sheets (concept left, render right), light maps
  with one band per stop, material swatches and warm masks.
- Data: the measurement JSON and region-probe tables.
- The light gate script of B.2.
- Research: the ten working files (A to I and the reviews), kept for
  tracing every claim to its source.


## Appendix C. The adversarial review, and what changed

Three reviewers who wrote none of the draft attacked it: one on the plans, one
on the evidence, one on the sources. Their full notes (R-plans, R-evidence,
R-sources) stay in the audit's working folder (not published). Accepted
points are folded into the report; this appendix records each decision.

### C.1 The plans (46 findings: 2 blockers, 23 major, 21 minor)

All 46 were accepted, two in part. Findings P-38 to P-46 reviewed the owner's
mock-up addition after it joined the plan.

| Finding | Decision | Where it changed the report |
| --- | --- | --- |
| P-01 (blocker): the light-ratio thresholds contradicted each other, mixed illuminance with picture luminance and failed the concept itself | Accepted | S2 and V3 now use region values within 0.5 stop of the concept on matched framing, with positive and negative controls; the WPA figures are an illuminance unit test only |
| P-02 (blocker): painting the production concept before dressing reverses the owner's 1 December rule without saying so | Accepted | S1 and V7 present it as an author's choice with two options; option (a) keeps parity before the final target |
| P-03: the cause of the even floor was assumed; the light notes credit the spill spots with only 10 to 19% of the walls' map light | Accepted | V0 recomposes the bake's passes first; section 2.3 states the cause as unmeasured; the floor-falloff gate added to V3 |
| P-04: the light-map strength was left free | Accepted | S3, S5, V3 (b) pin it to the physical value; "don't" 3 names it |
| P-05, P-06: nothing made the sources glow or the outside brighter than the room | Accepted | New S14; S3 and V3 (g) and (h); summary items 2 and 3 |
| P-07: reflections and the table's texel density were missing | Accepted | S6 and V6 |
| P-08: colour management undecided; thresholds mixed scene light with display pixels | Accepted | New S16; V3 (a); the venue grade put to the owner |
| P-09: a grey shader switch keeps the coloured bounce in the map | Accepted | S2 and V3 (c): a grey preview bake at sRGB 128 |
| P-10: framing at P2 left every light gate unable to block | Accepted | S7 moved to P1 with a 5-degree lens and heading pass |
| P-11: the light pass ran on a room that the restoration then changed | Accepted | Section 4.1 reordered: V0, V5, V1, V3, V4, with V2 in parallel |
| P-12: no skill item for rebuilds that revert work | Accepted | New S15 |
| P-13: live shadows for static wall objects are the costly route; a 1.3 cm texel figure was an arithmetic slip | Accepted | S3, V3 (f) and the summary bake them at about 0.75 cm a texel on lit patches; the venue session was told |
| P-14: "a source within 2 m of every wall" over-lights the room and is not general | Accepted | Lit areas follow the light plan, with a source close enough for the planned gradient; dark areas get none |
| P-15: the calibration board's threshold misread its source | Accepted | The board sits under a neutral test light of known illuminance |
| P-16: one tool in three languages; a look gate cannot run on the CI renderer | Accepted | S4 ships a golden image set; V2 ports the definitions; V9 runs look gates on a GPU runner |
| P-17: strict stage gates add waiting; mood art was dropped | Accepted in part | Only costly steps are gated; mood art comes first; the owner's mock-up review stays a signed step because it gates paid runs and final pictures |
| P-18: three of the five "do" items were process, not realism | Accepted | Section 6 now lists five realism changes and, separately, three changes that stop the churn |
| P-19: the budget change overrode an owner decision | Accepted | V11 is an owner decision with two options |
| P-20: the three risks were not the highest-risk assumptions | Accepted in part | Risks are now the unit agreement of engine and path tracer, the concept bands (with a held-out test) and the framing in the smaller room; the floor's cause moved to V0 and "Also watch"; frame rate to "Also watch" with the project's own targets |
| P-21 to P-37 (minor) | Accepted | S8's pass reworded; S13 no longer splits files; a content check added; contradicted skill rules named for deletion; density tolerance a factor of 1.4; bake count by invalidated bakes; light geometry hashed, intensities as scales; bounding-box test; variant check by crop distance; atlas repack before codec; the table rig change across venues put to the owner; the route rule stated by class with the project's own order kept; "common order with overlapping passes"; the headline uses a region number; "don't" 2 reworded; project numbers kept as examples; the research document added first in 4.4 |
| P-38 to P-42 (mock-up review, major): the mock-up, the blockout and the author check were three steps with three signatures; its terms clashed (pictures barred before the inventory exists; items absent by decision); "about ten items" could not decide; a signature alone let decided items return; reserved zones missing; placed after the light work | Accepted | S1a is one signed sheet (dimensions, placements, lens and heading) that reads the one registry; the gate bars only final pictures, paid runs and production bakes; absent items are "by design" rows; the trigger is a shell or unconfirmed sizes; a placement test reads the signed table; zones drawn; V1 leads section 4.1 |
| P-43 to P-46 (mock-up review, minor) | Accepted | The Bethesda source is described as a modular-kit proof; fixtures shown as place markers; renders kept in the assets folder; the mock-up sits under the churn changes in section 6 |

### C.2 The evidence (43 findings: 6 blockers, 20 major, 17 minor)

All 43 were accepted, with the reviewer's two related notes. An independent
script reproduced every whole-frame number in section 2.3; the findings are
about what the numbers mean.

| Finding | Decision | Where it changed the report |
| --- | --- | --- |
| B1 (blocker): "the bed takes 86% of its light from the fill" is contradicted by the region probe; the lit cloth does not move with the fill or the map | Accepted | The 86% claim removed from 2.2, 2.4 (problems 2 and 4), S3's evidence and V3's justification. In its place: the cloth's L* stays between 48.7 and 49.5 across every fill and map state measured, and the dark apron responds to the fill. V3's fill condition on the bed is noted as passing today |
| B2 (blocker): the light map, not the fill, carries the room | Accepted | 2.4 problem 2 retitled "Flat light: the baked bounce outweighs the direct light"; the fill told as history (12 values); the map's share of the floor beside the table (about 77%) in 2.2, 2.3, 2.4, S3, V0, V3 and section 5; the multiplier's rise from 18 to 30 on 1 December added; the venue session's plan to pin the multiplier to its physical value recorded; summary change 1 rewritten as "Bring the baked bounce back into proportion" |
| B3 (blocker): "pool headroom" is set by the doorway in the master concept | Accepted | Renamed the key-to-median ratio and made report-only (2.3 reading 2, B.1, B.2 and the gate's header comment); its value with the exterior masked (2.02 to 1.55) stated; gates use region measures on matched framing |
| B4 (blocker): the design numbers said to be chosen by builders were in the owner-merged plan, and the gig was the owner's own decision | Accepted | 2.2 Design sign-off, 2.4 problem 1, 2.5 pitfall 4, S1a's and V1's evidence and summary churn change 1: the plan stated the 12 x 6.5 m room and the screens, and the build followed; the 9.75 m gig was the owner's recorded decision of 28 November, replaced by the 5 m dinghy on the owner's instruction; the screens were placed once by the plan and once, on 1 December, against the recorded decision. The lesson stays: show design numbers as a signed drawing and table |
| B5 (blocker): "three readings hold in every view" is false for two of the four views | Accepted | 2.3 gives two patterns: mid-tones lifted in master and reverse; the brightest 5% 18 L* short in aim-across and doors. Warm surface is three times the concept's in master and reverse only |
| B6 (blocker): "the light accounts for the largest part of the difference" was asserted, not measured | Accepted | 2.3 and summary change 1 now say "we expect"; a grey-pass test in section 5 checks it |
| M1: the spill spots are a small share of the map | Accepted | 2.3, 2.4 problem 2 and V0: the spots add 5 to 19% of the map light on the walls and roof; turning them off will not by itself restore the falloff; V0 now measures the bounce's share of the floor and whole-table occlusion |
| M2: the spots are not fixtureless | Accepted | 2.2 and 2.4 problem 2: two shadowless spots at the table shades; the shades are opaque, so nothing visible motivates the spill |
| M3: the landward wall has a lamp | Accepted | 2.2 and 2.4 problem 2 name the near wall, the far end of the stove wall and the corners beside the stove as unlit; V3's wall list (f) keeps the storm lantern on the landward wall; 2.2 Shadows says only the lantern's and the bays' objects cast live shadows |
| M4: the smaller room is flatter, and the depth argument used wrong geometry | Accepted | 2.4 problem 1 retitled to the decision fault; the half-a-stop-per-metre argument removed; the bands are 0.0 and 1.386 m; 2.4 problem 2 says the room size's effect on the light is not yet measured |
| M5: the stone was a scan, its colour match kept its lightness, and the owner's frame was unknown | Accepted | 2.2 Materials and 2.4 problem 3, retitled "Stone judged against moving references and moving light": scan-derived from 29 November 13:09; two of the eight changes a revert and its reinstall; the last scan "lifted for the room light"; "hand-made" dropped. The verdict is placed in the venue session's transcript at about 09:00 on 1 December, on the 08:43 state, where the back wall sat 0.9 display stops darker than the concept's against the cloth |
| M6: 2.1 praised the albedo fix that 2.4 condemns | Accepted | 2.1 and 2.5 now use the lantern halo reverted on numbers and the roof box found by a ray cast; 2.4 problem 3 names the surround fix as an albedo change to match a painted target, the kind section 3 forbids, lost in the shrink |
| M7: the payload split's first effect was a loader that dropped the map | Accepted | 2.1: the split is committed in the assets and the game does not yet point at it; the loader dropped the map silently and invalidated eight captures, and now throws |
| M8: the stall was not shown to be base64 decoding | Accepted | 2.4 problem 6: the project's decoder costs about 0.1 s on a desktop (0.6 s slowed six times); the stall was never timed; the other candidates are named. S11's evidence says "a candidate" |
| M9: synthesis presented as studio practice | Accepted | 2.4 problem 2: the 2 m rule tagged [synthesis], outside "what studios do"; 2.4 problem 4: the WPA's two minima, with the 10 to 1 ratio as synthesis. The single luminance threshold was already settled by P-01 (within 0.5 stop of the concept's region value in S2 and V3) |
| M10: painting over early renders is the industry practice | Accepted | 2.2 Order of work, 2.5 pitfall 3, S1's and V7's evidence: the fault was using early paintovers as numeric gates, not painting them early |
| M11: two records of re-acceptance were mixed | Accepted | 2.2 Gates, 2.5 pitfall 10, S9's and V9's evidence: CI references re-baselined three times in 26 hours; the look's reference changed four times in three days |
| M12: the light-source warm share counts lit wood in renders | Accepted | 2.3 note 1 and B.1: a render's source share comes from the emissive mask; colour thresholds are for concepts only |
| M13: neither the cloth reference nor "stops" was what the draft said | Accepted | "Display stops" throughout section 2 and appendix B, defined in B.1; the cloth's differences across concepts in 2.3 and B.1; "of known colour" removed from the gate's comment |
| M14: the gate has no positive control, and its bands were fitted to the pictures it checks | Accepted | B.2: untested, no frame has passed it; the 0.6-stop spread between the two master concepts; a positive control (a Cycles frame or a photograph) beside the negative control |
| M15: Risk 2's pass was circular, and photographs vary by their openings | Accepted | Section 5 Risk 2: held-out photographs, openings masked, and a Cycles frame of the planned fixtures inside the bands |
| M16: a grey pass changes the metric it reads | Accepted | The grey-pass test in section 5 compares engine grey with Cycles grey, reads ratios within one surface, does not use the concept bands, and limits the lifted mid-tones to master and reverse |
| M17: the frame-rate baseline cannot show frame cost | Accepted | Section 5: one run of 55.5 frames a second, six runs from 45 to 60, a 95th percentile of 33.3 ms that is two refresh intervals; measure GPU time with timestamp queries, or with the cap off, over five runs. The texel size was already corrected to 0.75 cm by P-13 |
| M18: the missing-furniture list was stale and contradicted 2.3 | Accepted | 2.4 problem 5: missing in the 08:43 renders are the cue rack, chalkboard, oilskins, second chair and ball rack; the inventory listed the fire because it read 29 November renders; 2.1 keeps "by name" and the count claim is removed |
| M19: the dark table changed cause between sections | Accepted | 2.3 master row 6 is "material or light"; 2.4 problem 4 gives both causes and the check (the base colour of the table's maps, and an apron render at fill 0 and at twice its value) |
| M20: the bake count | Accepted | "11 shipped versions in 13.5 hours (nine new radiance bakes, one direction-only bake and one recompose); four forced by geometry or prop changes; a twelfth after the shrink" in 2.2 and 2.5; "11 bakes" replaced in 2.2, 2.4 problem 1, 2.5 pitfall 4, S1, S1a, S5, V4 and the summary |
| m1 to m17 (minor) | Accepted | Commit counts for the window (199 game commits, 87 without a body; 62 asset commits, 25 without); MiB for every delivery size; the rail's normal scale still set; the floating stove and the off-centre ridge marked unverified; the unsourced 1 cm stone grid removed from 2.5; B.3 completed with the captures from 10:12 to 10:22 and an uploaded-bytes column; "the back wall" for the 2.8-stop lift; the key-to-median gap stated for the map-lit renders only; now-master's cloth to room 1.06; contact shadows follow the sun only and screen-space AO is on; 12 fill values, two raises undone by other changes; the plan's bed target of 950 lux mean and 640 lux minimum, and the rig "uncalibrated"; the bay-footprint test has no failing control; the delivery faults marked as risks; the texture-contrast resampling and the doors upscale footnoted; "a quarter to a half"; the 10:20 confounds named |
| Two related notes | Accepted | Summary churn change 3 makes no claim that the blurred spread separates flat from pooled light, and says whole-frame ratios are reported, not gated. B.1 and section 5 Risk 2 carry the cautions on painted concepts (the 0.63-stop spread, different cloths, a possible painted vignette) and the check that would settle the vignette |

**Owner's change after the review (1 December).** The mock-up also tests the
lighting, shadows and reflections. This replaces P-45's "fixtures as place
markers only": the proxies carry their class's planned albedo and roughness,
and the planned fixtures light them through a preview bake, so the light is
judged on the same signed sheet as the layout. S2's light pass now runs on the
mock-up.


### C.3 The sources (37 checks)

The source reviewer read each cited source again and checked 25 assigned
claims and 12 more that looked doubtful. All corrections were accepted. The 25
assigned claims: 15 verified, 10 verified with correction. The 12 further
claims: 5 verified, 3 verified with correction, 2 not found, 2 wrong.

| Claim | Verdict | Where it changed the report |
| --- | --- | --- |
| 1: Epic says "Avoid ambient lighting!", a scene should look "flat and boring" unlit, and dark areas are "not completely black" | Verified | Appendix A [S145]: the quotes are from the UE 4.27 page (the UDK page says "Avoid skylights!"); archived copy added |
| 2: Naughty Dog bakes a GI baseline, paints ambient shadows, blocks the sky indoors and avoids light from an unseen source (Shoaf, 2020) | Verified with correction | 1.6 bullets 1 and 3: the "unseen source" quote restored in full; painted ambient shadows described as mainly outdoors; 1.10 row 3 notes it |
| 3: Naughty Dog artists collect 10 to 15 reference images per environment | Verified with correction | 1.1 bullet 2 and table: one lead artist's first reference set of "10 or 15 images", then more for each material |
| 4: Crytek aims at 512 texels per metre for most assets | Verified | Appendix A [S47]: the CryEngine 5 page, which holds the quote, listed first |
| 5: The WPA standard asks for 520 lux on the table, 50 lux in the room, and lamps at least 1.016 m or 1.65 m above the bed | Verified | 1.6 bullet 4 and table: "for sanctioned tournament tables"; the 10:1 ratio holds only if both minimums are met exactly, and the standard sets no ratio |
| 6: Unity's Material Validator uses 50 to 243 sRGB for non-metals and 186 to 255 for metals | Verified | None |
| 7: ITU-R BT.500 asks for at least 15 observers | Verified | 1.8 bullet and table, 1.10 row 9: observers must not have worked on the system, so the scene's artists do not count; BT.500 is a television method, used by analogy |
| 8: Sucker Punch found an exposure and albedo feedback loop | Verified with correction | 1.7 bullet 7: the loop was in the Infamous games; Ghost of Tsushima added a diffuse colour chart and a primarily illuminance-based exposure |
| 9: Nielsen's response-time limits of 0.1, 1 and 10 s | Verified | None |
| 10: A WebKit engineer gives iOS Safari pages 2 to 3 GB | Verified | 1.9 bullet and table: dated 2023 and marked as a mailing-list answer, not Apple documentation; Appendix A [S236] |
| 11: Granite about 0.33 to 0.37 linear; weathered oak about 0.18 | Verified with correction | 1.4 bullet 7 and table: the granite source does not say whether specular is included; oak is 0.35 and 0.18 with specular, about 0.31 and 0.14 diffuse; the weathered oak was outdoors, with dust and mould; Appendix A [S97], [S100] |
| 12: Quantum Break spaced probes 0.5 m apart near geometry | Verified | None |
| 13: Frostbite measured a 625 lm bulb at 57 lux at 1 m; K is 12.5 | Verified | None |
| 14: Skyrim's kit metrics, phases and team | Verified | None |
| 15: Fortnite impostors: 12 x 12 frames, 2,048 px, 8 triangles | Verified | None |
| 16: DOOM 2016 allows 4,000 decals a view, usually 1,000 or fewer, at most 256 per cluster | Verified with correction | 1.3 table and Appendix A [S67]: the 256-per-cluster limit is credited to Courrèges's frame study (practitioner), not the id talk |
| 17: Guerrilla has "two art passes and then a lighting pass" | Verified | Appendix A [S2]: the speaker (Blake Rubashow) and the talk title named |
| 18: Ubisoft makes "a couple hundred" paintovers | Verified | Appendix A [S8]: archived copy added |
| 19: In the Cornell 1986 blind test, 9 of 20 observers chose wrongly | Verified with correction | 1.8 bullet and table: the box was seen upside down through view cameras in a dark room, with the light hidden, so the result says little about free viewing of a game frame |
| 20: Unreal does not treat distance-field AO as the default remedy for floating props (1.10 row 5, "Wrong") | Verified with correction | 1.10 row 5 now "Unsupported (overstated)": no source contradicts the claim; 1.6 notes that the UE 4.27 page offers it for movable meshes, with or without precomputed lighting; Appendix A [S172] archived copy |
| 21: The Last of Us light maps hold ambient light plus one direction per texel | Verified | Appendix A [S160]: the notes copy blocks automated clients; archived copy added |
| 22: Max Payne rooms are about twice real size; furniture at most 10 to 20% larger | Verified with correction | 1.2 bullet 5, now two bullets, and table: rooms 150 to 200%; 10 to 20% is the talk's example, not a cap; the centimetre-on-the-floor line is an architecture rule of thumb, not a Remedy finding; Appendix A [S30] |
| 23: Bethesda settles clutter with a physics run | Verified | Appendix A [S132]: archived copy added |
| 24: The base64 and JSON timing test in research file F | Verified with correction | 1.9 bullet 5 and table, 1.10 row 24: the normal-speed timing stays; the slowed-CPU cells are marked as single runs; the memory figure is removed |
| 25: The daylight room-depth rule L/W + L/H ≤ 2/(1 − Rb) | Verified with correction | Appendix A [S177]: the worked example gives 6.0 m, not about 5 m; H is the window-head height; BS 8206-2 is superseded. The same fix belongs in research file D |
| A: Unity's directional mode needs "about twice as much video memory" | Not found | 1.6 and 1.9 bullets, 1.6 table, 1.10 row 25: the quote is now "uses twice as much texture memory" (2017.4 and 2018.4 manuals); Appendix A [S163] cites the 2018.4 page |
| B: Naughty Dog puts geometry larger than the hero in the light map | Wrong (as a studio rule) | 1.6 bullet 9: one lighting artist's own rule, and the alternative is vertex-baked light, not probes; Appendix A [S24] |
| C: Studios light the blockout with baking off | Wrong | 1.2 bullet 3 and 1.6 last bullet: one level designer's habit while blocking out; [S26] retagged practitioner |
| D: A 2048² map takes 21.33 MB as PNG and 4.00 MB as KTX2 | Verified with correction | 1.9 bullet 4 and Appendix A [S220]: 21.33 against 5.33 MiB, with mips on both sides |
| E: ARRI says mid-grey is "not standardized" | Verified with correction | 1.7 bullet and table, 1.10 row 7: the quote is "isn't standardized"; LogC3 39% at EI 800 |
| F: Low-end phones handle 100 to 200 draw calls | Verified with correction | 1.9 bullet and table: PlayCanvas gives it as "a rough target"; Appendix A [S234] |
| G: Horizon places about 500 types and about 100,000 models near the player; footprints of 6 m for trees and 1 m for bushes | Not found (the footprints) | 1.5 bullet and table: "more than 500 asset types; more than 100,000 objects in the scene" from the primary slides; the footprints marked unverified; Appendix A [S135], [S136] |
| H: NN/g's progress-indicator thresholds | Verified | None |
| I: Battlefront light-map texels of 50 and 25 cm; a 4096² Frostbite SH map takes 64 MB | Verified | None |
| J: Brunswick gives 13 x 16 ft for a 7 ft table | Verified | None |
| K: Teardown Atlas is AI-written by its own statement | Verified | None |
| L: The Maxis definition of Art Lock | Verified | 1.1 bullet: credited to a producer's tweet relayed by a fan site; Appendix A [S17] |

Tags: the review changed eleven tags. In Appendix A and in section 1, [S7]
and [S131] are now secondary, [S9] primary via secondary, [S17] a producer's
tweet through a fan site, [S26] practitioner, [S37] unverified until its PDFs
are opened, [S78] and [S111] vendor, [S96] secondary, and [S86] primary; [S24]
stays primary for the person, and section 1 now names "a Naughty Dog lighting
artist" where it quotes that person's own rules.

Link check: of 30 links drawn at random from Appendix A, 24 resolve, 3 block
automated clients ([S30], [S57], [S67]) and 3 were down on 2026-12-01 ([S74],
[S98], [S136]); Appendix A marks each one, with an archived copy for all but
[S136], which has none.

Benchmark: the timing at normal CPU speed is sound (the re-run gave JSON.parse
14 to 16 ms); the slowed-CPU cells are single noisy runs (fromBase64 at 4 times
slowdown took 131 ms in the report and 35 ms in both re-runs); the memory
figure is not a loader measurement, because the script held several copies of
the payload and did not clear unused memory before each reading.
