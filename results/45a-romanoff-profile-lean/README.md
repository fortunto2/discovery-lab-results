# 45a: Romanoff's constant, upper density of odd p + 2ᵏ in Lean

| | |
|---|---|
| **Kind** | Lean formalization, ours (Lean 4 + Mathlib v4.36.0) |
| **Statement** | Let A(N) count odd positive integers n ≤ N of the form p + 2ᵏ, with p prime and k ≥ 0. For every ε > 0, eventually A(N) ≤ (0.4925 + ε)·N. |
| **Scope** | The main result is the kernel-checked reduction chain for single-prime units. The example gives **0.4925**, weaker than the Habsieger–Roblot upper bound of **0.490941**. |
| **Date** | 14 Dec 2026 |
| **Status** | [Palomar preflight PASS](https://github.com/fortunto2/romanoff-profile-lean/actions/runs/49212776874), registered in Palomar 18 Dec 2026 at `6e2dc14` (PALOMAR-2026-12-18-000102). |
| **Original** | [fortunto2/romanoff-profile-lean @ 6e2dc14](https://github.com/fortunto2/romanoff-profile-lean/tree/6e2dc14d5293a89937a07edcdb4d43b9bf9073e2), submodule `upstream/romanoff-profile-lean` (Apache-2.0) |

## What Lean proves

Lean proves the Erdős–Habsieger–Roblot covering-obstruction bound for any finite set of odd primes.
For each residue a modulo the product of the primes, the proof counts exponents r in one common
period for which a − 2ʳ is coprime to that product. It first finds the exponents that survive
this test for a chosen base of primes.

A **unit** here is one additional prime q that excludes the exponents r satisfying 2ʳ ≡ a (mod q).
If a is a power of 2 modulo q, the unit is active and excludes one class modulo D, the
multiplicative order of 2 modulo q. Otherwise it excludes nothing. In the **shift model**,
each active unit independently excludes a uniformly chosen class of exponents modulo its order D.

The Chinese remainder theorem expresses the obstruction average exactly as a mixture of these models.
For the profile inequalities, the common period must be divisible by four. For concave functions, averaging by the counts of base survivors modulo 4 gives a bound between
the exact average and the plain Jensen bound. The kernel checks the numerical example using
Erdős' six primes and period 24. See the [five proof steps in the upstream README](https://github.com/fortunto2/romanoff-profile-lean/blob/6e2dc14d5293a89937a07edcdb4d43b9bf9073e2/README.md#L22-L95).

## Verify

```bash
git submodule update --init --depth 1 upstream/romanoff-profile-lean
results/45a-romanoff-profile-lean/verify.sh
```

Needs Git, tar, Python 3, Lean v4.36.0 with Lake and access to the Mathlib cache.
The script deletes and recreates `work/romanoff-profile-lean` from the pinned commit.
It scans Lean sources (except `Challenge.lean`) and Lake configuration for `sorry`, `admit` and
`guard_msgs` in any case, including in comments and strings.
After building `RomanoffProfile` and `Solution`, it checks for `sorry` warnings and verifies that
every project declaration outside `Challenge` (472 at this commit; a different count fails) uses only `propext`,
`Quot.sound` and `Classical.choice` as axioms.
It requires four axiom reports from `Certificate.lean`
and runs `#print axioms` on all nine theorems listed in `comparator.json` after importing `Solution`.

Full verification requires Linux with `bwrap` and user namespaces. If the local checks pass
on another OS or without `bwrap`, the script prints
`PARTIAL: comparator skipped (needs Linux with bwrap)` and exits with status **3**.
Only a successful Comparator run completes verification. A fresh-clone run on one commodity Windows machine
(Linux under WSL, 25 GB RAM) took 9.5 minutes with a peak of 7.6 GB and ended with all checks passed, the `con-ron` and
`nanoda` kernels both accepting the solution. The [preflight verification job](https://github.com/fortunto2/romanoff-profile-lean/actions/runs/49212776874/job/151396261557) took about 11 minutes.

## Inputs and checkers

| input | source | how we checked it |
|---|---|---|
| Prime number theorem in arithmetic progressions | Mathlib v4.36.0, `Nat.isEquivalent_card_prime_modEq` | trusted as Mathlib |
| Lean kernel | Lean v4.36.0 | checks proofs with only `propext`, `Quot.sound` and `Classical.choice` permitted |
| Comparator | `comparator.json`, [`scripts/verify-comparator.sh`](https://github.com/fortunto2/romanoff-profile-lean/blob/6e2dc14d5293a89937a07edcdb4d43b9bf9073e2/scripts/verify-comparator.sh) | runs `lake comparator` with `leanexport`, `leanchecker`, NanoDa (`nanoda_bin`) and `con-ron` to compare nine theorems in `Solution` against `Challenge` |
| External certificate | none | Lean checks the six-prime instance directly |

In separate full-export replays recorded in [`formalization.yaml`](https://github.com/fortunto2/romanoff-profile-lean/blob/6e2dc14d5293a89937a07edcdb4d43b9bf9073e2/formalization.yaml#L151),
`con-ron` and `con-leche` both accepted the full `Solution` export. Peak memory was about
20.6 GB for `con-ron` and 10.1 GB for `con-leche`.

## Not covered

The [0.48926165 certificate](../45a-romanoff-upper/) referenced in [Tao's 45a row](https://teorth.github.io/optimizationproblems/constants/45a.html)
groups primes into units, aggregates cells and evaluates the bound with outward-rounded floating point.
These steps and the resulting 0.48926165 bound lie outside the Lean proof.

## Credit

The averaging lemma refines steps by D. N. Niedbala Giraudin
([Hexagon 2611.00570v1](https://hexagonmath.org/2611.00570v1)) and A. LaVerdi.
Claude Opus 5.5, Claude Sonnet 5.5 and OpenAI GPT-6.3 produced the statements and proofs under the
direction of Rustam Salavatov, who takes responsibility for them. No outside mathematician has reviewed them.
