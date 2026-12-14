# Shared helpers for every results/<id>/verify.sh. Source it; do not run it.
#   fetch URL SHA256 DEST        download once, stop unless the sha256 matches
#   need_upstream PATH COMMIT    init the pinned submodule (depth 1) and stop unless HEAD == COMMIT
#   need CMD...                  stop with a clear message if a tool is missing
#   expect NAME GOT WANT         compare two strings, print PASS/FAIL, remember failures
#   finish                       exit 1 if any expect failed
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FAILS=0

sha256_of() {
  if command -v sha256sum >/dev/null; then sha256sum "$1" | cut -d' ' -f1; else shasum -a 256 "$1" | cut -d' ' -f1; fi
}

fetch() {
  local url=$1 sha=$2 dest=$3
  mkdir -p "$(dirname "$dest")"
  [ -s "$dest" ] || curl -sfL --retry 3 -o "$dest" "$url"
  local got; got=$(sha256_of "$dest")
  if [ "$got" != "$sha" ]; then
    echo "FAIL sha256 $dest: got $got, pinned $sha" >&2; exit 1
  fi
  echo "ok   sha256 $(basename "$dest") ${sha:0:12}…"
}

need_upstream() {
  local path=$1 commit=$2
  if [ ! -e "$ROOT/$path/.git" ]; then
    git -C "$ROOT" submodule update --init --depth 1 "$path"
  fi
  local head; head=$(git -C "$ROOT/$path" rev-parse HEAD)
  if [ "$head" != "$commit" ]; then
    echo "FAIL $path is at $head, this result pins $commit" >&2; exit 1
  fi
  local st; st=$(git -C "$ROOT/$path" status --porcelain --untracked-files=no) || { echo "FAIL git status in $path" >&2; exit 1; }
  if [ -n "$st" ]; then
    echo "FAIL $path has local changes to tracked files; reset it to the pinned commit" >&2; exit 1
  fi
  echo "ok   $path @ ${commit:0:7}"
}

need() {
  for c in "$@"; do command -v "$c" >/dev/null || { echo "missing tool: $c" >&2; exit 2; }; done
}

expect() {
  local name=$1 got=$2 want=$3
  if [ "$got" = "$want" ]; then echo "PASS $name: $got"; else echo "FAIL $name: got '$got', want '$want'"; FAILS=$((FAILS + 1)); fi
}

finish() {
  if [ "$FAILS" -eq 0 ]; then echo "== all checks passed"; else echo "== $FAILS check(s) failed"; exit 1; fi
}

# Re-run one of the replays stored in upstream/erdos-757-sidon45/replay/<name> from a copy under work/,
# then compare its verdict lines (timings stripped) with the log published at the pinned tag. Verdict lines are every
# OK/PASS/REJECTED line, axiom report, type-checker count, and every sorry, native_decide, error and warning line, so a
# new warning, a lost tamper test or an extra sorry changes the set and fails the check.
run_sidon45_replay() {
  local name=$1 U=upstream/erdos-757-sidon45
  need_upstream $U 7339c782bf16837263c75c2bab241f63c5e56a5d
  local W="$ROOT/work/$name"; mkdir -p "$W"
  rm -rf "$W/replay" "$W/build"; cp -R "$ROOT/$U/replay/$name" "$W/replay"   # fresh tree every run
  "$W/replay/replay.sh" "$W/build"
  verdicts() { grep -E ': OK|PASS|REJECTED|depends on axioms|Checked [0-9]+ declarations|^axioms:|sorry|native_decide|[Ee]rror|^warning:' "$1" | sed -E 's/ *\([0-9.]+ ?m?s[^)]*\)//g; s/ IN [0-9.]+ ?m?s/ IN _/' | sort -u; }
  verdicts "$ROOT/$U/replay/$name/results/replay.log" > "$W/verdicts.published"
  verdicts "$W/replay/results/replay.log" > "$W/verdicts.now"
  if diff -u "$W/verdicts.published" "$W/verdicts.now"; then
    echo "PASS $name: $(wc -l < "$W/verdicts.now" | tr -d ' ') verdict lines equal to the published replay"
  else
    echo "FAIL $name: verdict lines differ (diff above)"; FAILS=$((FAILS + 1))
  fi
  expect "$name FAIL lines" "$(grep -c 'FAIL' "$W/replay/results/replay.log" || true)" 0
}
