#!/usr/bin/env bash
# 49a: Rust re-implementation and recheck of the [FultzC492026] verifier (Tao's optimizationproblems, constant 49a).
# ~1 min plus the first build. Needs: cargo (Rust). Exit 0 only if every test passes and the check prints "verdict PASS".
source "$(dirname "$0")/../../lib/common.sh"
need cargo
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$ROOT/work/49a-verify-fultz"; mkdir -p "$W"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$W/target}"
echo "== 1. tests: brute-force cross-checks, negative controls, H, Du's block, Fultz's block, CLI exit codes"
(cd "$HERE" && cargo test --release --locked -q) > "$W/test.txt" 2>&1 || { tail -30 "$W/test.txt"; FAILS=$((FAILS + 1)); }
grep -E '^test result:' "$W/test.txt" | sed 's/^/   /'
echo "== 2. the block of [FultzC492026] and the exact rate inequality"
(cd "$HERE" && cargo run --release --locked -q -- check --q 1.570435863839853) > "$W/check.txt" 2>&1; rc=$?
tail -12 "$W/check.txt"
expect "check exit code" "$rc" 0
expect "verdict" "$(grep -o 'verdict [A-Z]*' "$W/check.txt" | tail -1)" "verdict PASS"
finish
