#!/usr/bin/env bash
# Erdős #757 small n: f(25) = 15 and f(27) = 16 (independent verification; Turcotte first).
# Quick mode (default, minutes): both witnesses, sha256 of the final class lists, the realisability test on every
# final class at n = 25 and n = 27, and the comparison with Turcotte's L023 classes. The enumerations themselves
# (hours on 64-80 threads, nauty) are rerun with the commands in the original README; see "Verify" in README.md.
# Needs: python3, a C++17 compiler, uv (step 4 downloads networkx, so it needs network access).
source "$(dirname "$0")/../../lib/common.sh"
U=upstream/erdos-757-sidon45
need_upstream $U 7339c782bf16837263c75c2bab241f63c5e56a5d
need python3 c++ uv
W="$ROOT/work/5b-erdos757-small-n"; mkdir -p "$W"
R="$ROOT/$U/results"

echo "== 1. witnesses: an explicit (4,5)-set with the claimed largest Sidon subset"
expect "n=25 witness" "$(python3 -I -B "$R/n25/witness_check.py" "$R/n25/witness25.json" | grep -o 'n 25 (4,5) True h [0-9]*')" "n 25 (4,5) True h 15"
expect "n=27 witness (Turcotte's C27)" "$(python3 -I -B "$R/n25/witness_check.py" "$R/n27/witness27.json" | grep -o 'n 27 (4,5) True h [0-9]*')" "n 27 (4,5) True h 16"

echo "== 2. final class lists of the enumerations (pinned)"
expect "n=27 final.txt sha256 (562 classes, run without the max-flow filter)" "$(sha256_of "$R/n27/final.txt")" d8ce37701c86b226c4b204d7ff96b37c2e64545263414a4564ac97e5d5996a80
expect "n=25 final.txt sha256 (4,568 classes, identical in two runs)" "$(sha256_of "$R/n25/final.txt")" 03e64fc69fc602847c498baa6c334bbc15d940a595912fba99cbb732fe3b198c

echo "== 3. no final class is realisable as a set of reals (exact test rt.cpp)"
c++ -O3 -std=c++17 -o "$W/rt" "$ROOT/$U/code/n23/rt.cpp"
for n in 25 27; do
  "$W/rt" "$R/n$n/final.txt" > "$W/rt-n$n.txt" 2> "$W/rt-n$n.err"
  total=$(wc -l < "$R/n$n/final.txt" | tr -d ' ')
  expect "n=$n unrealisable classes" "$(grep -c ' U ' "$W/rt-n$n.txt")" "$total"
  grep -o 'false_alarms=[0-9]*' "$W/rt-n$n.err" | head -1 | sed "s/^/   n=$n /" || true
done

echo "== 4. n = 25: Turcotte's L023 classes X_0..X_5 against ours"
(cd "$ROOT/$U/code" && PYTHONDONTWRITEBYTECODE=1 uv run -q --no-project --with networkx==3.4.2 python l023_vs_n25.py ../results/n25/turcotte-L023-X.txt ../results/n25/final.txt) > "$W/l023.txt" 2>&1 || { tail -5 "$W/l023.txt"; FAILS=$((FAILS + 1)); }
expect "L023 comparison" "$(grep -o 'RESULT EQUAL' "$W/l023.txt" | head -1)" "RESULT EQUAL"
finish
