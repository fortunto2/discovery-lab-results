# Census of connected linear F7-free sparse 3-graphs (class C), n <= 13, with transversal numbers

There are **2,602,464** connected 3-graphs in class C on at most 13 vertices, up to isomorphism.
The census files give the transversal number tau and two other invariants for the 2,602,463 graphs with
at least two edges. The remaining graph is the single edge (n = 3, m = 1).
Separate files list the 16 known connected J13-tight graphs in C and six (n, m, tau) cells with
14 <= n <= 20 in which exhaustive searches found no connected graph in C.

## Class C

A 3-graph has edges of size three. Let n count vertices lying in an edge and m count edges.
A 3-graph is in class C if it has all three properties below.

- It is **linear**. Two distinct edges share at most one vertex.
- It is **F7-free**. No seven distinct vertices carry the five edges 012, 034, 056, 135, 246. Extra edges are allowed.
- It is **sparse**. Every set X of at least two vertices contains at most |X| - 2 edges.
  Equivalently, every nonempty edge set S satisfies |S| <= |V(S)| - 2.

These properties hold for the hypergraph of three-term progressions of a (4,5)-set in Erdős problem 757.
The progression hypergraph is due to Gyárfás and Lehel [GL]. They state its linearity and the bound
m <= n - 2 without proof. They prove that it is F7-free [GL, Prop. 2.6].
[Ma and Tang](https://arxiv.org/abs/2602.23282) prove the bound in Lemma 2.4, extending it to weak Sidon sets, and
linearity in Lemma 2.5. They recall the F7-freeness result of Gyárfás and Lehel as Lemma 5.2. Applying the bound to the progression hypergraph of every
subset gives sparsity on every vertex set.

[GL] A. Gyárfás and J. Lehel, *Linear sets with five distinct differences among any four elements*,
J. Combin. Theory Ser. B 64 (1995), 108–118.

H. Turcotte's I11 note calls the class “class C”. The Pan Arabica Systems Lean development uses
`E757.Sparse` for sparsity and combines it with `E757.InA` for class C.
Since tau, n and m add over components, the census determines these quantities for any graph in C
whose components each have at most 13 vertices.

## What the census shows

| n | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | total |
|---|---|---|---|---|---|---|---|---|---|---|
| graphs (m >= 2) | 1 | 2 | 5 | 12 | 70 | 517 | 6,516 | 114,048 | 2,481,292 | 2,602,463 |

| m | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|
| graphs | 1 | 3 | 10 | 36 | 205 | 1,288 | 9,282 | 67,912 | 442,283 | 2,081,443 |

- **Turcotte's I11**, 11 tau <= 3n + 2m, holds on every graph in this range.
  The slack 3n + 2m - 11 tau is at most 2 for 431 census graphs (432 with the single edge).
  It is zero only for the single edge and five graphs with (n, m, tau) = (10, 7, 4).
- **J13**, 13 tau <= 3n + 3m + c, where c counts components, also holds throughout the census.
  We call a connected graph J13-tight if 13 tau = 3n + 3m + 1. Through n = 13, exactly the same
  six graphs are J13-tight. The tight list also includes ten graphs with (n, m, tau) = (17, 13, 7).

## Status of the two inequalities as of 14 December 2026

- H. Turcotte proposed I11 for progression hypergraphs. His certificates verify I11 on C for n <= 27
  ([note, hturcotte1/Erdos-757 @ 48c36b7](https://github.com/hturcotte1/Erdos-757/blob/48c36b7990bd28510b403109d0d089aa27cad489/kb/notes/i11_conjecture.md)).
  On 13 December 2026 Pan Arabica Systems stated a Lean proof of I11 on all of C (not rebuilt by us).
  The hypotheses of `PA757.sparse_inequality` match class C
  ([PanoramicaSystems/erdos757-six-elevenths @ 8f4f3ed](https://github.com/PanoramicaSystems/erdos757-six-elevenths/tree/8f4f3ed635f7b1f996ab4d9cc7864fc12bce25f1)).
- We announced the conjecture J13 for linear F7-free 3-graphs on 7 December 2026
  ([release v1.6.0](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.6.0), 23:21 UTC).
  R. Iqbal proves J13 in Lean on linear F7-free 3-graphs with no 3-regular subconfiguration
  ([commit 00d4e4a](https://github.com/abdulrahimiqbal/verified-world-records/tree/00d4e4acac99c86358b61959a5b7b0019b10a453/examples/erdos757_5b_seven_thirteenths)).
  We [replayed that proof independently](https://github.com/fortunto2/discovery-lab-results/tree/main/results/5b-verify-iqbal-7-13)
  ([v1.7.0](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.7.0)).
  The clean build used only standard axioms. We ran `leanchecker` on every module and checked the proof with a second kernel.
  Iqbal's hypotheses hold for C. A 3-regular subconfiguration on k vertices has k edges, which sparsity forbids.

## Files

| path | content |
|---|---|
| `census/mMM.jsonl.gz` | One JSON object per graph with m = MM edges. Fields are `n`, `m`, `tau`, `free`, `maxwit`, `edges` (lists of three distinct integers on vertices 0..n-1). |
| `tight/tight_in_c.jsonl` | The 16 known connected J13-tight graphs in C. Fields are `n`, `m`, `edges`. |
| `empty_cells.json` | Six empty (n, m, tau) cells for connected graphs in C. They are (14,7,5), (16,9,6), (17,8,6), (18,12,7), (19,11,7), (20,10,7). |
| `counts.json` | Graphs per n and per m, graphs with I11 slack <= 2 per n, tight graphs per (n, m). |
| `check_census.py` | Independent record check using Python >= 3.10, NumPy and pynauty. |
| `complete_census.py` | Completeness check against nauty's `genbg`. |
| `SHA256SUMS` | Checksums of every other file. |

The fields `n`, `m`, `tau`, `free` and `maxwit` must be JSON integers.
A transversal meets every edge. Its minimum possible size is `tau`.
The field `free` counts vertices in no minimum transversal.
For a pair {a, b} of vertices in no common edge, count vertices u outside {a, b} that lie in some minimum
transversal. Count u only if no minimum transversal contains both u and a, and none contains both u and b.
The field `maxwit` is the maximum of this count over all such pairs.
Vertex labels are arbitrary. Each isomorphism class has one representative.

## How it was made

Starting from the single edge, we added one edge at a time on 0, 1 or 2 new vertices.
We kept only children in C. We checked for F7 through the new edge and tested sparsity on edge sets containing it.
A canonical form based on colour refinement and individualisation removed isomorphic copies.
We used the Rust crate `j13nn`, module `domain::census`, commit 531324e0df81b68e4e9ac6263fea8c1023038b46.
Generation through n = 12 took 30 s on one core. The n = 13 run took about 14 h at background priority.
An earlier, separate Python implementation gave the same graph counts and the same multisets of
(n, tau, free, maxwit) at every level through n = 11.

## How it was checked, independently of the generator

Neither script shares code with `j13nn`. Both use nauty (B. McKay and A. Piperno).

1. `check_census.py DIR` checks that 5 <= n <= 13 and m matches the file name and the number of edges.
   The edges must be distinct triples covering exactly 0..n-1. The script checks connectivity, linearity,
   F7-freeness and sparsity over all 2^m edge sets. It recomputes tau, free and maxwit over all 2^n vertex sets.
   It tests I11 and J13 and checks the equality cases of each. It computes a nauty canonical certificate
   for each vertex-edge incidence graph with pynauty 2.8.8.1.
   The full run checked all 2,602,463 graphs in 16 min on 3 cores. It found 0 failing graphs and 0 duplicate certificates.
   In full mode the counts by n and by m matched both complete tables in `counts.json`.
   With `--max-m` the script compares only the selected counts by m. Full mode also prints joint (n, m) counts.
   The tight list has one (3, 1), five (10, 7) and ten (17, 13) graphs, as in `counts.json`.
   All 16 are connected, in C, J13-tight and pairwise non-isomorphic. In full mode the script checks that
   both census equality sets match the five (10, 7) certificates in the tight list.
2. `complete_census.py DIR NMIN NMAX` uses `genbg` (nauty 2.8.9) to enumerate connected linear 3-graphs
   with m <= n - 2 edges. For each n from 5 through 13 the range is floor(n/2) <= m <= n - 2.
   Connectivity gives n <= 2m + 1. Sparsity gives the upper bound on m. The single edge is separate.
   In the bipartite incidence graph, each edge node has degree 3 and no two edge nodes share two neighbours.
   For n = 5..13, `genbg` gave 1, 2, 6, 13, 80, 586, 7,373, 128,079 and 2,791,392 connected linear
   3-graphs with m <= n - 2 edges, respectively. After filtering for C, the certificate sets matched
   the census for every (n, m) in this range. The n = 11..13 run took 14 min on 3 cores.

On altered copies, the checks detected a relabelled duplicate, a changed tau, an empty tight file
and an edge with four entries, `[0,1,2,0]`. The record check rejected `true` for tau.
In full mode it rejected extra keys in both `by_m` and `by_n`.

## Inputs

| input | source | how checked |
|---|---|---|
| census graphs and their tau, free, maxwit | our generator (j13nn 531324e) | recomputed by `check_census.py` by brute force |
| completeness | our generator | `complete_census.py` against nauty `genbg`, 5 <= n <= 13 |
| isomorphism classes | our canonical form | nauty certificates (pynauty 2.8.8.1) |
| nauty, `genbg` | B. McKay and A. Piperno, nauty 2.8.9 | trusted, unchecked |
| ten (17, 13, 7) tight graphs | our J13 announcement (v1.6.0) | class C and tau recomputed by brute force (2^17 sets) |
| six empty cells (n >= 14) | separate exhaustive searches of ours | computed once without an independent check |

## Not covered

The census and the classification of equality cases stop at 13 vertices.
We did not independently recheck the six empty cells for 14 <= n <= 20.
We did not rebuild the Lean proof of I11 by Pan Arabica Systems.

## Reproduce

Use Python >= 3.10. The completeness check also needs nauty's `genbg`.

```bash
sha256sum -c SHA256SUMS
python3 -m pip install numpy pynauty
python3 check_census.py . --jobs 4              # use --max-m 9 for a quick run
python3 complete_census.py . 5 13 --genbg genbg # needs nauty's genbg on PATH
```

## Credit and provenance

Rustam Salavatov (SuperDuperAI) produced the data, checks and text with AI agents under his direction
(Claude, Anthropic, and GPT-6.3 Astra, OpenAI). I11 is H. Turcotte's. J13 is ours.
The data use CC BY 4.0 and the scripts use MIT.
