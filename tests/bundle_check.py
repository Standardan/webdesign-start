#!/usr/bin/env python3
"""Bundle integrity check for the webdesign-start skill (standard library only).

A copied install contains only the webdesign-start/ folder, so every file the
skill tells the model to read or run must exist inside it. This check fails on:

  REF        a path named in SKILL.md, a reference or a script that does not resolve inside the bundle
  REQUIRED   a path in update_skill.py REQUIRED_PATHS that is missing (older updaters refuse such releases)
  VERSION    VERSION is not "<major.minor.patch> <YYYY-MM-DD>"
  CHANGELOG  the newest CHANGELOG.md heading does not match VERSION
  CONTRACT   the fixed Business Quality Contract block is missing or appears more than once
  PRIVATE    a tracked file names a file git ignores (private material must never be referenced)

Usage: python tests/bundle_check.py            (exit 0 = clean, 1 = findings)
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "webdesign-start"

# Names the skill tells the model to create or read in the *user's project*, not in the bundle.
PROJECT_ARTIFACTS = {
    "DESIGN-BRIEF.md", "index.html", "tokens.json", "run.json", "paragraph.md", "bundle.md",
    "facts.json", "package.json", "research.json", "synthesis.json", "critique.json", "components.md",
    "item.json",  # one per vendored component folder, not a single bundle file
    "stand-ins.json", "app.json",  # photo credit receipt and site-starter manifest, both in the project
    "fill-1440.json", "fill-390.json",  # saved fill_audit.js results
}
PROJECT_PREFIXES = (".webdesign-start/", "data/cache/", "data/", "src/", "public/", "app/")
# Library and framework names that look like file names.
LIBRARY_NAMES = {"three.js", "next.js", "node.js", "p5.js", "chart.js", "d3.js", "vue.js", "react.js",
                 "anime.js", "matter.js", "pixi.js", "tone.js", "howler.js", "lenis.js", "gsap.js"}
PATH_TOKEN = re.compile(r"(?<![\w/.-])((?:[\w-]+/)*[\w.-]+\.(?:md|py|js|cjs|mjs|json))(?![\w/-])")


def tracked_files() -> list[Path]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [ROOT / p for p in out.decode("utf-8").split("\0") if p]


def ignored(paths: list[str]) -> set[str]:
    if not paths:
        return set()
    res = subprocess.run(["git", "check-ignore", "--no-index", "--stdin"], cwd=ROOT,
                         input="\n".join(paths).encode("utf-8"), capture_output=True)
    return {line.strip() for line in res.stdout.decode("utf-8").splitlines() if line.strip()}


def resolves(token: str, source: Path) -> bool:
    candidates = [
        source.parent / token,
        BUNDLE / token,
        BUNDLE / "references" / token,
        BUNDLE / "references" / "formats" / token,
        BUNDLE / "scripts" / token,
        BUNDLE / "components" / token,
    ]
    return any(c.is_file() for c in candidates)


def main() -> int:
    findings: list[str] = []

    # REF: every bundle file the skill names must exist inside the bundle.
    bundle_texts = [p for p in BUNDLE.rglob("*") if p.is_file() and p.suffix in {".md", ".py", ".js"}]
    tracked = {p.resolve() for p in tracked_files()}
    for source in bundle_texts:
        if source.resolve() not in tracked:
            continue
        text = source.read_text(encoding="utf-8")
        for match in PATH_TOKEN.finditer(text):
            token = match.group(1).strip("./") if match.group(1).startswith("./") else match.group(1)
            name = token.rsplit("/", 1)[-1]
            if name in PROJECT_ARTIFACTS or token.startswith(PROJECT_PREFIXES) or token.lower() in LIBRARY_NAMES:
                continue
            if token.startswith(("http", "www.")) or "://" in text[max(0, match.start() - 12):match.start()]:
                continue
            if not resolves(token, source):
                line = text.count("\n", 0, match.start()) + 1
                findings.append(f"REF {source.relative_to(ROOT)}:{line} names '{token}', which is not in the bundle")

    # REQUIRED: the updater's REQUIRED_PATHS must all exist.
    updater = (BUNDLE / "scripts" / "update_skill.py").read_text(encoding="utf-8")
    required = None
    for node in ast.walk(ast.parse(updater)):
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "REQUIRED_PATHS" for t in node.targets):
            required = ast.literal_eval(node.value)
    if required is None:
        findings.append("REQUIRED could not find REQUIRED_PATHS in scripts/update_skill.py")
    else:
        for rel in required:
            if not (BUNDLE / rel).is_file():
                findings.append(f"REQUIRED '{rel}' is in REQUIRED_PATHS but missing from the bundle")

    # VERSION and CHANGELOG agree.
    version_text = (BUNDLE / "VERSION").read_text(encoding="utf-8").strip()
    vm = re.fullmatch(r"(\d+\.\d+\.\d+) (\d{4}-\d{2}-\d{2})", version_text)
    if not vm:
        findings.append(f"VERSION '{version_text}' is not '<semver> <YYYY-MM-DD>'")
    else:
        heading = re.search(r"^## (\d+\.\d+\.\d+)\b.*?(\d{4}-\d{2}-\d{2})", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
        if not heading or heading.groups() != vm.groups():
            got = " ".join(heading.groups()) if heading else "none"
            findings.append(f"CHANGELOG newest entry is '{got}' but VERSION is '{version_text}'")

    # CONTRACT: exactly one fixed block.
    cd = (BUNDLE / "references" / "creative-direction.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```text\n(BUSINESS QUALITY CONTRACT.*?)```", cd, re.S)
    if len(blocks) != 1:
        findings.append(f"CONTRACT expected exactly one fixed block in creative-direction.md, found {len(blocks)}")

    # PRIVATE: no tracked file may name an ignored file.
    names: dict[str, list[str]] = {}
    for path in tracked_files():
        if path.suffix not in {".md", ".py", ".js", ".cjs", ".mjs", ".json", ".txt"} or not path.is_file():
            continue
        for match in PATH_TOKEN.finditer(path.read_text(encoding="utf-8", errors="replace")):
            names.setdefault(match.group(1), []).append(str(path.relative_to(ROOT)))
    candidates = [p for p in BUNDLE.rglob("*") if p.is_file()]
    rels = [str(c.relative_to(ROOT)).replace("\\", "/") for c in candidates]
    ignored_rels = ignored(rels)  # one git call: the vendored library holds thousands of files
    for candidate, rel in zip(candidates, rels):
        if rel in ignored_rels:
            short = candidate.name
            for token, sources in names.items():
                if token.endswith(short):
                    findings.append(f"PRIVATE {', '.join(sorted(set(sources)))} names ignored file '{short}'")

    for f in findings:
        print(f)
    print(f"bundle_check: {len(findings)} finding(s)" if findings else "bundle_check: clean")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
