#!/usr/bin/env python3
"""Print one random unread sysadmin horror story. Tracks what you've read in read.json."""
import html
import json
import random
import sys
import urllib.request
from pathlib import Path

URL = "https://koeln.ccc.de/archiv/w11g/TEXTE/SYSADMIN-HORROR.HTML"
HERE = Path(__file__).resolve().parent
CACHE = HERE / "stories.html"
STATE = HERE / "read.json"
SEP = "-" * 77


def stories():
    if not CACHE.exists():
        with urllib.request.urlopen(URL) as r:
            CACHE.write_bytes(r.read())
    text = CACHE.read_text(encoding="latin-1")
    body = text.split("<PRE>", 1)[1].split("</PRE>", 1)[0]
    parts = [html.unescape(p).strip() for p in body.split(SEP)]
    return [p for p in parts[1:] if p]  # parts[0] is the intro


def main():
    all_stories = stories()
    read = set(json.loads(STATE.read_text())) if STATE.exists() else set()
    if "--reset" in sys.argv:
        read = set()
    unread = [i for i in range(len(all_stories)) if i not in read]
    if not unread:
        sys.exit("All %d stories read. Run with --reset to start over." % len(all_stories))
    i = random.choice(unread)
    print("Story %d of %d (%d left)\n" % (i + 1, len(all_stories), len(unread) - 1))
    print(all_stories[i])
    read.add(i)
    STATE.write_text(json.dumps(sorted(read)))


if __name__ == "__main__":
    main()
