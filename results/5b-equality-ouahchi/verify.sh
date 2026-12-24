#!/usr/bin/env bash
# Equality cases of 15 tau <= 3n + 4m + 2c: recompute the closed list of 16 primitive graphs and test the program.
# Needs uv, nauty's genbg and Python >= 3.10. The census files come from the neighbour folder 5b-census-class-c, pinned by sha256.
source "$(dirname "$0")/../../lib/common.sh"
cd "$ROOT/results/5b-equality-ouahchi"
need uv
genbg=$(command -v genbg || command -v nauty-genbg || true)  # nauty; the Debian package calls it nauty-genbg
if [ -z "$genbg" ]; then need genbg; fi
export PYTHONDONTWRITEBYTECODE=1 UV_PYTHON=${UV_PYTHON:-3.11}
jobs=$(getconf _NPROCESSORS_ONLN 2>/dev/null || sysctl -n hw.ncpu || echo 1)
if [ "$jobs" -gt 8 ]; then jobs=8; fi
run() {
  local status=0
  uv run --no-project --with numpy==2.0.2 --with pynauty==2.8.8.1 python "$@" || status=$?
  expect "$1 exit code" "$status" 0
}
census="$ROOT/results/5b-census-class-c/data"
echo "== 1. census checksums"
sums=0
if command -v sha256sum >/dev/null; then (cd "$census" && sha256sum -c --quiet SHA256SUMS) || sums=$?
else (cd "$census" && shasum -a 256 -c SHA256SUMS >/dev/null) || sums=$?; fi
expect "census SHA256SUMS" "$sums" 0
echo "== 2. Ouahchi's five graphs";            run check_ouahchi.py
echo "== 3. tests of the program";             run check_kernel.py
echo "== 4. equality cases in the census";     run check_census.py "$census/census"
echo "== 5. all graphs with n <= 11";          run check_small.py --genbg "$genbg" --jobs "$jobs"
echo "== 6. closure of the list";              run closure.py --jobs "$jobs"
finish
