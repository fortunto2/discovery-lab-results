#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
source ../../lib/common.sh
need python3 curl
export PYTHONOPTIMIZE=0
if [[ -z ${SURVEY_BIN:-} ]]; then
  need cargo
  export CARGO_TARGET_DIR="$ROOT/work/romanoff-survey/target"
  cargo build --locked --release --manifest-path checks/Cargo.toml
  SURVEY_BIN="$CARGO_TARGET_DIR/release/survey"
fi
check() {
  local name=$1 expected=$2 output
  shift 2
  output=$("$@")
  case "$output" in
    *"$expected"*) expect "$name" "$expected" "$expected" ;;
    *) expect "$name" "$output" "$expected" ;;
  esac
}
check U04 '[0, 48, 720, 320,' "$SURVEY_BIN" U04
check A02 '48 disjoint progressions' "$SURVEY_BIN" A02
check F14 $'5: [12877723, 13445485, 14542811] total 3\n6: [] total 0' "$SURVEY_BIN" F14
check A05 'unresolved k=5 s=0 []' "$SURVEY_BIN" A05
check H $'survivors [1]\nunique e-15 15578323399480 15578323399481\nsupport e-15 17029521981774 17029521981775\nceiling e-15 18480720564067 18480720564068' "$SURVEY_BIN" H
check M16 'printed cap numerator 115706139 / 100000000' "$SURVEY_BIN" M16
check L08-L09 'floor sum e-18 107888582032473464' "$SURVEY_BIN" L
check witness 'Prime p = 2193987990567849550995511018217, p + 32 = A + 33M' python3 checks/a05c.py
check correction 'period T = 720; uncovered a (n = 2^a + p^k): 0 e.g. []; (n = -2^a + p^k): 0 e.g. []' python3 checks/a05b.py
moments=$(python3 checks/m16_m09.py)
check M09 '0.018480720564067698' echo "$moments"
check Wu 'Wu factor: 1.157006' echo "$moments"
check sieve-8 '1.160601738869' echo "$moments"
base=https://raw.githubusercontent.com/alexanderlvdi/verified-results/43d4da9349df48172f8e8ee591d86e3e241bc62e/29-generalized-romanoff-multi-base/certs
dir="$ROOT/work/romanoff-survey/certs"
while read -r sha file; do
  fetch "$base/$file" "$sha" "$dir/$file"
  name=${file:6:${#file}-11}
  expected=$(awk -v file="$file" '$2 == file {print $4}' checks.md)
  [[ $expected =~ ^[0-9]+$ ]] || { echo "Missing or invalid prime count for $file" >&2; exit 1; }
  output=$("$SURVEY_BIN" "$name" "$dir")
  echo "$output"
  actual=$(awk -v name="$name" '$1 == name && $2 ~ /^primes=[0-9]+$/ {print substr($2,8)}' <<< "$output")
  expect "$file primes" "$actual" "$expected"
done < manifests.sha256
check M16-subsum 'S >= 1.09352: True' python3 checks/m16_Slower.py
finish
