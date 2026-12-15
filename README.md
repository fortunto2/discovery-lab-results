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
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) | Romanoff's constant, upper density of {p + 2^k} | **C₄₅ < 0.48926165** | record, ours (in Tao's table as 0.48926165*, PR #785; the asterisk is Tao's mark) | quick (~1 min): stored certificates, known answer, brute force of the lemma, exact sum of the parts; `--full` (~1 h): re-evaluates the bound | [45a-romanoff-upper](results/45a-romanoff-upper/) |
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) | Romanoff's constant, Lean formalization of the reduction chain (single-prime units) | **0.4925** formally, weaker than the known 0.490941; the 0.48926165 evaluation is not formalized | ours; Palomar preflight PASS, not yet registered | ~10 min on Linux with `bwrap`: Lean build, source scan, axioms of all 472 project declarations, Comparator (con-ron, nanoda); elsewhere exits 3 (PARTIAL) | [45a-romanoff-profile-lean](results/45a-romanoff-profile-lean/) |
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) (variant) | Density of p + bᵏ, b = 3, 5, 6, 7, 10 | Upper densities are below **0.33318800, 0.37249070, 0.26222067, 0.28460728, 0.25680440**, respectively. Lower bounds unchanged. | ours, version 2 ([10.5281/zenodo.25206022](https://doi.org/10.5281/zenodo.25206022)), not listed on Tao's page | ~35 min, peak 1.16 GB, v1 certificates and v2 profile replay for all five bases (`--full` rebuilds the histograms) | [45a-pbk-bounds](results/45a-pbk-bounds/) |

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
- Survey *Densities of primes plus sparse sequences*: [10.5281/zenodo.25238236](https://doi.org/10.5281/zenodo.25238236); its checks are [45a-romanoff-survey](results/45a-romanoff-survey/) at tag `45a-romanoff-survey-v1`.
- Lean: [romanoff-profile-lean](https://github.com/fortunto2/romanoff-profile-lean) v1.1.0 ([10.5281/zenodo.25238125](https://doi.org/10.5281/zenodo.25238125)) and [pbk-profile-lean](https://github.com/fortunto2/pbk-profile-lean) v1.0.0 for the p + bᵏ note ([10.5281/zenodo.25238123](https://doi.org/10.5281/zenodo.25238123)).
- Six independent replays of recent machine-assisted bounds (the verifications above): [10.5281/zenodo.25142023](https://doi.org/10.5281/zenodo.25142023) (all versions; v2 = 25156945).
- `duper`, our open-source scheduler for splitting a computation across machines: [fortunto2/superdupercomputer](https://github.com/fortunto2/superdupercomputer), [10.5281/zenodo.25141248](https://doi.org/10.5281/zenodo.25141248).

## AI use

Found, checked and written with Claude (Anthropic) agents under Rustam Salavatov's direction. Every result here comes
with a script a reader can run, and every input we did not compute is listed with how it was checked.

## License and citation

Code: MIT (`LICENSE`), except `results/49a-verify-fultz`, which is CC BY-NC-SA 4.0 as an adaptation of Fultz's code (its own `LICENSE`). Cite a result through its folder's DOI, or this repository through `CITATION.cff`.
