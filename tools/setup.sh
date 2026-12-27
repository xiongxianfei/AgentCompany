#!/usr/bin/env bash
# Prepare a dedicated environment. Never install into the host interpreter.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
env_dir=${AGENTCOMPANY_VENV:-"$HOME/.venvs/agentcompany"}
browser=(install --only-shell chromium)
if [[ ${1:-} == --with-deps ]]; then
    browser+=(--with-deps)
    shift
fi
if (( $# )); then
    echo "Usage: bash tools/setup.sh [--with-deps]" >&2
    exit 2
fi

python="$env_dir/bin/python"
if [[ ! -e "$env_dir" ]]; then
    if command -v uv >/dev/null; then
        uv venv --python "$(command -v python3)" "$env_dir"
    else
        python3 -m venv "$env_dir"
    fi
fi
if [[ ! -f "$env_dir/pyvenv.cfg" || ! -x "$python" ]]; then
    echo "Expected a dedicated virtual environment at $env_dir" >&2
    exit 1
fi
if command -v uv >/dev/null; then
    uv pip install --python "$python" --only-binary :all: -r "$root/requirements-dev.txt"
    uv pip check --python "$python"
else
    "$python" -m pip install --only-binary :all: -r "$root/requirements-dev.txt"
    "$python" -m pip check
fi

# Preserve browser revisions that other projects may still use.
PLAYWRIGHT_SKIP_BROWSER_GC=1 "$python" -m playwright "${browser[@]}"
"$python" -B "$root/tools/check_environment.py"
echo "Ready. Run tests with $python"
