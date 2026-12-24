# 5b: Equality cases of Ouahchi's inequality 15τ ≤ 3n + 4m + 2c

| | |
|---|---|
| **Kind** | theorem, ours, on top of A. Ouahchi's inequality; computer-assisted |
| **Statement** | For linear F7-free 3-graphs, the connected equality cases of 15τ ≤ 3n + 4m + 2c are exactly the trees built from **16 primitive graphs** (the single edge, five with (n, m, τ) = (10, 7, 4), ten with (17, 13, 7)) by edges that join three parts. |
| **Corollary** | A connected sparse graph in the class has 13τ = 3n + 3m + 1 if and only if it is one of the 16. |
| **Status on Tao's page** | Structure behind the [5b](https://teorth.github.io/optimizationproblems/constants/5b.html) lower bound 8/15. No new bound. |
| **Paper** | [10.5281/zenodo.25585020](https://doi.org/10.5281/zenodo.25585020) |
| **Whose inequality** | [A. Ouahchi](https://github.com/aminouahchiao-lab/erdos757-eight-fifteenths/tree/c7e4f6785ac09c1636f9aaa63546f5990e16d8a7), with a Lean proof. He listed the equality cases with at most 10 vertices. |

## Verify

```bash
results/5b-equality-ouahchi/verify.sh
```

Needs `uv`, Python >= 3.10 and nauty's `genbg` (`brew install nauty`, `apt install nauty`). It recomputes the closed list from three starting graphs and compares it with `primitives.jsonl`,
tests the program against direct computation, compares the equality cases with n ≤ 13 with our census of sparse graphs, and checks
all 31,742 connected graphs of the class with 3 ≤ n ≤ 11, sparse or not.

## Inputs

| input | source | how we checked it |
|---|---|---|
| 15τ ≤ 3n + 4m + 2c | A. Ouahchi, Lean theorem `main_ineq` in [Solution.lean](https://github.com/aminouahchiao-lab/erdos757-eight-fifteenths/blob/c7e4f6785ac09c1636f9aaa63546f5990e16d8a7/Solution.lean) (n counts covered vertices; an isolated one adds 5 to the right side) | [our replay](../5b-verify-ouahchi-8-15) |
| 11τ ≤ 3n + 2m on sparse graphs (corollary only) | proposed by H. Turcotte, Lean theorem `sparse_inequality` in [Formal757.lean](https://github.com/PanoramicaSystems/erdos757-six-elevenths/blob/8f4f3ed635f7b1f996ab4d9cc7864fc12bce25f1/Formal757.lean) by Pan Arabica Systems | our replay, [erdos-757-sidon45 v1.10.0](https://github.com/fortunto2/erdos-757-sidon45/releases/tag/v1.10.0) |
| census of sparse graphs with n ≤ 13 | [ours](../5b-census-class-c) | its own `verify.sh` |
| nauty (`genbg`, and canonical forms through pynauty 2.8.8.1) | B. McKay and A. Piperno | trusted, unchecked |

## Not covered

The case analysis that reduces the problem to the three operations is a written proof, read by AI reviewers only. It is not formalized.
