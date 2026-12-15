# 45a: Density bounds for p + bᵏ with b = 3, 5, 6, 7, 10

| | |
|---|---|
| **Primary citation** | [Upper and lower bounds for the density of the integers p + bᵏ for b = 3, 5, 6, 7, 10](https://doi.org/10.5281/zenodo.25206022) (version 2, doi:10.5281/zenodo.25206022) |
| **Kind** | our result |
| **Statement** | For b = 3, 5, 6, 7, 10, we count all integers p + bᵏ (p prime, k ≥ 0) among all positive integers. The upper densities are below 0.33318800, 0.37249070, 0.26222067, 0.28460728 and 0.25680440, respectively. |
| **Value** | Version 2 improves all five [upper bounds](#what-it-is) and keeps the lower bounds from version 1. |
| **Status** | not listed on [Tao's page](https://teorth.github.io/optimizationproblems/constants/45a.html) |
| **Version 2** | romanoff-c45 v1.5.0, [`certs/pbk-v2` at `1a5d3fa`](https://github.com/fortunto2/romanoff-c45/tree/1a5d3fac15db61449dbb45ea225d15bb2a6e6b3b/certs/pbk-v2) |
| **Version 1** | romanoff-c45 v1.4.0, [`certs/pbk` at `4fc216b`](https://github.com/fortunto2/romanoff-c45/tree/4fc216bb5f85ec62a382ce26aa85c7b166eedfad/certs/pbk) |
| **Software and certificates** | [10.5281/zenodo.24796676](https://doi.org/10.5281/zenodo.24796676) (all versions of romanoff-c45) |

## What it is

| b | Lower density ≥ | Planitzer (2015), printed | Upper density < (version 2) | Upper density < (v1.4.0) | LaVerdi (2026) |
|---:|---:|---:|---:|---:|---:|
| 3 | 0.07475736 | 0.073588 | 0.33318800 | 0.33321556 | 0.3332490 |
| 5 | 0.08183368 | 0.081702 | 0.37249070 | 0.37274159 | 0.3735175 |
| 6 | 0.05775533 | 0.057118 | 0.26222067 | 0.26225350 | 0.2624690 |
| 7 | 0.06132869 | 0.060297 | 0.28460728 | 0.28465771 | 0.2847725 |
| 10 | 0.05615393 | 0.056825 | 0.25680440 | 0.25691972 | 0.2570565 |

All five upper bounds are below [A. LaVerdi's bounds at `fbfaaf3b`](https://github.com/alexanderlvdi/verified-results/tree/fbfaaf3b7cd3bfb419db6e7885b531a00d528b8b/29-generalized-romanoff-multi-base).
For b = 3, 5, 6, 7 the lower bounds exceed the values printed in Table 5.1 of
[S. Planitzer's 2015 master's thesis](https://doi.org/10.3217/kydpy-6rg98).

## Verify

Requires Python ≥ 3.12 with `venv`, Rust ≥ 1.88 with Cargo, g++ with C++17 support, Bash, Git, `shasum` and `/usr/bin/time`.
`verify.sh` runs both editions. It runs `verify-v1.sh` first, then reuses `work/pbk-venv` for the version 2 profile replay.
The wrapper creates or reuses `work/pbk-venv` and installs `sympy==1.14.0`, `numpy==2.5.4` and
`mpmath==1.3.0` there. The runs leave ignored build output in the v1 submodule’s `target/` directories and in `certs/pbk-v2/cache/` in the v2 submodule.
Leave `PYTHONOPTIMIZE` and `UPPER_BASES` unset. The wrapper requires a successful check of all five bases.

```bash
git submodule update --init --depth 1 upstream/romanoff-c45-v1.4.0 upstream/romanoff-c45-v1.5.0
results/45a-pbk-bounds/verify.sh          # use stored R0(b) files and histograms
results/45a-pbk-bounds/verify.sh --r0     # rebuild all six R0(b) files
results/45a-pbk-bounds/verify.sh --full   # also rebuild all five histograms
```

In every mode, version 1 rebuilds all seven lower-bound runs, checks all six R₀ tails,
replays Planitzer's sums and recomputes the five v1.4.0 upper bounds. Version 2 checks
the controls and witnesses, then replays all ten profile estimates and checks both
upper-bound columns in the paper after rounding up to eight decimal places.

The romanoff-c45 project uses a pool of commodity machines coordinated by [superdupercomputer](https://github.com/fortunto2/superdupercomputer).

Measured: fresh clone on one commodity machine, default mode, 35.1 min, peak 1.16 GB, PASS.

## Inputs

By default, the verifier checks the SHA-256 hashes and moments of the five pinned v1.4.0
histograms and trusts their bin counts. These checks alone do not prove the counts.
The version 2 replay also checks the hashes of the prime lists and unit tables.

LaVerdi's project 29 values serve only as comparisons. We did not verify his numerical
certificates. We use the binary profile from the [base-2 C₄₅ paper](https://doi.org/10.5281/zenodo.25206004)
only as a control. We trust the certificate's cells and their rounding. Neither those
cells nor the scalar controls enter the ten version 2 estimates.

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

Version 1 uses the unit definitions in `checks/laverdi-r8/units.py` without independent
verification. In every mode, `upb.py units` generates the tables for each base.

## Not covered

The version 2 replay does not regenerate the histograms. Only the version 1 `--full` run
rebuilds them with `dp_seed2.cpp` and compares them byte for byte with the stored copies.

The profile theorems, the extensions of Erdős' and Tomar's arguments to general b and
the inequalities behind the R₀(b) decomposition have no formal proof or outside review.

For b = 10 our lower bound of 0.05615393 is below Planitzer's printed 0.056825. We claim no improvement
there. The replay compares numerical values only.

## Credit

Under the author's direction, Claude Code (Anthropic) helped design,
code and run the computations and checks. GPT-6.3 Astra (OpenAI) via
Codex helped develop the profile argument, write the evaluator, fix
the verifier and generator and draft this revision. Separate Claude
and GPT agents reviewed the derivation and code. The author takes
responsibility for the content. No human expert has checked the work line by line.

The methods and certificates build on work by A. LaVerdi, D. N. Giraudin, T. S. Tomar, L. Eriksson,
S. Planitzer, C. Elsholtz, J.-C. Schlage-Puchta and J. Pintz.
