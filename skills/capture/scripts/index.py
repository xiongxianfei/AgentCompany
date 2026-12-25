"""Print a temporary cue list from an explicitly authorized lesson folder."""
import argparse
from pathlib import Path
import re
import stat
import sys


def preview(text):
    # Notes created or edited on Windows can retain CRLF line endings. Normalize
    # only the in-memory copy so the Markdown parser sees the same boundaries.
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    body = re.split(r"(?m)^(?:## Reuse Evidence\s*$|- Reuse )", text, maxsplit=1)[0]
    if body.startswith("---\n"):
        _, end, body = body[4:].partition("\n---\n")
        if not end:
            return ""
    parts = re.split(r"(?m)^## (.+)$", body)
    sections = dict(zip(parts[1::2], parts[2::2]))
    cues = [sections.get(key, "").strip() for key in ("Recognition", "Summary")]
    if not any(cues):
        # Older notes may contain only a title and prose.
        cues = [body.strip().split("\n", 1)[0]]
    return " | ".join(" ".join(c.split())[:160] for c in cues if c)


def entries(folder, terms=()):
    if not folder.is_absolute() or folder.resolve(strict=True) != folder or not folder.is_dir():
        raise ValueError("Expected a direct absolute lesson directory")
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
        cue = preview(text)
        line = f"{note.stem} | {cue}"
        if cue and (not terms or any(t.casefold() in line.casefold() for t in terms)):
            yield line


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("terms", nargs="*", help="Match any literal phrase in the ID or cues")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    for i, line in enumerate(entries(args.folder, args.terms)):
        if i == 12:
            print("More matches omitted. Narrow the terms if needed.")
            break
        print(line)
