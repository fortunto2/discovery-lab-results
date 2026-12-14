#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd -P)
source "$here/../../lib/common.sh"
v1=upstream/romanoff-c45-v1.4.0
v2=upstream/romanoff-c45-v1.5.0
trap 'echo "FAIL 45a-pbk-bounds" >&2' ERR
need_upstream "$v1" 4fc216bb5f85ec62a382ce26aa85c7b166eedfad
need_upstream "$v2" 1a5d3fac15db61449dbb45ea225d15bb2a6e6b3b
need rustc /usr/bin/time
unset UPPER_BASES
bash "$here/verify-v1.sh" "$@"
export PATH="$ROOT/work/pbk-venv/bin:$PATH"
bash "$ROOT/$v2/certs/pbk-v2/rs/replay.sh" "$ROOT/$v1"
echo "PASS 45a-pbk-bounds v1.4.0 and v1.5.0"
