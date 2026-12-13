#!/usr/bin/env bash
# Independent replay of R. Iqbal's 17a bundle, C_17 <= 3.7589 (commit a695c31).
# Re-runs replay/iqbal-17a of erdos-757-sidon45 @ v1.9.0 from a copy under work/ and compares its verdicts with the published log.
# Needs: git, curl, python3, cc, elan (Lean v4.32.1). Time: ~2 h, mostly the author's pure-Python verifier. Env PACKAGES=<dir> reuses an existing Mathlib .lake/packages (see the replay script header).
source "$(dirname "$0")/../../lib/common.sh"
run_sidon45_replay iqbal-17a
finish
