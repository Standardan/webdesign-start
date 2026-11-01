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
CHECKS SHOT APPROVAL AUDITS RUBRIC DEFECT FINAL RESEARCH SYNTHESIS CRITIQUE CONTRACT_VERSION. A clean result means every receipt exists and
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
from urllib.parse import unquote, urlsplit
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
RECORD_DIR = ".webdesign-start"
RECORD_NAME = "run.json"

ROUTES: dict[str, list[str]] = {
    "preview": ["update", "facts", "primary_action", "research", "gallery", "synthesis", "paragraph", "critique", "components", "contract",
                "build", "first_pass", "objective_check"],
    "client": ["update", "discovery", "facts", "primary_action", "research", "gallery", "synthesis", "paragraph", "critique", "components", "contract",
               "approval", "first_frame", "build", "polish", "review", "ledger"],
    "small-change": ["update", "read_context", "change", "review_slice"],
    "audit": ["update", "audit_findings"],
    "prompt-only": ["update", "facts", "primary_action", "research", "gallery", "synthesis", "paragraph", "critique", "delivery"],
}

STEP_HELP = {
    "update": "run scripts/update_skill.py; paste its JSON line into 'output'",
    "discovery": "short interview done; summary in 'note'",
    "facts": "every fact in top-level 'facts' has a source; unconfirmed items go in 'unknowns'",
    "primary_action": "the primary action and why, in 'value'",
    "research": "save research.json: audience, decision, differentiation, assets and handled unknowns; distinguish evidence from inference",
    "synthesis": "save synthesis.json: hash-bound research, transformations of the picked references and one direction",
    "critique": "save critique.json: final prompt/synthesis hashes and one bounded evidence-backed critique; non-pass stays open",
    "gallery": "2-3 'picks'; save each fetched prompt text to a file and give its 'path'",
    "paragraph": "write the paragraph to 'path' (default .webdesign-start/paragraph.md)",
    "components": "record BoardUI source receipts or a reasoned native choice; hash the implementation appendix included in the bundle",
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
RESEARCH_FIELDS = ["audience", "primary_decision", "differentiation", "asset_strategy"]
DIRECTION_FIELDS = ["idea", "first_frame", "typography", "imagery", "sequence", "interaction", "mobile"]
PROMPT_CHECKS = ["specificity", "coherence", "reference_transformation", "asset_feasibility", "mobile", "factual_fidelity"]
MAX_PROMPT_BYTES = 32768
AUDIT_SCRIPTS = ["copy_audit", "layout_audit", "page_audit"]
GALLERY_MARKERS = [r"^=== PROMPT", r"^=== DESCRIPTION ===", r"^=== MAJOR VISUAL TECHNIQUES ==="]
STATUSES = {"pending", "done", "skipped", "unverified", "failed"}
CHECK_RESULTS = {"pass", "fail", "unverified"}
VAGUE_SOURCES = {"", "assumed", "assumption", "guess", "guessed", "unknown", "typical", "likely", "inferred"}
SCALES = (1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0)


COMPONENT_SOURCE_FIELDS = ("name", "source_url", "revision", "source_path", "source_sha256", "license_path", "usage_path")


def implementation_payload(entry: dict) -> dict:
    """Exact machine-readable descriptor handed to the builder, not just a receipt."""
    payload = {"mode": entry.get("mode"), "stack": entry.get("stack")}
    if entry.get("mode") == "native":
        payload["reason"] = entry.get("reason")
    else:
        sources = entry.get("sources")
        payload["sources"] = [{key: item.get(key) for key in COMPONENT_SOURCE_FIELDS}
                              for item in sources if isinstance(item, dict)] if isinstance(sources, list) else []
    return payload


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
                if not self.text(pick.get("summary")):
                    self.find("GALLERY", step, f"{page} summary fallback needs the exact summary text used in 'summary'")
                if not str(pick.get("reason", "")).strip():
                    self.find("GALLERY", step, f"{page} uses the one-line summary: say why the mirror and the raw link both failed")
            else:
                self.find("GALLERY", step, f"{page} 'source' must be mirror, raw or summary")
        return ", ".join(f"{p.get('page', '?')[:3]}:{s}" for p, s in zip(picks, sources))

    def json_receipt(self, step, entry, code):
        p = self.existing(step, entry.get("path", f"{RECORD_DIR}/{step}.json"), f"{step} receipt")
        if p is None:
            return None
        try:
            if p.stat().st_size > 65536:
                raise ValueError("receipt exceeds 64 KiB")
            value = json.loads(p.read_text(encoding="utf-8"))
            if not isinstance(value, dict):
                raise ValueError("receipt must be a JSON object")
            return value
        except (ValueError, OSError) as exc:
            self.find(code, step, f"invalid receipt: {exc}")
            return None

    @staticmethod
    def text(value):
        return isinstance(value, str) and bool(value.strip())

    def bound_hash(self, step, receipt, field, target_step, code):
        entry = (self.record.get("steps") or {}).get(target_step) or {}
        suffix = "md" if target_step == "paragraph" else "json"
        p = self.existing(step, entry.get("path", f"{RECORD_DIR}/{target_step}.{suffix}"), f"{target_step} hash target")
        if p is not None:
            digest = hashlib.sha256(p.read_bytes()).hexdigest()
            if receipt.get(field) != digest:
                self.find(code, step, f"{field} does not match current {target_step} bytes; reconsider and recheck dependent evidence")

    def v_research(self, step, e):
        r = self.json_receipt(step, e, "RESEARCH")
        if r is None:
            return "missing or invalid"
        request = self.record.get("request")
        if not self.text(request) or r.get("request") != request:
            self.find("RESEARCH", step, "request must exactly match the nonempty top-level user request; refresh research when intent changes")
        primary_action = (self.record.get("steps") or {}).get("primary_action", {}).get("value")
        if not self.text(primary_action) or r.get("primary_action") != primary_action:
            self.find("RESEARCH", step, "primary_action must match the current primary_action.value; reconsider direction when the action changes")
        for key in RESEARCH_FIELDS:
            item = r.get(key)
            if not isinstance(item, dict) or not self.text(item.get("statement")):
                self.find("RESEARCH", step, f"{key} needs a concrete statement")
                continue
            if item.get("basis") not in {"verified", "inferred", "unknown"} or not self.text(item.get("evidence")):
                self.find("RESEARCH", step, f"{key} needs basis (verified/inferred/unknown) and evidence or reasoning")
            elif item.get("basis") == "verified" and item["evidence"].strip().lower() in VAGUE_SOURCES:
                self.find("RESEARCH", step, f"{key} claims verification without a source")
        # A snapshot, not a second independently editable set of business facts.
        if r.get("facts") != self.record.get("facts"):
            self.find("RESEARCH", step, "facts must match the current sourced top-level facts; refresh the brief after factual changes")
        unknowns = r.get("unknowns")
        if not isinstance(unknowns, list):
            self.find("RESEARCH", step, "unknowns must list question/handling objects (empty is allowed)")
            unknowns = []
        questions = []
        for item in unknowns:
            if not isinstance(item, dict) or not self.text(item.get("question")) or not self.text(item.get("handling")):
                self.find("RESEARCH", step, "each unknown needs question and handling; do not turn missing facts into assertions")
            else:
                questions.append(item["question"])
        for question in self.record.get("unknowns") or []:
            if question not in questions:
                self.find("RESEARCH", step, f"top-level unknown {question!r} has no handling in the brief")
        return "research receipt checked; judgment not machine-graded"

    def v_synthesis(self, step, e):
        r = self.json_receipt(step, e, "SYNTHESIS")
        if r is None:
            return "missing or invalid"
        self.bound_hash(step, r, "research_sha256", "research", "SYNTHESIS")
        picks = (self.record.get("steps") or {}).get("gallery", {}).get("picks") or []
        pages = [p.get("page") for p in picks if isinstance(p, dict)]
        expected_evidence = []
        for pick in picks:
            if not isinstance(pick, dict):
                continue
            item = {"page": pick.get("page"), "source": pick.get("source")}
            if pick.get("source") in {"raw", "mirror"}:
                item["path"] = pick.get("path")
                path = self.existing(step, pick.get("path"), "gallery evidence hash target")
                item["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest() if path is not None else None
            elif pick.get("source") == "summary":
                item.update(reason=pick.get("reason"), summary=pick.get("summary"))
            expected_evidence.append(item)
        actual_evidence = r.get("gallery_evidence")
        if (not isinstance(actual_evidence, list) or
                sorted(json.dumps(v, sort_keys=True) for v in actual_evidence) !=
                sorted(json.dumps(v, sort_keys=True) for v in expected_evidence)):
            self.find("SYNTHESIS", step, "gallery_evidence must match current pick provenance and exact raw SHA256 or summary/reason; re-read changed references")
        transforms = r.get("transformations")
        if not isinstance(transforms, list):
            self.find("SYNTHESIS", step, "transformations must be a list")
            transforms = []
        seen = []
        for item in transforms:
            if not isinstance(item, dict):
                self.find("SYNTHESIS", step, "each transformation must be an object")
                continue
            seen.append(item.get("page"))
            for key in ("page", "principle", "business_fit", "adaptation", "rejected"):
                if not self.text(item.get(key)):
                    self.find("SYNTHESIS", step, f"transformation needs {key}; record an original adaptation, not a copied recipe")
        if len(seen) != len(set(str(v) for v in seen)) or sorted(str(v) for v in seen) != sorted(str(v) for v in pages):
            self.find("SYNTHESIS", step, "transformations must match each current gallery pick exactly once")
        direction = r.get("direction")
        for key in DIRECTION_FIELDS:
            if not isinstance(direction, dict) or not self.text(direction.get(key)):
                self.find("SYNTHESIS", step, f"one direction needs {key}; an explained static/no-image choice is valid")
        return "reference and direction receipts checked; originality requires judgment"

    def v_paragraph(self, step, e):
        p = self.existing(step, e.get("path", f"{RECORD_DIR}/paragraph.md"), "paragraph file")
        if p is None:
            return "missing"
        try:
            data = p.read_bytes()
            if not data or len(data) > MAX_PROMPT_BYTES:
                raise ValueError("prompt must be nonempty and at most 32 KiB (a transport bound, not a quality score)")
            text = data.decode("utf-8")
            body = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#"))
            if (sum(not c.isspace() for c in body) < 40 or not any(c.isalnum() for c in body)
                    or any(ord(c) < 32 and c not in "\n\r\t" for c in body)):
                raise ValueError("prompt needs readable text with at least 40 non-whitespace characters; this is a sanity floor, not a quality score")
        except (ValueError, OSError) as exc:
            self.find("PARAGRAPH", step, str(exc))
            return "invalid"
        return f"{len(body.split())} words; creative quality is not inferred from length/colours"

    def v_critique(self, step, e):
        r = self.json_receipt(step, e, "CRITIQUE")
        if r is None:
            return "missing or invalid"
        self.bound_hash(step, r, "paragraph_sha256", "paragraph", "CRITIQUE")
        self.bound_hash(step, r, "synthesis_sha256", "synthesis", "CRITIQUE")
        paragraph_entry = (self.record.get("steps") or {}).get("paragraph") or {}
        paragraph_path = self.path(paragraph_entry.get("path", f"{RECORD_DIR}/paragraph.md"))
        try:
            paragraph_text = paragraph_path.read_text(encoding="utf-8") if paragraph_path.is_file() else ""
        except (ValueError, OSError):
            paragraph_text = ""
        checks = r.get("checks")
        for key in PROMPT_CHECKS:
            item = checks.get(key) if isinstance(checks, dict) else None
            if not isinstance(item, dict) or item.get("result") not in CHECK_RESULTS or not self.text(item.get("evidence")):
                self.find("CRITIQUE", step, f"{key} needs pass/fail/unverified and specific evidence")
            else:
                if item["result"] != "pass":
                    self.find("CRITIQUE", step, f"{key} is {item['result']}; do not build from an unready prompt")
                if not self.text(item.get("passage")) or item["passage"] not in paragraph_text:
                    self.find("CRITIQUE", step, f"{key} needs an exact nonempty passage from the final prompt anchoring the observation")
        revisions = r.get("revisions")
        if type(revisions) is not int or revisions not in {0, 1}:
            self.find("CRITIQUE", step, "revisions must be 0 or 1: one bounded correction, then report unresolved")
        elif revisions == 1:
            prior = self.existing(step, r.get("prior_paragraph_path"), "pre-correction prompt")
            if not self.text(r.get("revision_note")):
                self.find("CRITIQUE", step, "one correction needs a revision_note explaining the addressed issue")
            if prior is not None and hashlib.sha256(prior.read_bytes()).hexdigest() == r.get("paragraph_sha256"):
                self.find("CRITIQUE", step, "claimed correction has identical before/after bytes")
        return "bounded critique receipt checked; not proof of aesthetic quality"

    def component_file(self, step, value, expected=None):
        """Hash receipt files inside the project; never follow a receipt outside it."""
        if not isinstance(value, str) or not value.strip():
            self.find("COMPONENTS", step, "receipt path is missing")
            return None
        p = self.path(value)
        if not p.resolve().is_relative_to(self.project.resolve()) or not p.is_file():
            self.find("COMPONENTS", step, f"receipt file is missing or outside project: {value}")
            return None
        if not p.stat().st_size:
            self.find("COMPONENTS", step, f"receipt file is empty: {value}")
        if expected is not None and (not isinstance(expected, str)
                or not re.fullmatch(r"[0-9a-f]{64}", expected)
                or hashlib.sha256(p.read_bytes()).hexdigest() != expected):
            self.find("COMPONENTS", step, f"stale or missing SHA-256: {value}")
        return p

    @staticmethod
    def official_component_url(value):
        if not isinstance(value, str):
            return False
        try:
            u = urlsplit(value)
            if u.scheme != "https" or u.username or u.password or u.port not in (None, 443):
                return False
            if any(part in {".", ".."} for part in unquote(u.path).split("/")) or "\\" in unquote(u.path):
                return False
            if u.hostname in {"boardui.com", "www.boardui.com"}:
                return bool(u.path and u.path != "/")
            return (u.hostname in {"github.com", "raw.githubusercontent.com"}
                    and u.path.startswith("/BoardUI/boardui/"))
        except ValueError:
            return False

    def v_components(self, step, e):
        appendix = self.component_file(step, e.get("path"), e.get("sha256") or "")
        if appendix is not None:
            blocks = re.findall(r"^```implementation\n(.*?)^```[ \t]*$",
                                appendix.read_text(encoding="utf-8", errors="replace"), re.M | re.S)
            try:
                if len(blocks) != 1 or json.loads(blocks[0]) != implementation_payload(e):
                    raise ValueError("descriptor differs from receipt")
            except (ValueError, TypeError):
                self.find("COMPONENTS", step, "appendix needs one implementation JSON block matching mode, stack and source descriptors or native reason")
        if not self.text(e.get("stack")):
            self.find("COMPONENTS", step, "record the actual stack and output mode")
        mode = e.get("mode")
        if mode == "native":
            if not self.text(e.get("reason")):
                self.find("COMPONENTS", step, "native mode requires a concrete reason, not a BoardUI claim")
            if e.get("sources"):
                self.find("COMPONENTS", step, "native mode cannot claim BoardUI source integration")
            return "native choice recorded; no BoardUI integration claimed"
        if mode != "boardui":
            self.find("COMPONENTS", step, "mode must be boardui or native")
            return "invalid mode"
        sources = e.get("sources")
        if not isinstance(sources, list) or not sources:
            self.find("COMPONENTS", step, "BoardUI mode needs nonempty source receipts")
            return "missing source receipts"
        names = set()
        for source in sources:
            if not isinstance(source, dict):
                self.find("COMPONENTS", step, "each source receipt must be an object")
                continue
            name = source.get("name")
            if not self.text(name) or name in names:
                self.find("COMPONENTS", step, "source names must be nonempty and unique")
            if isinstance(name, str):
                names.add(name)
            if not self.official_component_url(source.get("source_url")):
                self.find("COMPONENTS", step, "source_url must identify an official BoardUI source")
            revision = source.get("revision")
            if not isinstance(revision, str) or not (re.fullmatch(r"[0-9a-f]{40}", revision)
                    or revision == "sha256:" + str(source.get("source_sha256") or "")
                    and re.fullmatch(r"sha256:[0-9a-f]{64}", revision)):
                self.find("COMPONENTS", step, "revision must be an immutable commit SHA or the source SHA-256 digest")
            self.component_file(step, source.get("source_path"), source.get("source_sha256") or "")
            self.component_file(step, source.get("license_path"))
            self.component_file(step, source.get("usage_path"))
        return "source receipts checked; not proof of runtime integration"

    def component_build(self, step, e):
        components = self.record.get("steps", {}).get("components", {})
        if not isinstance(components, dict) or components.get("mode") != "boardui":
            return
        sources = components.get("sources")
        sources = sources if isinstance(sources, list) else []
        by_name = {s["name"]: s for s in sources if isinstance(s, dict) and isinstance(s.get("name"), str)}
        used = e.get("used_components")
        if not isinstance(used, list) or not used:
            self.find("COMPONENTS", step, "BoardUI build needs used_components evidence")
            used = []
        seen = set()
        for item in used:
            if not isinstance(item, dict) or not isinstance(item.get("name"), str):
                self.find("COMPONENTS", step, "used_components entries need a source name")
                continue
            name = item["name"]
            if name not in by_name or name in seen:
                self.find("COMPONENTS", step, "used component must match one unique source receipt")
            seen.add(name)
            p = self.component_file(step, item.get("path"), item.get("sha256") or "")
            source_path = by_name.get(name, {}).get("source_path")
            if p is not None and isinstance(source_path, str) and p.resolve() == self.path(source_path).resolve():
                self.find("COMPONENTS", step, "keep upstream source snapshot separate from integrated file")
        if seen != set(by_name):
            self.find("COMPONENTS", step, "every selected source needs integrated-file evidence")
        compile_result = e.get("compile")
        if not isinstance(compile_result, dict):
            self.find("COMPONENTS", step, "BoardUI build needs a compile receipt")
            return
        if compile_result.get("status") != "pass" or not self.text(compile_result.get("command")):
            self.find("COMPONENTS", step, "compile receipt needs the command and pass status")
        self.component_file(step, compile_result.get("output_path"))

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
            if first and first not in bundle:
                self.find("CONTRACT", step, "the bundle does not contain the approved paragraph")
        components = self.record.get("steps", {}).get("components")
        if isinstance(components, dict):
            appendix = self.component_file(step, components.get("path"), components.get("sha256") or "")
            if appendix is not None:
                text = normalize(appendix.read_text(encoding="utf-8", errors="replace"))
                if not text or text not in bundle:
                    self.find("COMPONENTS", step, "builder bundle omits or changes the implementation appendix")
        return "contract intact" if not any(f.startswith("CONTRACT") for f in self.findings) else "changed"

    def v_files(self, step, e):
        files = e.get("files") or []
        if not files:
            self.find("BUILD", step, "'files' is empty")
        for f in files:
            self.existing(step, f, "built file")
        if step == "build" and e.get("builder") not in {"fresh", "self"}:
            self.find("BUILD", step, "'builder' must be fresh (a new context got only the bundle) or self")
        if step == "build":
            self.component_build(step, e)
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
            first = normalize(para.read_text(encoding="utf-8"))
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
        if route in {"preview", "client", "prompt-only"} and (
                type(self.record.get("prompt_contract_version")) is not int
                or self.record.get("prompt_contract_version") != 2):
            self.find("CONTRACT_VERSION", "-", "design routes require prompt_contract_version 2; review and refresh evidence with the pinned checker, never auto-migrate old receipts")
        if route in {"preview", "client"} and (type(self.record.get("component_handoff_version")) is not int
                or self.record.get("component_handoff_version") != 1):
            self.find("COMPONENTS", "-", "build routes require component_handoff_version 1; refresh real evidence, never auto-migrate receipts")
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
            if through == "contract" and status != "done":
                self.find("OPEN", step, f"prebuild requires done; {status} cannot authorize a build")
            if step in {"research", "synthesis", "critique"} and status in {"unverified", "failed"}:
                self.find("OPEN", step, f"{status} design evidence cannot satisfy the prebuild gate")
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
            "research": {"path": f"{RECORD_DIR}/research.json"},
            "synthesis": {"path": f"{RECORD_DIR}/synthesis.json"},
            "critique": {"path": f"{RECORD_DIR}/critique.json"},
            "paragraph": {"path": f"{RECORD_DIR}/paragraph.md"}, "contract": {"path": f"{RECORD_DIR}/bundle.md"},
            "components": {"mode": "", "stack": "", "path": f"{RECORD_DIR}/components.md", "sha256": "", "sources": []},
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
        **({"prompt_contract_version": 2} if route in {"preview", "client", "prompt-only"} else {}),
        **({"component_handoff_version": 1} if route in {"preview", "client"} else {}),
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
        print("Fill each step as it finishes.")
        if args.route in {"preview", "client"}:
            print("Before building run: check --through contract. At the end run: check")
        elif args.route == "prompt-only":
            print("Do not build in this route. After saving delivery run: check (no --through contract).")
        else:
            print("At the end run: check")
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
