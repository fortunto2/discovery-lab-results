#!/usr/bin/env bash
# Independent check of InfinitySpeed's C45 < 0.489355130049283 (Giraudin's Lemma 2 on our 35-prime base histogram,
# all odd primes < 10^6). Our code, published with the replays note (Zenodo 10.5281/zenodo.25156945, anc.zip).
# Quick (default): known-answer control with the 25 cluster primes of the 60-prime certificate.
# --full: all 78,462 non-base odd primes below 10^6.
# Needs: python3, a C++17 compiler, curl, unzip.
source "$(dirname "$0")/../../lib/common.sh"
U=upstream/romanoff-c45
need_upstream $U bd9add2d05a32980e1ed085638e56b77d14b97b8
need python3 c++ curl unzip
W="$ROOT/work/45a-verify-infinityspeed"; mkdir -p "$W"

echo "== 1. our check code (Zenodo anc.zip) and the base histogram, pinned by sha256"
fetch https://zenodo.org/api/records/25156945/files/anc.zip/content \
      be73f20b7b3d98d497d5101788d04c1963a487508735427f91a28463fd8fa871 "$W/anc.zip"
unzip -oq "$W/anc.zip" -d "$W"
A="$W/anc/infinityspeed"
gunzip -c "$ROOT/$U/certs/c45-60/seed_histogram.txt.gz" > "$W/hist60.txt"
expect "base histogram sha256" "$(sha256_of "$W/hist60.txt")" faeb38402213e6d89d06a3fbc962f2192c0498075571697ab6530becd37fc046
c++ -std=c++17 -O3 "$A/law.cpp" -o "$W/law"

echo "== 2. known answer: base + the 25 cluster primes must give the certified 60-prime value"
"$W/law" 0 17 "$A/cl25.txt" > "$W/atoms_cl25.txt"
python3 -I "$A/evalS.py" "$W/hist60.txt" "$W/atoms_cl25.txt" 0 "$A/cl25.txt" > "$W/eval_cl25.txt"
S0=$(grep -oE '0\.4894393[0-9]+' "$W/eval_cl25.txt" | head -1)
expect "control S (published exact 0.48943934150033801..., grid rounds up)" "${S0:0:19}" 0.48943934150034067

if [ "${1:-}" = "--full" ]; then
  echo "== 3. all odd primes below 10^6 outside the base"
  "$W/law" 1000000 17 > "$W/atoms_1e6.txt"
  python3 -I "$A/evalS.py" "$W/hist60.txt" "$W/atoms_1e6.txt" 1000000 > "$W/eval_1e6.txt"
  S=$(grep -oE '0\.4893551[0-9]+' "$W/eval_1e6.txt" | head -1)
  expect "S (own law, 80,308 atoms)" "${S:0:19}" 0.48935511642713151
  expect "S below the claim 0.489355130049283" "$(python3 -c "from fractions import Fraction as F;print(F('$S')<F('0.489355130049283'))")" True
fi
expect "Lemma 2 brute force (5 configurations x 4 values of lambda)" "$(python3 -I "$A/lemma2_brute.py" | tail -1)" "violations 0"
finish
