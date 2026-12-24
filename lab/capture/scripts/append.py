"""Append one authorized reuse observation to an existing private Markdown note."""
import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import stat
import time


def append(note, key, outcome, detail):
    if not re.fullmatch(r"[a-f0-9]{12,32}", key):
        raise ValueError("Reuse the same 12-32 hex task key on retries")
    if outcome not in ("Applied", "Rejected", "No change", "Harmful"):
        raise ValueError("Unknown outcome")
    if not detail.strip() or len(detail) > 500 or not detail.isprintable() or "<!--" in detail:
        raise ValueError("Expected one short line")
    if (note.suffix != ".md" or ":" in note.name or not note.is_absolute()
            or note.resolve(strict=True) != note or not note.is_file()):
        raise ValueError("Expected an existing, direct Markdown path")

    # Both hosts must contend for the same directory on the shared volume.
    lock = note.parent / ".capture-append.lock"
    for _ in range(100):
        try:
            lock.mkdir()
            break
        except FileExistsError:
            time.sleep(0.05)
    else:
        raise TimeoutError("Busy or stale lock. Leave it intact and report the skip.")
    try:
        flags = os.O_RDWR | os.O_APPEND | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)
        with os.fdopen(os.open(note, flags), "r+b", buffering=0) as f:
            info = os.fstat(f.fileno())
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or not info.st_size:
                raise ValueError("Expected a nonempty regular note with one link")
            original = f.read()
            marker = f"<!-- reuse:{key} -->"
            if marker in original.decode("utf-8"):
                return "Already recorded"
            when = datetime.now(timezone.utc).isoformat(timespec="seconds")
            # Keep the original retry marker readable by older writers.
            entry = f"\n\n- {when} | {detail} <!-- outcome:{outcome} --> {marker}\n".encode()
            f.seek(0, os.SEEK_END)
            if f.write(entry) != len(entry):
                raise OSError("Partial append. Inspect before retrying.")
            os.fsync(f.fileno())
            f.seek(0)
            if f.read() != original + entry:
                raise OSError("Verification failed. Inspect before retrying.")
            return "Appended"
    finally:
        lock.rmdir()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("note", type=Path)
    parser.add_argument("key")
    parser.add_argument("outcome")
    parser.add_argument("detail")
    print(append(**vars(parser.parse_args())))
