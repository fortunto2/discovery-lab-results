# 45a: Density bounds for p + bᵏ with b = 3, 5, 6, 7, 10

| | |
|---|---|
| **Kind** | our result |
| **Statement** | For each b = 3, 5, 6, 7, 10, we bound the lower and upper densities of the integers p + bᵏ, where p is prime and k ≥ 0. |
| **Value** | [Bounds by base](#what-it-is). All five upper bounds improve on LaVerdi's. Four lower bounds exceed Planitzer's printed values. |
| **Status** | not listed on [Tao's page](https://teorth.github.io/optimizationproblems/constants/45a.html) |
| **Original** | [fortunto2/romanoff-c45 @ v1.4.0](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.4.0), [`certs/pbk` at `4fc216b`](https://github.com/fortunto2/romanoff-c45/tree/4fc216bb5f85ec62a382ce26aa85c7b166eedfad/certs/pbk), submodule `upstream/romanoff-c45-v1.4.0` |
| **DOI** | [10.5281/zenodo.24796676](https://doi.org/10.5281/zenodo.24796676) (Zenodo, all versions of romanoff-c45) |

At v1.4.0, [`CITATION.cff`](https://github.com/fortunto2/romanoff-c45/blob/4fc216bb5f85ec62a382ce26aa85c7b166eedfad/CITATION.cff) still describes the C₄₅ release (v1.3.0).

## What it is

| b | Lower density ≥ | Planitzer (2015), printed | Upper density < | LaVerdi (2026) |
|---:|---:|---:|---:|---:|
| 3 | 0.07475736 | 0.073588 | 0.33321556 | 0.3332490 |
| 5 | 0.08183368 | 0.081702 | 0.37274159 | 0.3735175 |
| 6 | 0.05775533 | 0.057118 | 0.26225350 | 0.2624690 |
| 7 | 0.06132869 | 0.060297 | 0.28465771 | 0.2847725 |
| 10 | 0.05615393 | 0.056825 | 0.25691972 | 0.2570565 |

All five upper bounds are below [A. LaVerdi's bounds at `fbfaaf3b`](https://github.com/alexanderlvdi/verified-results/tree/fbfaaf3b7cd3bfb419db6e7885b531a00d528b8b/29-generalized-romanoff-multi-base).
For b = 3, 5, 6, 7 the lower bounds exceed the values printed in Table 5.1 of
[S. Planitzer's 2015 master's thesis](https://doi.org/10.3217/kydpy-6rg98).

The upper bound uses Erdős' obstruction argument. For each residue class, we count how many
exponents k in one period survive the divisibility tests for a fixed set of primes. A histogram
records how many classes give each count. The calculation
then averages over additional primes and evaluates the final sum with exact fractions.
The lower bound uses Tomar's form of the second-moment method. It counts representations in each
residue class, using log b and the multiplicative orders of b in place of those for base 2.

## Verify

Requires Python ≥ 3.12 (numpy 2.5.4 needs it) with `venv`, Rust ≥ 1.86 with Cargo, g++ with C++17 support and `shasum`.
The wrapper creates or reuses `work/pbk-venv` and installs `sympy==1.14.0`, `numpy==2.5.4` and
`mpmath==1.3.0` there. Upstream `certs/pbk/verify.sh` runs unmodified; its Cargo builds leave untracked `target/` directories in the submodule.
Leave `PYTHONOPTIMIZE` and `UPPER_BASES` unset. The wrapper requires a successful check of all five bases.

```bash
git submodule update --init --depth 1 upstream/romanoff-c45-v1.4.0
results/45a-pbk-bounds/verify.sh          # use all six stored R0(b) files and all five stored histograms
results/45a-pbk-bounds/verify.sh --r0     # rebuild all six R0(b) files and compare every field, reuse stored histograms
results/45a-pbk-bounds/verify.sh --full   # repeat the R0 rebuilds and also rebuild all five histograms
```

Measured: a fresh-clone default run on one commodity Windows machine (Linux under WSL, 16 threads) took 33 minutes with a peak of 0.43 GB and ended with ALL CHECKS PASSED for all five bases; tracked files in the submodule were unchanged.

In every mode, `certs/pbk/verify.sh` checks the published bounds against `pbk-expected.json` via
`pbk-check.py`. It rebuilds all seven lower runs, including two comparison runs, and checks all six
R₀ tails, including base 2. It also replays Planitzer's sums, checks the histogram hashes and moments,
and recomputes the five upper bounds from the histograms. Each evaluation must match the stored sum.
`--full` compares the rebuilt histograms byte for byte with the stored copies.

The romanoff-c45 project uses a pool of commodity machines coordinated by [superdupercomputer](https://github.com/fortunto2/superdupercomputer).

## Inputs

| Input | Source | How we checked it |
|---|---|---|
| Twin-prime constant C₀ ≤ 0.66016181584686958 | [OEIS A005597](https://oeis.org/A005597) | External input. `lower/bound.py` uses the stated upper bound as an exact fraction. The verifier does not prove it. |
| Second-moment bound by residue class | T. S. Tomar, [Proposition 4.2](https://hexagonmath.org/pdf/2611.00472v2) | Tomar's paper treats base 2. `romlow check` compares the enumeration with brute force on small moduli for all six bases. |
| Singular-series factor F_b | Re-derived for base b from the odd primes dividing b | Each such prime divides every difference of two positive powers of b. `lower/lowb.py` multiplies the factors (p − 1)/(p − 2) exactly and the verifier checks F_b in each rebuilt run. |
| Upper bound cap c_b | Re-derived from the primes dividing b(b − 1) | `upper/upb.py` multiplies (1 − 1/q) over these primes. `upper/test_upb.py` checks the resulting bound against direct enumeration on small examples for all six bases. |
| R₀(b) decomposition | L. Eriksson, adapted to base b | `lower/check_delta_rational.py` checks the prime product, grid, three tail terms and total with rational bounds. `lower/check_delta.py` checks the tail terms and their sum with interval arithmetic. |

The default mode trusts the stored `alpha_up`, `stop_up`, `beta_up` and `gamma_up` in each R₀(b) file.
It uses them with `delta_up` to check the total. Only `--r0` and `--full` recompute these four fields
with `romlow r0up` for b = 2, 3, 5, 6, 7, 10.

We copy LaVerdi's comparison values and the unit-table definitions in upstream's
`checks/laverdi-r8/units.py` without independently recomputing either. In every mode,
`upb.py units` uses those definitions to generate the tables for each base.

## Not covered

We re-derived the extensions of Erdős' and Tomar's arguments to general b and the inequalities
behind the R₀(b) decomposition. These derivations have no formal proof or outside review.

The separate Rust histogram program `upper.rs` reproduced all five histograms byte for byte, according
to the [upstream README](https://github.com/fortunto2/romanoff-c45/blob/4fc216bb5f85ec62a382ce26aa85c7b166eedfad/certs/pbk/README.md#upper-bounds-upper).
That file lists the SHA-256 hashes of the decompressed histograms. The release omits the Rust port,
so `--full` rebuilds the histograms with `dp_seed2.cpp`.

For b = 10 our lower bound of 0.05615393 is below Planitzer's printed 0.056825. We claim no improvement
there. The replay compares numerical values only.

## Credit

Rustam Salavatov directed the search and preparation of the generator, verifier and text with
Claude (Anthropic) agents. No human expert has checked the work line by line.
The methods and certificates build on work by A. LaVerdi, D. N. Giraudin, T. S. Tomar, L. Eriksson,
S. Planitzer, C. Elsholtz, J.-C. Schlage-Puchta and J. Pintz.
