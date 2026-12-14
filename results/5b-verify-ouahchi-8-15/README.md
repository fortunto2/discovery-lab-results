# 5b: independent replay of A. Ouahchi's Lean proof of C_5b ≥ 8/15

| | |
|---|---|
| **Kind** | independent verification (replay) of someone else's result |
| **Statement replayed** | `Erdos757EightFifteenths.eight_fifteenths_le_sSup : (8 / 15 : ℝ) ≤ sSup {c : ℝ \| IsAdmissible c}`, and behind it `E757.main_ineq` (15τ ≤ 3n + 4m + 2c for linear 3-uniform F7-free hypergraphs) |
| **Our result** | passes: statement equal to Formal Conjectures @ `f606af16`, no `sorry`/`axiom`/`native_decide` in the solution, standard axioms only, `leanchecker` OK, second kernel `nanoda_bin` 16,853 declarations, 0 type errors (1 pretty-printer note) |
| **Date** | 13 Dec 2026 |
| **Status on Tao's page** | [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) row 8/15 [Ou2026] (Palomar PALOMAR-2026-12-05-000021); our replay noted via [PR #755](https://github.com/teorth/optimizationproblems/pull/755), merged |
| **Their original** | [aminouahchiao-lab/erdos757-eight-fifteenths @ c7e4f67](https://github.com/aminouahchiao-lab/erdos757-eight-fifteenths/tree/c7e4f6785ac09c1636f9aaa63546f5990e16d8a7) |
| **Our replay** | [erdos-757-sidon45 `replay/ouahchi-8-15`](https://github.com/fortunto2/erdos-757-sidon45/tree/7339c782bf16837263c75c2bab241f63c5e56a5d/replay/ouahchi-8-15) (v1.8.0, in submodule @ v1.9.0); replays note [10.5281/zenodo.25142023](https://doi.org/10.5281/zenodo.25142023) (all versions; v2 = 25156945), section 3 |

## Verify

```bash
git submodule update --init --depth 1 upstream/erdos-757-sidon45
results/5b-verify-ouahchi-8-15/verify.sh
```

Needs git, curl, python3, shasum and elan (Lean v4.37.0-rc2). The script copies the replay to `work/`, runs it against the
pinned commit, and compares its verdict lines (timings removed) with the log published at v1.8.0.
`PACKAGES=<dir>` reuses an existing Mathlib v4.37.0-rc2 `.lake/packages`. Rerun on 14 Dec 2026: all verdicts equal.

## Inputs

| input | source | how we checked it |
|---|---|---|
| the statement | Formal Conjectures `ErdosProblems/757.lean` @ `f606af16` | `IsAdmissible` and `IsSidon` bodies compared after collapsing whitespace, against both `ErdosProblems/757.lean` and `FormalConjecturesForMathlib/Combinatorics/Basic.lean` |
| Lean kernel, Mathlib | Lean v4.37.0-rc2, Mathlib `0c200c9b` | second kernel (`nanoda_bin`, Rust) on the 97 MB export |

## Not covered

The informal paper is not refereed; the replay confirms that the Lean development builds and type-checks as stated.
