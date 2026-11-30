#!/usr/bin/env python3
"""Print one random unread sysadmin horror story. Tracks what you've read in read.json."""
import html
import json
import os
import random
import sys
import urllib.request

URL = "https://koeln.ccc.de/archiv/w11g/TEXTE/SYSADMIN-HORROR.HTML"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "stories.html")
STATE = os.path.join(HERE, "read.json")
SEP = "-" * 77


def stories():
    if not os.path.exists(CACHE):
        with urllib.request.urlopen(URL) as r:
            open(CACHE, "wb").write(r.read())
    text = open(CACHE, encoding="latin-1").read()
    body = text.split("<PRE>", 1)[1].split("</PRE>", 1)[0]
    parts = [html.unescape(p).strip() for p in body.split(SEP)]
    return [p for p in parts[1:] if p]  # parts[0] is the intro


def main():
    all_stories = stories()
    read = set(json.load(open(STATE))) if os.path.exists(STATE) else set()
    if "--reset" in sys.argv:
        read = set()
    unread = [i for i in range(len(all_stories)) if i not in read]
    if not unread:
        sys.exit("All %d stories read. Run with --reset to start over." % len(all_stories))
    i = random.choice(unread)
    print("Story %d of %d (%d left)\n" % (i + 1, len(all_stories), len(unread) - 1))
    print(all_stories[i])
    read.add(i)
    json.dump(sorted(read), open(STATE, "w"))


if __name__ == "__main__":
    main()
