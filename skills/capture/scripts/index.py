"""Print a temporary cue list from an explicitly authorized lesson folder."""
import argparse
from pathlib import Path
import re
import stat
import sys

WIDTH = 160
PAGE_SIZE = 12


def read_cues(text):
    body = re.split(r"(?m)^(?:## Reuse Evidence\s*$|- Reuse )", text, maxsplit=1)[0]
    if body.startswith("---\n"):
        _, end, body = body[4:].partition("\n---\n")
        if not end:
            return []
    parts = re.split(r"(?m)^## (.+)$", body)
    sections = dict(zip(parts[1::2], parts[2::2]))
    cues = [sections.get(key, "").strip() for key in ("Recognition", "Summary")]
    if not any(cues):
        # Older notes may contain only a title and prose.
        cues = [body.strip().split("\n", 1)[0]]
    return [" ".join(c.split()) for c in cues if c]


def excerpt(cue, terms):
    """Keep the usual prefix unless a hit would be cut off."""
    prefix = cue[:WIDTH]
    if len(cue) <= WIDTH or not terms:
        return prefix
    head = prefix.casefold()
    if any(t in head for t in terms):
        return prefix
    folded = cue.casefold()
    for term in terms:
        pos = folded.find(term)
        if pos < 0:
            continue
        # A folded offset can differ from the original (e.g. ß becomes ss).
        for i, char in enumerate(cue):
            pos -= len(char.casefold())
            if pos < 0:
                break
        room = WIDTH - len(term)
        if room <= 0:
            return cue[i:i + WIDTH]
        start = max(0, min(i - room // 2, len(cue) - WIDTH + 1))
        return "…" + cue[start:start + WIDTH - 1]
    return prefix


def entries(folder, terms=()):
    if not folder.is_absolute() or folder.resolve(strict=True) != folder or not folder.is_dir():
        raise ValueError("Expected a direct absolute lesson directory")
    terms = [t.casefold() for t in terms]
    warned = False
    for note in sorted(folder.glob("*.md")):
        info = note.lstat()
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or note.resolve() != note:
            continue
        try:
            text = note.read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            if not warned:
                print("Preview incomplete. Skipping notes that cannot be decoded as UTF-8.", file=sys.stderr)
                warned = True
            continue
        fields = read_cues(text)
        if not fields:
            continue
        if terms:
            values = [field.casefold() for field in [note.stem, *fields]]
            if not any(term in value for term in terms for value in values):
                continue
        cue = " | ".join(excerpt(field, terms) for field in fields)
        yield f"{note.stem} | {cue}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("folder", type=Path)
    parser.add_argument("terms", nargs="*", help="Match any literal phrase in the ID or cues")
    parser.add_argument("--page", type=int, default=1, help="Page of matches, starting at 1")
    args = parser.parse_intermixed_args()
    if args.page < 1:
        parser.error("--page must be positive")
    sys.stdout.reconfigure(encoding="utf-8")
    for i, line in enumerate(entries(args.folder, args.terms)):
        if i < (args.page - 1) * PAGE_SIZE:
            continue
        if i == args.page * PAGE_SIZE:
            print(f"More matches omitted. Narrow the terms or use --page {args.page + 1}.")
            break
        print(line)
