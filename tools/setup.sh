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
requirements=(-r "$root/requirements-dev.txt")
if (( $# > 1 )) || [[ $# == 1 && ! -f $1 ]]; then
    echo "Usage: bash tools/setup.sh [--with-deps] [extra-requirements.txt]" >&2
    exit 2
fi
if (( $# )); then requirements+=(-r "$1"); fi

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
    uv pip install --python "$python" --only-binary :all: "${requirements[@]}"
    uv pip check --python "$python"
else
    "$python" -m pip install --only-binary :all: "${requirements[@]}"
    "$python" -m pip check
fi

if [[ -n ${TIKTOKEN_CACHE_DIR:-} ]]; then
    "$python" -B -c 'import tiktoken; tiktoken.get_encoding("o200k_base")'
fi

# Preserve browser revisions that other projects may still use.
PLAYWRIGHT_SKIP_BROWSER_GC=1 "$python" -m playwright "${browser[@]}"
"$python" -B "$root/tools/check_environment.py" "$@"
echo "Ready. Run tests with $python"
