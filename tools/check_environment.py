"""Check the active project interpreter. No installation or checkout updates."""
import argparse
from importlib import import_module, metadata
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
IMPORTS = {"beautifulsoup4": "bs4", "pillow": "PIL", "pyyaml": "yaml"}


def packages(manifest):
    problems = []
    for line in manifest.read_text(encoding="utf-8").splitlines():
        pin = line.partition("#")[0].strip()
        if not pin:
            continue
        name, expected = pin.split("==")
        try:
            actual = metadata.version(name)
            if actual != expected:
                raise ValueError(f"found {actual}")
            import_module(IMPORTS.get(name.lower(), name))
        except Exception as exc:
            problems.append(f"{pin} ({exc})")
    if problems:
        raise ValueError(", ".join(problems))


def command(*args, cwd=ROOT):
    return subprocess.run(args, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                          timeout=30, check=True).stdout.strip()


def current(repo):
    head = command("git", "rev-parse", "HEAD", cwd=repo)
    remote = command("git", "ls-remote", "--exit-code", "origin", "refs/heads/main", cwd=repo).split()[0]
    if head != remote:
        raise ValueError(f"HEAD {head[:10]}, main {remote[:10]}")
    print(repo.name, head[:10])


def git_merge():
    help_text = subprocess.run(["git", "merge-tree", "-h"], capture_output=True, text=True)
    return "--write-tree" in help_text.stdout + help_text.stderr


def tokenizer():
    from unittest.mock import patch
    import tiktoken
    with patch("socket.socket.connect", side_effect=OSError):
        try:
            codec = tiktoken.get_encoding("o200k_base")
        except OSError as exc:
            raise ValueError("cache missing or corrupt, rerun setup with TIKTOKEN_CACHE_DIR") from exc
        return codec.decode(codec.encode("验证 test")) == "验证 test"


def browser():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as api:
        chromium = api.chromium.launch()
        page = chromium.new_page(offline=True)
        page.goto((ROOT / "docs/practice.html").as_uri())
        page.locator("#exercise").wait_for(timeout=5000)
        chromium.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("extra", nargs="?", type=Path, help="Additional pinned requirements")
    parser.add_argument("--cloud", action="store_true", help="Also check host tools and live main refs")
    args = parser.parse_args()
    errors = []

    def check(label, test):
        try:
            result = test()
            if result is False:
                raise ValueError("capability missing")
            print("PASS", label)
        except Exception as exc:
            errors.append(label)
            print("FAIL", label, str(exc).partition("\n")[0] or type(exc).__name__)

    print(sys.executable, sys.version.split()[0])
    check("Python 3.11+", lambda: sys.version_info >= (3, 11))
    manifests = [ROOT / "requirements-dev.txt"]
    if args.extra:
        manifests.append(args.extra.resolve())
    for manifest in manifests:
        check(manifest.name, lambda: packages(manifest))
        if args.cloud:
            repo = manifest.parent
            check(f"{repo.name} matches origin main", lambda: current(repo))
            check(f"{repo.name} GitHub access", lambda: command("gh", "repo", "view", "--json", "name", cwd=repo))

    if os.environ.get("TIKTOKEN_CACHE_DIR"):
        check("offline o200k_base", tokenizer)
    else:
        print("SKIP offline o200k_base (TIKTOKEN_CACHE_DIR unset)")
    check("Git merge-tree", git_merge)
    check("SQLite FTS5", lambda: sqlite3.connect(":memory:").execute(
        "CREATE VIRTUAL TABLE probe USING fts5(text)"))
    check("offline practice page", browser)
    if args.cloud:
        for tool in ("gh", "rg", "curl", "jq", "pdftotext"):
            check(tool, lambda: command(tool, "-v" if tool == "pdftotext" else "--version"))
        check("Node 24", lambda: command("node", "--version").startswith("v24."))
        check("Chinese fonts", lambda: bool(command("fc-list", ":lang=zh")))
    return int(bool(errors))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as cache:
        os.environ["MPLCONFIGDIR"] = cache
        sys.exit(main())
