# 5b: Census of connected 3-graphs in class C with n ≤ 13

| | |
|---|---|
| **Kind** | dataset, ours (computation) |
| **Statement** | Complete census of connected class-C 3-graphs with n ≤ 13, up to isomorphism, with transversal number tau. There are **2,602,464 graphs** including the single edge. The census files hold the 2,602,463 with m ≥ 2. |
| **Date** | 14 December 2026 |
| **Status on Tao's page** | Data for the I11 and J13 inequalities behind [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) lower bounds. This result gives no new bound. |
| **Original** | this folder |
| **DOI** | dataset [10.5281/zenodo.25184124](https://doi.org/10.5281/zenodo.25184124) (all versions: [10.5281/zenodo.25184123](https://doi.org/10.5281/zenodo.25184123)) |

## What it is

Class C consists of linear, F7-free, sparse 3-graphs. Here n counts vertices, m counts edges and tau is the
fewest vertices that meet every edge. Both I11 and J13 hold throughout the census. Equality in either occurs
only for the single edge and the same five graphs with (n, m, tau) = (10, 7, 4).
The I11 slack 3n + 2m - 11 tau is at most 2 for 431 census graphs (432 with the single edge).

The field `free` counts vertices in no minimum transversal. For a pair {a, b} in no common edge,
count vertices u outside {a, b} that lie in some minimum transversal. Count u only if no minimum
transversal contains both u and a, and none contains both u and b. The field `maxwit` is the maximum
of this count over all such pairs.

We call a connected graph J13-tight if 13 tau = 3n + 3m + 1. The separate list of the 16 known connected
J13-tight graphs in C includes the six above and ten with (n, m, tau) = (17, 13, 7).
The [dataset README](data/README.md) gives the definitions, counts and file formats.

## Status as of 14 December 2026

Pan Arabica Systems state a Lean proof of I11 on all of C (not rebuilt by us)
([commit 8f4f3ed](https://github.com/PanoramicaSystems/erdos757-six-elevenths/tree/8f4f3ed635f7b1f996ab4d9cc7864fc12bce25f1)).
We announced the conjecture J13 for linear F7-free 3-graphs on 7 December 2026
([release v1.6.0](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.6.0), 23:21 UTC).
R. Iqbal proves J13 in Lean on linear F7-free 3-graphs with no 3-regular subconfiguration
([commit 00d4e4a](https://github.com/abdulrahimiqbal/verified-world-records/tree/00d4e4acac99c86358b61959a5b7b0019b10a453/examples/erdos757_5b_seven_thirteenths)).
We [replayed that proof independently](https://github.com/fortunto2/discovery-lab-results/tree/main/results/5b-verify-iqbal-7-13)
([v1.7.0](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.7.0)).
The clean build used only standard axioms. We ran `leanchecker` on every module and checked the proof with a second kernel.
Iqbal's hypotheses hold for C. A 3-regular subconfiguration on k vertices has k edges, which sparsity forbids.

## Verify

```bash
results/5b-census-class-c/verify.sh
results/5b-census-class-c/verify.sh --full
```

Both modes need `uv` and Python >= 3.10. They check all SHA-256 sums and the exact file list under `data/`.
They ignore `__pycache__` directories. The quick run takes under 1 min.
It rechecks graphs with m ≤ 9 and tests completeness for n = 5..11. The full run checks all census files
and tests completeness for n = 5..13. If nauty's `genbg` is missing and the other checks pass,
both modes report `PARTIAL` and exit with code 0. A complete pass ends with `== all checks passed`.

The full check took 16 min on 3 cores for 2,602,463 graphs. It found **0 failing graphs and 0 duplicate certificates**.
Separate counts by n and by m matched `counts.json`. All 16 listed graphs are connected, in C, J13-tight and
pairwise non-isomorphic. The census files contain the five with n ≤ 13 and m ≥ 2.
After filtering for C, the certificate sets from `genbg` matched the census for every (n, m) with
5 ≤ n ≤ 13 and floor(n/2) ≤ m ≤ n − 2. The n = 11..13 run took 14 min on 3 cores.

## Inputs

| input | source | how we checked it |
|---|---|---|
| graphs, tau, free and maxwit | our generator, `j13nn` at `531324e` | class C tests and brute force over vertex subsets |
| isomorphism classes and completeness | our canonical form and enumeration | nauty certificates via pynauty 2.8.8.1 and independent enumeration with `genbg` |
| nauty 2.8.9 and `genbg` | B. McKay and A. Piperno | trusted, unchecked |
| ten tight graphs with (n, m, tau) = (17, 13, 7) | our J13 announcement, v1.6.0 | rechecked class C and recomputed tau by brute force |
| six empty cells with 14 ≤ n ≤ 20 | our separate exhaustive searches | computed once |

## Not covered

The census and the classification of equality cases stop at 13 vertices.
We did not independently recheck the six empty cells.
We did not rebuild the Lean proof of I11 by Pan Arabica Systems.

## Credit

Rustam Salavatov (SuperDuperAI) produced the data and checks with AI agents (Claude, Anthropic, and GPT-6.3 Astra, OpenAI).

The three-term progressions of a (4,5)-set in Erdős problem 757 form a hypergraph in C.
The progression hypergraph is due to Gyárfás and Lehel [GL]. They state its linearity and the bound
m <= n - 2 without proof. They prove that it is F7-free [GL, Prop. 2.6].
[Ma and Tang](https://arxiv.org/abs/2602.23282) prove the bound in Lemma 2.4, extending it to weak Sidon sets, and
linearity in Lemma 2.5. They recall the F7-freeness result of Gyárfás and Lehel as Lemma 5.2. Applying the bound to the progression hypergraph of every
subset gives sparsity on every vertex set.

[GL] A. Gyárfás and J. Lehel, *Linear sets with five distinct differences among any four elements*,
J. Combin. Theory Ser. B 64 (1995), 108–118.

I11 is H. Turcotte's. J13 is ours. The data use CC BY 4.0 and the scripts use MIT.
