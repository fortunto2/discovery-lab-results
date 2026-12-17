#!/usr/bin/env bash
# C45 < 0.4892527 (ours, on Tiruviluamala's and Wright's events). ~1 min with the cargo build.
# Runs romanoff-c45 v1.6.0 certs/c45-phase/verify.sh: clones superdupercomputer v0.1.3 (commit pinned), runs the phase
# tests on the public v1.2.0 inputs, and checks the exact fraction. Needs: cargo (Rust), git.
source "$(dirname "$0")/../../lib/common.sh"
U=upstream/romanoff-c45-v1.6.0
need_upstream $U 4821f77b83bf7a827d85cf9dd161670d3b721d10
need cargo git
W="$ROOT/work/45a-romanoff-phase"; mkdir -p "$W"
echo "== certs/c45-phase/verify.sh"
"$ROOT/$U/certs/c45-phase/verify.sh" > "$W/out.txt" 2>&1 || { tail -20 "$W/out.txt"; exit 1; }
expect "exact bound" "$(grep -c '^C45 upper bound = 57811966916019030028260781686030578237747017040031120541891/118163829334541077700024139005157455304052247541114191478784 (<= 0.489252652369143526)$' "$W/out.txt")" 1
expect "verdict" "$(tail -1 "$W/out.txt")" "verify: PASS"
finish
