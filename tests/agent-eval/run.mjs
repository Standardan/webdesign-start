#!/usr/bin/env node
// Agent evaluation for webdesign-start: run a fresh Claude Code agent per scenario in a disposable
// workspace with only the tracked skill installed, then grade what it actually did.
//
//   node tests/agent-eval/run.mjs                         cheap scenarios
//   node tests/agent-eval/run.mjs --all                   include the heavy full-site build
//   node tests/agent-eval/run.mjs --scenarios prompt-only,audit-only --model sonnet --budget 3
//
// Options: --out DIR (transcripts and summary; default a new temp folder), --keep (keep workspaces),
// --timeout MINUTES (default 25), --claude PATH, --python LAUNCHER.
// Needs a signed-in Claude Code CLI (run `claude`, then /login) or ANTHROPIC_API_KEY.
// The agent may run shell commands inside its workspace (acceptEdits plus the tool list below);
// that is the same trust as an ordinary session. Every scenario spends real tokens, capped by --budget.

import { spawn, spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { expandScenarios, grade, parseTranscript } from "./grade.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const repo = resolve(here, "..", "..");
const TOOLS = ["Skill", "Read", "Write", "Edit", "Glob", "Grep", "Bash", "PowerShell", "Task", "WebFetch", "WebSearch"];

const args = process.argv.slice(2);
const opt = (name, fallback) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 ? args[i + 1] : fallback;
};
const flag = (name) => args.includes(`--${name}`);

const all = expandScenarios(JSON.parse(readFileSync(join(here, "scenarios.json"), "utf8")));
const wanted = opt("scenarios")?.split(",").map((s) => s.trim()).filter(Boolean);
const scenarios = wanted ? all.filter((s) => wanted.includes(s.id)) : all.filter((s) => flag("all") || !s.heavy);
if (wanted && scenarios.length !== wanted.length) {
  console.error(`Unknown scenario in --scenarios. Known: ${all.map((s) => s.id).join(", ")}`);
  process.exit(2);
}
const out = resolve(opt("out", mkdtempSync(join(tmpdir(), "webdesign-eval-results-"))));
mkdirSync(out, { recursive: true });
const claude = opt("claude", "claude");
const timeoutMs = Number(opt("timeout", "25")) * 60_000;
const python = opt("python", process.platform === "win32" ? "python" : "python3");

const sha256 = (path) => createHash("sha256").update(readFileSync(path)).digest("hex");

function installSkill(workspace) {
  // Tracked files only, like a clone: ignored private material never reaches the agent.
  const listed = spawnSync("git", ["ls-files", "-z", "webdesign-start"], { cwd: repo, encoding: "utf8" });
  if (listed.status !== 0) throw new Error(`git ls-files failed: ${listed.stderr}`);
  for (const rel of listed.stdout.split("\0").filter(Boolean)) {
    const dest = join(workspace, ".claude", "skills", rel);
    mkdirSync(dirname(dest), { recursive: true });
    cpSync(join(repo, rel), dest);
  }
}

function runAgent(scenario, workspace) {
  const cliArgs = [
    "-p", "--output-format", "stream-json", "--verbose",
    "--setting-sources", "project", "--no-session-persistence",
    "--permission-mode", "acceptEdits",
    "--max-budget-usd", String(opt("budget", scenario.heavy ? "12" : "4")),
    "--allowedTools", ...TOOLS,
  ];
  const model = opt("model");
  if (model) cliArgs.push("--model", model);
  return new Promise((done) => {
    // No shell, and the prompt goes over stdin, so no text is ever parsed by a shell.
    const child = spawn(claude, cliArgs, { cwd: workspace, env: process.env });
    let stdout = "";
    let stderr = "";
    const timer = setTimeout(() => { stderr += "\n[eval] timed out\n"; child.kill(); }, timeoutMs);
    child.stdout.on("data", (d) => { stdout += d; });
    child.stderr.on("data", (d) => { stderr += d; });
    child.on("error", (err) => {
      clearTimeout(timer);
      console.error(`Could not start '${claude}' (${err.code}). Pass the executable with --claude PATH (on Windows, the claude.exe path from 'where claude').`);
      process.exit(2);
    });
    child.on("close", (code) => { clearTimeout(timer); done({ code, stdout, stderr }); });
    child.stdin.end(scenario.prompt);
  });
}

function observe(scenario, workspace, before) {
  const paths = new Set([...(scenario.expect.files?.exist ?? []), ...(scenario.expect.files?.absent ?? []),
    ...(scenario.expect.files?.unchanged ?? [])]);
  const files = {};
  for (const p of paths) {
    const full = join(workspace, p);
    files[p] = existsSync(full) ? { exists: true, sha256: sha256(full) } : { exists: false };
  }
  let runCheck = null;
  if (scenario.expect.runCheck) {
    const script = join(workspace, ".claude", "skills", "webdesign-start", "scripts", "run_check.py");
    const [cmd, ...pre] = python.split(" ");
    const r = spawnSync(cmd, [...pre, script, "check", "--project", workspace], { encoding: "utf8" });
    runCheck = { code: r.status, output: `${r.stdout}${r.stderr}` };
  }
  return { workspace, files, before, runCheck };
}

const results = [];
for (const scenario of scenarios) {
  const workspace = mkdtempSync(join(tmpdir(), `webdesign-eval-${scenario.id}-`));
  installSkill(workspace);
  if (scenario.fixture) cpSync(join(here, "fixtures", scenario.fixture), workspace, { recursive: true });
  const before = {};
  for (const p of scenario.expect.files?.unchanged ?? []) {
    if (existsSync(join(workspace, p))) before[p] = sha256(join(workspace, p));
  }
  process.stderr.write(`[eval] ${scenario.id}: running in ${workspace}\n`);
  const run = await runAgent(scenario, workspace);
  writeFileSync(join(out, `${scenario.id}.jsonl`), run.stdout);
  writeFileSync(join(out, `${scenario.id}.stderr.txt`), run.stderr);
  const transcript = parseTranscript(run.stdout);
  if (/Failed to authenticate|Invalid API key|Please run \/login|not logged in/i.test(`${transcript.finalText}\n${run.stderr}`)) {
    if (!flag("keep")) rmSync(workspace, { recursive: true, force: true });
    console.error("Claude Code is not signed in. Run `claude` and then /login (or set ANTHROPIC_API_KEY), then rerun.");
    process.exit(3);
  }
  const verdict = grade(transcript, scenario, observe(scenario, workspace, before));
  results.push(verdict);
  if (!flag("keep")) rmSync(workspace, { recursive: true, force: true });
  console.log(`\n${verdict.passed ? "PASS" : "FAIL"}  ${scenario.id}  (${verdict.metrics.calls} calls, ` +
    `$${verdict.metrics.costUsd ?? "?"}, ${verdict.metrics.inputTokens} in / ${verdict.metrics.outputTokens} out tokens)`);
  for (const c of verdict.checks) console.log(`  ${c.passed ? "ok  " : "FAIL"} ${c.id}${c.detail ? `  ${c.detail}` : ""}`);
}

writeFileSync(join(out, "summary.json"), `${JSON.stringify(results, null, 2)}\n`);
const failed = results.filter((r) => !r.passed).length;
console.log(`\n${results.length - failed}/${results.length} scenarios passed. Transcripts and summary: ${out}`);
process.exit(failed ? 1 : 0);
