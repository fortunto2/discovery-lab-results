# 45a · Romanoff survey arithmetic

**Kind** — Computational companion to Rustam Salavatov, *Densities of primes plus sparse sequences*. Independent finite checks of cited results and an audit of printed constants.

**Statement** — Given the eight upper sums in Elsholtz and Schlage-Puchta's Table 1, the period-24 reconstruction gives a lower bound of 0.107888582032473464. For Sun's printed modulus, the progression contains the prime 2193987990567849550995511018217 plus 32. The [check log](checks.md) gives the other results and assumptions. [The catalogue](inventory.csv) uses the survey's row IDs.

**Status** — This companion adds no endpoint to [Tao's 45a ledger](https://teorth.github.io/optimizationproblems/constants/45a.html).

## Reproduce

Run `./results/45a-romanoff-survey/verify.sh` from the results repository. Use Bash, Rust with Cargo, Python 3.10+ with SymPy and mpmath, curl, and sha256sum or shasum. Cargo uses checks/Cargo.lock. The first run downloads seven JSON files into the repository's work directory. A mismatch or failed assertion exits nonzero. A successful run ends with `== all checks passed`.

Measured: fresh clone of tag `45a-romanoff-survey-v1` on one commodity Linux machine, 1.1 min (crates and JSON downloads included), peak 0.11 GB, PASS.

## Inputs

* [ESP preprint](https://www.mathematik.uni-rostock.de/storages/uni-rostock/Alle_MNF/Mathematik/Struktur/Lehrstuehle/Algebra/papers/Rom6k.pdf), Table 1 and Theorem 2. The upper sums and analytic constants listed in [checks.md](checks.md) are trusted, unchecked.
* [Habsieger–Roblot](https://www.impan.pl/shop/publication/transaction/download/product/82462), [Chen–Dai–Li](https://arxiv.org/pdf/2402.06644), [Sun–Le](https://www.impan.pl/shop/en/publication/transaction/download/product/83066) and [Xu–Chen](https://arxiv.org/pdf/2506.03631) supply the finite examples. Their parameters are transcribed in the source.
* [LaVerdi project 29](https://github.com/alexanderlvdi/verified-results/tree/43d4da9349df48172f8e8ee591d86e3e241bc62e/29-generalized-romanoff-multi-base/certs) supplies the seven manifests. [SHA-256 pins](manifests.sha256) apply on every run. Only the data files are used.

## Not covered

The scripts do not prove the analytic lemmas, reconstruct ESP's upper sums, establish the full corrected signed prime-power exclusion, replay LaVerdi's convolutions or independently verify every catalogue entry. The earlier [binary bounds paper](https://doi.org/10.5281/zenodo.25206004) and [certificate release](https://github.com/fortunto2/romanoff-c45/tree/v1.5.0) have separate checks.
