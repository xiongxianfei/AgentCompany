#!/usr/bin/env bash
# Prepare one project environment, optionally with a second requirements file.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
env_dir=${AGENTCOMPANY_VENV:-"$HOME/.venvs/agentcompany"}
browser=(install --only-shell chromium)
if [[ ${1:-} == --with-deps ]]; then
    browser+=(--with-deps)
    shift
fi
requirements=(-r "$root/requirements-dev.txt")
if (( $# > 1 )) || [[ $# == 1 && ! -f $1 ]]; then
    echo "Usage: bash tools/setup.sh [--with-deps] [extra-requirements.txt]" >&2
    exit 2
fi
if (( $# )); then requirements+=(-r "$1"); fi

python="$env_dir/bin/python"
if command -v uv >/dev/null; then
    if [[ ! -x $python ]]; then uv venv --python "$(command -v python3)" "$env_dir"; fi
    uv pip install --python "$python" "${requirements[@]}"
else
    if [[ ! -x $python ]]; then python3 -m venv "$env_dir"; fi
    "$python" -m pip install "${requirements[@]}"
fi

# Preserve browser revisions that other projects may still use.
PLAYWRIGHT_SKIP_BROWSER_GC=1 "$python" -m playwright "${browser[@]}"
"$python" - <<'PY'
import sqlite3
import subprocess
from playwright.sync_api import sync_playwright

help_text = subprocess.run(["git", "merge-tree", "-h"], capture_output=True, text=True)
if "--write-tree" not in help_text.stdout + help_text.stderr:
    raise SystemExit("Git 2.38+ is required for review_queue.py")
sqlite3.connect(":memory:").execute("CREATE VIRTUAL TABLE probe USING fts5(text)")
with sync_playwright() as api:
    browser = api.chromium.launch()
    page = browser.new_page(offline=True)
    page.set_content("<h1>AgentCompany</h1>")
    if page.locator("h1").inner_text() != "AgentCompany":
        raise SystemExit("Chromium did not render the offline page")
    browser.close()
PY
echo "Ready. Run tests with $python"
