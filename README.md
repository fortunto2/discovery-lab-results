# Discovery Lab: verified results

Computer-assisted results on open problems in Tao's [optimization-constants table](https://teorth.github.io/optimizationproblems/),
and independent verifications of other people's records on the same pages. Every folder states one result, says where
it stands on Tao's page, lists the inputs it rests on and how each was checked, and has one command that re-runs
what can be re-run; the table says how deep each one goes.

The code and data of our results live in their original repositories, where Tao's pages, the DOIs and the pull
requests point. This repository pins them as git submodules (romanoff-c45 at v1.2.0, the certificate behind Tao's current 45a entry;
erdos-757-sidon45 at v1.9.0, which contains every earlier release that Tao's 5b page cites), so nothing moved and every
link still works. This repository copies no one's work: other people's files are fetched at a pinned commit or
checked by sha256 (the upstream repositories keep a few short extracts, each marked with its source).

## Our result

| page | problem | value | kind | what `verify.sh` runs | folder |
|---|---|---|---|---|---|
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) | Romanoff's constant, upper density of {p + 2^k} | **C₄₅ < 0.4892527** | ours, on Tiruviluamala's #990 and Wright's #996 events and our S2026c surrogate; only the per-bin enclosure is new; submitted as [Tao PR #1071](https://github.com/teorth/optimizationproblems/pull/1071) | ~1 min: superdupercomputer v0.1.3 tests on the public inputs, exact fraction | [45a-romanoff-phase](results/45a-romanoff-phase/) |
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) | Romanoff's constant, upper density of {p + 2^k} | **C₄₅ < 0.48926165** | ours (in Tao's table as 0.48926165*, PR #785; the asterisk is Tao's mark); since improved by #990, #996 and our #1071 on top of it | quick (~1 min): stored certificates, known answer, brute force of the lemma, exact sum of the parts; `--full` (~1 h): re-evaluates the bound | [45a-romanoff-upper](results/45a-romanoff-upper/) |
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) | Romanoff’s constant, single-prime reduction in [romanoff-profile-lean v1.1.1](https://github.com/fortunto2/romanoff-profile-lean/tree/v1.1.1) (single-file Challenge, Lean module system) | **0.4925** formally, weaker than the known 0.490941; the 0.48926165 evaluation is not formalized | Ours, registered in Palomar at `6e2dc14` (PALOMAR-2026-12-18-000102). All versions [10.5281/zenodo.25238124](https://doi.org/10.5281/zenodo.25238124), v1.1.0 archive [10.5281/zenodo.25238125](https://doi.org/10.5281/zenodo.25238125) | Pinned at `6e2dc14`. ~10 min on Linux with `bwrap`: Lean build, source scan, axioms of all 472 project declarations, Comparator (con-ron, nanoda); elsewhere exits 3 (PARTIAL) | [45a-romanoff-profile-lean](results/45a-romanoff-profile-lean/) |
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) (variant) | Density of p + bᵏ, b = 3, 5, 6, 7, 10 | Upper densities are below **0.33318800, 0.37249070, 0.26222067, 0.28460728, 0.25680440**, respectively. Lower bounds unchanged. | ours, version 2 ([10.5281/zenodo.25206022](https://doi.org/10.5281/zenodo.25206022)), not listed on Tao's page | ~35 min, peak 1.16 GB, v1 certificates and v2 profile replay for all five bases (`--full` rebuilds the histograms) | [45a-pbk-bounds](results/45a-pbk-bounds/) |
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) (variant) | General-base profile theorems for p + bᵏ in Lean 4 | Theorem 1 (finite part), Theorem 2 and Lemma 3. Numerical density bounds are outside the proof. | Ours, v1.0.2 registered in Palomar (PALOMAR-2026-12-18-000185). All versions [10.5281/zenodo.25238122](https://doi.org/10.5281/zenodo.25238122) | In the linked repository run `lake build` and `lake env lean Audit.lean` | [pbk-profile-lean v1.0.1](https://github.com/fortunto2/pbk-profile-lean/tree/v1.0.1) (upstream) |
| [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) (structure) | Equality cases of A. Ouahchi's inequality 15τ ≤ 3n + 4m + 2c for linear F7-free 3-graphs | Exactly **16 primitive graphs**; every connected equality case is a tree of copies of them | ours, on top of Ouahchi's inequality; computer-assisted, no human referee; no new bound | the closed list from three starting graphs, all 31,742 connected graphs with 3 ≤ n ≤ 11, the census with n ≤ 13, tests of the program | [5b-equality-ouahchi](results/5b-equality-ouahchi/) |

## Our data

| page | data | size | what `verify.sh` runs | folder |
|---|---|---|---|---|
| [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) | Census of class C (linear, F7-free, sparse 3-graphs). 2,602,464 connected graphs with n ≤ 13, each with tau. | 10 MB, in this folder and on Zenodo ([10.5281/zenodo.25184124](https://doi.org/10.5281/zenodo.25184124)) | Quick (~1 min) verifies checksums and rechecks every graph with m ≤ 9 (class C, tau by brute force, nauty certificates). `--full` checks all graphs. When available, `genbg` checks completeness through n = 11 in quick mode and n = 13 with `--full`. | [5b-census-class-c](results/5b-census-class-c/) |

## Our independent computations of values others found first

| page | problem | value | priority | what `verify.sh` runs | folder |
|---|---|---|---|---|---|
| [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) | Erdős #757, Sidon subsets of (4,5)-sets | f(25) = 15, f(27) = 16 | H. Turcotte first for both; Open Problems Lab also before us for f(25) | ~2 min: witnesses and the exact realisability test of all 4,568 + 562 final classes (the last stage; the enumerations took hours on rented machines) | [5b-erdos757-small-n](results/5b-erdos757-small-n/) |
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) | Survey *Densities of primes plus sparse sequences*: finite checks of cited results and printed constants | period-24 lower bound 0.107888582032473464 from Elsholtz–Schlage-Puchta's eight upper sums; a prime witness for Sun's printed modulus; others in the check log | cited authors' results; no new endpoint on Tao's page | ~1 min, peak 0.11 GB: seven pinned manifests, Rust and Python checks of the catalogue rows | [45a-romanoff-survey](results/45a-romanoff-survey/) |

## Verifications of other people's results

These are their results, not ours. We re-ran or recomputed them with our own tools and report what passed and what
was not covered.

| page | result (author) | our verdict | what `verify.sh` runs | folder |
|---|---|---|---|---|
| 45a | C₄₅ < 0.48935468 (A. LaVerdi) | valid; S ≤ 0.48935465445623648 | ~4 min: own sieve, orders, unit laws, Rust convolution, exact sum | [45a-verify-laverdi](results/45a-verify-laverdi/) |
| 45a | C₄₅ < 0.489355130049283 (InfinitySpeed, on D. N. Giraudin's lemma) | confirmed; own S = 0.48935511642713151 | seconds: known answer, brute force of the lemma; `--full`: own law of H over all primes < 10^6 | [45a-verify-infinityspeed](results/45a-verify-infinityspeed/) |
| 45a (lower side) | d ≥ 0.110825 (T. S. Tomar), d ≥ 0.11096505 (D. N. Giraudin) | arithmetic reproduced by our own evaluator (numbers in the replays note); their input R₀ < 1.93656 is false (L. Eriksson) | data only: both sources and four data files pinned by sha256 | [45a-lower-verify-tomar-giraudin](results/45a-lower-verify-tomar-giraudin/) |
| 5b | C_5b ≥ 7/13, Lean (R. Iqbal) | passes | Lean build, axioms, `leanchecker`, second kernel `nanoda_bin`; verdicts compared with the published log | [5b-verify-iqbal-7-13](results/5b-verify-iqbal-7-13/) |
| 5b | C_5b ≥ 8/15, Lean (A. Ouahchi) | passes | same as above | [5b-verify-ouahchi-8-15](results/5b-verify-ouahchi-8-15/) |
| [17a](https://teorth.github.io/optimizationproblems/constants/17a.html) | C₁₇ ≤ 3.7589, diagonal Ramsey (R. Iqbal) | passes, with a gap: Lean proves the reduction only; the instance rests on his C and Python exact verifiers | ~2 h: checksums, own endpoint, both verifiers, Lean build, `leanchecker` | [17a-verify-iqbal-ramsey](results/17a-verify-iqbal-ramsey/) |
| [49a](https://teorth.github.io/optimizationproblems/constants/49a.html) | C₄₉ > 1.570435863839853* (M. Fultz, extending G. Du) | reproduced; independent recheck (port): shares the verifier's algorithm, so it shows agreement; brute-force cross-checks added | ~1 min: `cargo test` (cross-checks, controls, Du's and Fultz's blocks), then the exact rate check | [49a-verify-fultz](results/49a-verify-fultz/) |
| [96a](https://teorth.github.io/optimizationproblems/constants/96a.html) | six flag-algebra bounds on the directed triangle constant, 0.3387 down to C₉₆ ≤ 0.338396 (C. Xiang, N. Tiruviluamala, D. Wright, Sonny) | finite computation passes for all six, conditional on the cited theorems and reductions | ~1 min: own enumeration and flag counts in exact arithmetic, six certificates, planted errors | [96a-verify-flag-certificates](results/96a-verify-flag-certificates/) |

## Run a check

```bash
git clone https://github.com/fortunto2/discovery-lab-results
cd discovery-lab-results
results/45a-romanoff-upper/verify.sh      # fetches the pinned submodule it needs (depth 1), then checks
```

`git clone --recursive` gets all the pinned code at once. Each `verify.sh` prints one PASS/FAIL line per check and
exits non-zero on any failure; large data comes from release assets or Zenodo by URL and is checked against a pinned
sha256 before use. Scratch files go to `work/` (ignored). Times and tools are in each folder's README.

## Layout

```
results/<page>-<topic>/README.md   statement, value, kind, status on Tao's page, pinned sources, DOI, Inputs, Not covered
results/<page>-<topic>/verify.sh   one command; quick by default, --full where a long recomputation exists
upstream/<repo>                    our original repositories as submodules, pinned at the cited tag
lib/common.sh                      fetch-and-check by sha256, pinned-submodule check, PASS/FAIL helpers
```

Bumping a submodule is a new version of the results that use it, noted in those folders' READMEs.

## Papers and tools

- Erdős #757 at small n: preprint [10.5281/zenodo.25139833](https://doi.org/10.5281/zenodo.25139833), [hexagon:2612.01492v1](https://hexagonmath.org/2612.01492v1); code [10.5281/zenodo.23494596](https://doi.org/10.5281/zenodo.23494596).
- Romanoff's constant certificates: [10.5281/zenodo.24796676](https://doi.org/10.5281/zenodo.24796676).
- Survey *Densities of primes plus sparse sequences*: [10.5281/zenodo.25585035](https://doi.org/10.5281/zenodo.25585035) (version 2), [hexagon:2612.02376](https://hexagonmath.org/abs/2612.02376); its checks are [45a-romanoff-survey](results/45a-romanoff-survey/) at tag `45a-romanoff-survey-v1`.
- Lean: [romanoff-profile-lean](https://github.com/fortunto2/romanoff-profile-lean) v1.1.0 ([10.5281/zenodo.25238125](https://doi.org/10.5281/zenodo.25238125)) and [pbk-profile-lean](https://github.com/fortunto2/pbk-profile-lean) v1.0.0 for the p + bᵏ note ([10.5281/zenodo.25238123](https://doi.org/10.5281/zenodo.25238123)).
- Six independent replays of recent machine-assisted bounds (the verifications above): [10.5281/zenodo.25142023](https://doi.org/10.5281/zenodo.25142023) (all versions; v4 = 25585052).
- `duper`, our open-source scheduler for splitting a computation across machines: [fortunto2/superdupercomputer](https://github.com/fortunto2/superdupercomputer), [10.5281/zenodo.25141248](https://doi.org/10.5281/zenodo.25141248).

## AI use

Found, checked and written with Claude (Anthropic) agents under Rustam Salavatov's direction. Every result here comes
with a script a reader can run, and every input we did not compute is listed with how it was checked.

<!-- related-works:start -->
## Related works

- Formally verified in Lean 4: [romanoff-profile-lean 6e2dc14](https://github.com/fortunto2/romanoff-profile-lean/tree/6e2dc14), [doi:10.5281/zenodo.25238124](https://doi.org/10.5281/zenodo.25238124) — the single-prime reduction and the 0.4925 example. The 0.48926165 evaluation is outside the proof. [v1.1.0 archive](https://doi.org/10.5281/zenodo.25238125)
- Formally verified in Lean 4: [pbk-profile-lean v1.0.2](https://github.com/fortunto2/pbk-profile-lean/tree/v1.0.2), [doi:10.5281/zenodo.25238122](https://doi.org/10.5281/zenodo.25238122) — the finite part of Theorem 1, Theorem 2 and Lemma 3 for general bases. Numerical density bounds are outside the proof. [v1.0.0 archive](https://doi.org/10.5281/zenodo.25238123)
- Two-sided density certificates for five bases (v1.4.0) (release) — [DOI 10.5281/zenodo.25184684](https://doi.org/10.5281/zenodo.25184684) · [GitHub](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.4.0)
- Profile replay for the five general-base upper bounds (v1.5.0) (release) — [GitHub](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.5.0)
- 45a: Density bounds for p + bᵏ with b = 3, 5, 6, 7, 10 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/45a-pbk-bounds)
- Romanoff's constant: new upper and lower bounds and a rigorous enclosure of R_0 (paper) — [DOI 10.5281/zenodo.25585027](https://doi.org/10.5281/zenodo.25585027) · [Hexagon 2612.02030](https://hexagonmath.org/abs/2612.02030)
- Romanoff’s constant and general-base density certificates (software) — [DOI 10.5281/zenodo.24796676](https://doi.org/10.5281/zenodo.24796676) · [GitHub](https://github.com/fortunto2/romanoff-c45)
- Densities of primes plus sparse sequences: a survey of bounds and their computational evidence (paper) — [DOI 10.5281/zenodo.25585035](https://doi.org/10.5281/zenodo.25585035) · [Hexagon 2612.02376](https://hexagonmath.org/abs/2612.02376)
- 45a · Romanoff survey arithmetic (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/45a-romanoff-survey-v1/results/45a-romanoff-survey)
- SuperDuperComputer: a job pool for exact search on the computers a family already owns (tool) — [DOI 10.5281/zenodo.25141248](https://doi.org/10.5281/zenodo.25141248) · [GitHub](https://github.com/fortunto2/superdupercomputer)
- Discovery Lab: verified results (tool) — [GitHub](https://github.com/fortunto2/discovery-lab-results)
- Testing mathematical checkers with paired critics and auditing the inputs that replays inherit (paper) — [DOI 10.5281/zenodo.25585049](https://doi.org/10.5281/zenodo.25585049)
- Upper and lower bounds for the density of the integers p+b^k for b=3,5,6,7,10 (note) — [DOI 10.5281/zenodo.25585028](https://doi.org/10.5281/zenodo.25585028)
- No 16-point (4,5)-set with Sidon number 9 and the fourteen-point classification (v1.0.0) (release) — [DOI 10.5281/zenodo.23494597](https://doi.org/10.5281/zenodo.23494597) · [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.0.0)
- Independent checks through 24 points (v1.1.0) (release) — [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.1.0)
- Independent generation of the final levels at 23 points (v1.2.0) (release) — [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.2.0)
- Independent computation of f(25) = 15 (v1.3.0) (release) — [DOI 10.5281/zenodo.24819086](https://doi.org/10.5281/zenodo.24819086) · [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.3.0)
- Partial check at n = 29, with credit corrected in v1.5.1 (v1.4.0) (release) — [DOI 10.5281/zenodo.24867218](https://doi.org/10.5281/zenodo.24867218) · [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.4.0)
- Independent computation of f(27) = 16 (v1.5.0) (release) — [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.5.0)
- 5b: Erdős #757 at small n: f(25) = 15 and f(27) = 16 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/5b-erdos757-small-n)
- Erdős #757: Sidon subsets of (4,5)-sets and independent proof checks (software) — [DOI 10.5281/zenodo.23494596](https://doi.org/10.5281/zenodo.23494596) · [GitHub](https://github.com/fortunto2/erdos-757-sidon45)
- Six independent replays of recent machine-assisted bounds: Erdős #757, diagonal Ramsey and Romanoff’s constant (note) — [DOI 10.5281/zenodo.25585052](https://doi.org/10.5281/zenodo.25585052)
- Connected sparse linear F7-free 3-graphs on at most 13 vertices with transversal numbers (dataset) — [DOI 10.5281/zenodo.25184124](https://doi.org/10.5281/zenodo.25184124)
- J13 conjecture, eighteen tight examples and verifier (v1.6.0) (release) — [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.6.0)
- Replay of Iqbal’s Lean proof of 7/13 (v1.7.0) (release) — [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.7.0)
- 17a: independent replay of R. Iqbal's diagonal Ramsey bound C₁₇ ≤ 3.7589 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/17a-verify-iqbal-ramsey)
- 45a, lower side: replay of Tomar's and Giraudin's lower bounds for Romanoff's constant (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/45a-lower-verify-tomar-giraudin)
- 45a: independent verification of InfinitySpeed's C₄₅ < 0.489355130049283 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/45a-verify-infinityspeed)
- 45a: independent verification of A. LaVerdi's C₄₅ < 0.48935468 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/45a-verify-laverdi)
- 5b: independent replay of R. Iqbal's Lean proof of C_5b ≥ 7/13 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/5b-verify-iqbal-7-13)
- 5b: independent replay of A. Ouahchi's Lean proof of C_5b ≥ 8/15 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/5b-verify-ouahchi-8-15)
- Small (4,5)-sets with few Sidon elements: an independent computer-assisted verification for n ≤ 27 and a partial check at n = 29 (Erdős Problem #757) (paper) — [DOI 10.5281/zenodo.25139833](https://doi.org/10.5281/zenodo.25139833) · [Hexagon 2612.01492](https://hexagonmath.org/abs/2612.01492)
- Replay of Ouahchi’s Lean proof of 8/15 (v1.8.0) (release) — [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.8.0)
- Replay of Iqbal’s diagonal Ramsey certificate (v1.9.0) (release) — [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.9.0)
- 5b: Census of connected 3-graphs in class C with n ≤ 13 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/5b-census-class-c)
- A census of connected sparse linear F7-free 3-graphs on at most 13 vertices, with transversal numbers (note) — [DOI 10.5281/zenodo.25585038](https://doi.org/10.5281/zenodo.25585038) · [Hexagon 2612.04017](https://hexagonmath.org/abs/2612.04017)
- Equality cases of Ouahchi's transversal inequality for linear F7-free 3-graphs (note) — [DOI 10.5281/zenodo.25585020](https://doi.org/10.5281/zenodo.25585020)
- SuperDuperComputer v0.1.0 (release) — [DOI 10.5281/zenodo.25141249](https://doi.org/10.5281/zenodo.25141249) · [GitHub](https://github.com/fortunto2/superdupercomputer/releases/tag/v0.1.0)
- SuperDuperComputer: exact search on the computers a family already owns (note) — [DOI 10.5281/zenodo.25156977](https://doi.org/10.5281/zenodo.25156977)
- 45a: Romanoff's constant, upper bound C₄₅ < 0.4892527 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/45a-romanoff-phase)
- 45a: Romanoff's constant, upper density of odd p + 2ᵏ in Lean (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/45a-romanoff-profile-lean)
- Romanoff upper density below 0.48926165 (v1.2.0) (release) — [DOI 10.5281/zenodo.25157165](https://doi.org/10.5281/zenodo.25157165) · [GitHub](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.2.0)
- Romanoff's constant C45: new bounds and a false estimate (video) — [YouTube](https://www.youtube.com/watch?v=W39G-GkPUgY)
- Romanoff upper density below 0.489481743486002 (v1.0.0) (release) — [GitHub](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.0.0)
- Romanoff upper bound with 60 primes (v1.1.0) (release) — [DOI 10.5281/zenodo.24860395](https://doi.org/10.5281/zenodo.24860395) · [GitHub](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.1.0)
- Romanoff lower density at least 0.11140885 and enclosure of R₀ (v1.3.0) (release) — [GitHub](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.3.0)
- 45a: Romanoff's constant, upper bound C₄₅ < 0.48926165 (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/45a-romanoff-upper)
- Romanoff upper density below 0.4892527 (v1.6.0) (release) — [DOI 10.5281/zenodo.25341235](https://doi.org/10.5281/zenodo.25341235) · [GitHub](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.6.0)
- Replay of Pan Arabica Systems’ Lean proof of 6/11 (v1.10.0) (release) — [DOI 10.5281/zenodo.25260762](https://doi.org/10.5281/zenodo.25260762) · [GitHub](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.10.0)
- 49a: Rust re-implementation and recheck of the Fultz verifier (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/49a-verify-fultz)
- 96a: exact recomputation of six order-6 flag-algebra certificates (Xiang, Tiruviluamala, Wright, Sonny) (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/96a-verify-flag-certificates)
- 5b: equality cases of Ouahchi's inequality 15τ ≤ 3n + 4m + 2c (verification) — [GitHub](https://github.com/fortunto2/discovery-lab-results/tree/main/results/5b-equality-ouahchi)
<!-- related-works:end -->

## License and citation

Code: MIT (`LICENSE`), except `results/49a-verify-fultz`, which is CC BY-NC-SA 4.0 as an adaptation of Fultz's code (its own `LICENSE`). Cite a result through its folder's DOI, or this repository through `CITATION.cff`.
