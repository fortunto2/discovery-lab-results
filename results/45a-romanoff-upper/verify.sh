#!/usr/bin/env bash
# C45 < 0.48926165 (ours). Quick mode (default, ~1 min with the cargo build): stored histograms, known answers, brute force of the lemma,
# exact sum of the certified parts. --full (~1 h, one core, 45 MB download): re-evaluates the 400-unit bound.
# Needs: python3 3.10+ with numpy (step 3), cargo (Rust), curl.
source "$(dirname "$0")/../../lib/common.sh"
U=upstream/romanoff-c45
need_upstream $U bd9add2d05a32980e1ed085638e56b77d14b97b8
need python3 cargo curl
python3 -c "import numpy" 2>/dev/null || { echo "missing: numpy (brute_profile.py)" >&2; exit 2; }
W="$ROOT/work/45a-romanoff-upper"; mkdir -p "$W"
C="$ROOT/$U"

echo "== 1. stored base histograms (51, 52, 54, 60 primes) against their certificates"
(cd "$C" && ./verify.sh --stored) > "$W/stored.txt" 2>&1 || { tail -20 "$W/stored.txt"; exit 1; }
grep '^proved:' "$W/stored.txt"
expect "stored certificates proved" "$(grep -c '^proved: upper density <' "$W/stored.txt")" 4

echo "== 2. evaluator known answer"
rm -rf "$W/profconv"; cp -R "$C/profile/profconv" "$W/profconv"   # build from a copy: cargo writes Cargo.lock next to the manifest
CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$W/target}" cargo build -q --release --manifest-path "$W/profconv/Cargo.toml"
PROFCONV="${CARGO_TARGET_DIR:-$W/target}/release/profconv"
"$PROFCONV" check | tee "$W/check.txt"
expect "profconv known answer 6.4/17" "$(python3 -I -c "import json;d=json.load(open('$W/check.txt'));print(d['S']>=d['want'] and d['S']-d['want']<1e-14)")" True

echo "== 3. brute force of the exact-profile lemma (exact <= profile <= Jensen)"
python3 -I -B "$C/profile/brute_profile.py" > "$W/brute.txt" 2>&1 || { tail -20 "$W/brute.txt"; exit 1; }
expect "brute force violations" "$(tail -1 "$W/brute.txt")" "violations 0"

echo "== 4. the bound from the certified parts (exact rationals)"
S=$(python3 -I - "$C/certs/c45-51-profile/result.json" <<'PY'
import json, sys
from fractions import Fraction as F
d = json.load(open(sys.argv[1]))
r = d["runs"]["vec_400"]
s = F(1, 2) - F(r["a"]) / 2 + F(r["b"])          # the parts are binary floats, exact as Fractions
assert s == F(r["S_exact_of_parts"]), s
assert s == F(141020067608644857, 2**58), s
assert s < F(48926165, 10**8)
print(f"{float(s):.14f}")
PY
)
expect "S (vec_400)" "$S" "0.48926164372911"

if [ "${1:-}" = "--full" ]; then
  echo "== 5. full re-evaluation of the 400-unit bound (~1 h)"
  fetch https://github.com/fortunto2/romanoff-c45/releases/download/v1.2.0/c45-51-profile-pcells.bin \
        022fa527dc14e170cf1e1148496ca150962797d0390f0ac7608ad5b02bf7d224 "$W/pcells.bin"
  P="$C/certs/c45-51-profile"
  gunzip -c "$P/atoms_rest400_17.txt.gz" > "$W/atoms_rest400_17.txt"
  # profconv job takes kappa as a value (first line of kappa.txt); the v1.2.0 README passed the file name, fixed on main in 06368f8.
  (cd "$W" && "$PROFCONV" job pcells.bin 0 1088673 "$P/vec_400.txt" atoms_rest400_17.txt "$(head -1 "$P/kappa.txt")" 12 8 > parts.json)
  S2=$(python3 -I -c "import json;from fractions import Fraction as F;d=json.load(open('$W/parts.json'));s=F(1,2)-F(d['a'])/2+F(d['b']);print(f'{float(s):.14f}', s<F(48926165,10**8))")
  expect "S re-evaluated" "$S2" "0.48926164372911 True"
fi
finish
