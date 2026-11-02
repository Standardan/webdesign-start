#!/usr/bin/env python3
"""Vendor MIT component libraries into webdesign-start/components and build the categorized catalog.

Maintainer tool; the skill itself never runs it. Standard library only.

    python tools/vendor_components.py fetch [--only LIB ...]   # network: refresh vendor/
    python tools/vendor_components.py index                    # offline: rebuild catalog from vendor/

fetch records provenance per library (repo commit at fetch time, registry digest, LICENSE) and per item
(the exact upstream JSON or HTML bytes, their SHA-256 and source URL). index reads only vendor/ and
components/categories.json, so categorization can be tuned without refetching.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMP = ROOT / "webdesign-start" / "components"
VENDOR = COMP / "vendor"
UA = {"User-Agent": "webdesign-start-vendor/1 (+https://github.com/Standardan/webdesign-start)"}
SKIP_SUFFIX = re.compile(r"-(demo|example|preview)$")


def get(url: str, tries: int = 4) -> bytes:
    headers = dict(UA)
    if "api.github.com" in url and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404) and "api.github.com" not in url:
                raise
            if attempt == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == tries - 1:
                raise
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError("unreachable")


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def safe(part: str) -> str:
    part = re.sub(r"[^A-Za-z0-9._-]+", "-", part).strip("-.")
    return part or "x"


def head_commit(repo: str) -> str:
    out = subprocess.run(["git", "ls-remote", repo + ".git", "HEAD"], capture_output=True, text=True, timeout=60)
    m = re.match(r"([0-9a-f]{40})", out.stdout)
    if not m:
        raise RuntimeError(f"cannot resolve HEAD of {repo}: {out.stderr.strip()}")
    return m.group(1)


def gh_slug(repo: str) -> str:
    return repo.removeprefix("https://github.com/").strip("/")


def fetch_license(lib: dict, commit: str, dest: Path) -> str:
    meta = json.loads(get(f"https://api.github.com/repos/{gh_slug(lib['repo'])}/license"))
    spdx = (meta.get("license") or {}).get("spdx_id")
    path = meta["path"]
    text = get(f"https://raw.githubusercontent.com/{gh_slug(lib['repo'])}/{commit}/{path}")
    if lib["license"] == "MIT" and b"Permission is hereby granted, free of charge" not in text:
        raise RuntimeError(f"{lib['id']}: LICENSE at {commit} is not MIT text")
    if spdx not in ("MIT", "NOASSERTION"):
        raise RuntimeError(f"{lib['id']}: GitHub reports licence {spdx}")
    dest.write_bytes(text)
    return path


def file_names(files: list[dict]) -> list[str]:
    """Short, unique local names for an item's files (basename unless two collide)."""
    paths = [f.get("path") or f.get("target") or "file" for f in files]
    bases = [p.replace("\\", "/").rsplit("/", 1)[-1] for p in paths]
    if len(set(bases)) == len(bases):
        return [safe(b) for b in bases]
    return ["__".join(safe(s) for s in p.replace("\\", "/").split("/") if s not in ("registry", "default", "new-york", "new-york-v4")) for p in paths]


def write_item(lib_dir: Path, name: str, item: dict, raw: bytes, url: str) -> None:
    d = lib_dir / safe(name)
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    files = [f for f in item.get("files", []) if isinstance(f, dict)]
    names = file_names(files)
    meta = {k: v for k, v in item.items() if k != "files"}
    meta["files"] = []
    for f, local in zip(files, names):
        content = f.get("content")
        entry = {k: v for k, v in f.items() if k != "content"}
        if isinstance(content, str):
            (d / local).write_bytes(content.encode("utf-8"))
            entry["local"] = local
        meta["files"].append(entry)
    meta["_vendor"] = {"url": url, "sha256": sha256(raw)}
    (d / "item.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="")


def fetch_registry(lib: dict, lib_dir: Path) -> dict:
    raw_index = get(lib["registry"])
    index = json.loads(raw_index)
    items = [i for i in index.get("items", []) if i.get("type") in lib["types"] and not SKIP_SUFFIX.search(i["name"])]
    fetched, failed = 0, []

    def one(entry: dict):
        name = entry["name"]
        inline = entry.get("files") and all(isinstance(f, dict) and f.get("content") for f in entry["files"])
        url = lib["item_url"].format(name=name)
        try:
            raw = get(url)
            item = json.loads(raw)
        except (urllib.error.HTTPError, json.JSONDecodeError) as e:
            if not inline:
                return name, f"{type(e).__name__}: {getattr(e, 'code', e)}"
            raw = json.dumps(entry, ensure_ascii=False).encode("utf-8")
            item, url = entry, lib["registry"] + "#" + name
        has_source = any(isinstance(f, dict) and f.get("content") for f in item.get("files", []))
        if not has_source and not (item.get("css") or item.get("cssVars")):
            return name, "no inline source (likely paid or unpublished)"
        write_item(lib_dir, name, item, raw, url)
        return name, None

    # Same-library dependencies the index omits (for example a CSS-only tokens item) are fetched too.
    host = urllib.parse.urlparse(lib["item_url"]).hostname
    done: set[str] = set()
    while items:
        with cf.ThreadPoolExecutor(8) as pool:
            for name, err in pool.map(one, items):
                done.add(name)
                if err:
                    failed.append({"name": name, "error": err})
                else:
                    fetched += 1
        wanted = set()
        for d in lib_dir.iterdir():
            if (d / "item.json").is_file():
                for dep in json.loads((d / "item.json").read_text(encoding="utf-8")).get("registryDependencies") or []:
                    if dep.startswith("http") and urllib.parse.urlparse(dep).hostname == host:
                        wanted.add(re.sub(r"\.json$", "", dep.rstrip("/").rsplit("/", 1)[-1]))
        items = [{"name": n} for n in sorted(wanted - done)]
    return {"registry_sha256": sha256(raw_index), "items": fetched, "skipped": failed}


def fetch_github_html(lib: dict, lib_dir: Path, commit: str) -> dict:
    slug = gh_slug(lib["repo"])
    tree = json.loads(get(f"https://api.github.com/repos/{slug}/git/trees/{commit}?recursive=1"))
    inc, grp = re.compile(lib["include"]), re.compile(lib["group"])
    groups: dict[str, list[str]] = {}
    for node in tree["tree"]:
        p = node["path"]
        if node["type"] == "blob" and inc.search(p):
            m = grp.search(p)
            if m:
                groups.setdefault("-".join(m.groups()), []).append(p)

    def one(kv):
        name, paths = kv
        d = lib_dir / safe(name)
        if d.exists():
            shutil.rmtree(d)
        d.mkdir(parents=True)
        files, digest = [], hashlib.sha256()
        for p in sorted(paths):
            b = get(f"https://raw.githubusercontent.com/{slug}/{commit}/{p}")
            local = safe(p.split("/", 1)[-1].replace("/", "__")) if "-examples/" in p else safe(p.rsplit("/", 1)[-1])
            (d / local).write_bytes(b)
            digest.update(p.encode() + b"\0" + b)
            files.append({"path": p, "local": local, "sha256": sha256(b)})
        meta = {"name": name, "type": "html", "files": files,
                "_vendor": {"url": f"{lib['repo']}/tree/{commit}/{paths[0].rsplit('/', 1)[0]}", "sha256": digest.hexdigest()}}
        (d / "item.json").write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8", newline="")
        return name

    with cf.ThreadPoolExecutor(8) as pool:
        done = list(pool.map(one, sorted(groups.items())))
    return {"items": len(done), "skipped": []}


def cmd_fetch(only: list[str]) -> None:
    sources = json.loads((COMP / "sources.json").read_text(encoding="utf-8"))
    for lib in sources["libraries"]:
        if only and lib["id"] not in only:
            continue
        print(f"[{lib['id']}] fetching…", flush=True)
        lib_dir = VENDOR / lib["id"]
        if lib_dir.exists():
            shutil.rmtree(lib_dir)
        lib_dir.mkdir(parents=True)
        commit = head_commit(lib["repo"])
        lic = fetch_license(lib, commit, lib_dir / "LICENSE")
        result = fetch_github_html(lib, lib_dir, commit) if lib["kind"] == "github-html" else fetch_registry(lib, lib_dir)
        record = {"id": lib["id"], "repo": lib["repo"], "license": lib["license"], "license_path": lic,
                  "commit": commit, "fetched": dt.date.today().isoformat(), **result}
        (lib_dir / "_library.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8", newline="")
        print(f"[{lib['id']}] {result['items']} items, {len(result['skipped'])} skipped, commit {commit[:10]}", flush=True)


# ---------------------------------------------------------------- index

VARIANT = re.compile(r"^(.*?)-?(\d+)$")


def words(*parts) -> str:
    text = " ".join(str(p) for p in parts if p)
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text).lower()
    return " " + re.sub(r"[^a-z0-9-]+", " ", text).strip() + " "


def tokens_with_splits(s: str) -> str:
    """Words plus their hyphen-split parts, so 'border-beam-button' matches both 'border-beam' and 'button'."""
    out = []
    for w in s.split():
        out.append(w)
        if "-" in w:
            out.extend(w.split("-"))
    return " " + " ".join(out) + " "


def categorize(lib: str, name: str, meta: dict, rules, overrides) -> str:
    base = VARIANT.sub(r"\1", name)
    for key in (f"{lib}/{name}", f"{lib}/{base}"):
        if key in overrides:
            return overrides[key]
    primary = tokens_with_splits(words(name, meta.get("title"), " ".join(meta.get("categories") or [])))
    for cat, rx in rules:
        # Utility words (data, theme, shared, direction) also name real components; match whole names only.
        if rx.fullmatch(name) if cat == "utilities" else rx.search(primary):
            return cat
    desc = tokens_with_splits(words(meta.get("description")))
    for cat, rx in rules:
        if cat != "utilities" and rx.search(desc):
            return cat
    return "other"


def resolve_dep(dep: str, lib: str, known: set[str], hosts: dict[str, str]) -> str:
    if dep.startswith("http"):
        host = urllib.parse.urlparse(dep).hostname or ""
        target = hosts.get(host.removeprefix("www."))
        name = re.sub(r"\.json$", "", dep.rstrip("/").rsplit("/", 1)[-1])
        return f"{target}/{name}" if target else dep
    if dep.startswith("@"):
        ns, _, name = dep[1:].partition("/")
        for cand in (ns, ns.replace("ui", "-ui")):
            if f"{cand}/{name}" in known:
                return f"{cand}/{name}"
        return dep
    if f"{lib}/{dep}" in known and lib != "shadcn":
        return f"{lib}/{dep}"
    return f"shadcn/{dep}"


def cmd_index() -> None:
    sources = json.loads((COMP / "sources.json").read_text(encoding="utf-8"))
    taxonomy = json.loads((COMP / "categories.json").read_text(encoding="utf-8"))
    rules = [(c, re.compile(rx)) for c, rx in taxonomy["rules"]]
    overrides = taxonomy.get("overrides", {})
    libs = {l["id"]: l for l in sources["libraries"]}
    hosts = {}
    for l in sources["libraries"]:
        if l["kind"] == "registry":
            hosts[urllib.parse.urlparse(l["registry"]).hostname.removeprefix("www.")] = l["id"]

    items, libraries = [], []
    for lib_id, lib in libs.items():
        lib_dir = VENDOR / lib_id
        if not (lib_dir / "_library.json").is_file():
            continue
        librec = json.loads((lib_dir / "_library.json").read_text(encoding="utf-8"))
        count = 0
        for d in sorted(p for p in lib_dir.iterdir() if p.is_dir()):
            meta = json.loads((d / "item.json").read_text(encoding="utf-8"))
            name = meta["name"]
            items.append({
                "id": f"{lib_id}/{name}",
                "library": lib_id,
                "name": name,
                "title": meta.get("title") or "",
                "description": (meta.get("description") or "").strip(),
                "type": (meta.get("type") or "").removeprefix("registry:"),
                "stack": lib["stack"],
                "dependencies": meta.get("dependencies") or [],
                "registryDependencies": meta.get("registryDependencies") or [],
                "path": d.relative_to(COMP).as_posix(),
                "files": [f["local"] for f in meta["files"] if f.get("local")],
                "source_url": meta["_vendor"]["url"],
                "sha256": meta["_vendor"]["sha256"],
                "_meta": meta,
            })
            count += 1
        libraries.append({**{k: lib[k] for k in ("id", "name", "repo", "license", "stack", "look")},
                          "commit": librec["commit"], "fetched": librec["fetched"], "license_path": f"vendor/{lib_id}/LICENSE",
                          "items": count})

    known = {i["id"] for i in items}
    for it in items:
        meta = it.pop("_meta")
        it["category"] = categorize(it["library"], it["name"], meta, rules, overrides)
        it["requires"] = sorted({resolve_dep(d, it["library"], known, hosts) for d in it["registryDependencies"]})
        it["missing"] = [r for r in it["requires"] if r not in known]
    install_check(items)

    cats = taxonomy["categories"]
    catalog = {"generated": dt.date.today().isoformat(), "libraries": libraries,
               "categories": [{k: c[k] for k in ("id", "title", "use")} for c in cats], "items": items}
    (COMP / "catalog.json").write_text(json.dumps(catalog, indent=0, ensure_ascii=False) + "\n", encoding="utf-8", newline="")
    write_markdown(catalog)
    other = [i["id"] for i in items if i["category"] == "other"]
    print(f"{len(items)} items in {len(libraries)} libraries; {len(other)} uncategorized")
    for o in other[:80]:
        print("  other:", o)


def install_check(items: list[dict]) -> None:
    """Install every React item into a scratch starter the way a run would; record imports nothing resolves.

    Items with unresolved imports reference files their upstream never published. They stay in
    catalog.json with 'unresolved' set, but are left out of the category files and refused by the checker.
    """
    import tempfile
    sys.path.insert(0, str(COMP.parent / "scripts"))
    import component_install as ci
    by_id = {i["id"]: i for i in items}

    def closure(cid):
        seen, todo = set(), [cid]
        while todo:
            c = todo.pop()
            if c in seen or c not in by_id:
                continue
            seen.add(c)
            todo.extend(by_id[c]["requires"])
        return [by_id[c] for c in sorted(seen)]

    with tempfile.TemporaryDirectory() as d:
        project = Path(d)
        ci.scaffold(project, "site")
        for it in items:
            it["unresolved"] = []
            if it["stack"].startswith("html"):
                continue
            report = ci.install(project, closure(it["id"]))
            it["unresolved"] = sorted({m.split(": ", 1)[1] for m in report["unresolved"]})


STACK_LABEL = {"html-tailwind": "HTML + Tailwind", "html-alpine-tailwind": "HTML + Alpine + Tailwind",
               "react-tailwind": "React + Tailwind", "react19-tailwind4": "React 19 + Tailwind 4",
               "react-tailwind-motion": "React + Tailwind + Motion"}


def short(s: str, n: int = 90) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def write_markdown(catalog: dict) -> None:
    out = COMP / "catalog"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    items, libs = catalog["items"], {l["id"]: l for l in catalog["libraries"]}
    by_cat: dict[str, list[dict]] = {}
    for it in items:
        if not it.get("unresolved"):
            by_cat.setdefault(it["category"], []).append(it)
    hidden = sum(1 for it in items if it.get("unresolved"))

    lines = ["# Component catalog", "",
             f"{len(items)} vendored components from {len(libs)} MIT libraries, generated {catalog['generated']} by "
             "the source repository's maintainer script (`tools/vendor_components`). Do not edit by hand. How to choose and install: `../references/component-sourcing.md`.", "",
             "Open only the category files for the surfaces your page needs. Every item here installs into the site "
             "starter with `run_check.py components add` and compiles into one self-contained index.html; React items "
             "import directly, HTML items paste in as JSX. "
             f"{hidden} items whose upstream never published files they import are left out of the lists.", "",
             "| Category | Use for | Items | HTML | React | File |", "|---|---|---:|---:|---:|---|"]
    for c in catalog["categories"]:
        group = by_cat.get(c["id"], [])
        if not group:
            continue
        html = sum(1 for i in group if i["stack"].startswith("html"))
        lines.append(f"| {c['title']} | {c['use']} | {len(group)} | {html} | {len(group) - html} | [catalog/{c['id']}.md](catalog/{c['id']}.md) |")
    lines += ["", "## Libraries", "", "| Library | Stack | Character | Items | Licence |", "|---|---|---|---:|---|"]
    for l in catalog["libraries"]:
        lines.append(f"| [{l['name']}]({l['repo']}) `{l['id']}` | {STACK_LABEL.get(l['stack'], l['stack'])} | {l['look']} | {l['items']} | "
                     f"[{l['license']}](vendor/{l['id']}/LICENSE) @ `{l['commit'][:10]}` |")
    (COMP / "CATALOG.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="")

    order = ["html-tailwind", "html-alpine-tailwind", "react-tailwind", "react19-tailwind4", "react-tailwind-motion"]
    for c in catalog["categories"]:
        group = by_cat.get(c["id"], [])
        if not group:
            continue
        md = [f"# {c['title']}", "", c["use"], "",
              "Each line: name — what it is · npm deps · → folder (relative to `components/`). "
              "Numbered variants are collapsed; their folders are `<name>-<n>` or `<name><n>`.", ""]
        for stack in order:
            for lib_id in [l for l in libs if libs[l]["stack"] == stack]:
                mine = [i for i in group if i["library"] == lib_id]
                if not mine:
                    continue
                md += [f"## {libs[lib_id]['name']} · {STACK_LABEL.get(stack, stack)}", ""]
                collapsed: dict[str, list[dict]] = {}
                for it in sorted(mine, key=lambda i: i["name"]):
                    m = VARIANT.match(it["name"])
                    key = m.group(1) if m and m.group(1) else it["name"]
                    collapsed.setdefault(key, []).append(it)
                for key, grp in collapsed.items():
                    first = grp[0]
                    desc = short(first["description"] or first["title"] or "")
                    deps = sorted({d.split("@")[0] if not d.startswith("@") else "@" + d[1:].split("@")[0] for i in grp for d in i["dependencies"]})
                    dep_s = f" · {', '.join(deps[:5])}{'…' if len(deps) > 5 else ''}" if deps else ""
                    if len(grp) == 1:
                        md.append(f"- **{first['name']}** — {desc}{dep_s} → `{first['path']}`")
                    else:
                        md.append(f"- **{key}** ({len(grp)} variants) — {desc}{dep_s} → `{first['path'].rsplit('/', 1)[0]}/{key}…`")
                md.append("")
        (out / f"{c['id']}.md").write_text("\n".join(md), encoding="utf-8", newline="")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("--only", nargs="*", default=[])
    sub.add_parser("index")
    a = ap.parse_args()
    if a.cmd == "fetch":
        cmd_fetch(a.only)
    cmd_index()
    return 0


if __name__ == "__main__":
    sys.exit(main())
