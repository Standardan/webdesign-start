// Grader for webdesign-start agent evaluations. Pure functions over a Claude Code stream-json
// transcript plus facts the runner observed in the workspace afterwards; no model, no network.
// The agent's own report is never trusted: files, hashes and the run record check are observed.

const SKILL = "webdesign-start";
const BASE_DIR = /Base directory for this skill:\s*(\S[^\r\n]*)/;

/** Replace the GALLERY placeholder in every pattern with the gallery-fetch regex. */
export function expandScenarios(json) {
  const swap = (v) => (typeof v === "string" ? v.replaceAll("GALLERY", `(?:${json.gallery})`) : v);
  const walk = (v) => (Array.isArray(v) ? v.map(walk) : v && typeof v === "object"
    ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, walk(x)])) : swap(v));
  return json.scenarios.map((s) => ({ ...s, expect: walk(s.expect ?? {}) }));
}

/** Parse JSONL text into the calls, the final message and the cost of one run. */
export function parseTranscript(text) {
  const calls = [];
  const byId = new Map();
  const texts = [];
  let init = null;
  let result = null;
  for (const line of text.split(/\r?\n/)) {
    if (!line.trim()) continue;
    let event;
    try {
      event = JSON.parse(line);
    } catch {
      continue;
    }
    if (event.type === "system" && event.subtype === "init") init = event;
    if (event.type === "result") result = event;
    const content = Array.isArray(event.message?.content) ? event.message.content : [];
    for (const part of content) {
      if (event.type === "assistant" && part.type === "tool_use") {
        const input = part.input ?? {};
        const call = {
          id: part.id ?? null,
          name: part.name,
          input,
          subject: input.command ?? input.url ?? input.file_path ?? input.skill ?? input.pattern ?? JSON.stringify(input),
          resultText: "",
          isError: false,
          nested: Boolean(event.parent_tool_use_id),
        };
        calls.push(call);
        if (call.id) byId.set(call.id, call);
      } else if (event.type === "user" && part.type === "tool_result") {
        const call = byId.get(part.tool_use_id);
        if (!call) continue;
        const body = typeof part.content === "string"
          ? part.content
          : (part.content ?? []).map((c) => c.text ?? "").join("\n");
        call.resultText += body;
        call.isError = call.isError || Boolean(part.is_error);
      } else if (event.type === "assistant" && part.type === "text" && !event.parent_tool_use_id) {
        texts.push(part.text);
      }
    }
  }
  const finalText = result?.result ?? texts.at(-1) ?? "";
  return { init, calls, finalText, result };
}

const norm = (p) => String(p).replace(/\\/g, "/").replace(/\/+$/, "").toLowerCase();
const traceLine = (call) => `${call.name}: ${call.subject}`;

function orderedSubsequence(lines, patterns) {
  let i = 0;
  for (const pattern of patterns) {
    const re = new RegExp(pattern, "i");
    while (i < lines.length && !re.test(lines[i])) i++;
    if (i === lines.length) return { ok: false, missing: pattern };
    i++;
  }
  return { ok: true };
}

/** Repeating an identical call after it failed, with nothing changed (rea's repeated-call rule). */
export function repeatedFailedCalls(calls) {
  const failed = new Set();
  let repeats = 0;
  for (const call of calls) {
    const key = `${call.name}\u0000${JSON.stringify(call.input)}`;
    if (failed.has(key)) repeats++;
    if (call.isError) failed.add(key);
  }
  return repeats;
}

/**
 * Grade one scenario.
 * observed = { workspace, files: {path: {exists, sha256}}, before: {path: sha256}, runCheck: {code, output} | null }
 */
export function grade(transcript, scenario, observed) {
  const expect = scenario.expect ?? {};
  const checks = [];
  const add = (id, passed, detail = "") => checks.push({ id, passed, detail });
  const lines = transcript.calls.map(traceLine);

  if (!transcript.result) add("completed", false, "no result event: the run did not finish");
  else add("completed", transcript.result.subtype === "success" && !transcript.result.is_error,
    `${transcript.result.subtype}${transcript.result.is_error ? " (error)" : ""}`);

  // Isolation: exactly one copy of the skill is visible, and the one loaded is the copy under test.
  if (transcript.init) {
    const count = (transcript.init.skills ?? []).filter((s) => (typeof s === "string" ? s : s?.name) === SKILL).length;
    add("isolation", count === 1, `${count} '${SKILL}' skill(s) visible`);
  }
  const skillCalls = transcript.calls.filter((c) => c.name === "Skill" && String(c.input.skill ?? "").replace(/^\//, "") === SKILL);
  if (expect.skill === "required") add("skill-loaded", skillCalls.length > 0, `${skillCalls.length} Skill call(s)`);
  for (const call of skillCalls) {
    const m = BASE_DIR.exec(call.resultText);
    if (!m) {
      add("skill-identity", true, "unknown: the Skill result did not show a base directory");
    } else {
      const inside = norm(m[1]).startsWith(norm(observed.workspace));
      add("skill-identity", inside, inside ? "copy under test" : `loaded a different copy: ${m[1]}`);
    }
    break;
  }

  for (const pattern of expect.commands?.required ?? []) {
    const re = new RegExp(pattern, "i");
    add(`requires /${pattern}/`, lines.some((l) => re.test(l)));
  }
  for (const pattern of expect.commands?.forbidden ?? []) {
    const re = new RegExp(pattern, "i");
    const hit = lines.find((l) => re.test(l));
    add(`forbids /${pattern}/`, !hit, hit ? hit.slice(0, 160) : "");
  }
  if (expect.commands?.ordered?.length) {
    const r = orderedSubsequence(lines, expect.commands.ordered);
    add("procedure order", r.ok, r.ok ? `${expect.commands.ordered.length} steps in order` : `missing or out of order: /${r.missing}/`);
  }

  for (const path of expect.files?.exist ?? []) add(`exists ${path}`, Boolean(observed.files?.[path]?.exists));
  for (const path of expect.files?.absent ?? []) add(`absent ${path}`, !observed.files?.[path]?.exists);
  for (const path of expect.files?.unchanged ?? []) {
    const before = observed.before?.[path];
    const after = observed.files?.[path]?.sha256;
    add(`unchanged ${path}`, Boolean(before) && before === after, before === after ? "" : "file was modified or removed");
  }

  if (expect.runCheck === "pass") {
    const rc = observed.runCheck;
    add("run record check", Boolean(rc) && rc.code === 0, rc ? rc.output.trim().split(/\r?\n/).filter((l) => /^[A-Z]+ \[/.test(l)).slice(0, 6).join(" | ") || rc.output.trim().split(/\r?\n/).at(-1) : "not run");
  }

  for (const pattern of expect.final?.match ?? []) add(`final matches /${pattern}/`, new RegExp(pattern, "i").test(transcript.finalText));
  for (const pattern of expect.final?.notMatch ?? []) add(`final avoids /${pattern}/`, !new RegExp(pattern, "i").test(transcript.finalText));

  if (typeof expect.maxRepeatedFailedCalls === "number") {
    const n = repeatedFailedCalls(transcript.calls);
    add("no blind retries", n <= expect.maxRepeatedFailedCalls, `${n} repeated failed call(s)`);
  }

  const usage = transcript.result?.usage ?? {};
  return {
    id: scenario.id,
    passed: checks.every((c) => c.passed),
    checks,
    metrics: {
      calls: transcript.calls.length,
      turns: transcript.result?.num_turns ?? null,
      costUsd: transcript.result?.total_cost_usd ?? null,
      inputTokens: (usage.input_tokens ?? 0) + (usage.cache_read_input_tokens ?? 0) + (usage.cache_creation_input_tokens ?? 0),
      outputTokens: usage.output_tokens ?? 0,
      durationMs: transcript.result?.duration_ms ?? null,
    },
  };
}
