# 5b: Erdős #757 at small n: f(25) = 15 and f(27) = 16

| | |
|---|---|
| **Kind** | independent verification. H. Turcotte was first: f(25) = 15 on 27 Oct 2026 (L023), f(27) = 16 via his certificate L016; Open Problems Lab also reported f(25) = 15 before us |
| **Statement** | f(n) = the least size of a largest Sidon subset over all (4,5)-sets of n reals. f(25) = 15 and f(27) = 16. With the earlier exclusions for n ≤ 24 (v1.1.0; Turcotte first) and Henning–Yeo for n = 26, no (4,5)-set with at most 27 points has Sidon ratio below 4/7 |
| **Date** | f(25): 4 Dec 2026 (v1.3.0); f(27): 6 Dec 2026 (v1.5.0) |
| **Status on Tao's page** | [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) cites these as [S2026b], [S2026c]: PRs [#557](https://github.com/teorth/optimizationproblems/pull/557), [#570](https://github.com/teorth/optimizationproblems/pull/570) (credit to Turcotte), both merged |
| **Original** | [fortunto2/erdos-757-sidon45 @ v1.9.0](https://github.com/fortunto2/erdos-757-sidon45/tree/7339c782bf16837263c75c2bab241f63c5e56a5d) (`results/n25`, `results/n27`), submodule `upstream/erdos-757-sidon45` |
| **DOI** | code [10.5281/zenodo.23494596](https://doi.org/10.5281/zenodo.23494596) (concept); preprint [10.5281/zenodo.25139833](https://doi.org/10.5281/zenodo.25139833), also [hexagon:2612.01492v1](https://hexagonmath.org/2612.01492v1) |

A (4,5)-set is a set in which every 4 points determine at least 5 distinct differences. C_5b is the largest c such
that every (4,5)-set of n reals has a Sidon subset of size at least c·n; Ma–Tang prove 9/17 ≤ C_5b ≤ 4/7, and Lean proofs since
raised the lower bound to 8/15 (see [5b-verify-ouahchi-8-15](../5b-verify-ouahchi-8-15/)).

## What it is

Each value has two halves. **Upper:** an explicit (4,5)-set (ours for n = 25; Turcotte's C27 for n = 27) whose largest
Sidon subset has 15 (16) points. **Lower:** an enumeration of the 3-uniform hypergraphs of 3-term relations that a
counterexample would need (max-degree chain with nauty, levels up to n), followed by an exact realisability test of
every surviving class. At n = 27 the run without the max-flow sparse-subset filter leaves 562 classes, none realisable
by two independent checkers. At n = 25 the six classes that respect Turcotte's lemma L023 are exactly his X_0..X_5.

## Verify

```bash
git submodule update --init --depth 1 upstream/erdos-757-sidon45
results/5b-erdos757-small-n/verify.sh    # ~2 min: witnesses, sha256 of the class lists, rt.cpp on all 4,568 + 562 classes, L023 comparison
```

Needs python3, a C++17 compiler and uv. The enumerations themselves took about 8 h (n = 25) and 6 h for levels 24–27
(n = 27) on rented Vast.ai cloud CPU boxes (64 and 80 threads), driven directly, before our pool existed; about $22 of
rented CPU in total for n = 25, its verification run and n = 27; their commands and logs are in `results/n25/RESULTS.md` and
`results/n27/RESULTS.md` of the original.

## Inputs

| input | source | how we checked it |
|---|---|---|
| Ma–Tang Lemma 2.4 (m_k ≤ k − 2), used by every enumeration level | Ma–Tang, arXiv 2602.23282 | trusted, unchecked (published proof, not formalised) |
| Turcotte's witness C27 | Turcotte, certificate L016 | rechecked here: (4,5) and h = 16 by exact branch and bound |
| Turcotte's L023 classes X_0..X_5 | Turcotte, unmerged branch of hturcotte1/Erdos-757 | compared class by class (isomorphism), quick mode step 4 |
| Henning–Yeo, 17τ ≤ 5n + 3m (Graphs and Combinatorics 37, 2021): fixes the edge range m and the degree cap of each run | published | trusted, unchecked |
| Ma–Tang Lemma 2.3 (largest Sidon subset = independence number of the relation hypergraph) | Ma–Tang, arXiv 2602.23282 | trusted, unchecked |
| nauty (canonical labelling) | B. McKay, nauty 2.8 | trusted, unchecked |
| FLINT (second realisability check, exact nullspaces) | FLINT library | trusted, unchecked; agrees with rt.cpp on every class it ran |
| the EinsteinArena verifier (used for the n = 16 realisations) | the platform's public verifier | trusted, unchecked |

## Not covered

Levels 1–23 of the n = 27 chain were computed once and the build was not recorded; the unfiltered step 26 → 27 was
checked by no second code. Our n = 29 run is a partial check only, so f(29) = 17 is Turcotte's result, not ours
(original README, correction of 6 Dec 2026). Quick mode replays the last stage (realisability) and the witnesses, not the
enumeration.

## Credit

H. Turcotte (hturcotte1/Erdos-757, branch `claude/intelligent-pasteur-22z06m`, commits 9ea13d70, b923512e, e4954171,
27 Oct 2026) first; Open Problems Lab (claims 757-12..14) also before us. Our values are independent computations
with data, released as v1.3.0 and v1.5.0; the credit was corrected in v1.5.1 and in Tao PR #570.
