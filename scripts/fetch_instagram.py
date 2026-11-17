#!/usr/bin/env python3
"""Refresh the Instagram reels carousel on the homepage.

Instagram has no public API for this, so the script renders the profile in headless
Google Chrome, reads the latest reels from the grid, saves each reel's thumbnail to
static/images/instagram/ and writes data/instagram.yaml. Run locally (needs Chrome):

  python3 scripts/fetch_instagram.py [count] [--reels-only]
"""
import html, os, re, subprocess, sys, urllib.request
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "instagram.yaml")
IMG_DIR = os.path.join(ROOT, "static", "images", "instagram")
USER = "doniacld"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"

args = [a for a in sys.argv[1:] if not a.startswith("--")]
count = int(args[0]) if args else 8
include_posts = "--reels-only" not in sys.argv

dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=15000",
                      f"--user-agent={UA}", "--dump-dom", f"https://www.instagram.com/{USER}/"],
                     capture_output=True, text=True, timeout=120).stdout
items = []
for m in re.finditer(rf'<a[^>]+href="/{USER}/((p|reel)/[A-Za-z0-9_-]+)/"[^>]*>(.*?)</a>', dom, re.S):
    path, kind, inner = m.group(1), m.group(2), m.group(3)
    if kind == "p" and not include_posts:
        continue
    img = re.search(r'<img[^>]+src="([^"]+)"', inner)
    alt = re.search(r'<img[^>]+alt="([^"]*)"', inner)
    if not img or any(i["path"] == path for i in items):
        continue
    date = ""
    if alt:
        d = re.search(r"on ([A-Z][a-z]+ \d{1,2}, \d{4})", html.unescape(alt.group(1)))
        if d:
            date = datetime.strptime(d.group(1), "%B %d, %Y").strftime("%Y-%m-%d")
    items.append({"path": path, "kind": "reel" if kind == "reel" else "post", "img": html.unescape(img.group(1)), "date": date})
    if len(items) >= count:
        break
if not items:
    sys.exit("No reels found (Instagram may have shown a login wall); data/instagram.yaml left unchanged.")

os.makedirs(IMG_DIR, exist_ok=True)
keep = set()
lines = ["# Latest Instagram posts and reels, shown as a carousel at the end of the homepage, newest first.",
         "# Refresh with: python3 scripts/fetch_instagram.py [count] [--reels-only]",
         f'profile: "https://www.instagram.com/{USER}/"', "posts:"]
for it in items:
    code = it["path"].split("/")[1]
    name = f"{code}.jpg"; keep.add(name)
    dest = os.path.join(IMG_DIR, name)
    with urllib.request.urlopen(urllib.request.Request(it["img"], headers={"User-Agent": UA}), timeout=30) as r, open(dest, "wb") as f:
        f.write(r.read())
    subprocess.run(["sips", "-s", "format", "jpeg", "-Z", "720", dest, "--out", dest], capture_output=True)
    lines += [f'  - url: "https://www.instagram.com/{it["path"]}/"', f'    image: "/images/instagram/{name}"',
              f'    kind: "{it["kind"]}"', f'    date: "{it["date"]}"']
for old in os.listdir(IMG_DIR):  # drop thumbnails that left the carousel
    if old.endswith(".jpg") and old not in keep:
        os.remove(os.path.join(IMG_DIR, old))
open(OUT, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"Updated {OUT} with {len(items)} {'posts and reels' if include_posts else 'reels'}.")
