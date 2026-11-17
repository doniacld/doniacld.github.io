#!/usr/bin/env python3
"""Refresh the latest Instagram posts shown on the homepage (data/instagram.yaml).

Instagram has no public API for this, so the script renders the profile in headless
Google Chrome and reads the post/reel links from the grid. Run locally (needs Chrome):
  python3 scripts/fetch_instagram.py [count]
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "instagram.yaml")
USER = "doniacld"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"

count = int(sys.argv[1]) if len(sys.argv) > 1 else 6
dom = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--virtual-time-budget=15000",
                      f"--user-agent={UA}", "--dump-dom", f"https://www.instagram.com/{USER}/"],
                     capture_output=True, text=True, timeout=120).stdout
links = []
for m in re.findall(rf'href="/{USER}/((?:p|reel)/[A-Za-z0-9_-]+)/', dom):
    if m not in links:
        links.append(m)
if not links:
    sys.exit("No posts found (Instagram may have shown a login wall); data/instagram.yaml left unchanged.")
text = open(OUT, encoding="utf-8").read()
posts = "posts:\n" + "\n".join(f'  - "https://www.instagram.com/{l}/"' for l in links[:count]) + "\n"
text = re.sub(r"posts:\n(?:  - .*\n)*|posts: \[\]\n?", posts, text, count=1)
open(OUT, "w", encoding="utf-8").write(text)
print(f"Updated {OUT} with {min(count, len(links))} posts.")
