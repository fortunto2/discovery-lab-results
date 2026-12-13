# Discovery Lab: verified results

Computer-assisted results on open problems in Tao's [optimization-constants table](https://teorth.github.io/optimizationproblems/),
and independent verifications of other people's records on the same pages. Every folder states one result, says where
it stands on Tao's page, lists the inputs it rests on and how each was checked, and replays the check with one
command.

The code and data of our results live in their original repositories, where Tao's pages, the DOIs and the pull
requests point. This repository pins them as git submodules at the exact tags those pages cite, so nothing moved and
every link still works. Other people's work is pinned by commit and sha256, never copied.

## Results

| page | problem | value | kind | checked by | folder |
|---|---|---|---|---|---|
| [45a](https://teorth.github.io/optimizationproblems/constants/45a.html) | Romanoff's constant, upper density of {p + 2^k} | **C₄₅ < 0.48926165** | record, ours (in Tao's table, PR #785) | exact rational sum of the certified parts; stored-histogram verifier; brute force of the lemma | [45a-romanoff-upper](results/45a-romanoff-upper/) |
| [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) | Erdős #757, Sidon subsets of (4,5)-sets | **f(25) = 15, f(27) = 16** | independent verification, ours (H. Turcotte first) | witnesses; exact realisability test of all 4,568 + 562 final classes | [5b-erdos757-small-n](results/5b-erdos757-small-n/) |

## Verifications of other people's results

These are their results, not ours. We re-ran or recomputed them with our own tools and report what passed and what
was not covered.

| page | result (author) | our verdict | how | folder |
|---|---|---|---|---|
| 45a | C₄₅ < 0.48935468 (A. LaVerdi) | valid; S ≤ 0.48935465445623648 | own sieve, orders, unit laws, Rust convolution, exact sum | [45a-verify-laverdi](results/45a-verify-laverdi/) |
| 45a | C₄₅ < 0.489355130049283 (InfinitySpeed, on D. N. Giraudin's lemma) | confirmed; own S = 0.48935511642713151 | own law of H, exact evaluator, brute force of the lemma | [45a-verify-infinityspeed](results/45a-verify-infinityspeed/) |
| 45a (lower side) | d ≥ 0.110825 (T. S. Tomar), d ≥ 0.11096505 (D. N. Giraudin) | arithmetic reproduced; input R₀ < 1.93656 false (L. Eriksson) | own evaluator of Tomar's Prop. 4.2; data pinned by sha256 | [45a-lower-verify-tomar-giraudin](results/45a-lower-verify-tomar-giraudin/) |
| 5b | C_5b ≥ 7/13, Lean (R. Iqbal) | passes | build, axioms, `leanchecker`, second kernel `nanoda_bin` | [5b-verify-iqbal-7-13](results/5b-verify-iqbal-7-13/) |
| 5b | C_5b ≥ 8/15, Lean (A. Ouahchi) | passes | build, axioms, `leanchecker`, second kernel `nanoda_bin` | [5b-verify-ouahchi-8-15](results/5b-verify-ouahchi-8-15/) |
| [17a](https://teorth.github.io/optimizationproblems/constants/17a.html) | C₁₇ ≤ 3.7589, diagonal Ramsey (R. Iqbal) | passes, gap stated | checksums, own endpoint, both exact verifiers, Lean build, `leanchecker` | [17a-verify-iqbal-ramsey](results/17a-verify-iqbal-ramsey/) |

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
- Six independent replays of recent machine-assisted bounds (the verifications above): [10.5281/zenodo.25156945](https://doi.org/10.5281/zenodo.25156945).
- `duper`, our open-source scheduler for splitting a computation across machines: [fortunto2/superdupercomputer](https://github.com/fortunto2/superdupercomputer), [10.5281/zenodo.25141248](https://doi.org/10.5281/zenodo.25141248).

## AI use

Found, checked and written with Claude (Anthropic) agents under Rustam Salavatov's direction. Every claim here is
backed by a script a reader can run, and every input we did not compute is listed with how it was checked.

## License and citation

Code: MIT (`LICENSE`). Cite a result through its folder's DOI, or this repository through `CITATION.cff`.
