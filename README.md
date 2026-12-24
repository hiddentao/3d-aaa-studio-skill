# Concept art to AAA-quality 3D objects, materials and scenes

An [Agent Skill](https://agentskills.io) that takes a concept picture to an
engine-ready 3D model, or a whole scene, with an AAA finish. An image model
makes the concept art and reference views, [Tripo3D](https://www.tripo3d.ai)
makes the base mesh, [Blender](https://www.blender.org) does every refinement,
and the target engine draws the result. The method does not depend on these
tools: another generator or modelling tool can take the same step.
[null3D](https://null3d.dev) is the recommended engine. The author's own choice
of engine wins.

It also lists the rendering techniques behind an AAA look, so that light, air,
ground, plants, water and the final image get the same care as the models.
**The techniques are not optional.** The agent applies all of them wherever the
scene has their subject and the platform can run them; what the engine lacks is
built, or a named substitute stands in until then. Only a measured frame rate
switches one off, at run time.

Use it for a prop, character, building or environment made from text, concept
art or a photo, and for Tripo3D setup, repair, baking, levels of detail, GLB
export and scene parity. It needs a coding agent on the machine that runs
Blender and the Tripo3D CLI.

## Two jobs

### One model

1. Write `spec.md`: use, target engine, size in metres, front, parts by side,
   materials, Blender-built parts and game mesh budget. Choose a quality tier.
2. Make two to four concept pictures, or take your own, and accept one.
3. Make front, left, back and right views at one scale and in one light. Name
   faces by their place in the picture; image models confuse an object's own
   left and right. Flip a passed opposite view when the outline will not come
   right.
4. Prepare and measure the views, then have a separate reviewer try to fail
   them. Spend no credits until they pass.
5. Dry-run the request. Name the model, read the credit estimate, and wait for
   your answer above the limits.
6. Run once and keep the raw download. In Blender, bake transforms, merge
   seams, set facing and height, seat the foot, cap textures, cut levels of
   detail, bake AAA maps onto a game mesh, and export.
7. Compare the finished model with the views, then judge it in the game's own
   light at play distance.

### A whole scene

An interior, a street, a landscape or a vehicle all take the same steps.

0. **Mood art and cameras.** A few mood and colour-key pictures, each fitted
   to a judged camera. For several views, rotate one dressed picture with a
   multi-angle model.
1. **The scene plan.** Decompose the concept pictures from the whole
   structure down to regions and parts into a written plan: frame and
   cameras, structural members in both directions with their connections and
   angles, every item with its full pose, body-part contacts, support,
   neighbours, materials and display detail, clusters, per-state lighting and
   shadow evidence, and open questions. A separate reviewer attacks the plan
   over rounds, with a soft cap of ten before the author rules on open
   findings. The plan also holds the technique plan: every rendering technique
   that the scene has a subject for, such as bounce light, soft shadows, haze,
   ground joins, wind and local exposure, and the engine setting for each. No
   stand-in is built until the plan is signed.
2. **The mock-up review.** A true-size, low-fidelity mock-up from the signed
   plan and the one placement registry. An independent reviewer fails it
   against the concept pictures for structure, items and relative placement
   before the author sees it. Sign the clay pass for placement, then the lit
   pass for light alone, before any final picture, paid run or production
   bake.
3. **Materials.** The route by surface class, and albedo from a calibrated
   reference inside its class band.
4. **Models and dressing.** Judge each model in the scene's own light at play
   distance. Place every item by the signed table and inventory it.
5. **Freeze and production bake.** Freeze the shell, the light-mapped props and
   the light geometry, then bake and record the hashes of the sources.
6. **Parity.** Measure the render against the concept on matched framing, and
   fix the scene rather than the picture. Prove each technique with an
   on and an off capture, because a disabled effect gives no error.
7. **Final targets and verification.** Paint each target from the parity render
   for finish only, sign it, and store the frames and numbers.

Only a paid run, a production bake and a final target wait for a signature.
Each device class that ships (desktop, console, phone, browser) gets its own
budget and reference device. For example, the first-frame line for a browser on
a mid-range phone at 20 Mbit/s is 20 MiB downloaded, 80 MiB resident, 24
pipelines, 800,000 triangles and 200 draws, inside 20 seconds.

Realism is light first: no constant ambient term, a believable source for every
fill, one fixed exposure, one regime per prop.
[pipeline](3d-aaa-studio/references/pipeline.md) has the stages and
gates; [craft](3d-aaa-studio/references/craft.md) has the studio
practice.

## Install

- A paid Tripo3D API account at
  [developers.tripo3d.ai](https://developers.tripo3d.ai) (international) or
  [developers.tripo3d.com](https://developers.tripo3d.com) (China mainland),
  with credits. Paid users own their models; free users' models belong to Tripo.
- Node.js 22.12 or later for `tripo-cli` 0.11.4, and Blender 5.x with
  `blender` on the path. Live control needs Blender Lab's
  [MCP add-on and server](https://projects.blender.org/lab/blender_mcp).

Checked with Blender 5.3.0 on macOS (`tripo-cli` 0.11.2, Node 24) and on Linux
(`tripo-cli` 0.11.4).

The skill follows the
[Agent Skills specification](https://agentskills.io/specification). Copy the
`3d-aaa-studio` directory into the folder your tool reads. Do not
rename it.

```bash
git clone https://github.com/hiddentao/3d-aaa-studio-skill.git
mkdir -p ~/.claude/skills
cp -r 3d-aaa-studio-skill/3d-aaa-studio ~/.claude/skills/
```

| Tool | Project level | User level |
| --- | --- | --- |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex CLI, ChatGPT desktop | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| GitHub Copilot, VS Code | `.github/skills/` | `~/.copilot/skills/` |
| Gemini CLI, Zed | native skills support | see the tool's docs |

### Claude Code plugin

```bash
claude plugin marketplace add hiddentao/3d-aaa-studio-skill
claude plugin install 3d-aaa-studio@3d-aaa-studio-skill
```

### claude.ai and the Claude desktop app

From the repository root, zip the skill folder for the chat apps:
`zip -r 3d-aaa-studio.zip 3d-aaa-studio/`. They have no
Blender, so the skill can plan but cannot finish. For an agent without skills
support, copy [`AGENTS.md`](AGENTS.md) and the skill directory beside it.

## Use it

Ask for the outcome. The agent reads the skill and follows it.

- "Make a weathered stone lantern, 2.2 m tall, from `lantern.png`. I need a GLB
  with two lower levels of detail and textures no larger than 512 texels."

The agent shows the credit estimate and waits for your answer before any run
over 50 credits, any run on P2, and any batch over 150 credits.

## What costs credits and time

| Trap | Rule |
| --- | --- |
| Setup shortcuts | Keep the API key in the system secret store and read it inline. Never print it or write it into a file. Use `tripo-cli`; `tripo-mcp` crashes and Tripo Bridge only receives models sent from the website. |
| A model and route chosen by habit | Name the model. Without `--model`, the CLI uses P2, about three times the cost of H3.1. AAA settings cost 60 to 70 credits. With both accounts, price Tripo3D and fal.ai both ways; fal.ai's H3.1 endpoints lack `delight`, `texture_version` and 8K textures. Stop on exit code 4; a timed-out run is still billed and resumes with `tripo task watch <task_id> --download`. |
| Paying twice, or losing the result | Review the input views first. Tripo3D copies its pictures, and a new run costs the credits again. Fix everything except the shape in Blender, and copy the raw model, `task.json` and `preview.png` into the project; links expire in about five minutes. |
| Torn seams or a model facing the wrong way | Merge doubled vertices before filling holes or cutting the mesh; the importer's `merge_vertices` does not join them. Check `front.png` and change `--turn` on the raw file; Tripo's default forward axis is +x. |
| Geometry from a concept picture | Concept pictures set mood, palette, contents and composition. Sizes and places come from the signed mock-up. |
| Flat light or a colour picked from art | No constant, unoccluded ambient term; a fill needs a believable source. Take albedo from a calibrated reference inside its class band. |
| Approval by look alone | Render in the game's own light, at the game camera's distance, at the strongest preset that ships. Inventory every item in every judged view and fix the largest gap in order: framing, light, content, materials, post. |
| Scene data by eye | Place from the signed table and test each real bounding box against walls, floors and reserved zones. Every scene reads placements from one registry, one command rebuilds it with a diff, and a missing or mismatched bake stops it. |
| A builder passing its own work | Use a separate reviewer agent that did not build the stage. |

Five changes do not help: more polygons, repainting before parity, tuning to
hit a mean, chasing the object count, and blind tests across framings.

## Reference map

[`SKILL.md`](3d-aaa-studio/SKILL.md) is the agent's route through
both jobs. Open a reference only when needed.

| Reference | Open it when you |
| --- | --- |
| [setup](3d-aaa-studio/references/setup.md) | install, sign in, add the MCP server, work on Linux, or consider another Tripo route |
| [concept](3d-aaa-studio/references/concept.md) | write the spec, choose a quality tier, or make and accept concept art |
| [scenes](3d-aaa-studio/references/scenes.md) | break a scene concept into items and draw each one |
| [pictures](3d-aaa-studio/references/pictures.md) | make, prepare, measure and review reference views |
| [generation](3d-aaa-studio/references/generation.md) | choose a model or parameters, use several pictures, chain Tripo's steps, or count credits |
| [blender](3d-aaa-studio/references/blender.md) | fix a model, compare it with the views, bake a game mesh, export for the target engine, or use live Blender |
| [pipeline](3d-aaa-studio/references/pipeline.md) | build a scene in seven stages, spend triangles and textures by role, set the first-frame budget, or look up a gate and its source |
| [craft](3d-aaa-studio/references/craft.md) | need the studio practice under a scene stage |
| [techniques](3d-aaa-studio/references/techniques.md) | plan a scene's rendering, find why a scene does not look AAA, or check a finished frame |
| [diagnosis](3d-aaa-studio/references/diagnosis.md) | see something wrong in a frame, or need to prove a rendering fix |
| [errors](3d-aaa-studio/references/errors.md) | read a failed command's exit code or a script error |

`3d-aaa-studio/tools/` holds eight Blender scripts:
`finish_model.py`, `preview_model.py`, `prepare_views.py`, `compare_views.py`,
`bake_maps.py`, `measure_frame.py`, `audit_scene.py` and `compare_scene.py`.
Five run on plain Python: `inventory_grid.py`, `compare_inventory.py`,
`project_landmarks.py`, `scene_record.py` and `read_pictures.py`, which also
needs the Codex CLI. Two run through `uv`, which fetches their packages:
`measure_picture.py` and `check_edit.py`.

## Contributing

Issues and pull requests are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) lists
the checks: the `humanizer` skill, the validator, and the Blender self-test.

```bash
node tools/validate.mjs
./tools/selftest.sh                 # BLENDER=/path/to/blender if it is not on the path
```

The self-test builds an awkward model, checks every output, prepares and
compares views, bakes it onto a lighter mesh, and checks the measuring script
against its golden set. It also runs the self-test of every other script. It
takes 30 to 90 seconds, runs no AI model and spends no credits.

## License

[MIT](LICENSE).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Validate](https://github.com/hiddentao/3d-aaa-studio-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/hiddentao/3d-aaa-studio-skill/actions/workflows/validate.yml)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-spec%20compliant-7c3aed)](https://agentskills.io/specification)
