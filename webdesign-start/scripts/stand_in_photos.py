#!/usr/bin/env python3
"""Find and fetch openly licensed stand-in photos from Wikimedia Commons, with credit receipts.

  python stand_in_photos.py search "hair salon interior" [--limit 12]
  python stand_in_photos.py fetch "File:Example.jpg" [...] --project DIR [--width 1600]

search lists photos whose licence allows commercial use (CC0 and public domain first, then CC BY and
CC BY-SA, which need the credit line). fetch downloads each one at the given width into the site's
assets (site/src/assets/stand-ins when the component starter exists, else assets/stand-ins) and
records title, source page, licence, author and SHA-256 in .webdesign-start/stand-ins.json, which
run_check.py verifies. Look at every photo before using it: no visible business names, signs or logos,
and no one presented as this business's staff or customers. Standard library only.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "webdesign-start/1 (https://github.com/Standardan/webdesign-start)"}
RECEIPT = ".webdesign-start/stand-ins.json"
# Licences that permit use on a commercial website; BY and BY-SA need the credit line.
LICENCE_RX = re.compile(r"^(CC0|Public domain|PDM|CC BY(-SA)? [0-9.]+)$", re.I)


def api(params: dict) -> dict:
    url = API + "?" + urllib.parse.urlencode({"format": "json", **params})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)


def plain(value: str) -> str:
    text = html.unescape(re.sub(r"<[^>]+>", "", value or "")).strip()
    return re.sub(r"^(.+?)\1+$", r"\1", text)  # Commons often repeats "Unknown author" in nested markup


def describe(page: dict) -> dict | None:
    info = (page.get("imageinfo") or [{}])[0]
    meta = info.get("extmetadata", {})
    licence = plain(meta.get("LicenseShortName", {}).get("value", ""))
    if not LICENCE_RX.match(licence) or info.get("mime") not in ("image/jpeg", "image/png", "image/webp"):
        return None
    return {"title": page["title"], "page": info.get("descriptionurl", ""), "licence": licence,
            "licence_url": plain(meta.get("LicenseUrl", {}).get("value", "")),
            "author": plain(meta.get("Artist", {}).get("value", "")) or "unknown",
            "width": info.get("width"), "height": info.get("height"), "url": info.get("thumburl") or info.get("url")}


def search(query: str, limit: int) -> list[dict]:
    data = api({"action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": min(limit * 3, 50),
                "gsrsearch": f"{query} filetype:bitmap", "prop": "imageinfo",
                "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 800})
    found = [d for d in (describe(p) for p in data.get("query", {}).get("pages", {}).values()) if d]
    found.sort(key=lambda d: (not re.match(r"CC0|Public|PDM", d["licence"], re.I), -(d["width"] or 0)))
    return found[:limit]


def fetch(titles: list[str], project: Path, width: int) -> list[dict]:
    manifest = project / ".webdesign-start" / "app.json"
    app = json.loads(manifest.read_text(encoding="utf-8"))["app"] if manifest.is_file() else None
    dest = project / (f"{app}/src/assets/stand-ins" if app else "assets/stand-ins")
    dest.mkdir(parents=True, exist_ok=True)
    data = api({"action": "query", "titles": "|".join(titles), "prop": "imageinfo",
                "iiprop": "url|size|mime|extmetadata", "iiurlwidth": width})
    receipt_path = project / RECEIPT
    receipt = json.loads(receipt_path.read_text(encoding="utf-8")) if receipt_path.is_file() else {"photos": []}
    added = []
    for page in data.get("query", {}).get("pages", {}).values():
        d = describe(page)
        if d is None:
            print(f"  skipped {page.get('title')}: missing, or its licence does not allow commercial use")
            continue
        ext = Path(urllib.parse.urlparse(d["url"]).path).suffix.lower() or ".jpg"
        name = re.sub(r"[^a-z0-9]+", "-", d["title"].split(":", 1)[-1].rsplit(".", 1)[0].lower()).strip("-")[:60] + ext
        with urllib.request.urlopen(urllib.request.Request(d["url"], headers=UA), timeout=60) as r:
            data_bytes = r.read()
        (dest / name).write_bytes(data_bytes)
        entry = {k: d[k] for k in ("title", "page", "licence", "licence_url", "author")}
        entry.update(path=(dest / name).relative_to(project).as_posix(), sha256=hashlib.sha256(data_bytes).hexdigest())
        receipt["photos"] = [p for p in receipt["photos"] if p["title"] != d["title"]] + [entry]
        added.append(entry)
        print(f"  saved {entry['path']}  ({d['licence']}, {d['author'][:60]})")
    receipt_path.parent.mkdir(parents=True, exist_ok=True)
    receipt_path.write_text(json.dumps(receipt, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return added


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--limit", type=int, default=12)
    f = sub.add_parser("fetch")
    f.add_argument("titles", nargs="+")
    f.add_argument("--project", default=".")
    f.add_argument("--width", type=int, default=1600)
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    if a.cmd == "search":
        for d in search(a.query, a.limit):
            print(f"{d['title']}\n    {d['licence']} | {d['width']}x{d['height']} | {d['author'][:50]} | preview {d['url']}")
        print("Look at each preview before fetching. Reject visible business names, signs, logos, or people who would read as this business's staff.")
        return 0
    added = fetch(a.titles, Path(a.project).resolve(), a.width)
    if added:
        print("Caption each photo 'Stand-in photo' on or under it (13px or larger) and credit it in the footer:")
        for e in added:
            print(f"  {e['title'].split(':', 1)[-1]} by {e['author']}, {e['licence']}, Wikimedia Commons")
    return 0 if added else 1


if __name__ == "__main__":
    sys.exit(main())
