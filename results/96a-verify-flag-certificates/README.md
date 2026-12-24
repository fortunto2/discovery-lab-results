# 96a: exact recomputation of six order-6 flag-algebra certificates (Caccetta–Häggkvist, directed triangle)

| | |
|---|---|
| **Kind** | independent check of other people's results: the arithmetic of six published certificates, recomputed by a separately written program |
| **Results checked** | six upper bounds on [Tao's page 96a](https://teorth.github.io/optimizationproblems/constants/96a.html), by C. Xiang (two), N. Tiruviluamala (two), D. Wright and Sonny; the smallest is C₉₆ ≤ 0.338396 [Tir2026-96a-v2] |
| **Our result** | all six pass: 0 violations in 6,583 rows each; for the five certificates whose authors print the maxima, ours agree to the digits printed |
| **Conditional on** | the cited theorems and the papers' reductions, listed under Inputs; we check the finite computation only |
| **Date** | computed 18–19 Dec 2026, published 25 Dec 2026 |
| **Status on Tao's page** | the six rows carry the asterisk, which is the maintainers' mark |

## What was recomputed

A certificate gives an affine function F(c, H) for each of the 6,583 triangle-free oriented graphs H on six vertices. If
F(c\*, H) < 0 and the slope F′(H) < 0 for every H, the flag-algebra argument of [Xia2026b] gives C₉₆ < c\*. The program
prints the largest F and the largest slope as exact fractions.

| Row | c\* | max F(c\*, H) | at H | max F′(H) | at H |
|---|---|---:|---:|---:|---:|
| [Xia2026b], CKLS | 677/2000 = 0.3385 | −715532298805654727/720000000000000000 | 3408 | −545234465099377/18000000000000 | 2379 |
| [Xia2026b], CSS | 3387/10000 = 0.3387 | −1794753040121893757/1800000000000000000 | 3408 | −890250329278387/40000000000000 | 2342 |
| [Tir2026-96a] | 423/1250 = 0.3384 | −2415381652038943/150000000000000000 | 5372 | −4999999999969/360000000000000 | 4921 |
| [NW2026-96ab] | 845999/2500000 = 0.3383996 | −388541/3000000000000000000 | 1520 | −4999999999969/360000000000000 | 4921 |
| [Son2026-96a] | 3383991/10000000 = 0.3383991 | −45148952282122991/112500000000000000000 | 6557 | −69300759417/1600000000000 | 2379 |
| [Tir2026-96a-v2] | 84599/250000 = 0.338396 | −11707705766366917/3750000000000000000 | 2423 | −31112954111/22500000000000 | 6549 |

The [NW2026-96ab] margin, about 1.3·10⁻¹³, is the smallest of the six. It is an exact fraction, so it is a pass.

## How

The Rust program was written from the TeX source of [Xia2026b] and the certificate files. The authors' verifiers were
not read or run. It enumerates the triangle-free oriented graphs on 3 to 6 vertices (6, 32, 317, 6,583) and every rooted
family itself, matches the published basis to its own classes one to one, counts the flag densities the certificates
need over all 720 vertex orders, and rebuilds F(c, H) from the integer data. The 43 semidefinite blocks are given by
triangular factors, so they are positive semidefinite by construction; each listed feedback-arc cone (at most 242) is
checked by an exact AM–GM inequality, and an unlisted one is zero. Integers are `i128` with overflow checks and
`BigInt`, and there is no floating point or tolerance.

Errors planted in the tests are rejected: one scaled Cholesky entry, removed out-regularity multipliers, a missing basis
row, a repeated cone, a cone index beyond 64 bits, a repeated block name, an inflated cone multiplier μ, an unknown term
name, malformed options, and five of the certificates run at a c below what they support.

## Verify

```bash
results/96a-verify-flag-certificates/verify.sh   # ~1 min plus the first build; fetches about 1.5 MB
```

One certificate by hand, in this folder: `cargo run --release -- --basis BASIS.json.gz --cert CERT.json.gz [--c P/Q]`.
Exit 0 is PASS, 1 a failed inequality, 2 bad input. Without `--c` the threshold is the one the certificate declares, as
in `verify.sh`; with `--c` a PASS holds for the supplied threshold only. One certificate takes a few seconds on a
laptop.

## Inputs

| input | source | how we checked it |
|---|---|---|
| graph basis, two certificates | [xccElephant/caccetta-haggkvist-f6 @ 9e7d378](https://github.com/xccElephant/caccetta-haggkvist-f6/tree/9e7d378a9abc53816c71663adf40506f0a810d36) | sha256; basis matched one to one with our own enumeration |
| certificate [Tir2026-96a] | [theslyprofessor/caccetta-haggkvist-c96a @ 9fe1c32](https://github.com/theslyprofessor/caccetta-haggkvist-c96a/tree/9fe1c325f1efee17faaf3cd1c4adaeb6e888c052) | sha256 |
| certificate [NW2026-96ab] | rebuilt by `overlay.py` from [Tir2026-96a] as [Wright's README](https://github.com/d3lefts/d3lefts/tree/ce16e06e94443f65bdc5c46d9162d841ff5aed44/research/optimization-constants/2026-12-16/96a-refinement) describes: one multiplier (index 162) + 21081833867, new c | sha256 of the JSON we built |
| certificate [Son2026-96a] | [SonnyChecksIn/caccetta-haggkvist-96a-ub @ d2355ba](https://github.com/SonnyChecksIn/caccetta-haggkvist-96a-ub/tree/d2355ba65ec856388fe1fb38408f588676f97e02) | sha256 |
| certificate [Tir2026-96a-v2] | [theslyprofessor/opt-certs-2026-12 @ 0591637](https://github.com/theslyprofessor/opt-certs-2026-12/tree/059163751e408b5b9ebebb0ce750ddda023480d0/C_96a_v2) | sha256 |
| feedback-arc bounds [CKLS2015] (β ≤ 0.8616γ) and [CSS2008] (β ≤ γ) | published | trusted, unchecked |
| flag-algebra framework, finite-to-limit reduction [HKN2017], soundness of each inequality family of [Xia2026b] | published / preprint | trusted, unchecked |

## Reading of the certificate format

The paper defines the inequalities and leaves parts of the file layout open. We inferred four conventions. Supporting
evidence: the maxima match the digits, and the graph indices, that three authors print for five certificates. The authors
have not confirmed the conventions.

1. Flat arrays follow the order of the supplied basis, with roots in the first slots. `lin_f6_nz` holds `[index, weight]`
   in family order λ, β, V, T, four-root sinks by ascending type, five-root sinks in F₄ order. The out-regularity term
   enters as +b·(α − c).
2. Lifted names: `ind4_q` is the sink-first construction on F₃[q]; a bare `ind3_t` sums over all its F₄ flags; a `g`
   suffix selects one flag.
3. In `cond3_tX_TN_hY_mM` each set bit j − 1 of M requires an arc to the new vertex from at least one root in the subset
   j, and these requirements are intersected. The size N and the membership of h are checked for each listed term. The masks
   therefore also give unions of root out-neighbourhoods, which the paper's wording ("non-empty intersection") does not
   clearly cover; its argument for the conditional inequality applies to any set T that contains h. R(T) is read as every
   flag outside T that some vertex of T can reach.
4. Cones are `[index, p, w, μ]`, group 2 in the order V, T, λ, β, then group 3 by ascending four-root sink type; β
   multiplies p only. Certificates may list a subset, and an unlisted cone is zero.

## Not covered

The proofs of the cited theorems and of the reductions in [Xia2026b]; the row [NW2026-96a] (0.33841), whose certificate we
did not fetch; the Lean row [Hou2026-96a]. The maxima of the two [Xia2026b] runs sit at graphs that do not involve the
five-root sink terms, so agreement there says nothing about those terms.

## AI use

The program was written by GPT-6.3 Astra (OpenAI), extended and reviewed by Claude (Anthropic) agents, and refereed by a
separate GPT-6.3 Astra session, under R. Salavatov's direction. This is an agent-run check: we make no claim of
line-by-line verification by a human expert. R. Salavatov holds no bound on page 96a. On page 45a, N. Tiruviluamala and
D. Wright have extended a bound of R. Salavatov's. Licence: MIT, as the repository.

[Xia2026b]: https://doi.org/10.5281/zenodo.24792731
[Tir2026-96a]: https://github.com/teorth/optimizationproblems/pull/991
[NW2026-96a]: https://github.com/teorth/optimizationproblems/pull/979
[NW2026-96ab]: https://github.com/teorth/optimizationproblems/pull/998
[Son2026-96a]: https://github.com/teorth/optimizationproblems/pull/1176
[Tir2026-96a-v2]: https://github.com/teorth/optimizationproblems/pull/1228
[Hou2026-96a]: https://github.com/teorth/optimizationproblems/pull/1431
[CKLS2015]: https://doi.org/10.13001/1081-3810.1947
[CSS2008]: https://doi.org/10.1007/s00493-008-2331-z
[HKN2017]: https://doi.org/10.1007/s00493-015-2662-5
