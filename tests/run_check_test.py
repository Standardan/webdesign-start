#!/usr/bin/env python3
"""Tests for webdesign-start/scripts/run_check.py (standard library only).

python tests/run_check_test.py

A complete preview run must be clean; each skipped or faked step must fail with its own code.
"""
from __future__ import annotations

import copy
import io
import hashlib
import json
import re
import struct
import sys
import tempfile
import unittest
import zlib
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "webdesign-start" / "scripts"))
import run_check  # noqa: E402

# Fixtures hash the str they write; Windows text mode (CRLF, cp1252) would break every hash.
_write_text, _read_text = Path.write_text, Path.read_text
Path.write_text = lambda self, data, encoding="utf-8", errors=None, newline="": _write_text(
    self, data, encoding, errors, newline)
Path.read_text = lambda self, encoding="utf-8", errors=None, newline=None: _read_text(
    self, encoding, errors, newline)

PARAGRAPH = (
    'Design "Harbor Lane Tires — Fitted While You Wait", a fictional two-bay tire shop on a harbor road, '
    "made as a service counter ticket in a plain, workshop-clean language. Ground: concrete floor grey "
    "#e9e7e2 with faint aggregate; palette: tread black #1d1f21 for type and the hero band, valve-cap "
    "red #c8102e used only for the booking button and focus rings, and sidewall-letter white #fafafa "
    "for small marks. Type: a condensed grotesque (Arial Narrow, Roboto Condensed, sans-serif) at 800 "
    "for the headline with tight tracking, 17px system sans for text, tabular numerals for sizes and "
    "prices. Hero: a single tire drawn in SVG at three quarters, its tread pattern crisp, with the "
    'headline "Tires on in an hour." left and a two-field booking strip (tire size, preferred time) '
    "fully inside the first phone screen. Sections: services as a ticket with four torn stubs "
    "(fitting, balancing, puncture repair, seasonal storage); hours and the address as a counter "
    "card exactly as supplied; a size guide as a sidewall diagram you read like a label. "
    "Components: the preferred-time field is coss/p-date-picker-1 labelled 'we confirm by message', and "
    "the hero band ground is magicui/retro-grid in tread black. "
    "Interactions: tapping a stub swaps the price note; typing a size highlights it on the diagram. "
    "Mobile: the tire sits above the booking strip and the stubs become one column. Plain, exact, calm."
)


def png(path: Path, width: int, height: int) -> None:
    raw = b"".join(b"\x00" + b"\x00" * (3 * width) for _ in range(height))
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw, 1)) + chunk(b"IEND", b""))


def good_run(project: Path) -> dict:
    d = project / ".webdesign-start"
    (d / "gallery").mkdir(parents=True)
    for slug in ("012-workshop-manual", "047-ticket-counter"):
        # Shaped like the real gallery files: three "=== ... ===" sections, several kilobytes.
        (d / "gallery" / f"{slug}.txt").write_text(
            f"{slug}\n\n=== PROMPT (exact prompt used) ===\n" + "A dense creative direction paragraph. " * 60
            + "\n\n=== DESCRIPTION ===\n" + "What the page is. " * 10
            + "\n\n=== MAJOR VISUAL TECHNIQUES ===\n- canvas\n- svg\n", encoding="utf-8")
    (d / "paragraph.md").write_text(PARAGRAPH + "\n", encoding="utf-8")
    (d / "bundle.md").write_text(PARAGRAPH + "\n\n" + run_check.canonical_contract()
                                 + "\n\nVERIFIED FACTS (the only facts available)\n- Harbor Lane Tires\n\nDeliver one self-contained index.html\n",
                                 encoding="utf-8")
    (project / "index.html").write_text("<!doctype html><title>Harbor Lane Tires</title>", encoding="utf-8")
    png(d / "shots" / "desktop.png", 1440, 900)
    png(d / "shots" / "phone.png", 780, 1688)  # a 2x capture of 390x844
    record = run_check.template("preview", project)
    record["request"] = "a site for my tire shop"
    record["facts"] = [{"fact": "Name: Harbor Lane Tires", "source": "user message"},
                       {"fact": "Services: fitting, balancing, puncture repair, storage", "source": "user message"}]
    record["unknowns"] = ["phone number", "prices"]
    s = record["steps"]
    s["update"].update(status="done", output='{"status": "up-to-date", "version": "3.1.0"}')
    s["discovery"].update(status="done", note="The project brief establishes the shop, services and fitting journey.")
    s["facts"].update(status="done")
    s["primary_action"].update(status="done", value="Book a fitting slot: customers book by size and time")
    s["gallery"].update(status="done", picks=[
        {"page": "012-workshop-manual", "role": "structure", "source": "raw", "path": ".webdesign-start/gallery/012-workshop-manual.txt"},
        {"page": "047-ticket-counter", "role": "tone", "source": "mirror", "path": ".webdesign-start/gallery/047-ticket-counter.txt"}])
    research = {
        "request": record["request"], "primary_action": s["primary_action"]["value"],
        "discovery": {key: s["discovery"][key] for key in ("note", "questions")},
        "facts": record["facts"],
        "unknowns": [{"question": q, "handling": "Omit from public copy until supplied."} for q in record["unknowns"]],
        "industry_sites": [{"url": f"https://{host}/", "sections": ["Services", "Prices", "Book", "Find us"]}
                           for host in ("www.northtyres.example", "fitandgo.example", "roadside-tyres.example")],
        "visitor_sections": [{"heading": h, "content": "What a driver needs here.", "seen_on": ["https://fitandgo.example/"], "source": src}
                             for h, src in (("Services & prices", "sample"), ("Book a fitting", "fact"), ("Find us", "sample"))],
        **{key: {"statement": "Specific visitor or asset decision for this tire shop.",
                 "basis": "inferred", "evidence": "Reasoning from user-supplied trade and services, not a verified claim."}
           for key in run_check.RESEARCH_FIELDS},
    }
    (d / "research.json").write_text(json.dumps(research), encoding="utf-8")
    synthesis = {
        "research_sha256": hashlib.sha256((d / "research.json").read_bytes()).hexdigest(),
        "gallery_evidence": [{"page": pick["page"], "source": pick["source"], "path": pick["path"],
                              "sha256": hashlib.sha256((project / pick["path"]).read_bytes()).hexdigest()}
                             for pick in s["gallery"]["picks"]],
        "transformations": [{"page": pick["page"], "principle": "Make service decisions visible.",
                             "business_fit": "Visitor needs fitting information.", "adaptation": "Use real tire-size guidance.",
                             "rejected": "Do not copy fictional proof or visual assets."} for pick in s["gallery"]["picks"]],
        "direction": {key: "Specific composed decision; static where appropriate."
                      for key in run_check.DIRECTION_FIELDS + run_check.JOURNEY_DIRECTION_FIELDS},
    }
    (d / "synthesis.json").write_text(json.dumps(synthesis), encoding="utf-8")
    critique = {
        "paragraph_sha256": hashlib.sha256((d / "paragraph.md").read_bytes()).hexdigest(),
        "synthesis_sha256": hashlib.sha256((d / "synthesis.json").read_bytes()).hexdigest(),
        "checks": {key: {"result": "pass", "evidence": "Specific observation of the prompt, not a render claim.", "passage": "Mobile: the tire sits above the booking strip"} for key in run_check.PROMPT_CHECKS + run_check.CRAFT_CHECKS},
        "revisions": 0,
    }
    (d / "critique.json").write_text(json.dumps(critique), encoding="utf-8")
    for key in ("research", "synthesis", "critique"):
        s[key]["status"] = "done"
    s["paragraph"].update(status="done")
    s["components"].update(status="done", mode="native", stack="HTML/CSS static",
                           depth_waiver="User: 'keep it a plain text page, no effects at all'", surfaces=[{
        "surface": "Call-to-book link", "category": "actions", "considered": ["hyperui/marketing-buttons-1", "shadcn/button"],
        "choice": "native", "reason_code": "no-match",
        "reason": "The page is one sentence of text with an inline tel link; both button items render a boxed control, and the user asked for plain text."}])
    appendix = "IMPLEMENTATION\n```implementation\n" + json.dumps(run_check.implementation_payload(s["components"])) + "\n```"
    (d / "components.md").write_text(appendix, encoding="utf-8")
    with (d / "bundle.md").open("a", encoding="utf-8") as stream:
        stream.write("\n" + appendix + "\n")
    s["components"]["sha256"] = hashlib.sha256(appendix.encode()).hexdigest()
    s["contract"].update(status="done")
    s["build"].update(status="done", builder="fresh")
    for k in run_check.FIRST_PASS:
        s["first_pass"]["checks"][k] = {"result": "pass", "evidence": f"{k} checked in the render"}
    s["first_pass"]["status"] = "done"
    s["objective_check"].update(status="done", screenshots=[
        {"path": ".webdesign-start/shots/desktop.png", "viewport": "1440x900"},
        {"path": ".webdesign-start/shots/phone.png", "viewport": "390x844"}])
    desktop, phone = s["objective_check"]["screenshots"]
    png(d / "shots/fitment.png", 780, 1688)
    destination = {**phone, "path": ".webdesign-start/shots/fitment.png"}
    s["first_frame"].update(status="done", screenshots=[desktop, phone], visitor_task="Find the fitting option.", result="pass",
                            outcome="The phone link opens the fitting section from the service list.",
                            observations={
                                "opening": {**desktop, "evidence": "The service title lines up with the booking strip."},
                                "below_fold": {**phone, "evidence": "The service summary leads into the fitting choices."},
                                "destination": {**destination, "evidence": "The fitting section exposes the expected sizes."},
                                "adverse": {**destination, "evidence": "The fitting control shows a complete keyboard focus ring."},
                            })
    for step in ("first_frame", "objective_check"):
        s[step]["craft"] = {
            "primary_action": {"result": "pass", "screenshots": [desktop, phone],
                               "evidence": "Size and selected slot are grouped next to the focused booking action."},
            "section_flow": {"result": "pass", "screenshots": [desktop, phone],
                             "evidence": "The fitting choices pick up the tire specification directly above."},
        }
    for k in run_check.PREVIEW_CHECKS:
        s["objective_check"]["checks"][k] = {"result": "pass", "evidence": f"{k} verified"}
    png(d / "shots/ref-012.png", 1440, 900)
    s["objective_check"]["parity"] = {
        "references": [{"page": "012-workshop-manual", "path": ".webdesign-start/shots/ref-012.png", "viewport": "1440x900"}],
        "axes": {k: {"verdict": "level", "evidence": f"{k} matches the reference at the same size"} for k in run_check.PARITY_AXES}}
    s["objective_check"]["parity"]["axes"]["crafted_detail"] = {
        "verdict": "gap", "evidence": "one drawn object on a bare ground; the reference fills its frame",
        "fix": "added the bench, tools and lamp named in the paragraph", "result": "fixed"}
    for viewport, name in (("1440x900", "fill-1440.json"), ("390x844", "fill-390.json")):
        (d / name).write_text(json.dumps({"metrics": {"viewport": viewport, "medianSpanPct": 82, "headingTexts": [
            "Tires on in an hour.", "Services and prices", "Book a fitting", "Find us"]}, "findings": []}), encoding="utf-8")
    s["objective_check"]["fill"] = {"1440x900": ".webdesign-start/fill-1440.json", "390x844": ".webdesign-start/fill-390.json"}
    record["final"] = {"status": "ready", "note": ""}
    return record


def check(project: Path, record: dict, *extra: str) -> tuple[int, str]:
    (project / ".webdesign-start" / "run.json").write_text(json.dumps(record), encoding="utf-8")
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = run_check.main(["check", "--project", str(project), *extra])
    return code, buf.getvalue()


class RunCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name)
        self.record = good_run(self.project)

    def tearDown(self):
        self.tmp.cleanup()

    def assertCode(self, record: dict, code: str, *extra: str) -> str:
        status, out = check(self.project, record, *extra)
        self.assertEqual(status, 1, out)
        self.assertRegex(out, rf"(?m)^{code} ", out)
        return out

    def mutate(self, fn) -> dict:
        r = copy.deepcopy(self.record)
        fn(r)
        return r

    def test_complete_run_is_clean(self):
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)
        self.assertIn("run_check: clean", out)

    def test_init_writes_checklist_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as other:
            buf = io.StringIO()
            with redirect_stdout(buf):
                self.assertEqual(run_check.main(["init", "preview", "--project", other]), 0)
                self.assertEqual(run_check.main(["init", "preview", "--project", other]), 2)
            self.assertIn("objective_check", buf.getvalue())
            status, out = check(Path(other), json.loads((Path(other) / ".webdesign-start/run.json").read_text()))
            self.assertEqual(status, 1)
            self.assertIn("OPEN [update]", out)

    def test_pending_step_is_open(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["gallery"].update(status="pending")), "OPEN")

    def test_updater_output_required(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["update"].update(output="ran it")), "UPDATE")

    def test_fact_without_source(self):
        self.assertCode(self.mutate(lambda r: r["facts"].append({"fact": "Open since 1998", "source": "assumed"})), "FACTS")

    def test_gallery_text_must_be_real(self):
        (self.project / ".webdesign-start/gallery/012-workshop-manual.txt").write_text("summary only", encoding="utf-8")
        self.assertCode(self.record, "GALLERY")

    def test_saved_404_page_is_caught(self):
        # curl -sL on a wrong page number exits 0 and saves this body.
        (self.project / ".webdesign-start/gallery/047-ticket-counter.txt").write_text("404: Not Found", encoding="utf-8")
        out = self.assertCode(self.record, "GALLERY")
        self.assertIn("14 bytes", out)

    def test_gallery_summary_needs_reason(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["gallery"]["picks"][0].update(source="summary", path="")), "GALLERY")

    def test_one_pick_is_not_enough(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["gallery"]["picks"].pop()), "GALLERY")

    def test_all_prebuild_prerequisites_must_be_done(self):
        steps = run_check.ROUTES["preview"][:run_check.ROUTES["preview"].index("contract") + 1]
        for step in steps:
            for state in ("pending", "unverified", "failed", "skipped"):
                with self.subTest(step=step, state=state):
                    r = copy.deepcopy(self.record)
                    r["steps"][step].update(status=state, note="Cannot complete.")
                    self.assertCode(r, "OPEN", "--through", "contract")

    def test_one_character_is_not_a_prompt(self):
        (self.project / ".webdesign-start/paragraph.md").write_text("x")
        self.assertCode(self.record, "PARAGRAPH")

    def test_synthesis_detects_gallery_content_change(self):
        p = self.project / ".webdesign-start/gallery/012-workshop-manual.txt"
        p.write_text(p.read_text() + "Changed mechanism")
        self.assertCode(self.record, "SYNTHESIS")

    def test_synthesis_detects_gallery_source_change(self):
        self.record["steps"]["gallery"]["picks"][0]["source"] = "mirror"
        self.assertCode(self.record, "SYNTHESIS")

    def test_summary_fallback_evidence_is_bound(self):
        picks = self.record["steps"]["gallery"]["picks"]
        picks[0] = {"page": picks[0]["page"], "source": "summary", "reason": "Mirror absent; raw fetch failed.", "summary": "Workshop layout explained in our own words."}
        self.edit_receipt("synthesis", lambda r: r["gallery_evidence"].__setitem__(0, dict(picks[0])))
        synthesis = self.project / ".webdesign-start/synthesis.json"
        self.edit_receipt("critique", lambda r: r.update(synthesis_sha256=hashlib.sha256(synthesis.read_bytes()).hexdigest()))
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)
        picks[0]["summary"] = "A different summary."
        self.assertCode(self.record, "SYNTHESIS")

    def test_critique_passage_must_be_in_final_prompt(self):
        self.edit_receipt("critique", lambda r: r["checks"]["mobile"].update(passage="This text is not in the prompt."))
        self.assertCode(self.record, "CRITIQUE")

    def test_critique_passage_cannot_be_empty(self):
        self.edit_receipt("critique", lambda r: r["checks"]["specificity"].update(passage=" "))
        self.assertCode(self.record, "CRITIQUE")

    def test_empty_paragraph(self):
        (self.project / ".webdesign-start/paragraph.md").write_text("# Heading only\n", encoding="utf-8")
        self.assertCode(self.record, "PARAGRAPH")

    def edit_receipt(self, name, change):
        path = self.project / f".webdesign-start/{name}.json"
        data = json.loads(path.read_text())
        change(data)
        path.write_text(json.dumps(data))

    def test_required_design_steps_each_block(self):
        for key in ("discovery", "research", "synthesis", "critique"):
            with self.subTest(key=key):
                record = copy.deepcopy(self.record)
                del record["steps"][key]
                self.assertCode(record, "OPEN", "--through", "contract")

    def test_unverified_and_failed_design_receipts_block_gate(self):
        for key in ("discovery", "research", "synthesis", "critique"):
            for status in ("unverified", "failed"):
                with self.subTest(key=key, status=status):
                    record = copy.deepcopy(self.record)
                    record["steps"][key].update(status=status, note="Cannot complete this evidence.")
                    self.assertCode(record, "OPEN", "--through", "contract")

    def test_research_request_change_invalidates_brief(self):
        self.record["request"] = "A different website request"
        self.assertCode(self.record, "RESEARCH")

    def test_discovery_answer_requires_decision_and_stays_bound_to_the_brief(self):
        question = {"question": "Should visitors call or request a time online?",
                    "answer": "Request a time online.", "basis": "user"}
        self.record["steps"]["discovery"]["questions"].append(question)
        self.assertCode(self.record, "DISCOVERY", "--through", "contract")
        question["decision"] = "Lead with the fitting request."
        self.assertCode(self.record, "RESEARCH", "--through", "contract")
        self.edit_receipt("research", lambda r: r["discovery"].update(questions=[question]))
        directory = self.project / ".webdesign-start"
        self.edit_receipt("synthesis", lambda s: s.update(
            research_sha256=hashlib.sha256((directory / "research.json").read_bytes()).hexdigest()))
        self.edit_receipt("critique", lambda c: c.update(
            synthesis_sha256=hashlib.sha256((directory / "synthesis.json").read_bytes()).hexdigest()))
        status, out = check(self.project, self.record, "--through", "contract")
        self.assertEqual(status, 0, out)

    def test_discovery_budget(self):
        questions = [{"question": f"Question {i}?", "answer": "A user answer.",
                      "basis": "user", "decision": "A design decision."} for i in range(6)]
        self.record["steps"]["discovery"]["questions"] = questions
        out = self.assertCode(self.record, "DISCOVERY", "--through", "contract")
        self.assertIn("at most 5", out)

    def test_discovery_without_questions_needs_a_readback(self):
        self.record["steps"]["discovery"]["note"] = ""
        self.assertCode(self.record, "DISCOVERY", "--through", "contract")

    def test_legacy_preview_has_no_new_discovery_or_journey_requirements(self):
        self.record.pop("design_evidence_version")
        for step in ("discovery", "first_frame"):
            self.record["steps"].pop(step)
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)

    def test_unsupported_evidence_version_is_reported(self):
        self.record["design_evidence_version"] = True
        out = self.assertCode(self.record, "DISCOVERY")
        self.assertIn("unsupported design_evidence_version", out)

    def test_design_request_cannot_be_empty(self):
        self.record["request"] = ""
        self.assertCode(self.record, "RESEARCH")

    def test_research_action_change_invalidates_brief(self):
        self.record["steps"]["primary_action"]["value"] = "Visit in person rather than book"
        self.assertCode(self.record, "RESEARCH")

    def test_research_requires_basis_and_reason(self):
        self.edit_receipt("research", lambda r: r["audience"].update(basis="guess", evidence=""))
        self.assertCode(self.record, "RESEARCH")

    def test_research_requires_handled_unknowns(self):
        self.edit_receipt("research", lambda r: r.update(unknowns=[]))
        self.assertCode(self.record, "RESEARCH")

    def test_research_facts_cannot_drift(self):
        self.record["facts"].append({"fact": "New factual statement", "source": "user"})
        self.assertCode(self.record, "RESEARCH")

    def test_research_claimed_verification_needs_real_evidence(self):
        self.edit_receipt("research", lambda r: r["asset_strategy"].update(basis="verified", evidence="assumed"))
        self.assertCode(self.record, "RESEARCH")

    def test_synthesis_hash_rejects_stale_research(self):
        self.edit_receipt("research", lambda r: r["audience"].update(statement="Changed audience"))
        self.assertCode(self.record, "SYNTHESIS")

    def test_synthesis_requires_current_gallery_ids(self):
        self.edit_receipt("synthesis", lambda r: r["transformations"][0].update(page="999-other"))
        self.assertCode(self.record, "SYNTHESIS")

    def test_synthesis_rejects_duplicate_reference(self):
        self.edit_receipt("synthesis", lambda r: r["transformations"].__setitem__(1, r["transformations"][0]))
        self.assertCode(self.record, "SYNTHESIS")

    def test_synthesis_requires_rejection_and_mobile_decision(self):
        self.edit_receipt("synthesis", lambda r: (r["transformations"][0].update(rejected=""), r["direction"].pop("mobile")))
        self.assertCode(self.record, "SYNTHESIS")

    def test_critique_binds_final_prompt(self):
        path = self.project / ".webdesign-start/paragraph.md"
        path.write_text(path.read_text() + " Changed mobile composition.")
        self.assertCode(self.record, "CRITIQUE")

    def test_critique_binds_direction(self):
        self.edit_receipt("synthesis", lambda r: r["direction"].update(idea="Changed idea"))
        self.assertCode(self.record, "CRITIQUE")

    def test_missing_craft_critique_blocks_prebuild(self):
        for name in run_check.CRAFT_CHECKS:
            with self.subTest(name=name):
                original = (self.project / ".webdesign-start/critique.json").read_text()
                self.edit_receipt("critique", lambda r: r["checks"].pop(name))
                out = self.assertCode(self.record, "CRITIQUE", "--through", "contract")
                self.assertIn(f"{name} needs pass/fail/unverified", out)
                (self.project / ".webdesign-start/critique.json").write_text(original)

    def test_critique_failure_or_unverified_cannot_pass(self):
        for result in ("fail", "unverified"):
            self.edit_receipt("critique", lambda r: r["checks"]["coherence"].update(result=result))
            self.assertCode(self.record, "CRITIQUE", "--through", "contract")

    def test_critique_needs_specific_evidence(self):
        self.edit_receipt("critique", lambda r: r["checks"]["factual_fidelity"].update(evidence=""))
        self.assertCode(self.record, "CRITIQUE")

    def test_critique_correction_is_bounded(self):
        self.edit_receipt("critique", lambda r: r.update(revisions=2))
        self.assertCode(self.record, "CRITIQUE")

    def test_critique_boolean_is_not_count(self):
        self.edit_receipt("critique", lambda r: r.update(revisions=True))
        self.assertCode(self.record, "CRITIQUE")

    def test_claimed_correction_requires_changed_prior_prompt(self):
        self.edit_receipt("critique", lambda r: r.update(revisions=1, prior_paragraph_path=".webdesign-start/paragraph.md", revision_note="Changed nothing"))
        self.assertCode(self.record, "CRITIQUE")

    def test_documented_single_correction_passes(self):
        (self.project / ".webdesign-start/paragraph-before.md").write_text("Earlier prompt with a named issue.")
        self.edit_receipt("critique", lambda r: r.update(revisions=1, prior_paragraph_path=".webdesign-start/paragraph-before.md", revision_note="Clarified mobile composition."))
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)

    def test_malformed_receipts_fail_without_traceback(self):
        for key, code in (("research", "RESEARCH"), ("synthesis", "SYNTHESIS"), ("critique", "CRITIQUE")):
            path = self.project / f".webdesign-start/{key}.json"
            prior = path.read_bytes()
            for content in ("[]", "{broken", "null"):
                path.write_text(content)
                self.assertCode(self.record, code)
            path.write_bytes(prior)

    def test_short_unquoted_monochrome_prompt_is_not_syntax_failure(self):
        # This checks absence of arbitrary style quotas, not that this prompt is good.
        path = self.project / ".webdesign-start/paragraph.md"
        path.write_text("Create a quiet monochrome catalogue with no motion. Keep original specimen photographs large; place buying details beside each specimen. On mobile, photos precede their corresponding details.")
        checker = run_check.Checker(self.project, self.record)
        checker.v_paragraph("paragraph", self.record["steps"]["paragraph"])
        self.assertEqual(checker.findings, [])

    def test_prompt_transport_bound(self):
        (self.project / ".webdesign-start/paragraph.md").write_text("x" * 32769)
        self.assertCode(self.record, "PARAGRAPH")

    def test_entire_prompt_must_reach_builder(self):
        b = self.project / ".webdesign-start/bundle.md"
        b.write_text(b.read_text().replace("Plain, exact, calm.", "A different ending."))
        self.assertCode(self.record, "CONTRACT")

    def test_design_contract_version_required(self):
        for version in (None, 1, "2", True, 3):
            with self.subTest(version=version):
                record = copy.deepcopy(self.record)
                if version is None:
                    record.pop("prompt_contract_version")
                else:
                    record["prompt_contract_version"] = version
                self.assertCode(record, "CONTRACT_VERSION", "--through", "contract")

    def test_init_sets_contract_version_only_for_design_routes(self):
        for route in run_check.ROUTES:
            record = run_check.template(route, self.project)
            self.assertEqual(record["schema"], 1)
            if route in {"preview", "client", "prompt-only"}:
                self.assertEqual(record["prompt_contract_version"], 2)
                self.assertEqual(record["design_evidence_version"], run_check.DESIGN_EVIDENCE_VERSION)
            else:
                self.assertNotIn("prompt_contract_version", record)
                self.assertNotIn("design_evidence_version", record)

    def test_non_design_routes_do_not_gain_research(self):
        for route in ("audit", "small-change"):
            record = run_check.template(route, self.project)
            for key in ("discovery", "research", "synthesis", "critique", "first_frame"):
                self.assertNotIn(key, record["steps"])

    def test_craft_failure_blocks_extension(self):
        self.record["steps"]["first_frame"]["craft"]["primary_action"]["result"] = "fail"
        out = self.assertCode(self.record, "CRAFT", "--through", "first_frame")
        self.assertIn("'primary_action' is fail", out)

    def test_final_section_flow_requires_evidence_and_both_viewports(self):
        section = self.record["steps"]["objective_check"]["craft"]["section_flow"]
        section.update(evidence="", screenshots=section["screenshots"][:1])
        out = self.assertCode(self.record, "CRAFT")
        self.assertIn("'section_flow' needs an observation", out)
        self.assertIn("no verified screenshot at 390x844", out)

    def test_version_one_design_keeps_previous_evidence_requirements(self):
        self.record["design_evidence_version"] = 1
        for step in ("first_frame", "objective_check"):
            self.record["steps"][step].pop("craft")
        self.edit_receipt("critique", lambda r: [r["checks"].pop(key) for key in run_check.CRAFT_CHECKS])
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)

    def test_journey_gate_requires_a_destination_capture(self):
        journey = self.record["steps"]["first_frame"]
        journey["observations"].pop("destination")
        out = self.assertCode(self.record, "JOURNEY", "--through", "first_frame")
        self.assertIn("'destination' observation", out)

    def test_failed_journey_blocks_extension(self):
        self.record["steps"]["first_frame"]["result"] = "fail"
        out = self.assertCode(self.record, "JOURNEY", "--through", "first_frame")
        self.assertIn("passing result", out)

    def test_preview_can_reuse_journey_capture_when_no_adverse_state_applies(self):
        journey = self.record["steps"]["first_frame"]
        journey["observations"].pop("adverse")
        journey["adverse_not_applicable"] = "The static service information has no empty or pending state."
        status, out = check(self.project, self.record, "--through", "first_frame")
        self.assertEqual(status, 0, out)

    def test_waiving_client_feedback_does_not_waive_journey_evidence(self):
        self.record["route"] = "client"
        self.record["steps"]["approval"] = {"status": "done", "quote": "Go ahead with that direction."}
        journey = self.record["steps"]["first_frame"]
        journey["waived"] = True
        status, out = check(self.project, self.record, "--through", "first_frame")
        self.assertEqual(status, 0, out)
        journey["observations"].pop("opening")
        self.assertCode(self.record, "JOURNEY", "--through", "first_frame")
        journey["waived"] = "yes"
        self.assertCode(self.record, "APPROVAL", "--through", "first_frame")

    def test_open_journey_finding_blocks_ready_and_fixes_need_after_capture(self):
        journey = self.record["steps"]["first_frame"]
        issue = {"id": "focus", "evidence": "A clipped focus outline makes the control hard to locate.",
                 "status": "unresolved", "before": journey["screenshots"][1]}
        journey["findings"] = [issue]
        self.assertCode(self.record, "FINAL")
        issue["status"] = "fixed"
        self.assertIn("'after' capture", self.assertCode(self.record, "JOURNEY"))
        issue["after"] = issue["before"]
        self.assertIn("new capture", self.assertCode(self.record, "JOURNEY"))
        issue["after"] = journey["observations"]["destination"]
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)

    def test_client_hero_warning_requires_composition_disposition(self):
        self.record["route"] = "client"
        steps = self.record["steps"]
        steps["approval"] = {"status": "done", "quote": "Go ahead with that direction."}
        steps["first_frame"]["waived"] = True
        self.record["steps"]["polish"] = {"status": "done", "audits": {
            "layout_audit": '["HERO the first frame is the formula"]', "copy_audit": "[]", "page_audit": "[]"}}
        shot = steps["first_frame"]["screenshots"][0]
        steps["review"] = {"status": "done", "screenshots": steps["first_frame"]["screenshots"], "findings": [],
                           "craft": steps["objective_check"]["craft"],
                           "rubric": {key: {"verdict": "strong", "evidence": "Observed in the saved render."}
                                      for key in run_check.RUBRIC}}
        out = self.assertCode(self.record, "JOURNEY", "--through", "review")
        self.assertIn("HERO warning", out)
        steps["review"]["findings"].append({"id": "HERO", "status": "accepted", "before": shot,
                                             "evidence": "The illustration aligns with the fitting strip and directs the eye to it."})
        status, out = check(self.project, self.record, "--through", "review")
        self.assertEqual(status, 0, out)


    def test_contract_must_be_unchanged(self):
        b = self.project / ".webdesign-start/bundle.md"
        b.write_text(b.read_text(encoding="utf-8").replace("at least 16px", "at least 14px"), encoding="utf-8")
        self.assertCode(self.record, "CONTRACT")

    def test_contract_survives_crlf(self):
        b = self.project / ".webdesign-start/bundle.md"
        b.write_bytes(b.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)

    def test_wrong_screenshot_size(self):
        png(self.project / ".webdesign-start/shots/phone.png", 1280, 720)
        self.assertCode(self.record, "SHOT")

    def test_missing_screenshot_file(self):
        (self.project / ".webdesign-start/shots/desktop.png").unlink()
        self.assertCode(self.record, "EVIDENCE")

    def test_failed_check_blocks(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["first_pass"]["checks"]["overflow"].update(result="fail")), "CHECKS")

    def test_check_needs_evidence(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["objective_check"]["checks"]["access"].update(evidence="")), "CHECKS")

    def parity(self, fn) -> dict:
        return self.mutate(lambda r: fn(r["steps"]["objective_check"]["parity"]))

    def test_parity_record_required(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["objective_check"].pop("parity")), "PARITY")

    def test_parity_reference_must_be_a_studied_pick(self):
        self.assertCode(self.parity(lambda p: p["references"][0].update(page="099-something-else")), "PARITY")

    def test_parity_reference_needs_a_real_screenshot(self):
        png(self.project / ".webdesign-start/shots/ref-012.png", 390, 844)
        self.assertCode(self.record, "SHOT")

    def test_parity_every_axis_needs_a_verdict(self):
        self.assertCode(self.parity(lambda p: p["axes"].pop("type")), "PARITY")
        self.assertCode(self.parity(lambda p: p["axes"]["depth"].update(evidence="")), "PARITY")

    def test_parity_gap_needs_a_fix(self):
        self.assertCode(self.parity(lambda p: p["axes"]["crafted_detail"].update(fix="")), "PARITY")
        self.assertCode(self.parity(lambda p: p["axes"]["crafted_detail"].pop("result")), "PARITY")

    def test_overused_face_in_direction_is_refused(self):
        para = self.project / ".webdesign-start/paragraph.md"
        para.write_text(PARAGRAPH.replace("Arial Narrow, Roboto Condensed", "Fraunces Variable at 400, Instrument Sans") + "\n")
        out = self.assertCode(self.record, "TYPEFACE")
        self.assertIn("Fraunces, Instrument Sans", out)
        # Prose words and longer families are not the listed face.
        para.write_text(PARAGRAPH.replace("Plain, exact, calm.", "An outfit of tools; Inter-bay signs.") + "\n")
        status, out = check(self.project, self.record)
        self.assertNotIn("TYPEFACE", out)

    def test_overused_face_allowed_when_the_user_named_it(self):
        (self.project / ".webdesign-start/paragraph.md").write_text(PARAGRAPH.replace("Arial Narrow", "Fraunces") + "\n")
        record = self.mutate(lambda r: r.update(font_request="User: 'use Fraunces, it is on our menu boards'"))
        status, out = check(self.project, record)
        self.assertNotIn("TYPEFACE", out)

    def test_overused_face_embedded_in_build_is_refused(self):
        (self.project / "index.html").write_text(
            '<!doctype html><style>@font-face{font-family:"Inter Variable";src:url(data:font/woff2;base64,AA)}</style>')
        out = self.assertCode(self.record, "TYPEFACE")
        self.assertIn("[build] index.html embeds Inter", out)

    def test_fill_audit_required_at_both_sizes(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["objective_check"].pop("fill")), "FILL")
        self.assertCode(self.mutate(lambda r: r["steps"]["objective_check"]["fill"].pop("390x844")), "FILL")

    def test_fill_output_must_match_its_viewport(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["objective_check"]["fill"].update(
            {"390x844": ".webdesign-start/fill-1440.json"})), "FILL")
        (self.project / ".webdesign-start/fill-390.json").write_text("6 findings, looked fine")
        self.assertCode(self.record, "FILL")

    def test_open_fill_finding_blocks(self):
        (self.project / ".webdesign-start/fill-1440.json").write_text(json.dumps({
            "metrics": {"viewport": "1440x900"},
            "findings": ["SPAN the median content row below the first screen uses 26% of the width (min 30%)"]}))
        out = self.assertCode(self.record, "FILL")
        self.assertIn("26% of the width", out)

    def research(self, fn) -> None:
        path = self.project / ".webdesign-start/research.json"
        r = json.loads(path.read_text())
        fn(r)
        path.write_text(json.dumps(r))

    def test_industry_sites_must_be_three_real_sites(self):
        self.research(lambda r: r["industry_sites"].pop())
        self.assertIn("2 distinct site(s)", self.assertCode(self.record, "SECTIONS"))
        # Three pages of one site are one site.
        self.research(lambda r: r["industry_sites"].extend(
            [{"url": "https://fitandgo.example/prices", "sections": ["Prices"]}]))
        self.assertCode(self.record, "SECTIONS")

    def test_visitor_sections_come_from_the_industry_sites(self):
        self.research(lambda r: r["visitor_sections"][0].update(seen_on=["https://somewhere-else.example/"]))
        self.assertIn("'seen_on'", self.assertCode(self.record, "SECTIONS"))

    def test_unknown_fact_cannot_drop_a_section(self):
        self.research(lambda r: r["visitor_sections"][2].update(source="omitted"))
        self.assertIn("never a missing one", self.assertCode(self.record, "SECTIONS"))

    def test_planned_section_must_render_as_a_heading(self):
        path = self.project / ".webdesign-start/fill-1440.json"
        out = json.loads(path.read_text())
        out["metrics"]["headingTexts"] = ["Tires on in an hour.", "What the two bays are for", "Book a fitting"]
        path.write_text(json.dumps(out))
        found = self.assertCode(self.record, "SECTIONS")
        self.assertIn("'Services & prices'", found)
        self.assertIn("'Find us'", found)

    def test_copy_about_what_the_page_knows_is_refused(self):
        (self.project / "index.html").write_text(
            "<!doctype html><footer><p>Address and hours aren&rsquo;t settled yet, so they aren't on this page.</p></footer>")
        self.assertIn("aren't settled yet", self.assertCode(self.record, "SELFTALK"))

    def test_labelled_samples_and_form_notice_are_not_self_talk(self):
        (self.project / "index.html").write_text(
            "<!doctype html><h2>Services and prices</h2><p>Sample prices: placeholders until the shop sets its own.</p>"
            "<p>This form isn't connected yet, so it sends nothing.</p><!-- data is not known here -->")
        status, out = check(self.project, self.record)
        self.assertNotIn("SELFTALK", out)

    def test_unresolved_parity_gap_cannot_be_ready(self):
        record = self.parity(lambda p: p["axes"]["crafted_detail"].update(result="unresolved"))
        self.assertCode(record, "FINAL")
        record["final"] = {"status": "unresolved", "note": "the hero still holds one object; two attempts made"}
        status, out = check(self.project, record)
        self.assertEqual(status, 0, out)

    def test_ready_with_unverified_step_is_refused(self):
        def f(r):
            r["steps"]["objective_check"].update(status="unverified", note="no browser available")
        self.assertCode(self.mutate(f), "FINAL")

    def test_honest_unverified_run_is_clean(self):
        def f(r):
            r["steps"]["objective_check"].update(status="unverified", note="no browser available")
            r["final"] = {"status": "unverified", "note": "visual check not run: no browser"}
        status, out = check(self.project, self.mutate(f))
        self.assertEqual(status, 0, out)

    def test_unverified_needs_note(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["objective_check"].update(status="unverified")), "NOTE")

    def test_skipping_a_required_step(self):
        self.assertCode(self.mutate(lambda r: r["steps"]["update"].update(status="skipped", note="felt unnecessary")), "SKIP")

    def test_third_attempt_is_refused(self):
        self.assertCode(self.mutate(lambda r: r["defects"].append(
            {"id": "overflow-390", "attempts": 3, "status": "fixed", "evidence": ["shot"]})), "DEFECT")

    def test_unresolved_defect_cannot_be_ready(self):
        self.assertCode(self.mutate(lambda r: r["defects"].append(
            {"id": "font-fallback", "attempts": 2, "status": "unresolved"})), "FINAL")

    def test_pre_build_gate(self):
        def f(r):
            for step in ("build", "first_pass", "objective_check"):
                r["steps"][step]["status"] = "pending"
            r["final"]["status"] = "pending"
        status, out = check(self.project, self.mutate(f), "--through", "contract")
        self.assertEqual(status, 0, out)
        status, out = check(self.project, self.mutate(f))
        self.assertEqual(status, 1)

    def test_gate_catches_missing_paragraph_before_build(self):
        (self.project / ".webdesign-start/paragraph.md").unlink()
        self.assertCode(self.record, "EVIDENCE", "--through", "contract")

    def test_init_instructions_match_route_gates(self):
        for route in run_check.ROUTES:
            with self.subTest(route=route), tempfile.TemporaryDirectory() as directory:
                output = io.StringIO()
                with redirect_stdout(output):
                    status = run_check.main(["init", route, "--project", directory])
                self.assertEqual(status, 0)
                if route in {"preview", "client"}:
                    self.assertIn("Before building run: check --through contract", output.getvalue())
                else:
                    self.assertNotIn("Before building run:", output.getvalue())
                if route == "prompt-only":
                    self.assertIn("Do not build in this route", output.getvalue())
                    self.assertIn("After saving delivery run: check", output.getvalue())

    def test_prompt_only_route(self):
        record = run_check.template("prompt-only", self.project)
        self.assertNotIn("contract", record["steps"])
        self.assertNotIn("first_frame", record["steps"])
        for step in ("update", "discovery", "facts", "primary_action", "research", "gallery", "synthesis", "paragraph", "critique"):
            record["steps"][step] = self.record["steps"][step]
        record["request"] = self.record["request"]
        record["facts"], record["unknowns"] = self.record["facts"], []
        prompt = self.project / ".webdesign-start/prompt.md"
        prompt.write_text("```\n" + PARAGRAPH + "\n\n" + run_check.canonical_contract() + "\n```\n", encoding="utf-8")
        record["steps"]["delivery"]["status"] = "done"
        record["final"]["status"] = "ready"
        status, out = check(self.project, record)
        self.assertEqual(status, 0, out)
        prompt.write_text("```\n" + run_check.canonical_contract() + "\n```\n", encoding="utf-8")
        self.assertCode(record, "CONTRACT")


if __name__ == "__main__":
    unittest.main(verbosity=1)
