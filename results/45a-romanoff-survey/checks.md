# Finite arithmetic checks · 15 December 2026

[Run the verifier](README.md#reproduce) with assertions enabled. Success includes reproducing the two printed discrepancies. The local replay took 44.93 s with the executable and seven pinned manifests already available.

| Rows | Computation | Result |
|---|---|---|
| U04 | Unit residues modulo 23205, order 24, φ = 9216 | First four bins 0, 48, 720, 320 |
| A02 | 48 distinct classes × 24 exponents | No prime exceptions. Minimality and completeness are separate claims. |
| F14 | Prime sieve through 10⁸ followed by unions of translates by 0, 1, 3, 34, 987, 75025, 14930352 | Five terms miss 12877723, 13445485 and 14542811. Six terms cover every integer in [2,10^8]. |
| U20–21, B3d, B5d, B6d, B7d, B10d | Trial division, distinctness, modular orders and period constraints in [project.rs](checks/src/project.rs) | Prime counts by manifest below |
| L08–09 | [ESP period 24](checks/src/esp.rs) | 16401 masks, 144 empty classes, downward sum 0.107888582032473464 |

| Manifest | Primes |
|---|---:|
| cert_b2_sc.json | 1520 |
| cert_b2_sota.json | 10524 |
| cert_b3.json | 1518 |
| cert_b5.json | 1523 |
| cert_b6.json | 1522 |
| cert_b7.json | 1523 |
| cert_b10.json | 1520 |

## A05

[Sun–Le, p. 183](https://www.impan.pl/shop/en/publication/transaction/download/product/83066) repeat Sun's 2000 values A = 47867742232066880047611079 and M = 66483034025018711639862527490. Sun gives the corrected modulus 66483084961588510124010691590 in [Groups and Combinatorial Number Theory, arXiv:math/0411289v1 (2004), p. 7](https://arxiv.org/pdf/math/0411289v1#page=7). Bell, Lawson, Pritchard and Yasaki identify the error and give the correction in [On locally infinite Cayley graphs of the integers, arXiv:1711.00809v1, 2 November 2017, p. 12, footnote 1](https://arxiv.org/pdf/1711.00809v1#page=12). They retain the footnote in [v2, p. 8](https://arxiv.org/pdf/1711.00809v2#page=8). Later discussion appears in [#171264](https://github.com/lefttosolve2/open-math-agents/issues/171264) and [#171410](https://github.com/lefttosolve2/open-math-agents/issues/171410).

The second term already fails. A + M − 2⁹ = 66530901767250778519910138057 is prime (SymPy `isprime`).

[The Lucas certificate](checks/a05c.py) proves p = 2193987990567849550995511018217 prime and checks p + 32 = A + 33M. [The coverage check](checks/a05b.py) finds a common odd divisor for both signs of the corrected class at every exponent modulo 720. Equality with a power of that divisor needs a separate argument.

## ESP inputs and rounding

Only the [2014 preprint](https://www.mathematik.uni-rostock.de/storages/uni-rostock/Alle_MNF/Mathematik/Struktur/Lehrstuehle/Algebra/papers/Rom6k.pdf) was checked. For L08–09 the divisors 1, 2, 3, 4, 6, 8, 12, 24 use Table 1 upper sums 1.01609, 1.04568, 1.02545, 1.06517, 1.08269, 1.06864, 1.12771, 1.14370. Include ordered pairs with equal residues and round each weighted contribution down to a multiple of 10⁻¹⁸. These sums, the Chen–Sun tail estimate (ESP Lemma 1, 2.7961 log D / D), the other analytic lemmas, the [upper input](https://doi.org/10.5281/zenodo.25206022) C₂ = 0.66016181584686958 and 0.693147180559945309 < log 2 < 0.693147180559945310 are trusted, unchecked.

For M09–10 and M16 only exponent 1 survives modulo 240. The first moment is 0.018480720564067698…, below 0.018481. Assuming c = 0.15705, uniqueness exceeds 0.015578323399480 and support exceeds 0.017029521981774. For M = 2²⁴⁰ − 1, C₃(M) multiplies (q−1)/(q−2) over prime divisors of M. The printed product gives 1.15706139. [Using unrounded coefficients](checks/m16_m09.py) gives 1.157006 at C₁ = 7.8209 and about 1.160602 at 8. ESP's upper sum 1.0991 and the high-precision twin-prime constant are trusted, unchecked. [The finite subsum](checks/m16_Slower.py) proves S ≥ 1.09352 using 1, primes below 3000000 and distinct prime pairs below 20000, excluding primes dividing M.

## Link audit

All 96 distinct bibliography URLs occur in the rebuilt PDF's link annotations. F05 links to the [journal issue](https://actamath.cjoe.ac.cn/Jwk_sxxb_cn/CN/Y2024/V67/I2). This comparison checks link inclusion only.
