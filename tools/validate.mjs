#!/usr/bin/env node
// Checks this repo against the Agent Skills spec and its own conventions.
// Wired into CI, because a check nobody runs stops being a check.
import { readFileSync, existsSync, readdirSync } from "node:fs";
import { dirname, resolve, basename } from "node:path";
import { fileURLToPath } from "node:url";
const SKILL_DIR = resolve(dirname(fileURLToPath(import.meta.url)), "../3d-aaa-studio");
const ORDER = ["setup", "concept", "scenes", "pictures", "generation", "blender", "scene-plan",
  "pipeline", "craft", "techniques", "diagnosis", "errors"];
const TOOLS = ["finish_model.py", "preview_model.py", "prepare_views.py", "compare_views.py", "bake_maps.py",
  "measure_frame.py", "audit_scene.py", "inventory_grid.py", "compare_inventory.py", "project_landmarks.py",
  "read_pictures.py", "scene_record.py", "measure_picture.py", "compare_scene.py", "check_edit.py"];

// A home folder names one person's machine, so none may travel with the skill.
const HOME_FOLDERS = [/\/Users\/\w/, /\/home\/[a-z]/, /\b[A-Z]:\\Users\\/i];

// The skill is written for any project. This wording ties a rule to one
// project, or tells the story of one dated test in place of the rule. null3D,
// the engine that the skill recommends, is the one named exception.
const ONE_PROJECT = [
  /\bour (own )?(scene|project|game|room|venue|level|demo|engine|repo|repository)s?\b/i,
  /\bthis session's\b|\b(model|project|scene|game) (in|of) this session\b/i,
  /\b(project|game|scene|room) (that )?this skill (comes|came|grew|was)\b/i,
  /\bthe (author|owner|user)'s (own )?(game|project|venue|demo)\b/i,
  /\b(test|run|trial|review|session) (on|of) 20\d\d-\d\d/i,
  /\btested on 20\d\d-\d\d/i,
  /(^|[.:;!?] )In the (test|run|trial)( above)?,/,
];

const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const fail = [];
const check = (ok, msg) => { if (!ok) fail.push(msg); };
const slug = (s) => s.toLowerCase().replace(/[^a-z0-9 -]/g, "").replace(/ /g, "-");
// Newline count, so these agree with what `wc -l` reports.
const lines = (text) => (text.match(/\n/g) || []).length;
// Every file under a folder, leaving out version control, installed packages
// and Python's bytecode cache, which are not part of the skill and which git
// ignores.
const SKIP = new Set([".git", "node_modules", "__pycache__"]);
const filesUnder = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) =>
  SKIP.has(e.name) ? []
    : e.isDirectory() ? filesUnder(`${d}/${e.name}`) : [`${d}/${e.name}`]);
// Pictures, archives and models are read as bytes, never as text.
const BINARY = /\.(png|jpg|jpeg|gif|webp|ico|zip|glb|exr|blend)$/i;

// --- frontmatter, against the published spec -------------------------------
const spine = readFileSync(`${SKILL_DIR}/SKILL.md`, "utf8");
const fm = spine.match(/^---\n([\s\S]*?)\n---\n/);
check(!!fm, "SKILL.md has no YAML frontmatter");
if (fm) {
  const name = fm[1].match(/^name:\s*(.+)$/m)?.[1]?.trim();
  const desc = fm[1].match(/^description:\s*(.+)$/m)?.[1]?.trim();
  check(!!name, "frontmatter: name missing");
  check(!!desc, "frontmatter: description missing");
  if (name) {
    check(/^[a-z0-9-]+$/.test(name), `name "${name}" must be lowercase letters, digits, hyphens`);
    check(!/^-|-$|--/.test(name), `name "${name}" cannot lead/trail or double a hyphen`);
    check(name.length <= 64, `name is ${name.length} chars, max 64`);
    check(!/anthropic|claude/i.test(name), `name "${name}" uses a reserved word`);
    check(name === basename(SKILL_DIR), `name "${name}" should match its directory`);
    check(name === basename(root) || new RegExp(`^${name}(-[a-z0-9]+)*-skill$`).test(basename(root)),
      `name "${name}" should match the repository it ships in`);
  }
  if (desc) {
    check(desc.length <= 1024, `description is ${desc.length} chars, max 1024`);
    check(!/[<>]/.test(desc), "description cannot contain angle brackets");
  }
}

// An agent reads SKILL.md on every use, so it stays short enough to be read.
check(lines(spine) <= 500, `SKILL.md is ${lines(spine)} lines, max 500`);

// --- every reference exists and is reachable -------------------------------
const refs = readdirSync(`${SKILL_DIR}/references`).filter((f) => f.endsWith(".md"));
check(refs.length === ORDER.length, `references/ has ${refs.length} files, expected ${ORDER.length}`);
for (const name of ORDER) check(existsSync(`${SKILL_DIR}/references/${name}.md`), `missing references/${name}.md`);

// --- the routing table's line counts are the real ones ----------------------
// They exist so an agent can budget a read. A stale number is worse than none,
// because the agent has no way to tell which of them it can still trust.
for (const name of ORDER) {
  if (!existsSync(`${SKILL_DIR}/references/${name}.md`)) continue;
  const actual = lines(readFileSync(`${SKILL_DIR}/references/${name}.md`, "utf8"));
  const row = spine.match(new RegExp(`^\\|\\s*\\[${name}\\]\\(.*?\\|\\s*(\\d+)\\s*\\|`, "m"));
  if (!row) { fail.push(`SKILL.md: no reference-table row for ${name}`); continue; }
  check(Number(row[1]) === actual,
    `SKILL.md: reference table says ${name} is ${row[1]} lines, it is ${actual}`);
}

// --- every script the prose runs exists ------------------------------------
// The commands in SKILL.md are run as written, so a renamed script fails on a
// real machine, not here, unless this checks it.
for (const tool of TOOLS) check(existsSync(`${SKILL_DIR}/tools/${tool}`), `missing tools/${tool}`);
const prose = [spine, ...refs.map((f) => readFileSync(`${SKILL_DIR}/references/${f}`, "utf8"))].join("\n");
for (const [, tool] of prose.matchAll(/tools\/([a-z_]+\.py)/g)) {
  check(TOOLS.includes(tool), `the prose runs tools/${tool}, which does not exist`);
}

// --- the plan reference carries the completeness gate and its tools -------
const scenePlanRef = readFileSync(`${SKILL_DIR}/references/scene-plan.md`, "utf8");
for (const needed of [
  "tools/inventory_grid.py", "tools/compare_inventory.py", "tools/project_landmarks.py",
  "planner-inventory.json", "reviewer-inventory.json", "inventory-diff.md",
  "Coverage matrix", "Inventory diff", "Camera projection",
  "Item box check", "Trace check", "Rounds and stopping", "at least ten rounds",
  "what is missing from the plan", "Crop and read each section at zoom",
  "exact inventory", "no approximations", "Parallelise the reading",
  "unviolable rule", "exact specification", "no change log", "No change log",
  "team of independent sub-agents", "master concept picture",
  "measured", "derived", "author's decision", "value labels",
  "structured scene record", "Readiness checks", "--aliases",
  "how each contact holds", "tools/read_pictures.py inventory", "tools/measure_picture.py",
  "tools/scene_record.py", "build --check", "scene-record:items"]) {
  check(scenePlanRef.includes(needed), `references/scene-plan.md is missing the completeness gate item "${needed}"`);
}

const pipelineRef = readFileSync(`${SKILL_DIR}/references/pipeline.md`, "utf8");
for (const needed of ["Adversarial fidelity rounds", "at least five", "The trace.", "The picture.", "The record.", "Exact specification", "no change log",
  "different AI model", "newest Astra model", "tools/read_pictures.py --check",
  "tools/read_pictures.py compare", "against the scene plan", "tools/compare_scene.py",
  "Every round starts from close-up crops", "measurement and pass test",
  "Batch fixes into one rebuild per round", "Run the readiness checks",
  "structured scene record", "View inventory matrix",
  "Part and silhouette probes", "Light probes", "require_connections"]) {
  check(pipelineRef.includes(needed), `references/pipeline.md is missing the mock-up review item "${needed}"`);
}

const conceptRef = readFileSync(`${SKILL_DIR}/references/concept.md`, "utf8");
for (const needed of ["Draw the bare frame", "tools/check_edit.py", "never overrides the master"]) {
  check(conceptRef.includes(needed), `references/concept.md is missing the bare frame item "${needed}"`);
}

// --- the technique catalogue: its rules, unique ids, and no reference to a
// technique that is not in it ------------------------------------------------
const techniquesRef = readFileSync(`${SKILL_DIR}/references/techniques.md`, "utf8");
const TECHNIQUE_STATUSES = ["use", "engine lacks it", "platform lacks it", "leave out", "author's no"];
for (const needed of ["The technique plan",
  "`leave out` has one valid reason: nothing to act on", "Switch off only at run time",
  "The scene ships with every technique of its plan on", "Lower before you switch off", "Measure on the device",
  "never from memory", "with the technique on and then off", "The frame checklist",
  "in hardware or in software", "blocks the final gate", "never proposes `author's no` for cost, time or speed"]) {
  check(techniquesRef.replace(/\s+/g, " ").includes(needed), `references/techniques.md is missing the technique plan item "${needed}"`);
}
check(scenePlanRef.includes("11. **Technique plan.**"), "references/scene-plan.md: the technique plan is not one of the plan's parts");
// The example plan sits in a fence, and its rows repeat real ids.
const techniqueIds = [...techniquesRef.replace(/^```[\s\S]*?^```/gm, "").matchAll(/^\| ([A-Z]\d{1,2}) \|/gm)].map((m) => m[1]);
const known = new Set(techniqueIds);
check(known.size === techniqueIds.length, "references/techniques.md: a technique id is used twice");
// Each letter runs from 1 without a gap, so a lost row shows.
for (const letter of new Set(techniqueIds.map((id) => id[0]))) {
  const count = techniqueIds.filter((id) => id[0] === letter).length;
  for (let n = 1; n <= count; n++) check(known.has(`${letter}${n}`), `references/techniques.md: technique ${letter}${n} has no row`);
}
// A technique is called for by a subject. A row that calls it optional, or a
// cell that weighs its cost, lets an agent drop it, and a cell with no words
// leaves the plan's author to guess.
for (const [row, id] of techniquesRef.replace(/^```[\s\S]*?^```/gm, "").matchAll(/^\| ([A-Z]\d{1,2}) \|.*$/gm)) {
  const cells = row.split("|").slice(1, -1).map((c) => c.trim());
  check(cells.length === 6 && cells.every((c) => /[a-z]/i.test(c)), `references/techniques.md: technique ${id} needs six cells with words in them`);
  check(!/\boption(al)?\b/i.test(row), `references/techniques.md: technique ${id} is marked as an option`);
  check(!/\b(budgets?|costs?|cheap(er)?|expensive|afford\w*|performance|frame rate|possible)\b/i.test(cells[3] ?? ""),
    `references/techniques.md: technique ${id} has a "Core for" cell that weighs cost`);
}
// The plan's states are listed in three files. Each list is read from its own
// place and must hold exactly the same states.
const agentsRule = readFileSync(`${root}/AGENTS.md`, "utf8").match(/^\*\*41\. [\s\S]*?(?=^\*\*42\. )/m)?.[0] ?? "";
const statusLists = {
  "references/techniques.md": [...(techniquesRef.match(/^\| Status \|[\s\S]*?\n\n/m)?.[0] ?? "").matchAll(/^\| `([^`]+)` \|/gm)].map((m) => m[1]),
  "references/scene-plan.md": (scenePlanRef.match(/\|\s+status \(([^)]*)\)/)?.[1] ?? "").split(",").map((s) => s.trim().replace(/\s+/g, " ")),
  "AGENTS.md rule 41": [...agentsRule.matchAll(/`([^`]+)`/g)].map((m) => m[1].replace(/\s+/g, " ")).filter((s) => !s.includes("/")),
};
const sameStates = (list) => [...new Set(list)].sort().join("|") === [...TECHNIQUE_STATUSES].sort().join("|");
for (const [file, list] of Object.entries(statusLists)) {
  check(sameStates(list), `${file}: lists the technique statuses "${list.join(", ")}", they are "${TECHNIQUE_STATUSES.join(", ")}"`);
}
const diagnosisRef = readFileSync(`${SKILL_DIR}/references/diagnosis.md`, "utf8");
for (const [file, text] of [["techniques", techniquesRef], ["diagnosis", diagnosisRef]]) {
  for (const [, id] of text.matchAll(/\b([LSARMGPWCEDNVFT]\d{1,2})\b/g)) {
    check(known.has(id), `references/${file}.md: names technique ${id}, which has no row`);
  }
}

// --- cross-file links resolve ----------------------------------------------
const files = [["SKILL.md", spine], ...refs.map((f) => [`references/${f}`, readFileSync(`${SKILL_DIR}/references/${f}`, "utf8")])];
const anchors = new Map(files.map(([f, t]) =>
  [f, new Set([...t.matchAll(/^#{1,6} (.+)$/gm)].map((m) => slug(m[1])))]));
for (const [file, text] of files) {
  for (const [, target, anchor] of text.matchAll(/\]\(((?:\.\.\/)?(?:references\/)?[a-zA-Z-]+\.md)?(#[a-z0-9-]+)?\)/g)) {
    let owner = file;
    if (target) {
      const base = basename(target);
      owner = base === "SKILL.md" ? "SKILL.md" : `references/${base}`;
      check(anchors.has(owner), `${file}: link to missing file ${target}`);
    }
    if (anchor && anchors.has(owner)) {
      check(anchors.get(owner).has(anchor.slice(1)), `${file}: dead anchor ${target ?? ""}${anchor}`);
    }
  }
  check(!/[—–]/.test(text), `${file}: contains an em or en dash`);

  // Prose wraps at 80. Fenced code is quoted verbatim and must not be reflowed,
  // table rows have nowhere to break, and a bare link cannot wrap at all.
  let fenced = false;
  // The frontmatter's description is one line by spec and cannot be wrapped.
  let frontmatter = text.startsWith("---\n");
  text.split("\n").forEach((line, i) => {
    if (frontmatter) { if (i > 0 && line === "---") frontmatter = false; return; }
    if (/^\s*```/.test(line)) { fenced = !fenced; return; }
    if (fenced || line.length <= 80) return;
    if (/^\s*\|/.test(line)) return;                     // table row
    if (/^\s*\[[^\]]+\]:\s*\S+$/.test(line)) return;     // link definition
    if (/^\s*\S+$/.test(line)) return;                   // one unbreakable token
    fail.push(`${file}:${i + 1}: prose line is ${line.length} columns, max 80`);
  });
}

// --- no home folder, and no owner's name outside the repository's address ---
// The skill directory and AGENTS.md are the files that travel into other
// people's tools and repositories.
const owner = JSON.parse(readFileSync(`${root}/.claude-plugin/marketplace.json`, "utf8")).owner.name.toLowerCase();
const travelling = [...filesUnder(SKILL_DIR).filter((f) => !BINARY.test(f)), `${root}/AGENTS.md`];
for (const path of travelling) {
  const text = readFileSync(path, "utf8");
  const rel = path.slice(root.length + 1);
  for (const pattern of HOME_FOLDERS) {
    const hit = text.match(pattern);
    check(!hit, `${rel}: names a home folder ("${hit?.[0]}")`);
  }
  check(!text.toLowerCase().replaceAll(`github.com/${owner}`, "").includes(owner),
    `${rel}: names the owner outside the repository's address`);
}

// --- no file is written for one project -------------------------------------
// Line breaks are joined first, so a phrase cannot hide across two lines.
for (const path of filesUnder(root).filter((f) => /\.(md|py|json)$/.test(f))) {
  const text = readFileSync(path, "utf8").replace(/\s+/g, " ");
  for (const pattern of ONE_PROJECT) {
    const hit = text.match(pattern);
    check(!hit, `${path.slice(root.length + 1)}: speaks of one project ("${hit?.[0]}"); state the general rule`);
  }
}

// --- the recommended engine stands, and its name is spelled one way ---------
// The recommendation is the owner's decision. The name is in small letters only
// in addresses, package names, code and the marketplace keyword.
const RECOMMENDATION = "[null3D](https://null3d.dev) is the recommended engine. The author's own choice of engine wins.";
for (const file of ["3d-aaa-studio/SKILL.md", "AGENTS.md", "README.md"]) {
  check(readFileSync(`${root}/${file}`, "utf8").replace(/\s+/g, " ").includes(RECOMMENDATION),
    `${file}: does not hold the sentence "${RECOMMENDATION}"`);
}
check(JSON.parse(readFileSync(`${root}/.claude-plugin/marketplace.json`, "utf8")).plugins
  .every((p) => p.description.includes("null3D, the recommended engine")), "marketplace.json: does not name null3D as the recommended engine");
for (const path of filesUnder(root).filter((f) => /\.(md|py|json)$/.test(f))) {
  const text = readFileSync(path, "utf8").replace(/^```[\s\S]*?^```/gm, "").replace(/`[^`\n]*`|https?:\/\/\S+|@null3d\/\S+|"null3d"/g, "");
  const hit = text.match(/\bnull ?3d\b/gi)?.find((name) => name !== "null3D");
  check(!hit, `${path.slice(root.length + 1)}: spells the engine "${hit}"; write null3D`);
}

// --- exactly one SKILL.md inside the skill directory ------------------------
// The Skills API and claude.ai reject an upload containing more than one, so a
// stray SKILL.md anywhere under the skill directory breaks installation there.
const nested = filesUnder(SKILL_DIR).filter((f) => basename(f) === "SKILL.md");
check(nested.length === 1, `skill directory holds ${nested.length} SKILL.md files, must hold exactly 1`);

// --- the marketplace manifest matches the repo -----------------------------
const mkt = JSON.parse(readFileSync(`${root}/.claude-plugin/marketplace.json`, "utf8"));
check(mkt.name === basename(root), `marketplace name "${mkt.name}" should match the repo directory`);
check(!/^(agent-skills|anthropic-marketplace|anthropic-plugins|claude-code-marketplace|claude-code-plugins|claude-plugins-official)$/.test(mkt.name),
  `marketplace name "${mkt.name}" is reserved`);
check(Array.isArray(mkt.plugins) && mkt.plugins.length > 0, "marketplace has no plugins");
for (const plugin of mkt.plugins ?? []) {
  for (const skill of plugin.skills ?? []) {
    check(existsSync(resolve(root, skill, "SKILL.md")), `marketplace lists ${skill}, which has no SKILL.md`);
  }
}

// --- AGENTS.md numbers its rules 1 to N -----------------------------------
// Readers cite a rule by its number, so a gap or a repeat sends them to the
// wrong rule.
const agents = readFileSync(`${root}/AGENTS.md`, "utf8");
const ruleNumbers = [...agents.matchAll(/^\*\*(\d+)\. /gm)].map((m) => Number(m[1]));
check(ruleNumbers.length > 0, "AGENTS.md: no numbered rules found");
ruleNumbers.forEach((n, i) => check(n === i + 1,
  `AGENTS.md: rule ${i + 1} is numbered ${n}; the rules must run 1 to ${ruleNumbers.length}`));

// --- no file names one of the skill's old folders ---------------------------
// The skill directory was renamed twice; a path to an old name sends a reader,
// or a script, to a folder that does not exist. The names are assembled here so
// this file does not match itself.
const STALE_FOLDERS = [["tripo3d", "blender"], ["3d-objects", "textures-aaa"]].map((p) => p.join("-"));
for (const path of filesUnder(root).filter((f) => !BINARY.test(f))) {
  const text = readFileSync(path, "utf8");
  for (const stale of STALE_FOLDERS) {
    check(!text.includes(stale), `${path.slice(root.length + 1)}: names the old folder ${stale}/`);
  }
}

// --- every threshold in the pipeline says where its number comes from ------
// The pipeline keeps one table of gates. A number with no source tag cannot be
// weighed, and an unsourced number read as published is how wrong gates last.
const SOURCES = new Set(["primary", "practitioner", "synthesis"]);
const pipeline = readFileSync(`${SKILL_DIR}/references/pipeline.md`, "utf8");
const gates = pipeline.split(/^## /m).find((part) => part.startsWith("Gates and thresholds\n"));
check(!!gates, "pipeline.md: no \"Gates and thresholds\" section");
if (gates) {
  const rows = gates.split("\n").filter((l) => /^\|/.test(l));
  const cells = (row) => row.split("|").slice(1, -1).map((c) => c.trim());
  const header = rows.length ? cells(rows[0]) : [];
  const col = header.indexOf("Source");
  const basis = header.indexOf("Basis");
  check(col >= 0 && basis >= 0, "pipeline.md: the gates table needs Basis and Source columns");
  const body = rows.slice(2);
  check(body.length > 0, "pipeline.md: the gates table has no rows");
  if (col >= 0 && basis >= 0) {
    for (const row of body) {
      const c = cells(row);
      check(c.length === header.length && SOURCES.has(c[col]),
        `pipeline.md: gate "${c[0]}" has Source "${c[col] ?? ""}"; use primary, practitioner or synthesis`);
      check(!!c[basis], `pipeline.md: gate "${c[0]}" gives no basis`);
    }
  }
}

// --- no file calls a technique optional ------------------------------------
// The three files that a reader opens first state the rule at their head, and
// a sentence that softens it anywhere undoes it.
for (const [file, text] of [["SKILL.md", spine], ["references/techniques.md", techniquesRef],
  ["README.md", readFileSync(`${root}/README.md`, "utf8")]]) {
  const head = text.replace(/^---\n[\s\S]*?\n---\n/, "").split(/^## /m)[0].replace(/\s+/g, " ");
  check(/techniques are not optional\.\*\* .*all of them wherever the scene has their subject/.test(head),
    `${file}: its head does not say that the techniques are not optional`);
}
for (const [file, text] of [["SKILL.md", spine], ...refs.map((f) => [`references/${f}`, readFileSync(`${SKILL_DIR}/references/${f}`, "utf8")]),
  ["AGENTS.md", agents], ["README.md", readFileSync(`${root}/README.md`, "utf8")]]) {
  for (const sentence of text.replace(/\s+/g, " ").split(/(?<=[.:;!?])\*{0,2} /)) {
    const softens = /\b(some|many|most) (of them )?(are|is) optional\b|\b(nice to have|(when|if) (time|the budget) (permits|allows)|techniques? can wait)\b/i.test(sentence);
    if (!softens && !(/\btechniques?\b/i.test(sentence) && /\boptional\b/i.test(sentence))) continue;
    check((!softens && /\b(no|none|never|not)\b/i.test(sentence)) || /marks a technique as optional/.test(sentence),
      `${file}: calls a technique optional: "${sentence.slice(0, 80)}"`);
  }
}

// --- claims the skill removed stay removed ----------------------------------
// Each was checked against its sources and found wrong or unsupported. A later
// edit that copies one back from an old file would bring the fault back with
// it, so the check names the reason.
const REMOVED = [
  [/\bIRE\b/, "a grey-card or cloth level in IRE, a video unit with no stated value for 18% grey"],
  [/at least one artist/i, "a blind test passed by one artist's mistake, which chance alone gives"],
  [/grain 0\.1 to 0\.2|vignette 0\.1 to 0\.3|aberration 0\.1 to 0\.2/i, "post-effect slider values, which mean different things in each engine"],
  [/same share of pixels glows/i, "bloom matched by a share of pixels"],
  [/decals per 100/i, "a decal density per area, which no studio publishes"],
  [/of the main route clear/i, "a clear share of the route, where clearances are widths"],
  [/silhouette events/i, "silhouette counts in fixed distance bands"],
  [/published starting figure/i, "1,024 px/m as a published figure"],
  [/17 MB at 1024|67 MB at 2048/i, "decoded map sizes without their GPU format"],
  [/two on a\s+phone/i, "a looser silent loading gap on phones"],
  [/Take the palette from the photo/i, "material colours sampled from a picture"],
  [/a missing item before a tone/i, "the old loop order; use framing, light, content, materials, post"],
  [/8 pixels per centimetre/i, "a fixed 8 px/cm texel floor"],
  [/strongest "game" signal/i, "uniform roughness ranked as the first fault"],
  [/default remedy for floating/i, "distance-field occlusion as Unreal's default grounding; Epic offers it as an option for moving props"],
  [/procedural material in the object's coordinates/i, "object-space procedural materials for planks and courses"],
  [/mean dE00 under 2, max under 5/i, "a colour-chart pass line stricter than a good camera"],
  [/4,000 px\/m/i, "a detail density said to hold the micro shadows"],
  [/no ambient fill/i, "no fill of any kind, which over-reads Epic"],
  [/generated or procedural (maps )?first|Materials start generated/i, "generated or procedural materials first for every class"],
  [/Real scans first for/i, "scans first for every class"],
  [/is a soft room/i, "a light-map texel size called soft without saying for what"],
];
const claimFiles = [["SKILL.md", spine], ...refs.map((f) => [`references/${f}`, readFileSync(`${SKILL_DIR}/references/${f}`, "utf8")]),
  ["AGENTS.md", agents], ["README.md", readFileSync(`${root}/README.md`, "utf8")]];
for (const [file, text] of claimFiles) {
  for (const [pattern, why] of REMOVED) {
    const hit = text.match(pattern);
    check(!hit, `${file}: brings back a removed claim ("${hit?.[0]}"): ${why}`);
  }
}

// --- a long reference opens with its sections -------------------------------
// An agent reads the head of a reference to decide where to go, so every
// reference over 100 lines lists its sections before the first one starts.
for (const name of ORDER) {
  const path = `${SKILL_DIR}/references/${name}.md`;
  if (!existsSync(path)) continue;
  const text = readFileSync(path, "utf8");
  if (lines(text) <= 100) continue;
  const head = text.split(/^## /m)[0];
  const listed = new Set([...head.matchAll(/\]\(#([a-z0-9-]+)\)/g)].map((m) => m[1]));
  for (const [, heading] of text.matchAll(/^## (.+)$/gm)) {
    check(listed.has(slug(heading)), `references/${name}.md: the section list at its head lacks "${heading}"`);
  }
}

// --- the golden set of the metric contract is complete ----------------------
// The golden pictures define the measurements, so a missing picture breaks the
// contract and fails the check.
const goldenDir = `${SKILL_DIR}/tools/golden`;
check(existsSync(`${goldenDir}/golden.json`), "tools/golden/golden.json is missing");
if (existsSync(`${goldenDir}/golden.json`)) {
  const golden = JSON.parse(readFileSync(`${goldenDir}/golden.json`, "utf8"));
  check((golden.pictures ?? []).length > 0, "tools/golden/golden.json lists no pictures");
  for (const p of golden.pictures ?? []) {
    check(existsSync(`${goldenDir}/${p.file}`), `tools/golden/${p.file} is listed but missing`);
  }
}

if (fail.length) {
  console.error(`FAIL (${fail.length})`);
  for (const f of fail) console.error(`  - ${f}`);
  process.exit(1);
}
console.log("OK: frontmatter, references, tools, links, manifest, scrubbing, wording for any project, recommended engine, rule numbers, folder names, " +
  "gate sources, removed claims, section lists and the golden set all valid");
