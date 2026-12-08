"""Collect per-article read counts from Abacus into stats.json.

Abacus allows 30 requests per 10 seconds per IP, so requests are paced.
Output: {"updated": ISO time, "week": "YYYY-Www", "posts": {slug: [all_time, this_week]}}
"""
import datetime
import json
import pathlib
import sys
import time
import urllib.error
import urllib.request

API = "https://abacus.jasoncameron.dev/get/br33z3-github-io/"
PACE = 0.4


def get(key):
    for _ in range(5):
        try:
            with urllib.request.urlopen(API + key, timeout=20) as r:
                return int(json.load(r).get("value", 0))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 0
            if e.code != 429:
                raise
        except urllib.error.URLError:
            pass
        time.sleep(11)
    raise RuntimeError("giving up on " + key)


def main(src, out):
    now = datetime.datetime.now(datetime.timezone.utc)
    year, week, _ = now.isocalendar()
    prefix = f"{str(year)[2:]}w{week:02d}-"
    slugs = sorted(p.stem for p in pathlib.Path(src).glob("*.md"))
    posts = {}
    for slug in slugs:
        total = get(slug)
        time.sleep(PACE)
        weekly = get((prefix + slug)[:64])
        time.sleep(PACE)
        posts[slug] = [total, weekly]
    data = {
        "updated": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "week": f"{year}-W{week:02d}",
        "posts": posts,
    }
    pathlib.Path(out).write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
    print(f"{len(posts)} posts, {sum(v[0] for v in posts.values())} all-time reads, "
          f"{sum(v[1] for v in posts.values())} this week")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
