# 45a: C₄₅ < 0.4892527 (phase events with a tighter bin enclosure)

| | |
|---|---|
| **Kind** | ours, on Tiruviluamala's #990 and Wright's #996 events and our own S2026c surrogate; only the per-bin enclosure is new |
| **Statement** | d̄({p + 2^k}) ≤ 57811966916019030028260781686030578237747017040031120541891 / 118163829334541077700024139005157455304052247541114191478784 = 0.489252652369143525… < 0.4892527 (the exact fraction is checked by verify.sh) |
| **Value** | 0.4892527 (reduction ≥ 8.991359961e-6 from S2026c = 141020067608644857/2⁵⁸) |
| **Date** | 17 Dec 2026 |
| **Status** | submitted as [Tao PR #1071](https://github.com/teorth/optimizationproblems/pull/1071) (reference [S2026e]; pending review, not yet in Tao's table) |
| **Certificate** | [romanoff-c45 v1.6.0 `certs/c45-phase`](https://github.com/fortunto2/romanoff-c45/tree/v1.6.0/certs/c45-phase) (submodule `upstream/romanoff-c45-v1.6.0` @ 4821f77), [release](https://github.com/fortunto2/romanoff-c45/releases/tag/v1.6.0) |
| **Code** | [superdupercomputer v0.1.3](https://github.com/fortunto2/superdupercomputer/tree/v0.1.3/crates/romanoff) (`cd46227`), crate `romanoff`, binary `romphase` |

## What it is

On the event of probability 4/15 where 3 and 5 leave one class mod 4, [Tir2026-45a] (N. Tiruviluamala, #990, building on
D. Wright's [NW2026-45a]) keeps the phase of 331 mod 12 and of 673 mod 48 before Jensen averaging, and [NW2026-45ab]
(D. Wright, #996) adds the event where both are active. We use the same three events and weights on our
[S2026c] surrogate. The only new part is the enclosure of the Jensen gap on each logarithmic bin. The gap uses the
(1 + 2y − |1 − 2y|)/4 form of min(1/2, y). The fine term is bounded below with one sign per bin and the coarse term
above by Cauchy–Schwarz. A simpler alternative takes the minimum at the bin endpoints.

Without the joint event the same code gives a reduction ≥ 8.698e-6. That is consistent with the bound claimed in #990
(5.829e-6) under a different enclosure; it is not a replay of their certificate.

## Verify

```bash
git submodule update --init --depth 1 upstream/romanoff-c45-v1.6.0
results/45a-romanoff-phase/verify.sh    # ~1 min with the cargo build: clones superdupercomputer v0.1.3, tests, exact fraction
```

## Inputs

| input | source | how we checked it |
|---|---|---|
| S2026c parts, atoms, κ, unit labels | romanoff-c45 v1.2.0 `certs/c45-51-profile` | sha256 pinned in the binary; exact known answer 141020067608644857/2⁵⁸ reproduced. The outward rounding of the v1.2.0 computation behind the parts is trusted here (it is checked by [45a-romanoff-upper](../45a-romanoff-upper/)) |
| events and weights | [Tir2026-45a], [NW2026-45ab] method descriptions | own derivation; activity masses sum exactly to 331·673; reviewed by a separate model |
| ord₃₃₁(2) = 30, ord₆₇₃(2) = 48, base mask laws | recomputed | brute force over residues |

## Not covered

The v1.2.0 pool computation of S2026c is not rerun here (see 45a-romanoff-upper `--full`). No formal (Lean) proof.
The checker was written by GPT-6.3 Astra from the published method descriptions (neither author's code was read or
run) and reviewed by a separate Claude Opus agent; it has not been verified line by line by a human expert.

[S2026c]: https://github.com/fortunto2/romanoff-c45/tree/v1.2.0/certs/c45-51-profile
[S2026e]: https://github.com/teorth/optimizationproblems/pull/1071
[Tir2026-45a]: https://github.com/teorth/optimizationproblems/pull/990
[NW2026-45a]: https://github.com/d3lefts/d3lefts/tree/2c10cea5223bed07558be949e71786132634d935/research/optimization-constants/2026-12-16/45a
[NW2026-45ab]: https://github.com/teorth/optimizationproblems/pull/996
