# 5b: independent replay of R. Iqbal's Lean proof of C_5b ≥ 7/13

| | |
|---|---|
| **Kind** | independent verification (replay) of someone else's result |
| **Statement replayed** | `Erdos757SevenThirteenths.seven_thirteenths_le_sSup : (7 / 13 : ℝ) ≤ sSup {c : ℝ \| IsAdmissible c}` (Erdős #757) |
| **Our result** | passes: statement equal to Formal Conjectures @ `f606af16`, clean build, standard axioms only, `leanchecker` OK on all modules, second kernel `nanoda_bin` 15,393 declarations, 0 type errors (1 pretty-printer note), author's `verify_typeIII.py` passes |
| **Date** | 13 Dec 2026 |
| **Status on Tao's page** | [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) row 7/13 [Iqb2026n]; our replay noted via [PR #755](https://github.com/teorth/optimizationproblems/pull/755), merged |
| **Their original** | [abdulrahimiqbal/verified-world-records @ 00d4e4a](https://github.com/abdulrahimiqbal/verified-world-records/tree/00d4e4acac99c86358b61959a5b7b0019b10a453/examples/erdos757_5b_seven_thirteenths) |
| **Our replay** | [erdos-757-sidon45 `replay/iqbal-7-13`](https://github.com/fortunto2/erdos-757-sidon45/tree/7339c782bf16837263c75c2bab241f63c5e56a5d/replay/iqbal-7-13) (v1.7.0, in submodule @ v1.9.0); replays note [10.5281/zenodo.25142023](https://doi.org/10.5281/zenodo.25142023) (all versions; v2 = 25156945), section 3 |

## Verify

```bash
git submodule update --init --depth 1 upstream/erdos-757-sidon45
results/5b-verify-iqbal-7-13/verify.sh
```

Needs git, curl, python3, shasum and elan (Lean v4.37.0-rc2, which ships `leanchecker`, `lean4export` and `nanoda_bin`).
The script copies the replay to `work/`, runs it against the pinned commit, and compares its verdict lines
(timings removed) with the log published at v1.7.0. Mathlib comes from its cache; `PACKAGES=<dir>` reuses an
existing Mathlib v4.37.0-rc2 `.lake/packages`. Rerun on 14 Dec 2026: all 12 verdicts equal.

## Inputs

| input | source | how we checked it |
|---|---|---|
| the statement | Formal Conjectures `ErdosProblems/757.lean` @ `f606af16` | `IsAdmissible` and `IsSidon` bodies compared after collapsing whitespace, against both `ErdosProblems/757.lean` and `FormalConjecturesForMathlib/Combinatorics/Basic.lean` |
| Lean kernel, Mathlib | Lean v4.37.0-rc2, Mathlib `0c200c9b` | second kernel (`nanoda_bin`, Rust) on the exported proof |

## Not covered

The informal paper is not refereed; the replay confirms that the Lean development builds and type-checks as stated.
The proof establishes the hypergraph inequality 13τ ≤ 3n + 3m + c on the no-3-regular subclass, which is enough
for 7/13; the inequality on all linear F7-free 3-graphs remains open.
