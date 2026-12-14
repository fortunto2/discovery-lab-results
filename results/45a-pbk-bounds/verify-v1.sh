#!/usr/bin/env bash
# shellcheck source-path=SCRIPTDIR
set -euo pipefail
# shellcheck disable=SC1091
source "$(dirname "$0")/../../lib/common.sh"
U=upstream/romanoff-c45-v1.4.0
need_upstream "$U" 4fc216bb5f85ec62a382ce26aa85c7b166eedfad
need python3 cargo g++ shasum

venv="$ROOT/work/pbk-venv"
if [[ ! -x "$venv/bin/python3" ]]; then
  python3 -m venv "$venv"
fi
export PATH="$venv/bin:$PATH"
packages=(sympy==1.14.0 numpy==2.5.4 mpmath==1.3.0)
if ! python3 -m pip install "${packages[@]}"; then
  echo "FAIL could not install ${packages[*]} in $venv" >&2
  exit 1
fi

# Upstream verify.sh runs unmodified; its Cargo builds leave untracked target/ dirs in the submodule.
cd "$ROOT/$U"

# Upstream checks pbk-expected.json but also exits zero for a partial UPPER_BASES run.
log=$(mktemp)
trap 'rm -f "$log"' EXIT
./certs/pbk/verify.sh "$@" | tee "$log"
expect "all five bases" "$(tail -n 1 "$log")" "ALL CHECKS PASSED"
finish
