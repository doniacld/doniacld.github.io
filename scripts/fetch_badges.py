#!/usr/bin/env python3
"""Add Credly badges to data/badges.json and save their images to static/images/badges/.

Usage (from the repo root), with any Credly badge URL form:
  python3 scripts/fetch_badges.py https://www.credly.com/badges/<id>/public_url ...
Run with no arguments to refresh every badge already in data/badges.json.
Uses Credly's public Open Badges v2 API. Standard library only (+ macOS `sips` to resize, if present).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "badges.json")
IMG_DIR = os.path.join(ROOT, "static", "images", "badges")
API = "https://api.credly.com/v1/obi/v2/badge_assertions/"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def category(name):
    n = name.lower()
    if "program committee" in n:
        return "program-committee"
    if "speaker" in n:
        return "speaker"
    if "organizer" in n or "ambassador" in n or "champion" in n:
        return "community"
    return "learning"


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fetch(badge_id):
    a = get_json(API + badge_id)
    b = get_json(a["badge"])
    issuer = b.get("issuer")
    issuer = get_json(issuer) if isinstance(issuer, str) else (issuer or {})
    img = b.get("image")
    img = img.get("id") if isinstance(img, dict) else img
    name = b["name"].strip()
    slug = slugify(name)
    local = os.path.join(IMG_DIR, slug + ".png")
    os.makedirs(IMG_DIR, exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(img, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r, open(local, "wb") as f:
        shutil.copyfileobj(r, f)
    if shutil.which("sips"):
        subprocess.run(["sips", "-Z", "240", local], check=False, capture_output=True)
    return {
        "id": badge_id, "name": name, "issuer": issuer.get("name", ""),
        "issued": a["issuedOn"][:10], "expires": (a.get("expires") or "")[:10],
        "category": category(name), "image": f"/images/badges/{slug}.png",
        "url": f"https://www.credly.com/badges/{badge_id}/public_url",
    }


def main(args):
    badges = {b["id"]: b for b in (json.load(open(OUT)) if os.path.exists(OUT) else [])}
    ids = [m.group(0) for a in args for m in [re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", a)] if m] or list(badges)
    for i in dict.fromkeys(ids):
        try:
            new = fetch(i)
            if i in badges and badges[i].get("category"):
                new["category"] = badges[i]["category"]  # keep manual overrides
            badges[i] = new
            print(f"ok   {new['issued']}  {new['name']}")
        except Exception as e:
            print(f"fail {i}: {e}", file=sys.stderr)
    out = sorted(badges.values(), key=lambda b: b["issued"], reverse=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    main(sys.argv[1:])
