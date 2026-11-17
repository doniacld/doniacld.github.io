#!/usr/bin/env python3
"""Refresh data/stats.json with Speaker Deck, YouTube and GitHub numbers.

Reads slides_url, video_url and repos from the front matter in content/talks
and content/podcasts, then fetches:
  - Speaker Deck: player/presentation id and view count (scraped from the deck page)
  - YouTube: view count (scraped from the watch page)
  - GitHub: description, stars, language (REST API; uses GITHUB_TOKEN if set)

If a fetch fails, the previous value is kept, so a flaky network never wipes data.
Standard library only. Run from the repo root:  python3 scripts/fetch_stats.py
"""
import datetime
import glob
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "stats.json")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126 Safari/537.36"


def front_matter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    if not m:
        return {}
    fm, key = {}, None
    for line in m.group(1).splitlines():
        item = re.match(r"^\s+-\s+(.*)$", line)
        if item and key:
            fm.setdefault(key, []).append(item.group(1).strip().strip('"\''))
            continue
        kv = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if kv:
            key, val = kv.group(1), kv.group(2).strip().strip('"\'')
            fm[key] = val if val else fm.get(key, [])
    return fm


def get(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en", **(headers or {})})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode("utf-8", "ignore")


def speakerdeck_slug(url):
    m = re.match(r"https?://speakerdeck\.com/doniacld/([^/?#]+)", url or "")
    return m.group(1) if m else None


def youtube_id(url):
    m = re.search(r"(?:youtu\.be/|[?&]v=|embed/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else None


def fetch_speakerdeck(slug):
    page = get(f"https://speakerdeck.com/doniacld/{slug}")
    pid = re.search(r'class="speakerdeck-embed"[^>]*data-id="([a-f0-9]+)"', page)
    views = re.search(r'title="([\d,]+) views?"', page[page.find('class="deck-meta"'):])
    if not pid:
        raise ValueError("no presentation id")
    return {"id": pid.group(1), "views": int(views.group(1).replace(",", "")) if views else None}


def fetch_youtube(vid):
    page = get(f"https://www.youtube.com/watch?v={vid}", {"Cookie": "CONSENT=YES+1; SOCS=CAI"})
    m = re.search(r'"videoDetails":\{.*?"viewCount":"(\d+)"', page, re.S)
    if not m:
        raise ValueError("no viewCount")
    return {"views": int(m.group(1))}


def fetch_github(repo):
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    d = json.loads(get(f"https://api.github.com/repos/{repo}", headers))
    return {"description": d.get("description") or "", "stars": d.get("stargazers_count", 0),
            "language": d.get("language") or "", "url": d.get("html_url")}


def main():
    old = json.load(open(OUT)) if os.path.exists(OUT) else {}
    want = {"speakerdeck": set(), "youtube": set(), "github": set()}
    for path in glob.glob(os.path.join(ROOT, "content", "talks", "*.md")) + glob.glob(os.path.join(ROOT, "content", "podcasts", "*.md")):
        fm = front_matter(path)
        if s := speakerdeck_slug(fm.get("slides_url")):
            want["speakerdeck"].add(s)
        if v := youtube_id(fm.get("video_url")):
            want["youtube"].add(v)
        for r in fm.get("repos") or []:
            want["github"].add(r)

    fetchers = {"speakerdeck": fetch_speakerdeck, "youtube": fetch_youtube, "github": fetch_github}
    out, failures = {"updated": datetime.date.today().isoformat()}, 0
    for kind, keys in want.items():
        out[kind] = {}
        for key in sorted(keys):
            try:
                out[kind][key] = fetchers[kind](key)
            except Exception as e:  # keep the last known value
                failures += 1
                print(f"warn: {kind} {key}: {e}", file=sys.stderr)
                if key in old.get(kind, {}):
                    out[kind][key] = old[kind][key]
            time.sleep(0.3)

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False, sort_keys=True)
        f.write("\n")
    print(f"stats: {sum(len(v) for k, v in out.items() if k != 'updated')} entries, {failures} failures")


if __name__ == "__main__":
    main()
