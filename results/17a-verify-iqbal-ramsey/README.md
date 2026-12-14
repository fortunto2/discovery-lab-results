# 17a: independent replay of R. Iqbal's diagonal Ramsey bound C₁₇ ≤ 3.7589

| | |
|---|---|
| **Kind** | independent verification (replay) of someone else's result |
| **Statement replayed** | limsup R(k,k)^{1/k} ≤ exp F(1) ≤ 37589/10000 for the asymmetric book-descent functional (certificate `cert_17a_asym.json`) |
| **Our result** | passes, with a stated gap: 13/13 bundle checksums; our own recomputation of F_s(1) for all 10 stages agrees (< 1e-11), Track A exp F(1) = 3.758865085526685; author's C11 and Python exact verifiers PASS (10/10 and 14/14 tamper tests rejected); Lean 4.32.1 build 0 errors, 0 `sorry`; 19/19 theorems on standard axioms; `leanchecker` OK |
| **Gap** | Lean proves the reduction (descent hypotheses ⇒ bound); that the certificate's functions satisfy the hypotheses with exp F(1) ≤ 3.7589 is checked by the C and Python verifiers, not in Lean |
| **Date** | 13 Dec 2026 |
| **Status on Tao's page** | [17a](https://teorth.github.io/optimizationproblems/constants/17a.html), 3.7589* [Iqb2026q] ([PR #749](https://github.com/teorth/optimizationproblems/pull/749), merged); our replay [commented there](https://github.com/teorth/optimizationproblems/pull/749#issuecomment-7674076752) |
| **Their original** | [abdulrahimiqbal/verified-world-records @ a695c31](https://github.com/abdulrahimiqbal/verified-world-records/tree/a695c319b510efe2c93ae01a31a8d2c41b2223ea/examples/ramsey_17a_asymmetric), on [snorin239/RamseyLean @ 90e87da](https://github.com/snorin239/RamseyLean/tree/90e87da214701dd6eb3d56a2c7121839d8269d14) |
| **Our replay** | [erdos-757-sidon45 `replay/iqbal-17a`](https://github.com/fortunto2/erdos-757-sidon45/tree/7339c782bf16837263c75c2bab241f63c5e56a5d/replay/iqbal-17a) (v1.9.0); replays note [10.5281/zenodo.25142023](https://doi.org/10.5281/zenodo.25142023) (all versions; v2 = 25156945), section 4 |

## Verify

```bash
git submodule update --init --depth 1 upstream/erdos-757-sidon45
results/17a-verify-iqbal-ramsey/verify.sh    # ~2 h, most of it the author's pure-Python verifier
```

Needs git, curl, python3, shasum, a C11 compiler and elan (Lean v4.32.1). The script copies the replay to `work/`, runs it
against the pinned commit, and compares its 20 verdict lines (timings removed) with the log published at v1.9.0.
This wrapper uses the same runner as the two 5b replays (both rerun on 14 Dec 2026, equal); the 17a replay itself ran on 13 Dec 2026 as separate steps
assembled into the published log (its first line says so); this wrapper has not yet run it in one pass.

## Inputs

| input | source | how we checked it |
|---|---|---|
| the certificate and both verifiers | Iqbal @ a695c31 | checksums; endpoint recomputed by our `check_endpoint.py` (stdlib, Fraction coefficients, 60-digit exp) |
| the Ramsey reduction | RamseyLean @ 90e87da, Mathlib v4.32.1 | Lean build, axioms, `leanchecker` |

## Not covered

A second kernel (`nanoda_bin`): the v4.32.1 toolchain ships no `lean4export`. The instance check rests on the two
exact verifiers, as stated in the gap above.
