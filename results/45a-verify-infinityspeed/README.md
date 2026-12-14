# 45a: independent verification of InfinitySpeed's C₄₅ < 0.489355130049283

| | |
|---|---|
| **Kind** | independent verification of someone else's record (not our bound) |
| **Statement verified** | d̄({p + 2^k}) < 0.489355130049283: D. N. Giraudin's averaging lemma ([hexagon:2611.00570v1](https://hexagonmath.org/2611.00570v1), his own bound 0.489356157186869) applied by InfinitySpeed to our 35-prime base histogram with all odd primes below 10^6 |
| **Our result** | confirmed. Our own law of H (own sieve, orders, grid) with our exact evaluator gives S = 0.48935511642713151… (re-run by `verify.sh --full`). In the replays note we also fed their own atoms (from their generator) through our evaluator: S = 0.48935513004928224…; that run is not part of this script |
| **Date** | 13 Dec 2026 |
| **Status** | reported to us as [fortunto2/romanoff-c45#1](https://github.com/fortunto2/romanoff-c45/issues/1); credited in the romanoff-c45 README and CITATION |
| **Their original** | [InfinitySpeed/mathematical-results-2026-12-06 @ cdfbb47](https://github.com/InfinitySpeed/mathematical-results-2026-12-06/tree/cdfbb47227a2d7391900378d2e9a9f3fc0e83513/romanoff-density) |
| **Our check code** | `anc/infinityspeed/` in the replays note's `anc.zip`, [10.5281/zenodo.25142023](https://doi.org/10.5281/zenodo.25142023) (all versions; v2 = 25156945) (sha256 `be73f20b…a871`), section 5 |

## Verify

```bash
git submodule update --init --depth 1 upstream/romanoff-c45
results/45a-verify-infinityspeed/verify.sh          # seconds: known answer (base + 25 cluster primes = the certified 60-prime value), Lemma 2 brute force
results/45a-verify-infinityspeed/verify.sh --full   # + all 78,462 non-base odd primes below 10^6 (80,308 atoms)
```

`law.cpp` computes the law of H in fixed point 2^62 on a logarithmic grid, written without their code; `evalS.py`
sums exactly in rationals over the base histogram; `lemma2_brute.py` checks Lemma 2 against the Lemma 1 sum on
5 configurations × 4 values of λ.

## Inputs

| input | source | how we checked it |
|---|---|---|
| 35-prime base histogram (sha256 `faeb3840…c046`) | ours, 60-prime certificate | checked against its certificate; not regenerated |
| Giraudin's Lemma 2 | [hexagon:2611.00570v1](https://hexagonmath.org/2611.00570v1) | brute force on small configurations |
| our checker (`law.cpp`, `evalS.py`, `lemma2_brute.py`) and the cluster list `cl25.txt` | Zenodo `anc.zip`, sha256 `be73f20b…a871` | pinned; the control run reproduces the certified 60-prime value |
| their atoms (output of their `romanoff.cpp 1000000 17`) | InfinitySpeed @ cdfbb47 | compared in the replays note only (S = 0.48935513004928224…), not by this script |

## Not covered

Running their own generator (`romanoff.cpp`) is described in the note but not part of this script; the script
reproduces the bound with our code only.
