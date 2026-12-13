#!/usr/bin/env bash
# Independent replay of A. Ouahchi's Lean proof of C_5b >= 8/15 (commit c7e4f67).
# Re-runs replay/ouahchi-8-15 of erdos-757-sidon45 @ v1.9.0 from a copy under work/ and compares its verdicts with the published log.
# Needs: git, curl, python3, elan (Lean v4.37.0-rc2). Time: Mathlib cache download + ~1 min build. Env PACKAGES=<dir> reuses an existing Mathlib .lake/packages (see the replay script header).
source "$(dirname "$0")/../../lib/common.sh"
run_sidon45_replay ouahchi-8-15
finish
