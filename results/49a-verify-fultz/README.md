# 49a: Rust re-implementation and recheck of the [FultzC492026] verifier

| | |
|---|---|
| **Kind** | independent recheck (port) of someone else's result. It shares its algorithm with Fultz's verifier, so it shows agreement, not an independent proof; the brute-force cross-checks on small families are the only algorithmically independent part |
| **Result rechecked** | M. Fultz, [FultzC492026]: the 3-sunflower-free capacity satisfies C₄₉ > 1.570435863839853*, from a 26-point block of 105,486 sets extending G. Du's block [DuC492026] |
| **Our result** | reproduces 105,486 distinct sets, Sperner and strongly 3-sunflower-free; port counts (16010, 26421, 26421, 36634); a two-copy join count of 5,350,973,410 (from the port counts) with no nonconstant equal-intersection triple; ρ(M)^{1/24} = 1.570435863839853484823470704518… > 1.570435863839853 exactly |
| **Date** | 14 Dec 2026 |
| **Status on Tao's page** | [49a](https://teorth.github.io/optimizationproblems/constants/49a.html) row [FultzC492026] (PR #758, merged), asterisk kept: this check is agent-run and not offered toward clearing it. Our recheck is cited on the page as [Sal2026r] ([PR #797](https://github.com/teorth/optimizationproblems/pull/797), merged 14 Dec 2026, merge commit `71cd594`) |
| **Their original** | [fitchmultz/c49a-sunflower-capacity @ 313ca12](https://github.com/fitchmultz/c49a-sunflower-capacity/tree/313ca1236facb932f250767ff0053792955f41f3) (`verify_uncompressed.py`); Du's block at [math-optimization-problems/c49a-sunflower-capacity @ b5b9c627](https://github.com/math-optimization-problems/c49a-sunflower-capacity/tree/b5b9c627d75096ccbfd5288ec94977cd78437add) |
| **Licence** | CC BY-NC-SA 4.0 (this folder only), as an adaptation of Fultz's repository; full text in `LICENSE` |

## What is ported, what is added

Ported from Fultz's verifier: the input lists X, E1, E2, H and the ten added sets (`src/data.rs`, copied); the expansion,
the trie walk over the bit patterns 000, 001, 010, 100, 111 and the two-block join count; the exact integer check of
q^24 < ρ. The expected values in the tests (105,486 sets, the port matrix, 5,350,973,410) are his. The verifier was read,
not run; the Lean proof was not read.

Added: a 30-digit exact floor of the rate; brute-force cross-checks of the walk (200 random families, O(n³) brute force)
and of the join count (4,000 random families against explicit joins); negative controls (a strict superset of a
member, the full set and the empty set are rejected; `--q 2.0` gives `verdict FAIL`, exit 1); a strict CLI (exit 0
PASS, 1 FAIL, 2 bad options or input, fixed by an integration test); the block of [DuC492026] as described in Fultz's
note, rebuilt by the same code (105,476 sets, ports (16008, 26417, 26417, 36634), as on the page).

## Verify

```bash
results/49a-verify-fultz/verify.sh     # cargo test --release, then check --q 1.570435863839853 (verdict PASS, exit 0)
```

Or by hand in this folder: `cargo test --release` and `cargo run --release -- check --q 1.570435863839853`. The check
takes about 3 s on one commodity macOS machine (10 threads), compilation excluded.

## Inputs

| input | source | how we checked it |
|---|---|---|
| the block (X, E1, E2, H, ten added sets) | Fultz's verifier @ 313ca12 | copied; Sperner and strongly 3-sunflower-free rechecked by the ported walk, the walk itself checked against brute force on small families |
| H, the 121-set family of [Cla2026] | as listed in Fultz's verifier | strongly sunflower-free on its own (test) |
| gluing lemma, [DEGKM1997] Lemma 4.4 | published | trusted, unchecked; every strongly sunflower-free family in the random sample had a clean join, which is consistent with it but does not check it |
| chain formulas beyond two blocks, the step from chain size to capacity | Fultz's note | trusted, unchecked |
| Fultz's finite certificate (45 squarings at n = 24·2^45 + 2) and his choice of ports (650 port pairs) | Fultz's note and verifier | not checked here |

## Not covered

The inequality is verified for the limiting transfer-matrix rate only, not its implication for capacity or the finite
certificate. This is a check of the computation, not a claim on the row.

Written by Claude Opus 5.5 (Anthropic) agents directed by R. Salavatov, who checked the references; audited by further
Claude sessions and by GPT-6.3 Astra (OpenAI); not reviewed by a human mathematician. The author has no connection with
the authors of [FultzC492026] or [DuC492026].
