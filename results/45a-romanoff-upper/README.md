# 45a: Romanoff's constant, upper bound C₄₅ < 0.48926165

| | |
|---|---|
| **Kind** | record (ours); Tao lists it as 0.48926165* (the asterisk is his mark, see his page) |
| **Statement** | The upper density of A = {n odd : n = p + 2^k, p prime, k ≥ 0} satisfies d̄(A) ≤ S = 141020067608644857 / 2^58 = 0.4892616437291… < 0.48926165 |
| **Margin** | 9.30e-5 below the previous best, A. LaVerdi's 0.48935468 [LaV2026] |
| **Date** | 13 Dec 2026 |
| **Status on Tao's page** | in the [45a table](https://teorth.github.io/optimizationproblems/constants/45a.html) as 0.48926165*, [PR #785](https://github.com/teorth/optimizationproblems/pull/785) merged 13 Dec 2026 |
| **Original** | [fortunto2/romanoff-c45 @ v1.2.0](https://github.com/fortunto2/romanoff-c45/tree/bd9add2d05a32980e1ed085638e56b77d14b97b8/certs/c45-51-profile) (commit `bd9add2`), submodule `upstream/romanoff-c45` |
| **DOI** | [10.5281/zenodo.24796676](https://doi.org/10.5281/zenodo.24796676) (concept, all versions of romanoff-c45) |

## What it is

Erdős' covering-obstruction inequality over a 51-prime base (24-prime exact histogram, T₀ = 65520, 27 cluster
primes) plus 17,792 averaged units: those of LaVerdi's certificate, our cluster {23, 89}, and his 9 base primes
outside our 51 taken as fractional units. Giraudin's Lemma 2 averages every unit over its
free shift (Jensen). Here, for a unit of order D with g = gcd(D, 4) > 1 (so g = 2 or 4), the shift is kept exact mod g against the base
survivors' law by r mod 4, which is far from uniform; averaging the residue class afterwards gives back Lemma 2, so
the change never loses. The 400 units with the largest mod-4 contrast are used this way, the rest as Jensen atoms.
The method, the argument that every merge only raises S, and the control runs are in the
[original README](https://github.com/fortunto2/romanoff-c45/blob/bd9add2d05a32980e1ed085638e56b77d14b97b8/certs/c45-51-profile/README.md).

## Verify

```bash
git submodule update --init --depth 1 upstream/romanoff-c45
results/45a-romanoff-upper/verify.sh          # ~30 s: 4 stored certificates, known answer, brute force, exact sum of the parts
results/45a-romanoff-upper/verify.sh --full   # + ~1 h on one core: re-evaluate the 400-unit bound from the 45 MB cell file
```

Needs python3 with numpy (the brute-force step), cargo, curl. The cell file is fetched from the v1.2.0 release by URL
and checked against sha256 `022fa527…d224` before use.

How it was computed: the cell file (18 jobs, 3,936 CPU-s) and the 400-unit evaluation (4,437 CPU-s, one job), about
2.3 CPU-hours in all, ran on a pool of three commodity machines (20 cores: a laptop, a small server and a NAS)
coordinated by [superdupercomputer](https://github.com/fortunto2/superdupercomputer) (v0.1 series); cost $0, all
own machines.

## Inputs

| input | source | how we checked it |
|---|---|---|
| 51-prime base histogram (56,798 bins, sha256 `67943dd5…7b6f`) | ours, `certs/c45-51` | rebuilt from the residue conditions by `upstream/romanoff-c45/verify.sh cert-51.json` (~17 min); quick mode checks the stored copy against its certificate |
| the units (clusters, coupled primes, fractional units, mixed-order groups) | A. LaVerdi, `cert_r8.json` @ `fbfaaf3b`, sha256 `23a0494d…ad26` | his certificate on his 35-prime base was checked by our own code ([45a-verify-laverdi](../45a-verify-laverdi/)); the units are rebuilt from it here by our `profile/units51.py` (own orders and tables), not by a second independent code |
| the cluster {23, 89} and the 9 extra fractional units | ours | same unit construction, covered by the brute-force checks of the lemma; no second independent code |
| Giraudin's Lemma 2 (averaging) | D. N. Giraudin, [hexagon:2611.00570v1](https://hexagonmath.org/2611.00570v1) | brute force against the definition on small configurations (`profile/brute_profile.py`, run by quick mode; `checks/laverdi-r8/brute.py`) |
| the exact-profile refinement | ours | brute force, 60 cases, exact ≤ profile ≤ Jensen (quick mode); end-to-end small base (`profile/e2e_small.py`) |
| log 2 | rational lower bound 2 Σ_{j<J} 1/((2j+1)·3^(2j+1)): J = 60 in the profile generator (`profile/units51.py`), J = 40 in the stored-certificate verifier | own code, exact |
| the survivor law σ (`--sigma-cache`, sha256 `54344ed7…a155`) | ours | `profconv phist` stops unless it reproduces the 51-prime histogram mod 2^128 (rebuild steps in the original README) |

## Not covered

Quick mode does not rebuild the cell file `pcells.bin` from the generator; `--full` re-evaluates the bound from the
released cell file. A rebuilt cell file can differ in the last float bits (summation order); every version is an upper
bound by the merge argument.

## History of this bound (ours, superseded)

0.489520050199154 (51 primes) → 0.489507858991149 (52) → 0.489481743486002 (54, [S2026], in Tao's table 1 Dec 2026)
→ 0.489439341500339 (60, [PR #551](https://github.com/teorth/optimizationproblems/pull/551), v1.1.0) → 0.48926165 (v1.2.0).
Between v1.1.0 and v1.2.0 better upper bounds were posted by D. N. Giraudin (0.489356157186869), InfinitySpeed
(0.489355130049283) and A. LaVerdi (0.48935468, in Tao's table on 7 Dec); see
[45a-verify-infinityspeed](../45a-verify-infinityspeed/) and [45a-verify-laverdi](../45a-verify-laverdi/).

[LaV2026]: https://github.com/alexanderlvdi/verified-results/tree/fbfaaf3b7cd3bfb419db6e7885b531a00d528b8b/23-romanoff-constant-c45
