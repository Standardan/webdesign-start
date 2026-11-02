"""Install vendored components into the site starter so they compile without hand edits.

Used by run_check.py (components scaffold / add). Standard library only.

Each library keeps its own tree under <app>/src/vendor/<library>/, placed by the item's declared
target or registry path. Every "@/..." import is rewritten to the file it means: the same
library's file when one matches, otherwise the shared shadcn primitive or the starter's
"@/lib/utils". Imports nothing matches are reported, never guessed.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
COMPONENTS_DIR = SKILL_DIR / "components"
STARTER_DIR = COMPONENTS_DIR / "starter"
APP_MANIFEST = ".webdesign-start/app.json"
CODE_EXT = (".tsx", ".ts", ".jsx", ".js")
IMPORT_RX = re.compile(r"""((?:from|import)\s*\(?\s*)(["'])(@/[^"']+)\2""")
CN_RX = re.compile(r"""(from\s*)(["'])cn\2""")
SHARED = {"@/lib/utils"}
NOT_PACKAGES = {"cn"}  # helper names some registries list as dependencies


def root_css_block(css: str) -> str:
    m = re.search(r":root\s*\{[^}]*\}", css)
    return m.group(0) if m else ""


def starter_root_sha() -> str:
    return hashlib.sha256(root_css_block((STARTER_DIR / "src" / "index.css").read_text(encoding="utf-8")).encode()).hexdigest()


def load_manifest(project: Path) -> dict | None:
    p = project / APP_MANIFEST
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def save_manifest(project: Path, manifest: dict) -> None:
    p = project / APP_MANIFEST
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")


def scaffold(project: Path, app: str) -> tuple[Path, bool]:
    """Copy the starter to <project>/<app> once and record it."""
    dest = project / app
    created = not (dest / "package.json").is_file()
    if created:
        shutil.copytree(STARTER_DIR, dest, dirs_exist_ok=True)
    manifest = load_manifest(project) or {"app": app, "installed": {}, "modules": {}}
    manifest["app"] = app
    save_manifest(project, manifest)
    return dest, created


def _norm(p: str) -> str:
    p = (p or "").replace("\\", "/").strip()
    for prefix in ("./", "~/", "/"):
        while p.startswith(prefix):
            p = p[len(prefix):]
    if p.startswith("@components/"):
        p = "components/" + p[len("@components/"):]
    elif p.startswith("@ui/"):
        p = "components/ui/" + p[len("@ui/"):]
    elif p.startswith("@/"):
        p = p[2:]
    return p


def _stem(p: str) -> str:
    p = re.sub(r"\.(tsx|ts|jsx|js|css|json)$", "", p)
    return p


def placement(lib: str, name: str, f: dict) -> str:
    """Path of one registry file inside src/vendor/<lib>/, from its target or registry path."""
    target, path = _norm(f.get("target", "")), _norm(f.get("path", ""))
    rel = target if target and not target.startswith(("app/", "pages/", "..")) else path
    if rel.startswith(("app/", "pages/")) or "/" not in rel:
        rel = f"components/{lib}/{name}/{rel.rsplit('/', 1)[-1] or f.get('local', 'index.tsx')}"
    return rel


def _keys(f: dict, rel: str) -> set[str]:
    keys = set()
    for p in (rel, _norm(f.get("path", "")), _norm(f.get("target", ""))):
        if p:
            s = _stem(p)
            keys.add(s)
            if s.endswith("/index"):
                keys.add(s[: -len("/index")])
    return keys


def _resolve(spec: str, lib: str, modules: dict) -> str | None:
    if spec in SHARED:
        return spec
    want = _stem(spec[2:])
    own, shad = modules.get(lib, {}), modules.get("shadcn", {})
    if want in own:
        return own[want]
    if want == "lib/utils" or want.endswith("/lib/utils"):  # every library's cn() helper is the starter's
        return "@/lib/utils"
    tail = want.rsplit("/", 1)[-1]
    if re.match(r"(components/ui|registry/[^/]+/ui)/", want):
        for key in (f"registry/new-york-v4/ui/{tail}",):
            if key in shad:
                return shad[key]
    if want.startswith("hooks/") and f"registry/new-york-v4/hooks/{tail}" in shad:
        return shad[f"registry/new-york-v4/hooks/{tail}"]
    # Last resort: a unique file in the same library whose path ends with the requested tail.
    two = "/".join(want.split("/")[-2:])
    matches = {v for k, v in own.items() if k == two or k.endswith("/" + two)}
    if len(matches) == 1:
        return matches.pop()
    matches = {v for k, v in own.items() if k.endswith("/" + tail)}
    return matches.pop() if len(matches) == 1 else None


def _css_text(node, indent: str = "") -> str:
    out = []
    for key, value in node.items():
        if isinstance(value, dict):
            out.append(f"{indent}{key} {{\n{_css_text(value, indent + '  ')}{indent}}}\n")
        else:
            out.append(f"{indent}{key}: {value};\n")
    return "".join(out)


def _item_css(meta: dict) -> str:
    parts = []
    css_vars = meta.get("cssVars") or {}
    if css_vars.get("theme"):
        parts.append("@theme inline {\n" + "".join(f"  --{k}: {v};\n" for k, v in css_vars["theme"].items()) + "}\n")
    if css_vars.get("light"):
        parts.append(":root {\n" + "".join(f"  --{k}: {v};\n" for k, v in css_vars["light"].items()) + "}\n")
    if css_vars.get("dark"):
        parts.append(".dark {\n" + "".join(f"  --{k}: {v};\n" for k, v in css_vars["dark"].items()) + "}\n")
    if meta.get("css"):
        parts.append(_css_text(meta["css"]))
    return "".join(parts)


def _split_dep(dep: str) -> tuple[str, str]:
    at = dep.rfind("@")
    return (dep[:at], dep[at + 1:]) if at > 0 else (dep, "latest")


def install(project: Path, items: list[dict]) -> dict:
    """Install catalog items (already including everything they require) into the scaffolded app."""
    manifest = load_manifest(project)
    if not manifest:
        raise RuntimeError("no site starter: run 'run_check.py components scaffold' first")
    app = project / manifest["app"]
    src = app / "src"
    modules: dict = manifest.setdefault("modules", {})
    installed: dict = manifest.setdefault("installed", {})
    report = {"imports": {}, "unresolved": [], "deps": [], "notes": []}

    plan = []  # (item, meta, file, rel)
    for item in items:
        lib, name = item["id"].split("/", 1)
        folder = COMPONENTS_DIR / item["path"]
        meta = json.loads((folder / "item.json").read_text(encoding="utf-8"))
        if item["stack"].startswith("html"):
            dest = src / "vendor" / lib / name
            dest.mkdir(parents=True, exist_ok=True)
            for f in item["files"]:
                shutil.copyfile(folder / f, dest / f)
            installed[item["id"]] = {"module": None, "files": [f"src/vendor/{lib}/{name}/{f}" for f in item["files"]]}
            report["notes"].append(f"{item['id']}: HTML + Tailwind markup in src/vendor/{lib}/{name}/; paste it into JSX "
                                   "(class to className) and it compiles with the starter's Tailwind"
                                   + ("; Pines needs the alpinejs package" if lib == "pines" else ""))
            if lib == "pines":
                report["deps"].append("alpinejs")
            continue
        for f in meta["files"]:
            if not f.get("local"):
                continue
            rel = placement(lib, name, f)
            plan.append((item, meta, f, rel))
            for key in _keys(f, rel):
                modules.setdefault(lib, {})[key] = "@/vendor/" + lib + "/" + _stem(rel)

    css_add, css_imports = [], []
    deps, dev_deps = {}, {}
    for item, meta, f, rel in plan:
        lib, name = item["id"].split("/", 1)
        text = (COMPONENTS_DIR / item["path"] / f["local"]).read_text(encoding="utf-8")
        if rel.endswith(CODE_EXT):
            def fix(m, lib=lib, rel=rel):
                target = _resolve(m.group(3), lib, modules)
                if target is None:
                    report["unresolved"].append(f"{lib}/{rel}: {m.group(3)}")
                    return m.group(0)
                return f"{m.group(1)}{m.group(2)}{target}{m.group(2)}"
            text = IMPORT_RX.sub(fix, text)
            # shadcn's registry serves `from "cn"` as a placeholder its CLI rewrites; so do we.
            text = CN_RX.sub(r'\1\2@/lib/utils\2', text)
        dest = src / "vendor" / lib / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8", newline="")
        if rel.endswith(".css"):
            css_imports.append(f'@import "./vendor/{lib}/{rel}";')
        rec = installed.setdefault(item["id"], {"module": None, "files": []})
        rec["files"] = sorted(set(rec["files"]) | {f"src/vendor/{lib}/{rel}"})
        if rel.endswith((".tsx", ".jsx")) and (rec["module"] is None or Path(rel).stem in (name, "index")):
            rec["module"] = "@/vendor/" + lib + "/" + _stem(rel)
    for item in items:
        if item["stack"].startswith("html"):
            continue
        meta = json.loads((COMPONENTS_DIR / item["path"] / "item.json").read_text(encoding="utf-8"))
        block = _item_css(meta)
        if block:
            css_add.append((item["id"], block))
        for d in meta.get("dependencies") or []:
            deps.setdefault(*_split_dep(d))
        for d in meta.get("devDependencies") or []:
            dev_deps.setdefault(*_split_dep(d))
        rec = installed.get(item["id"])
        if rec and rec["module"]:
            report["imports"][item["id"]] = rec["module"]
    for d in report["deps"]:
        deps.setdefault(d, "latest")

    css_path = src / "index.css"
    css = css_path.read_text(encoding="utf-8")
    for line in css_imports:
        if line not in css:
            css = css.replace('@import "tw-animate-css";', '@import "tw-animate-css";\n' + line, 1)
    for item_id, block in css_add:
        marker = f"/* from {item_id} */"
        if marker not in css:
            css += f"\n{marker}\n{block}"
    css_path.write_text(css, encoding="utf-8", newline="")

    pkg_path = app / "package.json"
    pkg = json.loads(pkg_path.read_text(encoding="utf-8"))
    for section, wanted in (("dependencies", deps), ("devDependencies", dev_deps)):
        have = pkg.setdefault(section, {})
        for dep, version in sorted(wanted.items()):
            if dep and dep not in NOT_PACKAGES and dep not in pkg.get("dependencies", {}) and dep not in pkg.get("devDependencies", {}):
                have[dep] = version if re.match(r"^[\^~]?\d", version) else "latest"
                report["deps"].append(dep)
    pkg_path.write_text(json.dumps(pkg, indent=2) + "\n", encoding="utf-8")
    report["deps"] = sorted(set(report["deps"]))
    save_manifest(project, manifest)
    return report
