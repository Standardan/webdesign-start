#!/usr/bin/env python3
"""Library-first component regressions: real vendored items, the real CLI, offline (no npm).

python tests/component_handoff_test.py

The compiled output is a fixture here; the real compile is covered by the manual build in the changelog.
"""
import copy
import hashlib
import io
import json
import re
import unittest
from contextlib import redirect_stdout

import run_check_test as base
from run_check_test import check, run_check

import component_install

BOOKING = "coss/p-date-picker-1"     # React, needs the starter and a compile receipt
DEPTH = "magicui/retro-grid"         # React, backgrounds-effects: the page's depth layer
HTML_ITEM = "hyperui/application-tabs-1"


def cli(*args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = run_check.main(list(args))
    return code, buf.getvalue()


# The specific finding each failing case must produce, so a side effect cannot make it pass.
EXPECT = {
    "test_surfaces_required": r"list the page's 'surfaces'",
    "test_surface_must_list_considered_items": r"looked at in 'considered'",
    "test_considered_must_name_a_known_library": r"'somewhere/button' is not library/name",
    "test_surface_category_must_exist": r"'category' must be a catalog category",
    "test_react_items_must_be_considered": r"consider at least one React item",
    "test_broken_upstream_item_rejected": r"imports files its upstream never published",
    "test_native_needs_reason_code": r"native needs a 'reason_code'",
    "test_native_needs_a_specific_reason": r"native needs a specific 'reason'",
    "test_native_reason_cannot_be_copied_across_surfaces": r"same native reason is copied",
    "test_choice_must_be_considered_or_native": r"'choice' must be one of 'considered'",
    "test_mode_must_follow_choices": r"mode must be 'library'",
    "test_page_needs_a_depth_item": r"no library item gives the page depth",
    "test_paragraph_must_name_chosen_items": r"paragraph must name each chosen item \(missing: shadcn/calendar\)",
    "test_chosen_item_needs_a_receipt": r"chosen items without a source receipt: coss/p-date-picker-1",
    "test_unchosen_receipt_rejected": r"source receipts no surface chose or requires: pines/modal",
    "test_source_must_be_vendored_bytes": r"not byte-identical to a vendored file",
    "test_license_must_be_mit_text": r"not the MIT licence text",
    "test_unknown_library_rejected": r"'nowhere/thing': unknown library",
    "test_native_appendix_cannot_back_library_receipt": r"mode must be 'library'",
    "test_bundle_must_carry_the_appendix": r"bundle omits or changes the implementation appendix",
    "test_handoff_version_one_rejected": r"require component_handoff_version 2",
    "test_build_needs_used_components": r"needs 'used_components' evidence",
    "test_used_path_cannot_be_the_library_copy": r"must be the site's own source",
    "test_site_file_must_import_the_component": r"does not import \"@/vendor/coss/",
    "test_starter_tokens_must_change": r"still has the starter's :root tokens",
    "test_react_items_need_compile_receipt": r"React components need a 'compile' receipt",
    "test_react_items_need_the_starter": r"run 'run_check.py components scaffold'",
    "test_compiled_file_must_exist": r"no compiled site/dist/index.html",
    "test_compiled_file_must_be_self_contained": r"still loads scripts or stylesheets",
    "test_compiled_file_must_be_listed": r"list site/dist/index.html in build 'files'",
    "test_html_item_must_be_restyled": r"still the upstream demo",
}
FIELD_EXPECT = {"source_url": r"source_url must match the catalog entry", "revision": r"revision must be the catalog digest",
                "license_path": r"receipt file is missing", "source_path": r"receipt path is missing"}


class ComponentHandoffTest(unittest.TestCase):
    setUp = base.RunCheckTest.setUp
    tearDown = base.RunCheckTest.tearDown

    def assertCode(self, record, code, *extra, pattern=None):
        out = base.RunCheckTest.assertCode(self, record, code, *extra)
        self.assertRegex(out, pattern or EXPECT[self._testMethodName], out)
        return out

    def write(self, rel, text):
        p = self.project / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return hashlib.sha256(text.encode()).hexdigest()

    def surfaces(self):
        return [
            {"surface": "Preferred time", "category": "booking-time",
             "considered": [BOOKING, "shadcn/calendar", "boardui/date-picker"], "choice": BOOKING},
            {"surface": "Hero band ground", "category": "backgrounds-effects",
             "considered": [DEPTH, "kokonut/background-paths"], "choice": DEPTH},
            {"surface": "Call-to-book link", "category": "actions", "considered": ["shadcn/button"],
             "choice": "native", "reason_code": "no-match",
             "reason": "The call link is inline text inside the counter card sentence; shadcn/button renders a boxed control there."},
        ]

    def library(self, scaffold=True):
        """A complete library run, wired through the real CLI against the real catalog."""
        r = copy.deepcopy(self.record)
        r["steps"]["components"].update(mode="library", stack="Site starter: Vite + React + Tailwind, compiled to one file",
                                        sources=[], surfaces=self.surfaces())
        r["steps"]["components"].pop("depth_waiver", None)
        (self.project / ".webdesign-start/run.json").write_text(json.dumps(r), encoding="utf-8")
        old_appendix = (self.project / ".webdesign-start/components.md").read_text()
        if scaffold:
            self.assertEqual(cli("components", "scaffold", "--project", str(self.project))[0], 0)
        code, out = cli("components", "add", BOOKING, DEPTH, "--project", str(self.project))
        self.assertEqual(code, 0, out)
        self.assertNotIn("UNRESOLVED", out)
        code, out = cli("components", "appendix", "--project", str(self.project))
        self.assertEqual(code, 0, out)
        r = json.loads((self.project / ".webdesign-start/run.json").read_text())
        appendix = (self.project / ".webdesign-start/components.md").read_text()
        bundle = self.project / ".webdesign-start/bundle.md"
        bundle.write_text(bundle.read_text().replace(old_appendix, appendix))
        if scaffold:
            css = self.project / "site/src/index.css"
            css.write_text(css.read_text().replace("--background: oklch(1 0 0);", "--background: #e9e7e2;", 1))
            manifest = component_install.load_manifest(self.project)
            app = "".join(f'import X{i} from "{manifest["installed"][c]["module"]}";\n' for i, c in enumerate((BOOKING, DEPTH)))
            app_sha = self.write("site/src/App.tsx", app + "export default function App() { return null; }\n")
            self.write("site/dist/index.html", "<!doctype html><title>t</title><script type=module>/*inlined*/</script>")
            self.write(".webdesign-start/compile.log", "vite build: dist/index.html 290 kB")
            r["steps"]["build"].update(files=["index.html", "site/dist/index.html"],
                                       used_components=[{"id": c, "path": "site/src/App.tsx", "sha256": app_sha} for c in (BOOKING, DEPTH)],
                                       compile={"status": "pass", "command": "npm run build", "output_path": ".webdesign-start/compile.log"})
        return r

    def source(self, r, sid):
        return next(s for s in r["steps"]["components"]["sources"] if s["id"] == sid)

    # passing runs

    def test_library_run_passes(self):
        status, out = check(self.project, self.library())
        self.assertEqual(status, 0, out)

    def test_native_page_with_quoted_waiver_passes(self):
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)

    # surfaces: the step that makes the agent use the library

    def test_surfaces_required(self):
        r = self.library()
        r["steps"]["components"]["surfaces"] = []
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_surface_must_list_considered_items(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][2]["considered"] = []
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_considered_must_name_a_known_library(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][2]["considered"].append("somewhere/button")
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_surface_category_must_exist(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][0]["category"] = "widgets"
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_react_items_must_be_considered(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][2]["considered"] = ["hyperui/marketing-buttons-1"]
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_broken_upstream_item_rejected(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][2]["considered"].append("ui-layouts/productcard1")
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_native_needs_reason_code(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][2]["reason_code"] = "simpler"
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_native_needs_a_specific_reason(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][2]["reason"] = "not needed here"
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_native_reason_cannot_be_copied_across_surfaces(self):
        r = self.library()
        s = r["steps"]["components"]["surfaces"]
        s.append(dict(s[2], surface="Map link"))
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_choice_must_be_considered_or_native(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][0]["choice"] = "kibo/calendar"
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_mode_must_follow_choices(self):
        r = self.library()
        r["steps"]["components"]["mode"] = "native"
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_page_needs_a_depth_item(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][1].update(choice="native", reason_code="no-match",
                                                       reason="Tried both backgrounds and wanted the band plain grey instead of animated lines.")
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_plain_status_reading_and_composed_depth_pass(self):
        components = self.record["steps"]["components"]
        components.pop("depth_waiver")
        components["depth_composition"] = "Overlap the hero's crop with the fitting strip and use the tire tread to direct the eye."
        components["surfaces"] = [{
            "surface": "Plain connection reading", "category": "feedback",
            "considered": ["shadcn/badge"], "choice": "native", "reason_code": "simple-semantics",
            "semantic_kind": "reading",
            "reason": "A plain text reading sits beside its label, needs no interaction, and needs none of the badge styling.",
        }]
        path = self.project / ".webdesign-start/components.md"
        appendix = "IMPLEMENTATION\n```implementation\n" + json.dumps(run_check.implementation_payload(components)) + "\n```"
        bundle = self.project / ".webdesign-start/bundle.md"
        bundle.write_text(bundle.read_text().replace(path.read_text(), appendix))
        path.write_text(appendix)
        components["sha256"] = hashlib.sha256(appendix.encode()).hexdigest()
        status, out = base.check(self.project, self.record, "--through", "contract")
        self.assertEqual(status, 0, out)

    def test_simple_semantics_cannot_replace_a_dialog(self):
        components = self.record["steps"]["components"]
        components["surfaces"][0].update(surface="Keyboard-operated dialog", category="overlays",
                                          considered=["shadcn/dialog"], reason_code="simple-semantics",
                                          semantic_kind="link")
        self.assertCode(self.record, "COMPONENTS", "--through", "components",
                        pattern="simple-semantics only covers")

    def test_paragraph_must_name_chosen_items(self):
        r = self.library()
        r["steps"]["components"]["surfaces"][0]["choice"] = "shadcn/calendar"
        self.assertCode(r, "COMPONENTS", "--through", "components")

    # source receipts

    def test_chosen_item_needs_a_receipt(self):
        r = self.library()
        r["steps"]["components"]["sources"] = [s for s in r["steps"]["components"]["sources"] if s["id"] != BOOKING]
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_unchosen_receipt_rejected(self):
        r = self.library()
        r["steps"]["components"]["sources"].append(dict(self.source(r, BOOKING), id="pines/modal"))
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_source_must_be_vendored_bytes(self):
        r = self.library()
        src = self.source(r, BOOKING)
        src["source_sha256"] = self.write(src["source_path"], "export default function Lookalike() {}")
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_bad_source_fields_rejected(self):
        for field, value in [("source_url", "https://example.com/date-picker"), ("revision", "latest"),
                             ("license_path", "missing"), ("source_path", None)]:
            with self.subTest(field=field, value=value):
                r = self.library()
                self.source(r, BOOKING)[field] = value
                self.assertCode(r, "COMPONENTS", "--through", "components", pattern=FIELD_EXPECT[field])

    def test_license_must_be_mit_text(self):
        r = self.library()
        self.write(self.source(r, BOOKING)["license_path"], "All rights reserved.")
        self.assertCode(r, "COMPONENTS", "--through", "components")

    def test_unknown_library_rejected(self):
        r = self.library()
        r["steps"]["components"]["sources"].append(dict(self.source(r, BOOKING), id="nowhere/thing"))
        self.assertCode(r, "COMPONENTS", "--through", "components")

    # handoff into the bundle

    def test_native_appendix_cannot_back_library_receipt(self):
        r = self.library()
        r["steps"]["components"]["mode"] = "native"
        self.assertCode(r, "COMPONENTS", "--through", "contract")

    def test_bundle_must_carry_the_appendix(self):
        r = self.library()
        bundle = self.project / ".webdesign-start/bundle.md"
        bundle.write_text(bundle.read_text().replace("```implementation", "```text"))
        self.assertCode(r, "COMPONENTS", "--through", "contract")

    def test_handoff_version_one_rejected(self):
        r = self.library()
        r["component_handoff_version"] = 1
        self.assertCode(r, "COMPONENTS", "--through", "contract")

    # build evidence

    def test_build_needs_used_components(self):
        r = self.library()
        del r["steps"]["build"]["used_components"]
        self.assertCode(r, "COMPONENTS")

    def test_used_path_cannot_be_the_library_copy(self):
        r = self.library()
        manifest = component_install.load_manifest(self.project)
        copy_path = manifest["installed"][BOOKING]["files"][0]
        used = r["steps"]["build"]["used_components"][0]
        used.update(path="site/" + copy_path, sha256=hashlib.sha256((self.project / "site" / copy_path).read_bytes()).hexdigest())
        self.assertCode(r, "COMPONENTS")

    def test_site_file_must_import_the_component(self):
        r = self.library()
        sha = self.write("site/src/App.tsx", "export default function App() { return <div>hand-built</div>; }\n")
        for u in r["steps"]["build"]["used_components"]:
            u["sha256"] = sha
        self.assertCode(r, "COMPONENTS")

    def test_starter_tokens_must_change(self):
        r = self.library()
        css = self.project / "site/src/index.css"
        css.write_text(css.read_text().replace("--background: #e9e7e2;", "--background: oklch(1 0 0);", 1))
        self.assertCode(r, "COMPONENTS")

    def test_react_items_need_compile_receipt(self):
        r = self.library()
        del r["steps"]["build"]["compile"]
        self.assertCode(r, "COMPONENTS")

    def test_react_items_need_the_starter(self):
        r = self.library()
        (self.project / component_install.APP_MANIFEST).unlink()
        self.assertCode(r, "COMPONENTS")

    def test_compiled_file_must_exist(self):
        r = self.library()
        (self.project / "site/dist/index.html").unlink()
        self.assertCode(r, "COMPONENTS")

    def test_compiled_file_must_be_self_contained(self):
        r = self.library()
        self.write("site/dist/index.html", '<!doctype html><script type="module" src="/assets/index.js"></script>')
        self.assertCode(r, "COMPONENTS")

    def test_compiled_file_must_be_listed(self):
        r = self.library()
        r["steps"]["build"]["files"] = ["index.html"]
        self.assertCode(r, "COMPONENTS")

    def test_html_item_must_be_restyled(self):
        r = self.library()
        s = r["steps"]["components"]["surfaces"]
        s.append({"surface": "Service tabs", "category": "navigation", "considered": [HTML_ITEM, "shadcn/tabs"], "choice": HTML_ITEM})
        (self.project / ".webdesign-start/run.json").write_text(json.dumps(r), encoding="utf-8")
        self.assertEqual(cli("components", "add", HTML_ITEM, "--project", str(self.project))[0], 0)
        r2 = json.loads((self.project / ".webdesign-start/run.json").read_text())
        r["steps"]["components"]["sources"] = r2["steps"]["components"]["sources"]
        upstream = self.project / self.source(r, HTML_ITEM)["source_path"]
        sha = self.write("site/src/Tabs.html", upstream.read_text())
        r["steps"]["build"]["used_components"].append({"id": HTML_ITEM, "path": "site/src/Tabs.html", "sha256": sha})
        self.assertCode(r, "COMPONENTS", pattern=EXPECT["test_html_item_must_be_restyled"])

    # CLI and installer

    def test_find_skips_broken_items_and_add_rejects_unknown(self):
        code, out = cli("components", "find", "productcard")
        self.assertEqual(code, 0)
        self.assertNotIn("ui-layouts/productcard1 ", out)
        code, out = cli("components", "add", "pines/not-a-thing", "--project", str(self.project))
        self.assertEqual(code, 2, out)

    def test_installer_rewrites_every_import(self):
        self.library()
        manifest = component_install.load_manifest(self.project)
        for cid in (BOOKING, DEPTH, "coss/calendar", "coss/popover"):
            for rel in manifest["installed"][cid]["files"]:
                text = (self.project / "site" / rel).read_text()
                for spec in re.findall(r"""from\s+["'](@/[^"']+)["']""", text):
                    self.assertTrue(spec == "@/lib/utils" or spec.startswith("@/vendor/"), f"{rel}: {spec}")
                self.assertNotRegex(text, r"""from\s+["']cn["']""")
        pkg = json.loads((self.project / "site/package.json").read_text())
        self.assertIn("date-fns", pkg["dependencies"])
        self.assertIn("/* from coss/button */", (self.project / "site/src/index.css").read_text())  # its cssVars

    def test_init_template_uses_current_handoff_version(self):
        self.assertEqual(run_check.template("preview", self.project)["component_handoff_version"],
                         run_check.COMPONENT_HANDOFF_VERSION)


class StandInPhotoTest(unittest.TestCase):
    setUp = base.RunCheckTest.setUp
    tearDown = base.RunCheckTest.tearDown

    def receipt(self, **change):
        img = self.project / "assets/stand-ins/salon.jpg"
        img.parent.mkdir(parents=True, exist_ok=True)
        img.write_bytes(b"\xff\xd8fixture")
        photo = {"title": "File:Salon.jpg", "page": "https://commons.wikimedia.org/wiki/File:Salon.jpg",
                 "licence": "CC0", "author": "Someone", "path": "assets/stand-ins/salon.jpg",
                 "sha256": hashlib.sha256(img.read_bytes()).hexdigest(), **change}
        (self.project / ".webdesign-start/stand-ins.json").write_text(json.dumps({"photos": [photo]}), encoding="utf-8")

    def test_credited_open_photo_passes(self):
        self.receipt()
        status, out = check(self.project, self.record)
        self.assertEqual(status, 0, out)

    def test_bad_receipts_fail(self):
        for change, pattern in [({"licence": "All rights reserved"}, r"no licence that allows"),
                                ({"licence": "CC BY-NC 4.0"}, r"no licence that allows"),
                                ({"author": ""}, r"needs its author"),
                                ({"sha256": "0" * 64}, r"no longer matches")]:
            with self.subTest(change=change):
                self.receipt(**change)
                status, out = check(self.project, self.record)
                self.assertEqual(status, 1, out)
                self.assertRegex(out, r"(?m)^PHOTOS .*" + pattern)


class CatalogIntegrityTest(unittest.TestCase):
    def test_catalog_items_have_files_licences_and_categories(self):
        lib = run_check.component_library()
        self.assertGreater(len(lib["items"]), 1000)
        broken = 0
        for item in lib["items"].values():
            folder = run_check.COMPONENTS_DIR / item["path"]
            self.assertTrue((folder / "item.json").is_file(), item["id"])
            for f in item["files"]:
                self.assertTrue((folder / f).is_file(), f"{item['id']}: {f}")
            self.assertIn(item["category"], lib["categories"], item["id"])
            self.assertNotEqual(item["category"], "other", item["id"])
            self.assertFalse(item["missing"], f"{item['id']} requires unvendored {item['missing']}")
            broken += bool(item.get("unresolved"))
        self.assertLess(broken, 60, "more catalog items fail the install check than expected; refetch or override")
        for lib_id in lib["libs"]:
            licence = run_check.COMPONENTS_DIR / "vendor" / lib_id / "LICENSE"
            self.assertIn(b"Permission is hereby granted", licence.read_bytes(), lib_id)


if __name__ == "__main__":
    unittest.main()
