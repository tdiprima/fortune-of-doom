# Fortune of Doom 🐉 

A tiny Python CLI that serves up one random, unread Unix sysadmin horror story from the classic 1992 `comp.unix.admin` thread, and remembers which ones you've already read.

## Thirty Years of "Don't Do That" Lessons, Buried in a Wall of Text

In October 1992, Unix administrators on Usenet shared the worst mistakes of their careers: `rm -rf` typos, backups that were never verified, `cp` run against device files, root shells pointed at binaries that didn't exist. Anatoly Ivasyuk compiled 77 of them into a single plain-text FAQ that is still mirrored online today.

The stories are funny, short, and genuinely educational. The format is not. They live in one 140 KB HTML page with no navigation, so most people skim the first few, lose their place, and never come back. The lessons stay buried.

## One Story Per Run, Never the Same One Twice

`main.py` turns that archive into a daily-dose habit:

- Downloads the archive once from the Chaos Computer Club mirror and caches it locally as `stories.html`.
- Splits the page on the original ASCII separators into 77 individual stories, skipping the intro.
- Picks one story at random from the ones you haven't seen.
- Records the story's index in `read.json` so it won't repeat.
- Tells you how many stories you have left, and when you've read them all, offers a `--reset`.

Zero dependencies beyond the Python standard library. No virtualenv, no install step, no config.

## What It Looks Like

```
$ python3 main.py
Story 8 of 77 (69 left)


<the story, exactly as it was posted in 1992>
```

Run it again and you get a different story. Run it 77 times and:

```
All 77 stories read. Run with --reset to start over.
```

## Usage

Requires Python 3.13 or newer. Nothing to install.

```bash
git clone https://github.com/tdiprima/fortune-of-doom.git
cd fortune-of-doom
python3 main.py
```

Start the cycle over after you've read them all:

```bash
python3 main.py --reset
```

Files the script creates next to itself:

| File | Purpose |
|------|---------|
| `stories.html` | Cached copy of the archive, fetched on first run (gitignored) |
| `read.json` | Sorted list of story indexes you've already seen (gitignored) |

Delete `stories.html` to force a fresh download. Delete `read.json` for the same effect as `--reset`.

Source archive: [Unix Admin. Horror Story Summary, version 1.0](https://koeln.ccc.de/archiv/w11g/TEXTE/SYSADMIN-HORROR.HTML), compiled by Anatoly Ivasyuk.

## License

The MIT License in this repository covers the code only. The stories are not included here and are not mine to license: each one belongs to its original author, and the compilation to Anatoly Ivasyuk. The script downloads them from the public mirror to your machine for personal reading.

<br>
