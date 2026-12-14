#!/usr/bin/env bash
# Independent check of A. LaVerdi's C45 < 0.48935468 (cert_r8.json @ fbfaaf3b). Our code only; his scripts are not run.
# ~5 min. Needs: python3 with numpy (brute force step), cargo, curl.
source "$(dirname "$0")/../../lib/common.sh"
U=upstream/romanoff-c45
need_upstream $U bd9add2d05a32980e1ed085638e56b77d14b97b8
need python3 cargo curl
python3 -c "import numpy" 2>/dev/null || { echo "missing: numpy (brute.py)" >&2; exit 2; }
W="$ROOT/work/45a-verify-laverdi"; mkdir -p "$W"
K="$ROOT/$U/checks/laverdi-r8"

echo "== 1. the certificate, pinned by commit and sha256"
fetch https://raw.githubusercontent.com/alexanderlvdi/verified-results/fbfaaf3b7cd3bfb419db6e7885b531a00d528b8b/23-romanoff-constant-c45/cert_r8.json \
      23a0494df7889f1dc5489b0f7811761959503c18a2ea07d10503ccc79d4bad26 "$W/cert_r8.json"
gunzip -c "$ROOT/$U/certs/c45-60/seed_histogram.txt.gz" > "$W/hist60.txt"
expect "base histogram sha256 (35-prime base of the 60-prime certificate)" "$(sha256_of "$W/hist60.txt")" faeb38402213e6d89d06a3fbc962f2192c0498075571697ab6530becd37fc046

echo "== 2. own sieve, orders and unit laws (units.py), product of the laws (romconv, Rust)"
CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$W/target}" cargo build -q --release --manifest-path "$K/romconv/Cargo.toml"
ROMCONV="${CARGO_TARGET_DIR:-$W/target}/release/romconv"
(cd "$W" && python3 -I -B "$K/units.py" cert_r8.json units.txt primes.txt > units.log 2>&1) || { tail -20 "$W/units.log"; exit 1; }
tail -3 "$W/units.log"
"$ROMCONV" 17 < "$W/units.txt" > "$W/atoms17.txt"

echo "== 3. exact rational sum over the base histogram"
python3 -I -B "$K/evalS.py" "$W/hist60.txt" "$W/atoms17.txt" 0 "$W/primes.txt" | tee "$W/evalS.txt" | tail -3
S=$(grep -oE '0\.489354[0-9]+' "$W/evalS.txt" | tail -1)
expect "S (2^17 cells per octave, rounded up to 17 digits)" "$(python3 -I -c "from decimal import Decimal as D, ROUND_CEILING as C;print(D('$S').quantize(D('1e-17'),rounding=C))")" 0.48935465445623648
expect "S below the claim 0.48935468" "$(python3 -c "from fractions import Fraction as F;print(F('$S')<F('0.48935468'))")" True

echo "== 4. brute force of the averaging rules against the definition"
python3 -I -B "$K/brute.py" > "$W/brute.txt"
expect "brute force" "$(tail -1 "$W/brute.txt")" "violations 0"
finish
