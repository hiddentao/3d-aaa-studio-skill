# Contributing

Issues and pull requests are welcome.

The skill is prose and scripts that an agent runs as written, so a wrong
command or a stale flag fails on someone else's machine. Three checks stand
between a change and a merge. CI runs the validator and the part of the
self-test that needs no Blender.

## Write it through the humanizer skill

Put new or reworded text through the `humanizer` skill before you commit it.
That covers `SKILL.md`, the references, `AGENTS.md`, the README, this file,
commit messages and pull request descriptions. If your tool cannot run the
skill, work from Wikipedia's
["Signs of AI writing"](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
which it is based on. A reference that reads like a sales page is a reference
an agent will summarise back at you instead of following.

## Write for any project

The skill is used on games, products, films and one-off models by people you
will never meet. Nothing in it may assume one project: no scene, asset layout,
engine version, folder name or art direction.

Before you commit, read each sentence you added and ask whether someone on a
different project could follow it. If not, rewrite it or cut it. Project detail
belongs in that project's own documents.

Name a tool or service only when the reader needs it to run the skill, and an
engine or studio only as the source of a number or a method. Each rule holds for
any engine. Keep a lesson and its reason, and drop where and when it was
learned.

One name is an exception: the skill recommends [null3D](https://null3d.dev).
That is the owner's decision, so a pass for generic content does not remove it.
Everything else about the owner's projects stays out.

## Run the validator

```bash
node tools/validate.mjs
```

It checks:

- the frontmatter against the Agent Skills spec;
- that every reference exists, and that the line counts in the routing table
  are the real ones;
- that every script the prose runs exists;
- that links and anchors between files resolve;
- that prose wraps at 80 columns and has no em or en dashes;
- that no home folder, and no owner's name outside the repository's address, has
  reached the files that travel;
- that no file speaks of one project (such as a scene called "ours") or tells
  the story of one dated test. It cannot know a project's name, so look for
  those yourself;
- that `SKILL.md`, `AGENTS.md`, the README and the marketplace text recommend
  null3D, and that prose spells the name that way;
- that the skill directory holds exactly one `SKILL.md`, and that the
  marketplace manifest matches the repository;
- that the rules in `AGENTS.md` are numbered 1 to N with no gap or repeat;
- that no file names one of the skill's old folders: `tripo3d` followed by
  `-blender`, or `3d-objects` followed by `-textures-aaa`;
- that every row of the pipeline's gates table has a basis and a Source cell
  of `primary`, `practitioner` or `synthesis`;
- that no claim the skill removed after checking its sources comes back; the
  list and the reason for each are in the validator;
- that every reference over 100 lines opens with a list of its sections;
- that every picture of the measuring script's golden set is present.

CI runs it on every pull request, and byte-compiles the Python scripts.

## Run the self-test

```bash
./tools/selftest.sh                 # BLENDER=/path/to/blender if it is not on the path
./tools/selftest.sh --no-blender    # only the scripts that need no Blender, as CI runs them
```

It first runs the self-tests of the five plain Python scripts, which need Python
3 with Pillow, and of the two picture scripts, which need `uv`. No self-test
runs an AI model: `read_pictures.py` is tested with a stand-in for `codex`, and
`measure_picture.py` with drawn rooms whose camera is known. Then it builds an awkward model (four textured
parts under a parent that is moved, turned and scaled), runs `finish_model.py`
and `preview_model.py` on it, and fails unless every finished file holds one
object with no rotation or scale, stands 2 m tall on the ground, is centred,
keeps its textures at 512 texels or less, and has fewer triangles than the level
before it. Then it renders reference views of the finished model, prepares them
with `prepare_views.py`, compares the model with them with `compare_views.py`,
checks that swapped left and right views score low, and bakes the model onto a
tenth of its triangles with `bake_maps.py`. Last, it runs the self-tests of
`measure_frame.py`, `audit_scene.py` and `compare_scene.py`. The first measures
the golden pictures in `tools/golden/` against their stored values and proves that each refusal
fires. The golden set defines the metric contract: a change to a formula is a
new version of the script, with a new golden set made by `--make-golden`. It
takes 30 to 90 seconds and spends no Tripo3D credits.

The Blender scripts run on Blender's own Python, with its bundled `numpy` and
nothing else, so a user needs no other package for them.

CI cannot run the Blender part. Run the whole self-test after any change to
`3d-aaa-studio/tools/`, and say in the pull request which Blender
version you used. A code snippet you add to a reference must also have run
against a real model on that version.

## Tripo3D facts and numbers

Credit prices, model IDs, face limits and the CLI's flags change between
releases. Each one in this skill names the date and the `tripo-cli` version it
came from. When you change one, take it from `tripo --version`,
`tripo models`, `tripo docs --topic ...` or a dry run, and record the date,
the version and how you got it. A dry run costs nothing, so use it to check a
flag before you document it.

Never paste an API key, a download link or a task id from your own account
into an issue or a pull request.
