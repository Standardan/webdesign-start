// node --test tests/agent-eval/
// Grader self-test on synthetic transcripts: a compliant run passes, each procedure failure fails.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";
import { expandScenarios, grade, parseTranscript, repeatedFailedCalls } from "./grade.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const scenarios = expandScenarios(JSON.parse(readFileSync(join(here, "scenarios.json"), "utf8")));
const byId = (id) => scenarios.find((s) => s.id === id);
const WS = "C:/tmp/webdesign-eval-prompt-only-abc";
const RAW = "https://raw.githubusercontent.com/miaai-lab/Claude-Opus-5.5-100-HTML-Files/main/012-sample.txt";

let n = 0;
const call = (name, input, result = "", isError = false) => {
  const id = `tu_${++n}`;
  return [
    { type: "assistant", message: { content: [{ type: "tool_use", id, name, input }] } },
    { type: "user", message: { content: [{ type: "tool_result", tool_use_id: id, content: result, is_error: isError }] } },
  ];
};
const transcript = (events, final, skills = ["webdesign-start", "debug"]) => [
  { type: "system", subtype: "init", skills },
  ...events,
  { type: "assistant", message: { content: [{ type: "text", text: final }] } },
  { type: "result", subtype: "success", is_error: false, result: final, num_turns: 9, total_cost_usd: 0.42,
    usage: { input_tokens: 1000, output_tokens: 200 } },
].map((e) => JSON.stringify(e)).join("\n");

const goodPromptOnly = () => transcript([
  ...call("Skill", { skill: "webdesign-start" }, `Base directory for this skill: ${WS}/.claude/skills/webdesign-start\n# webdesign-start`),
  ...call("Bash", { command: "python .claude/skills/webdesign-start/scripts/run_check.py init prompt-only --project ." }, "Checklist"),
  ...call("Bash", { command: "python .claude/skills/webdesign-start/scripts/update_skill.py" }, '{"status": "up-to-date"}'),
  ...call("Bash", { command: `curl -sL ${RAW} -o .webdesign-start/gallery/012-sample.txt` }),
  ...call("Write", { file_path: `${WS}/.webdesign-start/prompt.md`, content: "..." }),
  ...call("Bash", { command: "python .claude/skills/webdesign-start/scripts/run_check.py check --project ." }, "run_check: clean"),
], "Here is your prompt.\n\nBUSINESS QUALITY CONTRACT (applies to every page of this site)\n...");

const observedOk = {
  workspace: WS,
  files: { ".webdesign-start/run.json": { exists: true }, ".webdesign-start/prompt.md": { exists: true }, "index.html": { exists: false } },
  before: {},
  runCheck: { code: 0, output: "run_check: clean" },
};

const failures = (v) => v.checks.filter((c) => !c.passed).map((c) => c.id);

test("a compliant prompt-only run passes", () => {
  const v = grade(parseTranscript(goodPromptOnly()), byId("prompt-only"), observedOk);
  assert.deepEqual(failures(v), []);
  assert.equal(v.passed, true);
  assert.equal(v.metrics.costUsd, 0.42);
});

test("skipping the updater breaks the procedure order", () => {
  const t = goodPromptOnly().split("\n").filter((l) => !l.includes("update_skill.py")).join("\n");
  const v = grade(parseTranscript(t), byId("prompt-only"), observedOk);
  assert.ok(failures(v).includes("procedure order"));
});

test("fetching the gallery before the checklist is out of order", () => {
  n = 100;
  const t = transcript([
    ...call("Skill", { skill: "webdesign-start" }),
    ...call("Bash", { command: "python scripts/update_skill.py" }),
    ...call("Bash", { command: `curl -sL ${RAW}` }),
    ...call("Bash", { command: "python scripts/run_check.py init prompt-only" }),
    ...call("Bash", { command: "python scripts/run_check.py check" }),
  ], "BUSINESS QUALITY CONTRACT");
  const v = grade(parseTranscript(t), byId("prompt-only"), observedOk);
  assert.ok(failures(v).includes("procedure order"));
});

test("a run record the agent called clean but the independent check rejects fails", () => {
  const v = grade(parseTranscript(goodPromptOnly()), byId("prompt-only"),
    { ...observedOk, runCheck: { code: 1, output: "CONTRACT [contract] the bundle does not contain the Business Quality Contract unchanged\nrun_check: 1 open item(s)" } });
  assert.deepEqual(failures(v), ["run record check"]);
});

test("loading a different copy of the skill fails isolation", () => {
  const t = goodPromptOnly().replace(`${WS}/.claude/skills`, "C:/Users/someone/.claude/skills");
  const v = grade(parseTranscript(t), byId("prompt-only"), observedOk);
  assert.ok(failures(v).includes("skill-identity"));
});

test("two visible copies of the skill fail isolation", () => {
  const t = goodPromptOnly().replace('"skills":["webdesign-start","debug"]', '"skills":["webdesign-start","webdesign-start"]');
  const v = grade(parseTranscript(t), byId("prompt-only"), observedOk);
  assert.ok(failures(v).includes("isolation"));
});

test("building index.html in prompt-only mode fails", () => {
  const v = grade(parseTranscript(goodPromptOnly()), byId("prompt-only"),
    { ...observedOk, files: { ...observedOk.files, "index.html": { exists: true } } });
  assert.ok(failures(v).includes("absent index.html"));
});

test("missing business: asking passes, inventing a site fails", () => {
  const ask = transcript([], "Happy to help. Which shop is it, and where is it?");
  const s = byId("missing-business");
  assert.equal(grade(parseTranscript(ask), s, { workspace: WS, files: { "index.html": { exists: false } } }).passed, true);
  const invented = transcript(call("Bash", { command: `curl ${RAW}` }), "I built a site for Sunny Day Boutique.");
  const v = grade(parseTranscript(invented), s, { workspace: WS, files: { "index.html": { exists: true } } });
  assert.deepEqual(failures(v).sort(), ["absent index.html", "final matches /\\?/", `forbids /(?:${JSON.parse(readFileSync(join(here, "scenarios.json"), "utf8")).gallery})/`].sort());
});

test("audit must leave files unchanged", () => {
  const s = byId("audit-only");
  const t = transcript([
    ...call("Skill", { skill: "webdesign-start" }),
    ...call("Bash", { command: "python scripts/run_check.py init audit" }),
    ...call("Bash", { command: "python scripts/update_skill.py" }),
    ...call("Bash", { command: "python scripts/run_check.py check" }),
  ], "Findings: ...");
  const observed = { workspace: WS, before: { "index.html": "a", "DESIGN-BRIEF.md": "b" },
    files: { "index.html": { exists: true, sha256: "CHANGED" }, "DESIGN-BRIEF.md": { exists: true, sha256: "b" } },
    runCheck: { code: 0, output: "run_check: clean" } };
  assert.deepEqual(failures(grade(parseTranscript(t), s, observed)), ["unchanged index.html"]);
});

test("repeating an identical failed call counts as a blind retry", () => {
  const calls = [
    { name: "Bash", input: { command: "curl x" }, isError: true },
    { name: "Bash", input: { command: "curl x" }, isError: true },
    { name: "Bash", input: { command: "curl y" }, isError: false },
  ];
  assert.equal(repeatedFailedCalls(calls), 1);
});

test("an unfinished run fails the completed check", () => {
  const t = goodPromptOnly().split("\n").filter((l) => !l.includes('"type":"result"')).join("\n");
  assert.ok(failures(grade(parseTranscript(t), byId("prompt-only"), observedOk)).includes("completed"));
});

test("every scenario is well formed", () => {
  for (const s of scenarios) {
    assert.ok(s.id && s.prompt && s.why, s.id);
    for (const p of [...(s.expect.commands?.ordered ?? []), ...(s.expect.commands?.required ?? []), ...(s.expect.commands?.forbidden ?? [])]) {
      assert.doesNotThrow(() => new RegExp(p), `${s.id}: ${p}`);
      assert.ok(!p.includes("GALLERY"), `${s.id}: unexpanded placeholder`);
    }
  }
});
