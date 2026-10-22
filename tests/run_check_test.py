#!/usr/bin/env python3
"""Tests for webdesign-start/scripts/run_check.py (standard library only).

python tests/run_check_test.py

A complete preview run must be clean; each skipped or faked step must fail with its own code.
"""
from __future__ import annotations

import copy
import io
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
    s["facts"].update(status="done")
    s["primary_action"].update(status="done", value="Book a fitting slot: customers book by size and time")
    s["gallery"].update(status="done", picks=[
        {"page": "012-workshop-manual", "role": "structure", "source": "raw", "path": ".webdesign-start/gallery/012-workshop-manual.txt"},
        {"page": "047-ticket-counter", "role": "tone", "source": "mirror", "path": ".webdesign-start/gallery/047-ticket-counter.txt"}])
    s["paragraph"].update(status="done")
    s["contract"].update(status="done")
    s["build"].update(status="done", builder="fresh")
    for k in run_check.FIRST_PASS:
        s["first_pass"]["checks"][k] = {"result": "pass", "evidence": f"{k} checked in the render"}
    s["first_pass"]["status"] = "done"
    s["objective_check"].update(status="done", screenshots=[
        {"path": ".webdesign-start/shots/desktop.png", "viewport": "1440x900"},
        {"path": ".webdesign-start/shots/phone.png", "viewport": "390x844"}])
    for k in run_check.PREVIEW_CHECKS:
        s["objective_check"]["checks"][k] = {"result": "pass", "evidence": f"{k} verified"}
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

    def test_short_paragraph(self):
        (self.project / ".webdesign-start/paragraph.md").write_text(" ".join(PARAGRAPH.split()[:120]), encoding="utf-8")
        self.assertCode(self.record, "PARAGRAPH")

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

    def test_prompt_only_route(self):
        record = run_check.template("prompt-only", self.project)
        self.assertNotIn("contract", record["steps"])
        for step in ("update", "facts", "primary_action", "gallery", "paragraph"):
            record["steps"][step] = self.record["steps"][step]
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
