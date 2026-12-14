#!/usr/bin/env bash
# Check SHA-256 sums, class C, transversal numbers, nauty certificates and completeness.
# Needs uv and Python >= 3.10. Building pynauty on Linux needs a C compiler and make.
# Completeness also needs nauty's genbg on PATH.
# Quick (under 1 min) checks m <= 9 and completeness for n = 5..11.
# On 3 cores the record check took 16 min. Completeness for n = 11..13 took 14 min.
source "$(dirname "$0")/../../lib/common.sh"
cd "$ROOT/results/5b-census-class-c"
need uv

case "$*" in
  "")     nmax=11; set -- --max-m 9 ;;
  --full) nmax=13; set -- ;;
  *) echo "Usage: $0 [--full]" >&2; exit 2 ;;
esac

# complete_census imports check_census. Keep Python from writing under data/.
export PYTHONDONTWRITEBYTECODE=1
# Default to a Python version with wheels for NumPy 2.0.2.
export UV_PYTHON=${UV_PYTHON:-3.11}

echo "== 1. SHA-256 checksums"
uv run --no-project python - <<'PY'
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

root = Path("data")
expected = {f"census/m{m:02d}.jsonl.gz" for m in range(2, 12)}
expected.update({
    "tight/tight_in_c.jsonl", "empty_cells.json", "counts.json",
    "README.md", "check_census.py", "complete_census.py",
})
digests = {}
try:
    with (root / "SHA256SUMS").open("rb") as manifest:
        for number, line in enumerate(manifest, 1):
            match = re.fullmatch(rb"([0-9a-fA-F]{64})  ([a-zA-Z0-9_./]+)\n?", line)
            if not match:
                sys.exit(f"FAIL malformed SHA256SUMS line {number}")
            name = match[2].decode("ascii")
            if name not in expected:
                sys.exit(f"FAIL unexpected SHA256SUMS entry {name}")
            if name in digests:
                sys.exit(f"FAIL duplicate SHA256SUMS entry {name}")
            digests[name] = match[1].decode("ascii").lower()
    missing = expected - digests.keys()
    if missing:
        sys.exit(f"FAIL missing SHA256SUMS entries {sorted(missing)}")
    for name, digest in digests.items():
        actual = hashlib.sha256((root / name).read_bytes()).hexdigest()
        if actual != digest:
            sys.exit(f"FAIL sha256 {name}: got {actual}, want {digest}")
        print(f"PASS sha256 {name}: {actual}")
except OSError as error:
    sys.exit(f"FAIL checksum input: {error}")

expected.add("SHA256SUMS")
try:
    paths = subprocess.check_output(
        ["find", ".", "-type", "d", "-name", "__pycache__", "-prune", "-o",
         "!", "-type", "d", "-print0"],
        cwd=root,
    )
except (OSError, subprocess.CalledProcessError) as error:
    sys.exit(f"FAIL listing data files: {error}")
files = {os.fsdecode(p).removeprefix("./") for p in paths.split(b"\0") if p}
if files != expected:
    sys.exit(f"FAIL data files: missing {sorted(expected - files)}, extra {sorted(files - expected)}")
print(f"PASS data file set: {len(files)} files")
PY

jobs=$(getconf _NPROCESSORS_ONLN 2>/dev/null || sysctl -n hw.ncpu || echo 1)
if [ "$jobs" -gt 8 ]; then jobs=8; fi

run_check() {
  local script=$1 status=0
  shift
  uv run --no-project --with numpy==2.0.2 --with pynauty==2.8.8.1 python "data/$script" data "$@" || status=$?
  expect "$script exit code" "$status" 0
}

echo "== 2. class C, transversal numbers and nauty certificates"
run_check check_census.py --jobs "$jobs" "$@"

echo "== 3. completeness for n = 5..$nmax"
if command -v genbg >/dev/null; then
  run_check complete_census.py 5 "$nmax" --genbg "$(command -v genbg)"
elif [ "$FAILS" -eq 0 ]; then
  echo "== PARTIAL: checks passed, completeness SKIPPED (genbg not found)"
  exit 0
else
  echo "SKIP completeness: genbg (nauty) not found"
fi
finish
