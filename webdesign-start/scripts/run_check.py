#!/usr/bin/env python3
"""Run record for webdesign-start: the checklist at the start and the receipt check at the end.

Procedures hold because every step leaves evidence that this script checks, not because the
steps are remembered. Standard library only.

  python run_check.py init <route> --project DIR    write DIR/.webdesign-start/run.json and print the checklist
  python run_check.py check --project DIR           check every step; exit 0 only when nothing is open
  python run_check.py check --project DIR --through contract
                                                    check the steps up to and including one step (pre-build gate)

Routes: preview, client, small-change, audit, prompt-only.

Finding codes: JSON STATUS OPEN NOTE SKIP EVIDENCE UPDATE FACTS GALLERY PARAGRAPH CONTRACT BUILD
CHECKS SHOT APPROVAL AUDITS RUBRIC DEFECT FINAL. A clean result means every receipt exists and
agrees with the rules; it does not judge taste.
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
RECORD_DIR = ".webdesign-start"
RECORD_NAME = "run.json"

ROUTES: dict[str, list[str]] = {
    "preview": ["update", "facts", "primary_action", "gallery", "paragraph", "contract",
                "build", "first_pass", "objective_check"],
    "client": ["update", "discovery", "facts", "primary_action", "gallery", "paragraph", "contract",
               "approval", "first_frame", "build", "polish", "review", "ledger"],
    "small-change": ["update", "read_context", "change", "review_slice"],
    "audit": ["update", "audit_findings"],
    "prompt-only": ["update", "facts", "primary_action", "gallery", "paragraph", "delivery"],
}

STEP_HELP = {
    "update": "run scripts/update_skill.py; paste its JSON line into 'output'",
    "discovery": "short interview done; summary in 'note'",
    "facts": "every fact in top-level 'facts' has a source; unconfirmed items go in 'unknowns'",
    "primary_action": "the primary action and why, in 'value'",
    "gallery": "2-3 'picks'; save each fetched prompt text to a file and give its 'path'",
    "paragraph": "write the paragraph to 'path' (default .webdesign-start/paragraph.md)",
    "contract": "write the builder bundle (paragraph + unchanged contract + facts + build line) to 'path'",
    "approval": "the user's approval in their own words, in 'quote'",
    "first_frame": "'screenshots' of the first frame, and the user's 'quote' or 'waived': true",
    "build": "the built 'files' and 'builder' (fresh or self)",
    "first_pass": "all nine first-pass 'checks' from build-standards.md with result and evidence",
    "objective_check": "'screenshots' at 1440x900 and 390x844 and the six preview 'checks' from review.md",
    "polish": "'audits': output files of copy_audit.js, layout_audit.js and page_audit.js",
    "review": "'screenshots' and the eight 'rubric' verdicts from review.md",
    "ledger": "the ledger entry path in 'evidence'",
    "read_context": "where the site's language came from, in 'source' (the brief or the code)",
    "change": "the changed 'files'",
    "review_slice": "'screenshots' of the changed surface at 1440x900 and 390x844",
    "audit_findings": "'screenshots' and the 'findings' list; no project file changed",
    "delivery": "the delivered prompt saved to 'path' (paragraph + contract + build line + review line)",
}

FIRST_PASS = ["fonts", "overflow", "phone_first_screen", "small_text", "facts_trace", "assets_note",
              "drawn_art", "links_controls", "tokens_motion"]
PREVIEW_CHECKS = ["facts", "rights", "assets", "layout", "function", "access"]
RUBRIC = ["composition", "typography", "spacing", "imagery_color", "coherence", "detail",
          "interaction_states", "mobile"]
AUDIT_SCRIPTS = ["copy_audit", "layout_audit", "page_audit"]
GALLERY_MARKERS = [r"^=== PROMPT", r"^=== DESCRIPTION ===", r"^=== MAJOR VISUAL TECHNIQUES ==="]
STATUSES = {"pending", "done", "skipped", "unverified", "failed"}
CHECK_RESULTS = {"pass", "fail", "unverified"}
VAGUE_SOURCES = {"", "assumed", "assumption", "guess", "guessed", "unknown", "typical", "likely", "inferred"}
SCALES = (1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0)


def canonical_contract() -> str:
    text = (SKILL_DIR / "references" / "creative-direction.md").read_text(encoding="utf-8")
    match = re.search(r"```text\n(BUSINESS QUALITY CONTRACT.*?)```", text, re.S)
    if not match:
        raise SystemExit("run_check: cannot find the fixed contract in references/creative-direction.md")
    return normalize(match.group(1))


def normalize(text: str) -> str:
    return "\n".join(line.rstrip() for line in text.replace("\r\n", "\n").strip().split("\n"))


def image_size(path: Path) -> tuple[int, int] | None:
    data = path.read_bytes()[:65536]
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        return struct.unpack(">II", data[16:24])
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            length = struct.unpack(">H", data[i + 2:i + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                return w, h
            i += 2 + length
    return None


def matches_viewport(size: tuple[int, int], viewport: str) -> bool:
    vw, vh = (int(v) for v in viewport.lower().split("x"))
    w, h = size
    return any(abs(w - vw * s) <= 2 and h >= vh * s - 2 for s in SCALES)


class Checker:
    def __init__(self, project: Path, record: dict):
        self.project = project
        self.record = record
        self.findings: list[str] = []
        self.rows: list[tuple[str, str, str]] = []

    def find(self, code: str, step: str, text: str) -> None:
        self.findings.append(f"{code} [{step}] {text}")

    def path(self, value: str) -> Path:
        p = Path(value)
        return p if p.is_absolute() else self.project / p

    def existing(self, step: str, value: object, what: str) -> Path | None:
        if not isinstance(value, str) or not value.strip():
            self.find("EVIDENCE", step, f"{what} is missing")
            return None
        p = self.path(value)
        if not p.is_file():
            self.find("EVIDENCE", step, f"{what} '{value}' does not exist")
            return None
        return p

    def screenshots(self, step: str, entry: dict, required: tuple[str, ...] = ("1440x900", "390x844")) -> str:
        shots = entry.get("screenshots") or []
        seen = set()
        for shot in shots if isinstance(shots, list) else []:
            if not isinstance(shot, dict):
                continue
            p = self.existing(step, shot.get("path"), "screenshot")
            viewport = str(shot.get("viewport", ""))
            if p is None or not re.fullmatch(r"\d+x\d+", viewport):
                if p is not None:
                    self.find("SHOT", step, f"screenshot '{shot.get('path')}' needs a 'viewport' like 1440x900")
                continue
            size = image_size(p)
            if size is None:
                self.find("SHOT", step, f"'{shot.get('path')}' is not a PNG or JPEG, so its size cannot be verified")
            elif not matches_viewport(size, viewport):
                self.find("SHOT", step, f"'{shot.get('path')}' is {size[0]}x{size[1]}, not a capture of {viewport}")
            else:
                seen.add(viewport)
        missing = [v for v in required if v not in seen]
        if missing:
            self.find("SHOT", step, f"no verified screenshot at {', '.join(missing)}")
        return f"{len(seen)} verified size(s)"

    def checks(self, step: str, entry: dict, names: list[str], key: str = "checks") -> str:
        results = entry.get(key) or {}
        counts = {"pass": 0, "fail": 0, "unverified": 0}
        for name in names:
            item = results.get(name) if isinstance(results, dict) else None
            if not isinstance(item, dict) or item.get("result") not in CHECK_RESULTS:
                self.find("CHECKS", step, f"check '{name}' has no result (pass, fail or unverified)")
                continue
            counts[item["result"]] += 1
            if not str(item.get("evidence", "")).strip():
                self.find("CHECKS", step, f"check '{name}' has no evidence")
            if item["result"] == "fail":
                self.find("CHECKS", step, f"check '{name}' failed: fix it or record a defect and finish as unresolved")
        return f"{counts['pass']} pass, {counts['fail']} fail, {counts['unverified']} unverified"

    # Step validators return a short detail for the table.
    def v_update(self, step, e):
        out = str(e.get("output", "")).strip()
        try:
            status = json.loads(out.splitlines()[-1])["status"] if out else None
        except (ValueError, KeyError, TypeError, IndexError):
            status = None
        if status not in {"updated", "up-to-date", "error"}:
            self.find("UPDATE", step, "'output' must be the updater's JSON line, e.g. {\"status\": \"up-to-date\", ...}")
            return "no updater output"
        if status == "error":
            self.find("UPDATE", step, "the updater reported error: mark this step unverified with the reason")
        return status

    def v_facts(self, step, e):
        facts = self.record.get("facts")
        unknowns = self.record.get("unknowns")
        if not isinstance(facts, list) or not facts:
            self.find("FACTS", step, "top-level 'facts' is empty")
            facts = []
        if not isinstance(unknowns, list):
            self.find("FACTS", step, "top-level 'unknowns' must be a list (an empty list is fine)")
        for i, f in enumerate(facts):
            if not isinstance(f, dict) or not str(f.get("fact", "")).strip():
                self.find("FACTS", step, f"facts[{i}] has no 'fact'")
            elif str(f.get("source", "")).strip().lower() in VAGUE_SOURCES:
                self.find("FACTS", step, f"'{f['fact']}' has no real source: move it to 'unknowns' or name where it came from")
        return f"{len(facts)} facts, {len(unknowns) if isinstance(unknowns, list) else '?'} unknowns"

    def v_primary_action(self, step, e):
        if not str(e.get("value", "")).strip():
            self.find("EVIDENCE", step, "'value' (the primary action and why) is empty")
        return str(e.get("value", ""))[:40]

    def v_gallery(self, step, e):
        picks = e.get("picks") or []
        if not isinstance(picks, list) or not 2 <= len(picks) <= 3:
            self.find("GALLERY", step, "pick two or three gallery pages")
            return f"{len(picks) if isinstance(picks, list) else 0} picks"
        sources = []
        for pick in picks:
            page, source = str(pick.get("page", "")), pick.get("source")
            sources.append(source)
            if not re.match(r"^\d{3}", page):
                self.find("GALLERY", step, f"pick '{page}' should start with its three-digit gallery number")
            if source in {"mirror", "raw"}:
                p = self.existing(step, pick.get("path"), f"saved prompt text for {page}")
                if p is not None:
                    text = p.read_text(encoding="utf-8", errors="replace")
                    # A wrong page number saves a 14-byte "404: Not Found" without any curl error.
                    missing = [m for m in GALLERY_MARKERS if not re.search(m, text, re.M)]
                    if len(text) < 1000 or missing:
                        self.find("GALLERY", step, f"'{pick.get('path')}' is not a full gallery prompt file "
                                  f"({len(text)} bytes; missing {', '.join(x.strip('^') for x in missing) or 'nothing'}): check the page number and fetch again")
                    else:
                        pick["_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()[:12]
            elif source == "summary":
                if not str(pick.get("reason", "")).strip():
                    self.find("GALLERY", step, f"{page} uses the one-line summary: say why the mirror and the raw link both failed")
            else:
                self.find("GALLERY", step, f"{page} 'source' must be mirror, raw or summary")
        return ", ".join(f"{p.get('page', '?')[:3]}:{s}" for p, s in zip(picks, sources))

    def v_paragraph(self, step, e):
        p = self.existing(step, e.get("path", f"{RECORD_DIR}/paragraph.md"), "paragraph file")
        if p is None:
            return "missing"
        text = p.read_text(encoding="utf-8")
        body = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))
        words = len(re.findall(r"\S+", body))
        pages = int(self.record.get("pages", 1) or 1)
        if pages == 1 and not 150 <= words <= 250:
            self.find("PARAGRAPH", step, f"{words} words: one page needs one paragraph of 150 to 250 words")
        if len(set(re.findall(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b", body))) < 3:
            self.find("PARAGRAPH", step, "fewer than three hex colours: every colour is a named thing with a hex and a job")
        if not re.search(r"[\"“][^\"”]{2,}[\"”]", body):
            self.find("PARAGRAPH", step, "no quoted name: open with the verb and the business's quoted name")
        return f"{words} words"

    def v_contract(self, step, e):
        p = self.existing(step, e.get("path", f"{RECORD_DIR}/bundle.md"), "builder bundle")
        if p is None:
            return "missing"
        bundle = normalize(p.read_text(encoding="utf-8"))
        if canonical_contract() not in bundle:
            self.find("CONTRACT", step, "the bundle does not contain the Business Quality Contract unchanged")
        para = self.record.get("steps", {}).get("paragraph", {}).get("path", f"{RECORD_DIR}/paragraph.md")
        pp = self.path(para)
        if pp.is_file():
            first = normalize(pp.read_text(encoding="utf-8"))
            first = next((l for l in first.split("\n") if l and not l.startswith("#")), "")[:80]
            if first and first not in bundle:
                self.find("CONTRACT", step, "the bundle does not contain the approved paragraph")
        return "contract intact" if not any(f.startswith("CONTRACT") for f in self.findings) else "changed"

    def v_files(self, step, e):
        files = e.get("files") or []
        if not files:
            self.find("BUILD", step, "'files' is empty")
        for f in files:
            self.existing(step, f, "built file")
        if step == "build" and e.get("builder") not in {"fresh", "self"}:
            self.find("BUILD", step, "'builder' must be fresh (a new context got only the bundle) or self")
        return f"{len(files)} file(s), builder={e.get('builder', '-')}" if step == "build" else f"{len(files)} file(s)"

    def v_first_pass(self, step, e):
        return self.checks(step, e, FIRST_PASS)

    def v_objective_check(self, step, e):
        return self.screenshots(step, e) + "; " + self.checks(step, e, PREVIEW_CHECKS)

    def v_approval(self, step, e):
        if not str(e.get("quote", "")).strip():
            self.find("APPROVAL", step, "quote the user's approval in their own words")
        return "quoted" if e.get("quote") else "none"

    def v_first_frame(self, step, e):
        detail = self.screenshots(step, e)
        if not e.get("waived") and not str(e.get("quote", "")).strip():
            self.find("APPROVAL", step, "quote the user's reaction, or set 'waived': true if they waived the checkpoint")
        return detail

    def v_polish(self, step, e):
        audits = e.get("audits") or {}
        for name in AUDIT_SCRIPTS:
            value = audits.get(name) if isinstance(audits, dict) else None
            if not value:
                self.find("AUDITS", step, f"no output recorded for {name}.js")
            elif isinstance(value, str) and not value.lstrip().startswith(("[", "{")):
                self.existing(step, value, f"{name} output")
        return f"{len(audits) if isinstance(audits, dict) else 0} audit(s)"

    def v_review(self, step, e):
        detail = self.screenshots(step, e)
        rubric = e.get("rubric") or {}
        for dim in RUBRIC:
            item = rubric.get(dim) if isinstance(rubric, dict) else None
            if not isinstance(item, dict) or item.get("verdict") not in {"strong", "needs work", "unverified"}:
                self.find("RUBRIC", step, f"'{dim}' needs a verdict: strong, needs work or unverified")
            elif not str(item.get("evidence", "")).strip():
                self.find("RUBRIC", step, f"'{dim}' has no observable evidence")
            elif item["verdict"] == "needs work":
                self.find("RUBRIC", step, f"'{dim}' needs work: fix it or record a defect")
        return detail

    def v_ledger(self, step, e):
        for ev in e.get("evidence") or [None]:
            self.existing(step, ev, "ledger entry")
        return "recorded"

    def v_read_context(self, step, e):
        if not str(e.get("source", "")).strip():
            self.find("EVIDENCE", step, "'source' must say where the site's language came from")
        return str(e.get("source", ""))[:40]

    def v_review_slice(self, step, e):
        return self.screenshots(step, e)

    def v_audit_findings(self, step, e):
        detail = self.screenshots(step, e)
        if not isinstance(e.get("findings"), list):
            self.find("EVIDENCE", step, "'findings' must be a list")
        return detail + f"; {len(e.get('findings') or [])} finding(s)"

    def v_delivery(self, step, e):
        p = self.existing(step, e.get("path", f"{RECORD_DIR}/prompt.md"), "delivered prompt")
        if p is None:
            return "missing"
        delivered = normalize(p.read_text(encoding="utf-8"))
        if canonical_contract() not in delivered:
            self.find("CONTRACT", step, "the delivered prompt does not contain the contract unchanged")
        para = self.path(self.record.get("steps", {}).get("paragraph", {}).get("path", f"{RECORD_DIR}/paragraph.md"))
        if para.is_file():
            first = next((l for l in normalize(para.read_text(encoding="utf-8")).split("\n") if l and not l.startswith("#")), "")[:80]
            if first and first not in delivered:
                self.find("CONTRACT", step, "the delivered prompt does not contain the paragraph")
        return "delivered"

    def v_discovery(self, step, e):
        if not str(e.get("note", "")).strip():
            self.find("EVIDENCE", step, "summarise the interview in 'note'")
        return "summarised"

    def run(self, through: str | None) -> None:
        route = self.record.get("route")
        if route not in ROUTES:
            self.find("JSON", "-", f"unknown route '{route}'")
            return
        order = ROUTES[route]
        if through is not None:
            if through not in order:
                self.find("JSON", "-", f"'{through}' is not a step of route {route}")
                return
            order = order[: order.index(through) + 1]
        steps = self.record.get("steps") or {}
        validators = {"build": self.v_files, "change": self.v_files}
        open_steps = 0
        for step in order:
            e = steps.get(step)
            if not isinstance(e, dict):
                self.find("OPEN", step, "step is missing from the record")
                self.rows.append((step, "missing", ""))
                open_steps += 1
                continue
            status = e.get("status", "pending")
            if status not in STATUSES:
                self.find("STATUS", step, f"status '{status}' is not one of {sorted(STATUSES)}")
                self.rows.append((step, str(status), ""))
                continue
            if status == "pending":
                self.find("OPEN", step, STEP_HELP[step])
                self.rows.append((step, status, ""))
                open_steps += 1
                continue
            if status != "done" and not str(e.get("note", "")).strip():
                self.find("NOTE", step, f"a '{status}' step needs a 'note' saying why")
            if status == "skipped":
                self.find("SKIP", step, "a required step was skipped; do it, or finish as unresolved")
            detail = ""
            if status in {"done", "failed"}:
                validator = validators.get(step) or getattr(self, f"v_{step}")
                detail = validator(step, e)
            self.rows.append((step, status, detail))
        self.check_defects()
        if through is None:
            self.check_final(open_steps)

    def check_defects(self) -> None:
        for d in self.record.get("defects") or []:
            name = d.get("id") or d.get("description", "?")
            attempts = d.get("attempts", 0)
            if not isinstance(attempts, int) or attempts > 2:
                self.find("DEFECT", name, "more than two attempts: stop and report it as unresolved")
            if d.get("status") == "fixed" and not d.get("evidence"):
                self.find("DEFECT", name, "a fixed defect needs recheck evidence")
            if d.get("status") not in {"fixed", "unresolved"}:
                self.find("DEFECT", name, "status must be fixed or unresolved")

    def check_final(self, open_steps: int) -> None:
        final = self.record.get("final") or {}
        status = final.get("status", "pending")
        steps = (self.record.get("steps") or {}).values()
        unverified = any(isinstance(s, dict) and s.get("status") == "unverified" for s in steps)
        failed = any(isinstance(s, dict) and s.get("status") == "failed" for s in steps) or any(
            d.get("status") == "unresolved" for d in self.record.get("defects") or [])
        blocking = [f for f in self.findings if not f.startswith(("NOTE",))]
        if status == "pending":
            self.find("FINAL", "final", "set final.status to ready, unverified or unresolved")
        elif status == "ready" and (blocking or unverified or failed or open_steps):
            self.find("FINAL", "final", "'ready' needs every step done with evidence and nothing failed, unverified or unresolved")
        elif status == "unverified" and (failed or not unverified):
            self.find("FINAL", "final", "'unverified' is for a run whose only gaps are checks that could not run")
        elif status == "unresolved" and not (failed or blocking):
            self.find("FINAL", "final", "nothing is unresolved: use ready or unverified")
        elif status not in {"ready", "unverified", "unresolved"}:
            self.find("FINAL", "final", f"unknown final status '{status}'")
        if status in {"unverified", "unresolved"} and not str(final.get("note", "")).strip():
            self.find("FINAL", "final", "say what is unverified or unresolved in final.note")


def template(route: str, project: Path) -> dict:
    version = (SKILL_DIR / "VERSION").read_text(encoding="utf-8").strip()
    steps = {}
    for step in ROUTES[route]:
        entry: dict = {"status": "pending", "note": ""}
        extra = {
            "update": {"output": ""}, "primary_action": {"value": ""},
            "gallery": {"picks": [{"page": "", "role": "structure", "source": "raw", "path": f"{RECORD_DIR}/gallery/NNN-slug.txt"}]},
            "paragraph": {"path": f"{RECORD_DIR}/paragraph.md"}, "contract": {"path": f"{RECORD_DIR}/bundle.md"},
            "build": {"files": ["index.html"], "builder": ""}, "change": {"files": []},
            "first_pass": {"checks": {k: {"result": "", "evidence": ""} for k in FIRST_PASS}},
            "objective_check": {"screenshots": [{"path": "", "viewport": "1440x900"}, {"path": "", "viewport": "390x844"}],
                                "checks": {k: {"result": "", "evidence": ""} for k in PREVIEW_CHECKS}},
            "approval": {"quote": ""}, "first_frame": {"screenshots": [], "quote": "", "waived": False},
            "polish": {"audits": {k: "" for k in AUDIT_SCRIPTS}},
            "review": {"screenshots": [], "rubric": {k: {"verdict": "", "evidence": ""} for k in RUBRIC}},
            "ledger": {"evidence": []}, "read_context": {"source": ""}, "review_slice": {"screenshots": []},
            "audit_findings": {"screenshots": [], "findings": []}, "delivery": {"path": f"{RECORD_DIR}/prompt.md"},
        }.get(step, {})
        entry.update(extra)
        steps[step] = entry
    return {
        "schema": 1, "route": route, "skill_version": version,
        "created": _dt.datetime.now().isoformat(timespec="seconds"),
        "request": "", "pages": 1, "facts": [], "unknowns": [],
        "steps": steps, "defects": [], "final": {"status": "pending", "note": ""},
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="webdesign-start run record")
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("init")
    init.add_argument("route", choices=sorted(ROUTES))
    init.add_argument("--project", default=".")
    init.add_argument("--force", action="store_true", help="replace an existing run record")
    check = sub.add_parser("check")
    check.add_argument("--project", default=".")
    check.add_argument("--through")
    args = parser.parse_args(argv)
    project = Path(args.project).resolve()
    record_path = project / RECORD_DIR / RECORD_NAME

    if args.command == "init":
        if record_path.exists() and not args.force:
            print(f"run_check: {record_path} already exists; continue it, or pass --force to start a new run")
            return 2
        record_path.parent.mkdir(parents=True, exist_ok=True)
        record_path.write_text(json.dumps(template(args.route, project), indent=2) + "\n", encoding="utf-8")
        print(f"run_check: wrote {record_path}\nChecklist for route '{args.route}':")
        for i, step in enumerate(ROUTES[args.route], 1):
            print(f"  {i:>2}. {step:<16} {STEP_HELP[step]}")
        print("Fill each step as it finishes. Before building run: check --through contract. At the end run: check")
        return 0

    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"JSON [-] no run record at {record_path}: run 'init <route>' first")
        return 1
    except ValueError as exc:
        print(f"JSON [-] {record_path} is not valid JSON: {exc}")
        return 1
    checker = Checker(project, record)
    checker.run(args.through)
    width = max([len(r[0]) for r in checker.rows] + [4])
    print(f"run record: route={record.get('route')} skill={record.get('skill_version')} "
          f"final={record.get('final', {}).get('status')}" + (f" (through {args.through})" if args.through else ""))
    for step, status, detail in checker.rows:
        print(f"  {step:<{width}}  {status:<10}  {detail}")
    for finding in checker.findings:
        print(finding)
    print(f"run_check: {len(checker.findings)} open item(s)" if checker.findings else "run_check: clean")
    return 1 if checker.findings else 0


if __name__ == "__main__":
    sys.exit(main())
