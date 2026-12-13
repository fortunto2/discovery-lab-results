# 45a: independent verification of A. LaVerdi's C₄₅ < 0.48935468

| | |
|---|---|
| **Kind** | independent verification of someone else's record (not our bound) |
| **Statement verified** | [LaV2026]: d̄({p + 2^k}) < 0.48935468, certificate `cert_r8.json` (21,235 added primes in clusters, coupled primes, fractional units and 999 mixed-order translation-orbit groups, on our 35-prime base histogram) |
| **Our result** | valid. S ≤ 0.48935465445623648 (2^17 cells per octave; 0.48935465441300315 at 2^20), below his own 0.48935467412 |
| **Date** | 13 Dec 2026 |
| **Status** | LaVerdi accepted it and added an "Independent Verification" section to his README; posted as [issue alexanderlvdi/verified-results#1](https://github.com/alexanderlvdi/verified-results/issues/1) and on [Tao PR #579](https://github.com/teorth/optimizationproblems/pull/579) |
| **Their original** | [alexanderlvdi/verified-results @ fbfaaf3b](https://github.com/alexanderlvdi/verified-results/tree/fbfaaf3b7cd3bfb419db6e7885b531a00d528b8b/23-romanoff-constant-c45), `cert_r8.json` sha256 `23a0494df7889f1dc5489b0f7811761959503c18a2ea07d10503ccc79d4bad26` |
| **Our check code** | [fortunto2/romanoff-c45 `checks/laverdi-r8`](https://github.com/fortunto2/romanoff-c45/tree/693e395/checks/laverdi-r8) (in submodule `upstream/romanoff-c45` @ v1.2.0) |
| **Write-up** | replays note, [10.5281/zenodo.25142023](https://doi.org/10.5281/zenodo.25142023) (all versions; v2 = 25156945), section 5 |

## Verify

```bash
git submodule update --init --depth 1 upstream/romanoff-c45
results/45a-verify-laverdi/verify.sh    # ~4 min: fetch cert_r8.json (sha256), own units and orders, Rust convolution, exact sum, brute force
```

Nothing reuses his `verify_win.py` or `audit_verify.py`; his scripts were read, not run. Our sieve and orders, our
exact law of every unit, a Rust product of the laws in fixed point (weights rounded down, values up, Jensen merges
of one logarithmic cell), and an exact rational sum over the base histogram. `brute.py` checks the averaging rules
against the definition on small configurations.

## Inputs

| input | source | how we checked it |
|---|---|---|
| `cert_r8.json` | LaVerdi @ fbfaaf3b | sha256 pinned; every prime, order, modulus and unit structure recomputed by `units.py` |
| 35-prime base histogram (sha256 `faeb3840…c046`) | ours, 60-prime certificate | checked against its certificate by the stored-histogram verifier; generated once (9.5 h on 128 threads), not regenerated here |
| Giraudin's Lemma 2 | [hexagon:2611.00570v1](https://hexagonmath.org/2611.00570v1) | brute force (`brute.py`) |

## Not covered

The base histogram is trusted through its hash and its own certificate, not regenerated; our bound, his bound and
InfinitySpeed's all rest on that single computation.
