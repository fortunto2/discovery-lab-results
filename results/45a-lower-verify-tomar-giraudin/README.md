# 45a, lower side: replay of Tomar's and Giraudin's lower bounds for Romanoff's constant

| | |
|---|---|
| **Kind** | independent verification of others' results (not our bounds), with an input found false by L. Eriksson |
| **Statements replayed** | T. S. Tomar, [hexagon:2611.00472v2](https://hexagonmath.org/abs/2611.00472v2): d ≥ 0.110825 (modulus l₃, period 27720). D. N. Giraudin, [hexagon:2611.00515v1](https://hexagonmath.org/abs/2611.00515v1): d ≥ 0.11096505 (modulus l_E = l₃·89·127/241). Here d is the lower density of the integers p + 2^a |
| **Our result** | the arithmetic reproduces from the stated inputs: 0.1109650514647637… for l_E and 0.1108257386731… for l₃; for l_E all 43 × 96 exact partial sums equal Giraudin's file integer for integer |
| **Input note** | both certificates take R₀ < 1.93656 (attributed to Pintz) as an input. L. Eriksson ([preprint, 11 Dec 2026](https://github.com/lluiseriksson/romanoff-lower-bound-c45)) showed it is false, 1.936677367 < R₀ < 1.936832955. So the certificates do not prove 0.110825 and 0.11096505 as stated; Eriksson states that both numbers remain true as corollaries of his bound d ≥ 0.111362 |
| **Date** | 13 Dec 2026 |
| **Write-up** | replays note, [10.5281/zenodo.25156945](https://doi.org/10.5281/zenodo.25156945), section 6 |

## Verify

```bash
results/45a-lower-verify-tomar-giraudin/verify.sh    # fetch both Hexagon sources, check the four pinned data files
```

What the script checks today: the four data files our replay used, pinned by sha256: `cert_E_27720.json`
(`17cd5169…`), `partial_sums_0_822.json` (`0521d42c…`), `fac300_41e4cdd6.json` (`41e4cdd6…`),
`fac1200_fdb_af082adc.json` (`af082adc…`). Our evaluator of Tomar's Proposition 4.2 (written independently of both
authors' checkers; neither of their checkers was executed) is not released yet, so this folder reports the numbers
and the data hashes only. The evaluator will be added here, with a one-command replay, when it is published.

## Inputs (of the replayed certificates)

| input | source | status |
|---|---|---|
| R₀ < 1.93656 | Pintz, Acta Math. Hungar. 112 (2006), Lemma 2″, as quoted by Pintz–Tichy | **false** (Eriksson, 11 Dec 2026) |
| the per-class sieve constant 8, C₀ < 0.66016181584686958, bounds on log 2 | the papers, as stated | trusted, unchecked |
| primality of the factors in the factorisation tables | Giraudin's data | tested with BPSW, not proved (Tomar's checker proves it) |

## Not covered

The analytic inputs, as listed. For l₃ only the final bound was compared; the group-by-group comparison exists for l_E
alone. The l₃ run used the factorisation tables from Giraudin's deposit; Tomar's own deposit was not hashed.
