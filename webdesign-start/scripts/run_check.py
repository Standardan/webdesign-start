#!/usr/bin/env python3
"""Run record for webdesign-start: the checklist at the start and the receipt check at the end.

Procedures hold because every step leaves evidence that this script checks, not because the
steps are remembered. Standard library only.

  python run_check.py init <route> --project DIR    write DIR/.webdesign-start/run.json and print the checklist
  python run_check.py check --project DIR           check every step; exit 0 only when nothing is open
  python run_check.py check --project DIR --through contract
                                                    check the steps up to and including one step (pre-build gate)
  python run_check.py components find WORDS [--category C] [--stack html|react]
                                                    search the vendored component catalog (components/)
  python run_check.py components add ID... --project DIR
                                                    copy catalog items and what they require into .webdesign-start/upstream
                                                    and record their source receipts
  python run_check.py components appendix --project DIR
                                                    write the implementation block of components.md and its sha256

Routes: preview, client, small-change, audit, prompt-only.

Finding codes: JSON STATUS OPEN NOTE SKIP EVIDENCE UPDATE FACTS GALLERY PARAGRAPH CONTRACT BUILD
CHECKS SHOT APPROVAL AUDITS RUBRIC DEFECT FINAL RESEARCH SYNTHESIS CRITIQUE CONTRACT_VERSION COMPONENTS PARITY PHOTOS
TYPEFACE FILL SECTIONS SELFTALK DISCOVERY JOURNEY CRAFT. A clean result means every receipt exists and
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

import component_install
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
RECORD_DIR = ".webdesign-start"
RECORD_NAME = "run.json"

ROUTES: dict[str, list[str]] = {
    "preview": ["update", "discovery", "facts", "primary_action", "research", "gallery", "synthesis", "paragraph", "critique", "components", "contract",
                "first_frame", "build", "first_pass", "objective_check"],
    "client": ["update", "discovery", "facts", "primary_action", "research", "gallery", "synthesis", "paragraph", "critique", "components", "contract",
               "approval", "first_frame", "build", "polish", "review", "ledger"],
    "small-change": ["update", "read_context", "change", "review_slice"],
    "audit": ["update", "audit_findings"],
    "prompt-only": ["update", "discovery", "facts", "primary_action", "research", "gallery", "synthesis", "paragraph", "critique", "delivery"],
}

DESIGN_ROUTES = {"preview", "client", "prompt-only"}
DESIGN_EVIDENCE_VERSION = 2
MAX_DISCOVERY_QUESTIONS = 5

STEP_HELP = {
    "update": "run scripts/update_skill.py; paste its JSON line into 'output'",
    "discovery": "brief decisions in 'note' and up to five 'questions'; an empty list is valid",
    "facts": "every fact in top-level 'facts' has a source; unconfirmed items go in 'unknowns'",
    "primary_action": "the primary action and why, in 'value'",
    "research": "save research.json: audience, decision, differentiation, assets and handled unknowns; distinguish evidence from inference",
    "synthesis": "save synthesis.json: hash-bound research, transformations of the picked references and one direction",
    "critique": "save critique.json: final prompt/synthesis hashes and one bounded evidence-backed critique; non-pass stays open",
    "gallery": "2-3 'picks'; save each fetched prompt text to a file and give its 'path'",
    "paragraph": "write the paragraph to 'path' (default .webdesign-start/paragraph.md)",
    "components": "pick library items while writing the paragraph (it names them); 'components scaffold', 'components add' each, then 'components appendix'",
    "contract": "write the builder bundle (paragraph + unchanged contract + facts + build line) to 'path'",
    "approval": "the user's approval in their own words, in 'quote'",
    "first_frame": "representative journey, rendered craft, findings, and client reaction or waiver if applicable",
    "build": "the built 'files' and 'builder' (fresh or self)",
    "first_pass": "all nine first-pass 'checks' from build-standards.md with result and evidence",
    "objective_check": "'screenshots' at both sizes, preview 'checks', rendered 'craft', reference 'parity' and 'fill' audits from review.md",
    "polish": "'audits': output files of copy_audit.js, layout_audit.js and page_audit.js",
    "review": "'screenshots', rendered 'craft' and the eight 'rubric' verdicts from review.md",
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
# Reference parity (review.md): the preview's render beside the gallery pages this run studied, on fixed axes.
PARITY_AXES = ["finished_at_load", "crafted_detail", "type", "below_fold", "depth", "content"]
RUBRIC = ["composition", "typography", "spacing", "imagery_color", "coherence", "detail",
          "interaction_states", "mobile"]
RESEARCH_FIELDS = ["audience", "primary_decision", "differentiation", "asset_strategy"]
DIRECTION_FIELDS = ["idea", "first_frame", "typography", "imagery", "sequence", "interaction", "mobile"]
JOURNEY_DIRECTION_FIELDS = ["visitor_task", "destination"]
PROMPT_CHECKS = ["specificity", "coherence", "reference_transformation", "asset_feasibility", "mobile", "factual_fidelity",
                 "content_scale", "depth", "type", "width"]
CRAFT_CHECKS = ["primary_action", "section_flow"]
# Faces AI-built sites default to (scripts/overused_fonts.json); refused unless the user named one ('font_request').
OVERUSED_FONTS = json.loads((Path(__file__).resolve().parent / "overused_fonts.json").read_text(encoding="utf-8"))["families"]
FILL_VIEWPORTS = ("1440x900", "390x844")
# Industry research: real sites of this kind of business, and the sections visitors look for on them.
MIN_INDUSTRY_SITES = 3
MIN_VISITOR_SECTIONS = 3
SECTION_SOURCES = {"fact", "sample", "general"}
# Copy that talks about what the site knows instead of about the business. Narrow on purpose:
# these are the explicit forms; the direction and the contract carry the general rule.
SELF_TALK = [
    r"\b(?:are|is)(?: not|n't)(?: yet)? (?:set|settled|known|supplied|decided|listed)\b",
    r"\bnot (?:set|settled|known|supplied|decided) (?:yet|for this)\b",
    r"\bnothing (?:here |else )?(?:is |was )?known\b",
    r"\bthe only (?:fact|thing) (?:we|this page|the page)\b",
    r"\bthere is no (?:longer )?list\b",
]
# Licences stand_in_photos.py accepts; anything else in the receipt is refused.
STAND_IN_LICENCE_RX = re.compile(r"^(CC0|Public domain|PDM|CC BY(-SA)? [0-9.]+)$", re.I)
MAX_PROMPT_BYTES = 32768
AUDIT_SCRIPTS = ["copy_audit", "layout_audit", "page_audit"]
GALLERY_MARKERS = [r"^=== PROMPT", r"^=== DESCRIPTION ===", r"^=== MAJOR VISUAL TECHNIQUES ==="]
STATUSES = {"pending", "done", "skipped", "unverified", "failed"}
CHECK_RESULTS = {"pass", "fail", "unverified"}
VAGUE_SOURCES = {"", "assumed", "assumption", "guess", "guessed", "unknown", "typical", "likely", "inferred"}
SCALES = (1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0)


COMPONENT_HANDOFF_VERSION = 2
COMPONENT_SOURCE_FIELDS = ("id", "source_url", "revision", "source_path", "source_sha256", "license_path", "usage_path")
SURFACE_FIELDS = ("surface", "choice", "reason_code", "reason", "semantic_kind")
# Existing native exceptions for catalog surfaces with an objective blocker.
NATIVE_REASON_CODES = {"no-match", "honesty", "accessibility", "licence"}
SIMPLE_SEMANTICS = {"link": {"actions", "navigation"}, "reading": {"data-display", "feedback"},
                    "note": {"layout", "marketing-sections"}}
# A library item in one of these categories can supply the visual depth.
VISUAL_CATEGORIES = {"backgrounds-effects", "text-effects", "motion-interaction", "media-gallery"}
COMPONENTS_DIR = SKILL_DIR / "components"
UPSTREAM_DIR = f"{RECORD_DIR}/upstream"
_LIBRARY: dict | None = None


def component_library() -> dict:
    """The vendored catalog plus the library manifest, loaded once."""
    global _LIBRARY
    if _LIBRARY is None:
        catalog_path, sources_path = COMPONENTS_DIR / "catalog.json", COMPONENTS_DIR / "sources.json"
        catalog = json.loads(catalog_path.read_text(encoding="utf-8")) if catalog_path.is_file() else {}
        sources = json.loads(sources_path.read_text(encoding="utf-8")) if sources_path.is_file() else {}
        libs = {lib["id"]: lib for lib in sources.get("libraries", [])}
        for lib in catalog.get("libraries", []):
            libs.setdefault(lib["id"], {}).update(commit=lib.get("commit"))
        _LIBRARY = {"items": {i["id"]: i for i in catalog.get("items", [])}, "libs": libs,
                    "categories": {c["id"] for c in catalog.get("categories", [])}}
    return _LIBRARY


def requirement_closure(ids) -> set[str]:
    """Catalog items plus every catalog item they transitively require."""
    items, seen, todo = component_library()["items"], set(), list(ids)
    while todo:
        cid = todo.pop()
        if cid in seen:
            continue
        seen.add(cid)
        todo.extend(items.get(cid, {}).get("requires", []))
    return seen


def implementation_payload(entry: dict) -> dict:
    """Exact machine-readable descriptor handed to the builder, not just a receipt."""
    surfaces = entry.get("surfaces")
    payload = {"mode": entry.get("mode"), "stack": entry.get("stack"),
               "surfaces": [{k: s[k] for k in SURFACE_FIELDS if s.get(k)} for s in surfaces if isinstance(s, dict)]
               if isinstance(surfaces, list) else []}
    if entry.get("depth_composition"):
        payload["depth_composition"] = entry["depth_composition"]
    if entry.get("mode") == "library":
        sources = entry.get("sources")
        payload["sources"] = [{key: item.get(key) for key in COMPONENT_SOURCE_FIELDS if item.get(key) is not None}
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

    @property
    def current_design_evidence(self) -> bool:
        version = self.record.get("design_evidence_version")
        return type(version) is int and version in (1, DESIGN_EVIDENCE_VERSION)

    @property
    def requires_craft_evidence(self) -> bool:
        return self.current_design_evidence and self.record["design_evidence_version"] == DESIGN_EVIDENCE_VERSION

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
        if self.current_design_evidence:
            discovery = (self.record.get("steps") or {}).get("discovery")
            if isinstance(discovery, dict):
                snapshot = {key: discovery.get(key) for key in ("note", "questions")}
                if r.get("discovery") != snapshot:
                    self.find("RESEARCH", step, "discovery must match the current discovery note and questions; refresh research after answers change")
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
        self.industry(step, r)
        return "research receipt checked; judgment not machine-graded"

    def industry(self, step, r) -> None:
        """Real sites of this industry were opened, and the visitor sections come from them."""
        sites = r.get("industry_sites")
        urls, hosts = set(), set()
        for site in sites if isinstance(sites, list) else []:
            url = site.get("url") if isinstance(site, dict) else None
            parts = urlsplit(url) if isinstance(url, str) else None
            heads = site.get("sections") if isinstance(site, dict) else None
            if not parts or parts.scheme not in {"http", "https"} or not parts.hostname \
                    or not isinstance(heads, list) or not [h for h in heads if self.text(h)]:
                self.find("SECTIONS", step, "each industry_sites entry needs the 'url' of a real site you opened and the 'sections' it shows")
                continue
            urls.add(url)
            hosts.add(parts.hostname.lower().removeprefix("www."))
        if len(hosts) < MIN_INDUSTRY_SITES:
            self.find("SECTIONS", step, f"industry_sites lists {len(hosts)} distinct site(s); open at least {MIN_INDUSTRY_SITES} real "
                                        "sites of this kind of business and record the sections each one shows")
        sections = r.get("visitor_sections")
        good = 0
        for item in sections if isinstance(sections, list) else []:
            if not isinstance(item, dict) or not self.text(item.get("heading")) or not self.text(item.get("content")):
                self.find("SECTIONS", step, "each visitor_sections entry needs the 'heading' visitors look for and its 'content'")
                continue
            seen = item.get("seen_on")
            if not isinstance(seen, list) or not seen or not set(seen) <= urls:
                self.find("SECTIONS", step, f"section {item['heading']!r}: 'seen_on' must list industry_sites urls where it appears")
            if item.get("source") not in SECTION_SOURCES:
                self.find("SECTIONS", step, f"section {item['heading']!r}: 'source' must be fact, sample or general; "
                                            "an unknown fact makes a labelled sample section, never a missing one")
            good += 1
        if good < MIN_VISITOR_SECTIONS:
            self.find("SECTIONS", step, f"visitor_sections needs at least {MIN_VISITOR_SECTIONS} sections taken from the industry sites")

    def visitor_headings(self) -> list[str]:
        steps = self.record.get("steps") or {}
        path = (steps.get("research") or {}).get("path", f"{RECORD_DIR}/research.json")
        try:
            r = json.loads(self.path(path).read_text(encoding="utf-8"))
            return [i["heading"] for i in r.get("visitor_sections") or [] if isinstance(i, dict) and self.text(i.get("heading"))]
        except (OSError, ValueError, TypeError, AttributeError):
            return []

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
        keys = DIRECTION_FIELDS + JOURNEY_DIRECTION_FIELDS if self.current_design_evidence else DIRECTION_FIELDS
        for key in keys:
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
        self.typefaces(step, text, "the direction names")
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
        keys = PROMPT_CHECKS + CRAFT_CHECKS if self.requires_craft_evidence else PROMPT_CHECKS
        for key in keys:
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

    def typefaces(self, step, text: str, where: str) -> None:
        """Refuse the default AI faces unless the user asked for that face by name."""
        request = str(self.record.get("font_request") or "").lower()
        # Whole family names, case-sensitive: "outfit" in prose is not a font, and Roboto Condensed is not Roboto.
        hits = [f for f in OVERUSED_FONTS if f.lower() not in request
                and re.search(rf"(?<![\w-]){re.escape(f)}(?![\w-]|\s+(?!Variable\b)[A-Z])", text)]
        if hits:
            self.find("TYPEFACE", step, f"{where} {', '.join(hits)}: faces AI-built sites default to; choose from this "
                                        "business's own signals, or quote the user asking for one in 'font_request'")

    def built_fonts(self, step, files) -> None:
        """@font-face families declared in the built page and its stylesheets."""
        for f in files:
            p = self.path(str(f))
            if not p.is_file() or p.suffix.lower() not in {".html", ".css"}:
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            names = re.findall(r"@font-face\s*\{[^}]*?font-family\s*:\s*[\"']?([^;\"'}]+)", text, re.I)
            families = {re.sub(r"\s+Variable$", "", n.strip(), flags=re.I) for n in names}
            self.typefaces(step, "\n".join(sorted(families)), f"{f} embeds")

    def fill(self, step, value) -> str:
        """fill_audit.js output at both sizes, saved as JSON; findings must be fixed, not explained away."""
        if not isinstance(value, dict):
            self.find("FILL", step, "no 'fill' record: run scripts/fill_audit.js at 1440x900 and 390x844 and save each result as JSON")
            return "no fill audit"
        total = 0
        for viewport in FILL_VIEWPORTS:
            p = self.existing(step, value.get(viewport), f"fill_audit output at {viewport}")
            if p is None:
                self.find("FILL", step, f"'fill' needs the saved fill_audit.js result for {viewport}")
                continue
            try:
                out = json.loads(p.read_text(encoding="utf-8"))
                metrics, findings = out["metrics"], out["findings"]
                if metrics.get("viewport") != viewport or not isinstance(findings, list):
                    raise ValueError
            except (ValueError, KeyError, TypeError, AttributeError):
                self.find("FILL", step, f"{value.get(viewport)} is not fill_audit.js output at {viewport} ({{metrics, findings}})")
                continue
            for f in findings:
                total += 1
                self.find("FILL", step, f"{viewport}: {f} (fix the layout and rerun; two failed attempts leave the run unresolved)")
            if viewport == "1440x900":
                self.rendered_sections(step, metrics.get("headingTexts"))
        return f"fill audit, {total} open finding(s)"

    def rendered_sections(self, step, rendered) -> None:
        """Every section planned from the industry research is a visible heading in the render."""
        norm = lambda t: re.sub(r"[^a-z0-9]+", " ", str(t).lower().replace("&", " and ")).strip()
        if not isinstance(rendered, list):
            self.find("SECTIONS", step, "the 1440 fill_audit.js output has no 'headingTexts'; rerun the current script")
            return
        shown = [norm(t) for t in rendered]
        for heading in self.visitor_headings():
            if not any(norm(heading) in t for t in shown):
                self.find("SECTIONS", step, f"planned section {heading!r} is not a visible heading in the render; "
                                            "headings say what the section holds, in the words visitors look for")

    def self_talk(self, step, files) -> None:
        """Explicit copy about what the site knows, in the page or the site's own source."""
        paths = [self.path(str(f)) for f in files]
        manifest = component_install.load_manifest(self.project)
        if manifest:
            src = self.project / manifest["app"] / "src"
            # A compiled bundle also holds library strings, so read the site's own source instead.
            paths = [q for q in paths if q.suffix.lower() != ".html" or manifest["app"] not in q.as_posix()]
            paths += [q for q in src.rglob("*") if q.suffix in {".tsx", ".ts", ".jsx", ".js", ".html"} and "vendor" not in q.parts]
        for q in paths:
            if not q.is_file() or q.suffix.lower() not in {".html", ".tsx", ".ts", ".jsx", ".js"}:
                continue
            text = q.read_text(encoding="utf-8", errors="replace")
            text = re.sub(r"<style[\s\S]*?</style>|<!--[\s\S]*?-->|/\*[\s\S]*?\*/|^\s*//.*$", " ", text, flags=re.M)
            text = re.sub(r"&rsquo;|&#8217;|&#x2019;|&apos;|&#39;|’", "'", re.sub(r"\s+", " ", text), flags=re.I)
            for rx in SELF_TALK:
                m = re.search(rx, text, re.I)
                if m:
                    around = text[max(0, m.start() - 40):m.end() + 30].strip()
                    self.find("SELFTALK", step, f"{q.name}: \"{around}\": copy talks about what the site knows; say what the "
                                                "business does, or show a labelled sample")
                    break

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
    def library_url(lib: dict, value) -> bool:
        """An https URL on the library's own registry host or its GitHub repository."""
        if not isinstance(value, str) or not lib:
            return False
        try:
            u = urlsplit(value)
            if u.scheme != "https" or u.username or u.password or u.port not in (None, 443):
                return False
            if any(part in {".", ".."} for part in unquote(u.path).split("/")) or "\\" in unquote(u.path):
                return False
            hosts = {urlsplit(lib[k]).hostname for k in ("registry", "item_url") if lib.get(k)}
            hosts |= {h.removeprefix("www.") for h in hosts} | {"www." + h for h in hosts if h and not h.startswith("www.")}
            if u.hostname in hosts:
                return bool(u.path and u.path != "/")
            repo = urlsplit(lib.get("repo", "")).path.rstrip("/")
            return bool(repo) and u.hostname in {"github.com", "raw.githubusercontent.com"} and u.path.startswith(repo + "/")
        except ValueError:
            return False

    def surfaces(self, step, e) -> tuple[list[str], int]:
        """Library first: every surface looks at React items, chooses one, or names an objective blocker."""
        lib = component_library()
        surfaces = e.get("surfaces")
        if not isinstance(surfaces, list) or not surfaces:
            self.find("COMPONENTS", step, "list the page's 'surfaces' (each interactive part and section) with the catalog items considered for each")
            return [], 0
        react_categories = {i["category"] for i in lib["items"].values()
                            if i["stack"].startswith("react") and not i.get("unresolved")}
        chosen, reasons = [], []
        for s in surfaces:
            if not isinstance(s, dict):
                self.find("COMPONENTS", step, "each surface must be an object")
                continue
            name = s.get("surface") if self.text(s.get("surface")) else "?"
            if name == "?":
                self.find("COMPONENTS", step, "each surface needs a 'surface' name")
            if s.get("category") not in lib["categories"]:
                self.find("COMPONENTS", step, f"surface '{name}': 'category' must be a catalog category (components/CATALOG.md)")
            considered = s.get("considered")
            if not isinstance(considered, list) or not considered:
                self.find("COMPONENTS", step, f"surface '{name}': list the catalog items you looked at in 'considered'")
                considered = []
            for cid in considered:
                if not isinstance(cid, str) or cid.split("/", 1)[0] not in lib["libs"] or "/" not in cid:
                    self.find("COMPONENTS", step, f"surface '{name}': '{cid}' is not library/name for a library in components/sources.json")
                elif lib["items"].get(cid, {}).get("unresolved"):
                    self.find("COMPONENTS", step, f"surface '{name}': '{cid}' imports files its upstream never published; pick another")
            # The React libraries hold most of the polished work; HTML snippets alone are not a search.
            if s.get("category") in react_categories and not any(
                    str(lib["items"].get(c, {}).get("stack", "")).startswith("react") for c in considered):
                self.find("COMPONENTS", step, f"surface '{name}': consider at least one React item from its category; they compile into the single file")
            choice = s.get("choice")
            if choice == "native":
                reason, code = s.get("reason"), s.get("reason_code")
                if self.current_design_evidence and code == "simple-semantics":
                    kind = s.get("semantic_kind")
                    allowed = SIMPLE_SEMANTICS.get(kind, ()) if isinstance(kind, str) else ()
                    if s.get("category") not in allowed:
                        self.find("COMPONENTS", step, f"surface '{name}': simple-semantics only covers a plain link, reading or note in its matching category")
                elif not isinstance(code, str) or code not in NATIVE_REASON_CODES:
                    self.find("COMPONENTS", step, f"surface '{name}': native needs a 'reason_code' naming an objective blocker "
                                                   f"({', '.join(sorted(NATIVE_REASON_CODES))}); taste, effort and 'simpler' are not blockers")
                if not self.text(reason) or len(str(reason).split()) < 12:
                    self.find("COMPONENTS", step, f"surface '{name}': native needs a specific 'reason' for the catalog choice and required behavior")
                else:
                    reasons.append(" ".join(str(reason).lower().split()))
            elif isinstance(choice, str) and choice in considered:
                chosen.append(choice)
            else:
                self.find("COMPONENTS", step, f"surface '{name}': 'choice' must be one of 'considered' or 'native'")
        if len(set(reasons)) < len(reasons):
            self.find("COMPONENTS", step, "the same native reason is copied across surfaces; give each surface its own")
        visual = [c for s in surfaces if isinstance(s, dict) for c in [s.get("choice")]
                  if c in chosen and lib["items"].get(c, {}).get("category") in VISUAL_CATEGORIES]
        composed_depth = self.current_design_evidence and self.text(e.get("depth_composition"))
        if not visual and not self.text(e.get("depth_waiver")) and not composed_depth:
            fallback = "record the visual mechanism in 'depth_composition', or " if self.current_design_evidence else ""
            self.find("COMPONENTS", step, "no library item gives the page depth: choose one from "
                                           f"{', '.join(sorted(VISUAL_CATEGORIES))}, {fallback}"
                                           "quote the user asking for a plain page in 'depth_waiver'")
        para = self.path(self.record.get("steps", {}).get("paragraph", {}).get("path", f"{RECORD_DIR}/paragraph.md"))
        if chosen and para.is_file():
            text = para.read_text(encoding="utf-8", errors="replace")
            unnamed = [c for c in chosen if c not in text]
            if unnamed:
                self.find("COMPONENTS", step, "choose components while writing the direction: the paragraph must name each chosen item "
                                               f"(missing: {', '.join(unnamed)})")
        return chosen, len(reasons)

    def v_components(self, step, e):
        appendix = self.component_file(step, e.get("path"), e.get("sha256") or "")
        if appendix is not None:
            blocks = re.findall(r"^```implementation\n(.*?)^```[ \t]*$",
                                appendix.read_text(encoding="utf-8", errors="replace"), re.M | re.S)
            try:
                if len(blocks) != 1 or json.loads(blocks[0]) != implementation_payload(e):
                    raise ValueError("descriptor differs from receipt")
            except (ValueError, TypeError):
                self.find("COMPONENTS", step, "appendix needs one implementation JSON block matching the receipt (run: run_check.py components appendix)")
        if not self.text(e.get("stack")):
            self.find("COMPONENTS", step, "record the actual stack and output mode")
        chosen, natives = self.surfaces(step, e)
        mode = "library" if chosen else "native"
        if e.get("mode") != mode:
            self.find("COMPONENTS", step, f"mode must be '{mode}' for these surface choices")
        sources = e.get("sources")
        if mode == "native":
            if sources:
                self.find("COMPONENTS", step, "native mode cannot claim component sources")
            return f"{natives} surface(s), all native with their own reasons"
        if not isinstance(sources, list):
            sources = []
        lib = component_library()
        ids = set()
        for source in sources:
            if not isinstance(source, dict):
                self.find("COMPONENTS", step, "each source receipt must be an object")
                continue
            sid = source.get("id")
            if not self.text(sid) or sid in ids:
                self.find("COMPONENTS", step, "source ids must be nonempty and unique")
                continue
            ids.add(sid)
            library = lib["libs"].get(sid.split("/", 1)[0], {})
            item = lib["items"].get(sid)
            src = self.component_file(step, source.get("source_path"), source.get("source_sha256") or "")
            revision = source.get("revision")
            if item:
                if source.get("source_url") != item["source_url"]:
                    self.find("COMPONENTS", step, f"'{sid}': source_url must match the catalog entry")
                if revision not in {"sha256:" + item["sha256"], library.get("commit")}:
                    self.find("COMPONENTS", step, f"'{sid}': revision must be the catalog digest or the vendored commit")
                vendored = {hashlib.sha256((COMPONENTS_DIR / item["path"] / f).read_bytes()).hexdigest()
                            for f in item["files"] + ["item.json"] if (COMPONENTS_DIR / item["path"] / f).is_file()}
                if src is not None and hashlib.sha256(src.read_bytes()).hexdigest() not in vendored:
                    self.find("COMPONENTS", step, f"'{sid}': source_path is not byte-identical to a vendored file of that item (copy it with run_check.py components add)")
            elif library:
                if not self.library_url(library, source.get("source_url")):
                    self.find("COMPONENTS", step, f"'{sid}': source_url must be on that library's official registry or repository")
                if not isinstance(revision, str) or not (re.fullmatch(r"[0-9a-f]{40}", revision)
                        or revision == "sha256:" + str(source.get("source_sha256") or "")
                        and re.fullmatch(r"sha256:[0-9a-f]{64}", revision)):
                    self.find("COMPONENTS", step, f"'{sid}': revision must be an immutable commit SHA or the source SHA-256 digest")
            else:
                self.find("COMPONENTS", step, f"'{sid}': unknown library; vendored libraries are listed in components/sources.json")
            lic = self.component_file(step, source.get("license_path"))
            if lic is not None and b"Permission is hereby granted" not in lic.read_bytes():
                self.find("COMPONENTS", step, f"'{sid}': license_path is not the MIT licence text")
            if source.get("usage_path") is not None:
                self.component_file(step, source.get("usage_path"))
        missing = sorted(set(chosen) - ids)
        if missing:
            self.find("COMPONENTS", step, f"chosen items without a source receipt: {', '.join(missing)}")
        extra = sorted(ids - requirement_closure(chosen))
        if extra:
            self.find("COMPONENTS", step, f"source receipts no surface chose or requires: {', '.join(extra)}")
        return f"{len(chosen)} surface(s) from the library, {natives} native; source bytes checked, not runtime use"

    def component_build(self, step, e):
        components = self.record.get("steps", {}).get("components", {})
        if not isinstance(components, dict) or components.get("mode") != "library":
            return
        lib = component_library()
        sources = components.get("sources")
        by_id = {s["id"]: s for s in sources if isinstance(s, dict) and isinstance(s.get("id"), str)} if isinstance(sources, list) else {}
        chosen = {s.get("choice") for s in components.get("surfaces") or [] if isinstance(s, dict) and s.get("choice") != "native"}
        used = e.get("used_components")
        if not isinstance(used, list) or not used:
            self.find("COMPONENTS", step, "a library build needs 'used_components' evidence")
            used = []
        manifest = component_install.load_manifest(self.project)
        installed = (manifest or {}).get("installed", {})
        seen = set()
        for item in used:
            if not isinstance(item, dict) or not isinstance(item.get("id"), str):
                self.find("COMPONENTS", step, "used_components entries need a source 'id'")
                continue
            sid = item["id"]
            if sid not in by_id:
                self.find("COMPONENTS", step, f"used component '{sid}' has no source receipt")
            seen.add(sid)
            p = self.component_file(step, item.get("path"), item.get("sha256") or "")
            if p is None:
                continue
            rel = p.resolve().relative_to(self.project.resolve()).as_posix()
            if "/src/vendor/" in "/" + rel or rel.startswith(UPSTREAM_DIR):
                self.find("COMPONENTS", step, f"'{sid}': 'path' must be the site's own source that uses the component, not the library copy")
                continue
            module = installed.get(sid, {}).get("module")
            if module:
                if module not in p.read_text(encoding="utf-8", errors="replace"):
                    self.find("COMPONENTS", step, f"'{sid}': {item.get('path')} does not import \"{module}\"")
            else:
                source_path = by_id.get(sid, {}).get("source_path")
                if isinstance(source_path, str) and self.path(source_path).is_file() \
                        and p.read_bytes() == self.path(source_path).read_bytes():
                    self.find("COMPONENTS", step, f"'{sid}': integrated file is still the upstream demo; restyle it to the site's tokens")
        if not chosen <= seen:
            self.find("COMPONENTS", step, f"every chosen item needs evidence of use: {', '.join(sorted(chosen - seen))}")
        stacks = {lib["items"].get(sid, {}).get("stack") or lib["libs"].get(sid.split("/", 1)[0], {}).get("stack", "")
                  for sid in chosen}
        if not any(str(s).startswith("react") for s in stacks):
            return
        if manifest is None:
            self.find("COMPONENTS", step, "React components are built in the site starter: run 'run_check.py components scaffold', then add")
            return
        app = self.project / manifest["app"]
        css = app / "src" / "index.css"
        if css.is_file() and hashlib.sha256(component_install.root_css_block(css.read_text(encoding="utf-8")).encode()).hexdigest() \
                == component_install.starter_root_sha():
            self.find("COMPONENTS", step, "src/index.css still has the starter's :root tokens; set the direction's palette, radius and fonts")
        compile_result = e.get("compile")
        if not isinstance(compile_result, dict):
            self.find("COMPONENTS", step, "React components need a 'compile' receipt")
            return
        if compile_result.get("status") != "pass" or not self.text(compile_result.get("command")):
            self.find("COMPONENTS", step, "compile receipt needs the command and pass status")
        self.component_file(step, compile_result.get("output_path"))
        built = app / "dist" / "index.html"
        if not built.is_file():
            self.find("COMPONENTS", step, f"no compiled {manifest['app']}/dist/index.html")
        else:
            html = built.read_text(encoding="utf-8", errors="replace")
            if re.search(r"<script[^>]+\bsrc=|<link[^>]+rel=[\"']?stylesheet", html, re.I):
                self.find("COMPONENTS", step, "dist/index.html still loads scripts or stylesheets from separate files; build with the starter's single-file config")
            if f"{manifest['app']}/dist/index.html" not in [str(f).replace("\\", "/") for f in e.get("files") or []]:
                self.find("COMPONENTS", step, f"list {manifest['app']}/dist/index.html in build 'files'")

    def stand_ins(self, step):
        """Stand-in photos fetched with stand_in_photos.py: present, unchanged, openly licensed, credited."""
        p = self.project / RECORD_DIR / "stand-ins.json"
        if not p.is_file():
            return
        try:
            photos = json.loads(p.read_text(encoding="utf-8")).get("photos")
        except ValueError:
            photos = None
        if not isinstance(photos, list):
            self.find("PHOTOS", step, "stand-ins.json needs a 'photos' list")
            return
        for ph in photos:
            title = ph.get("title", "?") if isinstance(ph, dict) else "?"
            if not isinstance(ph, dict) or not STAND_IN_LICENCE_RX.match(str(ph.get("licence", ""))):
                self.find("PHOTOS", step, f"stand-in '{title}' has no licence that allows this use")
                continue
            if not self.text(ph.get("author")) or not str(ph.get("page", "")).startswith("https://commons.wikimedia.org/"):
                self.find("PHOTOS", step, f"stand-in '{title}' needs its author and Commons page for the credit")
            f = self.path(str(ph.get("path", "")))
            if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != ph.get("sha256"):
                self.find("PHOTOS", step, f"stand-in '{title}' is missing or no longer matches the fetched file")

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
            self.stand_ins(step)
            self.built_fonts(step, files)
            self.self_talk(step, files)
        return f"{len(files)} file(s), builder={e.get('builder', '-')}" if step == "build" else f"{len(files)} file(s)"

    def v_first_pass(self, step, e):
        return self.checks(step, e, FIRST_PASS)

    def v_objective_check(self, step, e):
        detail = self.screenshots(step, e) + "; " + self.checks(step, e, PREVIEW_CHECKS)
        self.rendered_craft(step, e)
        return detail + "; " + self.parity(step, e.get("parity")) + "; " + self.fill(step, e.get("fill"))

    def rendered_craft(self, step: str, entry: dict) -> None:
        """Require evidence of a human judgment. Screenshots do not validate the judgment itself."""
        if not self.requires_craft_evidence:
            return
        craft = entry.get("craft")
        for name in CRAFT_CHECKS:
            item = craft.get(name) if isinstance(craft, dict) else None
            if not isinstance(item, dict) or item.get("result") not in CHECK_RESULTS:
                self.find("CRAFT", step, f"'{name}' needs a rendered craft result")
                continue
            if item["result"] != "pass":
                self.find("CRAFT", step, f"'{name}' is {item['result']}; resolve or report the craft finding")
            if not self.text(item.get("evidence")):
                self.find("CRAFT", step, f"'{name}' needs an observation about the visible design")
            self.screenshots(step, item)

    def parity(self, step: str, p) -> str:
        if not isinstance(p, dict):
            self.find("PARITY", step, "no 'parity' record: compare the render with the studied gallery pages (review.md)")
            return "no parity"
        picks = {str(x.get("page", "")).strip() for x in (self.record.get("steps", {}).get("gallery", {}).get("picks") or [])
                 if isinstance(x, dict)}
        refs = p.get("references") if isinstance(p.get("references"), list) else []
        for ref in refs:
            if not isinstance(ref, dict) or str(ref.get("page", "")).strip() not in picks:
                self.find("PARITY", step, f"reference {ref.get('page') if isinstance(ref, dict) else ref!r} is not one of this run's gallery picks")
        if not refs:
            self.find("PARITY", step, "'references' needs a 1440x900 screenshot of at least one studied gallery page")
        else:
            self.screenshots(step, {"screenshots": refs}, ("1440x900",))
        axes = p.get("axes") if isinstance(p.get("axes"), dict) else {}
        gaps = 0
        for axis in PARITY_AXES:
            a = axes.get(axis)
            if not isinstance(a, dict) or a.get("verdict") not in {"level", "gap"}:
                self.find("PARITY", step, f"axis '{axis}' needs a verdict: level or gap")
                continue
            if not str(a.get("evidence", "")).strip():
                self.find("PARITY", step, f"axis '{axis}' has no observation from the two screenshots")
            if a["verdict"] == "gap":
                gaps += 1
                if not str(a.get("fix", "")).strip():
                    self.find("PARITY", step, f"axis '{axis}' names a gap but no fix")
                if a.get("result") not in {"fixed", "unresolved"}:
                    self.find("PARITY", step, f"axis '{axis}': result must be fixed or unresolved")
        return f"{len(refs)} reference(s), {gaps} gap(s)"

    def v_approval(self, step, e):
        if not str(e.get("quote", "")).strip():
            self.find("APPROVAL", step, "quote the user's approval in their own words")
        return "quoted" if e.get("quote") else "none"

    def v_first_frame(self, step, e):
        detail = self.screenshots(step, e)
        if self.record.get("route") == "client" and e.get("waived") is not True and not self.text(e.get("quote")):
            self.find("APPROVAL", step, "quote the user's reaction, or set 'waived': true if they waived the checkpoint")
        if self.current_design_evidence:
            self.journey(step, e)
        self.rendered_craft(step, e)
        return detail

    def journey(self, step, entry) -> None:
        for field in ("visitor_task", "outcome"):
            if not self.text(entry.get(field)):
                self.find("JOURNEY", step, f"describe the journey's {field} in 'first_frame'")
        if entry.get("result") != "pass":
            self.find("JOURNEY", step, "the visitor task needs a passing result before extending the design")
        observations = entry.get("observations")
        observations = observations if isinstance(observations, dict) else {}
        for state in ("opening", "below_fold", "destination", "adverse"):
            if state == "adverse" and state not in observations and self.text(entry.get("adverse_not_applicable")):
                continue
            observation = observations.get(state)
            if not isinstance(observation, dict) or not self.text(observation.get("evidence")):
                self.find("JOURNEY", step, f"record the '{state}' observation and its capture")
                continue
            self.screenshots(step, {"screenshots": [observation]}, required=())
        self.visual_findings(step, entry)

    def visual_findings(self, step, entry) -> set[str]:
        findings = entry.get("findings")
        if not isinstance(findings, list):
            self.find("JOURNEY", step, "'findings' must list substantial visual issues and their dispositions (empty is valid)")
            return set()
        ids = set()
        for issue in findings:
            if not isinstance(issue, dict) or not all(self.text(issue.get(k)) for k in ("id", "evidence")):
                self.find("JOURNEY", step, "each finding needs an id and evidence addressing the issue")
                continue
            name, status = issue["id"], issue.get("status")
            if name in ids:
                self.find("JOURNEY", step, f"record a single disposition for '{name}'")
            ids.add(name)
            if status not in ("fixed", "accepted", "unresolved"):
                self.find("JOURNEY", step, f"'{name}' needs a disposition: fixed, accepted or unresolved")
            captures = ("before", "after") if status == "fixed" else ("before",)
            paths = []
            for key in captures:
                shot = issue.get(key)
                if isinstance(shot, dict):
                    self.screenshots(step, {"screenshots": [shot]}, required=())
                    if self.text(shot.get("path")):
                        paths.append(self.path(shot["path"]).resolve())
                else:
                    self.find("JOURNEY", step, f"'{name}' needs its '{key}' capture")
            if len(paths) == 2 and paths[0] == paths[1]:
                self.find("JOURNEY", step, f"'{name}' needs a new capture after the fix")
            if status == "unresolved":
                self.find("JOURNEY", step, f"'{name}' is unresolved; it cannot be marked ready")
        return ids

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
        self.rendered_craft(step, e)
        rubric = e.get("rubric") or {}
        for dim in RUBRIC:
            item = rubric.get(dim) if isinstance(rubric, dict) else None
            if not isinstance(item, dict) or item.get("verdict") not in {"strong", "needs work", "unverified"}:
                self.find("RUBRIC", step, f"'{dim}' needs a verdict: strong, needs work or unverified")
            elif not str(item.get("evidence", "")).strip():
                self.find("RUBRIC", step, f"'{dim}' has no observable evidence")
            elif item["verdict"] == "needs work":
                self.find("RUBRIC", step, f"'{dim}' needs work: fix it or record a defect")
        if self.current_design_evidence:
            dispositions = self.visual_findings(step, e)
            polish = (self.record.get("steps") or {}).get("polish") or {}
            audits = polish.get("audits") if isinstance(polish, dict) else None
            raw = audits.get("layout_audit") if isinstance(audits, dict) else None
            if raw:
                try:
                    if not isinstance(raw, str):
                        raise ValueError("expected path or JSON string")
                    output = raw if raw.lstrip().startswith("[") else self.path(raw).read_text(encoding="utf-8")
                    layout = json.loads(output)
                    if not isinstance(layout, list) or not all(isinstance(line, str) for line in layout):
                        raise ValueError("expected layout audit strings")
                except (OSError, ValueError):
                    self.find("AUDITS", step, "layout_audit must contain the script's JSON array of findings")
                else:
                    if any(line.startswith("HERO ") for line in layout) and "HERO" not in dispositions:
                        self.find("JOURNEY", step, "give the layout audit's HERO warning a composition disposition")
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
        if not self.text(e.get("note")):
            self.find("DISCOVERY", step, "summarise the brief decisions in 'note', including why no questions were needed if applicable")
        if not self.current_design_evidence:
            return "summarised"
        questions = e.get("questions")
        if not isinstance(questions, list) or len(questions) > MAX_DISCOVERY_QUESTIONS:
            self.find("DISCOVERY", step, f"'questions' must list at most {MAX_DISCOVERY_QUESTIONS} questions actually asked; use [] when none were needed")
            return "invalid question list"
        for item in questions:
            if (not isinstance(item, dict) or item.get("basis") not in ("user", "assumed")
                    or not all(self.text(item.get(key)) for key in ("question", "answer", "decision"))):
                self.find("DISCOVERY", step, "each question needs its answer or reversible assumption, basis (user or assumed), and design decision")
        return f"{len(questions)} question(s)"

    def run(self, through: str | None) -> None:
        route = self.record.get("route")
        if route not in ROUTES:
            self.find("JSON", "-", f"unknown route '{route}'")
            return
        if route in DESIGN_ROUTES and (
                type(self.record.get("prompt_contract_version")) is not int
                or self.record.get("prompt_contract_version") != 2):
            self.find("CONTRACT_VERSION", "-", "design routes require prompt_contract_version 2; review and refresh evidence with the pinned checker, never auto-migrate old receipts")
        if route in {"preview", "client"} and (type(self.record.get("component_handoff_version")) is not int
                or self.record.get("component_handoff_version") != COMPONENT_HANDOFF_VERSION):
            self.find("COMPONENTS", "-", f"build routes require component_handoff_version {COMPONENT_HANDOFF_VERSION}; refresh real evidence, never auto-migrate receipts")
        order = ROUTES[route]
        if route in DESIGN_ROUTES and not self.current_design_evidence:
            if "design_evidence_version" in self.record:
                self.find("DISCOVERY", "-", f"unsupported design_evidence_version; this checker supports 1 and {DESIGN_EVIDENCE_VERSION}")
                return
            # Pre-existing runs keep the steps that applied when they were written.
            legacy_extras = {"preview": {"discovery", "first_frame"}, "prompt-only": {"discovery"}}
            order = [step for step in order if step not in legacy_extras.get(route, ())]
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
            if through in {"contract", "first_frame"} and status != "done" and step != "first_frame":
                self.find("OPEN", step, f"prebuild requires done; {status} cannot authorize a build")
            if through == "first_frame" and step == "first_frame" and status == "failed":
                self.find("OPEN", step, "resolve the failed representative journey before extending the design")
            if step in {"discovery", "research", "synthesis", "critique"} and status in {"unverified", "failed"}:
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
        parity = ((self.record.get("steps") or {}).get("objective_check") or {}).get("parity")
        axes = parity.get("axes") if isinstance(parity, dict) and isinstance(parity.get("axes"), dict) else {}
        failed = any(isinstance(s, dict) and s.get("status") == "failed" for s in steps) or any(
            d.get("status") == "unresolved" for d in self.record.get("defects") or []) or any(
            isinstance(a, dict) and a.get("result") == "unresolved" for a in axes.values())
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
            "update": {"output": ""}, "discovery": {"questions": []}, "primary_action": {"value": ""},
            "gallery": {"picks": [{"page": "", "role": "structure", "source": "raw", "path": f"{RECORD_DIR}/gallery/NNN-slug.txt"}]},
            "research": {"path": f"{RECORD_DIR}/research.json"},
            "synthesis": {"path": f"{RECORD_DIR}/synthesis.json"},
            "critique": {"path": f"{RECORD_DIR}/critique.json"},
            "paragraph": {"path": f"{RECORD_DIR}/paragraph.md"}, "contract": {"path": f"{RECORD_DIR}/bundle.md"},
            "components": {"mode": "", "stack": "", "surfaces": [{"surface": "", "category": "", "considered": [], "choice": "", "reason_code": "", "reason": ""}],
                           "path": f"{RECORD_DIR}/components.md", "sha256": "", "sources": []},
            "build": {"files": ["index.html"], "builder": ""}, "change": {"files": []},
            "first_pass": {"checks": {k: {"result": "", "evidence": ""} for k in FIRST_PASS}},
            "objective_check": {"screenshots": [{"path": "", "viewport": "1440x900"}, {"path": "", "viewport": "390x844"}],
                                "checks": {k: {"result": "", "evidence": ""} for k in PREVIEW_CHECKS},
                                "parity": {"references": [{"page": "", "path": "", "viewport": "1440x900"}],
                                           "axes": {k: {"verdict": "", "evidence": "", "fix": "", "result": ""} for k in PARITY_AXES}},
                                "fill": {v: f"{RECORD_DIR}/fill-{v.split('x')[0]}.json" for v in FILL_VIEWPORTS}},
            "approval": {"quote": ""},
            "first_frame": {"screenshots": [], "visitor_task": "", "outcome": "", "result": "",
                            "observations": {}, "findings": [],
                            **({"quote": "", "waived": False} if route == "client" else {})},
            "polish": {"audits": {k: "" for k in AUDIT_SCRIPTS}},
            "review": {"screenshots": [], "rubric": {k: {"verdict": "", "evidence": ""} for k in RUBRIC}, "findings": []},
            "ledger": {"evidence": []}, "read_context": {"source": ""}, "review_slice": {"screenshots": []},
            "audit_findings": {"screenshots": [], "findings": []}, "delivery": {"path": f"{RECORD_DIR}/prompt.md"},
        }.get(step, {})
        entry.update(extra)
        if step in {"first_frame", "objective_check", "review"}:
            entry["craft"] = {name: {"result": "", "evidence": "", "screenshots": []} for name in CRAFT_CHECKS}
        steps[step] = entry
    return {
        "schema": 1, "route": route, "skill_version": version,
        **({"prompt_contract_version": 2, "design_evidence_version": DESIGN_EVIDENCE_VERSION} if route in DESIGN_ROUTES else {}),
        **({"component_handoff_version": COMPONENT_HANDOFF_VERSION} if route in {"preview", "client"} else {}),
        "created": _dt.datetime.now().isoformat(timespec="seconds"),
        "request": "", "font_request": "", "pages": 1, "facts": [], "unknowns": [],
        "steps": steps, "defects": [], "final": {"status": "pending", "note": ""},
    }


def components_command(args, project: Path, record_path: Path) -> int:
    """find: search the catalog. add: copy items (and what they require) with receipts. appendix: write the handoff block."""
    # Catalog text holds arrows and symbols a Windows console code page cannot encode.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    lib = component_library()
    if not lib["items"]:
        print("run_check: no components/catalog.json beside this skill; reinstall or update the skill")
        return 2
    if args.action == "find":
        terms = [t.lower() for t in args.terms]
        hits = []
        for item in lib["items"].values():
            text = " ".join([item["id"], item["title"], item["description"], item["category"]]).lower()
            if item.get("unresolved"):
                continue
            if all(t in text for t in terms) and (not args.category or item["category"] == args.category) \
                    and (not args.stack or item["stack"].startswith(args.stack)):
                hits.append(item)
        for item in hits[:60]:
            desc = " ".join((item["description"] or item["title"]).split())[:80]
            print(f"{item['id']:<48} {item['category']:<20} {item['stack']:<22} {desc}")
        print(f"{len(hits)} match(es)" + (" (first 60 shown)" if len(hits) > 60 else ""))
        return 0

    if args.action == "scaffold":
        app, created = component_install.scaffold(project, args.app)
        print(f"run_check: {'created' if created else 'kept existing'} site starter at {app}")
        print("  Vite + React + Tailwind v4; 'npm install' then 'npm run build' writes one self-contained dist/index.html.")
        print("  Replace the :root tokens in src/index.css with the direction's palette; components add installs into src/vendor/.")
        return 0

    try:
        record = json.loads(record_path.read_text(encoding="utf-8"))
        entry = record["steps"]["components"]
    except (OSError, ValueError, KeyError):
        print(f"run_check: no preview/client run record with a components step at {record_path}")
        return 2

    if args.action == "add":
        unknown = [t for t in args.terms if t not in lib["items"]]
        if unknown or not args.terms:
            print(f"run_check: not in the catalog: {', '.join(unknown) or '(none given)'}; try: components find <words>")
            return 2
        sources = [s for s in entry.get("sources") or [] if isinstance(s, dict)]
        have = {s.get("id") for s in sources}
        npm, css = set(), []
        for cid in sorted(requirement_closure(args.terms)):
            item = lib["items"].get(cid)
            if item is None:
                print(f"  note: {cid} is required but not vendored; fetch it from its official registry")
                continue
            lib_id, name = cid.split("/", 1)
            src_dir, dest = COMPONENTS_DIR / item["path"], project / UPSTREAM_DIR / lib_id / name
            dest.mkdir(parents=True, exist_ok=True)
            for f in item["files"] + ["item.json"]:
                (dest / f).write_bytes((src_dir / f).read_bytes())
            licence = project / UPSTREAM_DIR / lib_id / "LICENSE"
            licence.write_bytes((COMPONENTS_DIR / "vendor" / lib_id / "LICENSE").read_bytes())
            code = [f for f in item["files"] if not f.endswith(".json")]
            main_file = next((f for f in code if f.rsplit(".", 1)[0] == name), code[0] if code else
                             (item["files"][0] if item["files"] else "item.json"))
            npm.update(item["dependencies"])
            meta = json.loads((src_dir / "item.json").read_text(encoding="utf-8"))
            if meta.get("css") or meta.get("cssVars"):
                css.append(cid)
            if cid in have:
                continue
            sources.append({"id": cid, "source_url": item["source_url"], "revision": "sha256:" + item["sha256"],
                            "source_path": f"{UPSTREAM_DIR}/{lib_id}/{name}/{main_file}",
                            "source_sha256": hashlib.sha256((dest / main_file).read_bytes()).hexdigest(),
                            "license_path": f"{UPSTREAM_DIR}/{lib_id}/LICENSE"})
            have.add(cid)
            print(f"  added {cid} → {UPSTREAM_DIR}/{lib_id}/{name}/ ({len(item['files'])} file(s), {item['stack']})")
        entry["sources"] = sources
        record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        if component_install.load_manifest(project) is None:
            if npm:
                print("  npm dependencies: " + " ".join(sorted(npm)))
            if css:
                print("  CSS or CSS variables to merge from item.json: " + ", ".join(css))
            print("No site starter yet: run 'components scaffold' and add again to install these into it.")
            return 0
        closure = [lib["items"][c] for c in sorted(requirement_closure(args.terms)) if c in lib["items"]]
        report = component_install.install(project, closure)
        for cid, module in report["imports"].items():
            if cid in args.terms:
                print(f"  import from \"{module}\"   ({cid})")
        for note in report["notes"]:
            print("  " + note)
        if report["deps"]:
            print("  added to package.json: " + " ".join(report["deps"]) + "  (run npm install)")
        for miss in report["unresolved"]:
            print("  UNRESOLVED import " + miss)
        print("Use them in the site's own files (src/App.tsx and its sections) and list those files in build.used_components.")
        return 0

    path = project / (entry.get("path") or f"{RECORD_DIR}/components.md")
    block = "```implementation\n" + json.dumps(implementation_payload(entry), indent=1, ensure_ascii=False) + "\n```"
    if path.is_file():
        text = path.read_text(encoding="utf-8")
        text, n = re.subn(r"^```implementation\n.*?^```[ \t]*$", lambda _: block, text, count=1, flags=re.M | re.S)
        if not n:
            text = block + "\n\n" + text
    else:
        text = (block + "\n\nDependencies and versions: \nTheme and token wiring: \n"
                "Build command and output directory: \nLimitations: \n")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")
    entry["path"] = path.relative_to(project).as_posix() if path.is_relative_to(project) else str(path)
    entry["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"run_check: wrote {entry['path']} and its sha256; rerun this after editing the prose, then paste the file into the bundle unchanged")
    return 0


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
    comp = sub.add_parser("components", help="find, add and hand off vendored components")
    comp.add_argument("action", choices=["find", "scaffold", "add", "appendix"])
    comp.add_argument("--app", default="site", help="scaffold: folder for the site starter (default site)")
    comp.add_argument("terms", nargs="*", help="find: search words; add: catalog ids (library/name)")
    comp.add_argument("--project", default=".")
    comp.add_argument("--category")
    comp.add_argument("--stack", help="find: html or react")
    args = parser.parse_args(argv)
    project = Path(args.project).resolve()
    record_path = project / RECORD_DIR / RECORD_NAME

    if args.command == "components":
        return components_command(args, project, record_path)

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
            print("Before building run: check --through contract. Before extending run: check --through first_frame. At the end run: check")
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
