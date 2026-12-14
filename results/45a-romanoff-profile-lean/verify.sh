#!/usr/bin/env bash
source "$(dirname "$0")/../../lib/common.sh"
U=upstream/romanoff-profile-lean
need_upstream "$U" 6e2dc14d5293a89937a07edcdb4d43b9bf9073e2
need lake python3

W="$ROOT/work/romanoff-profile-lean"
rm -rf "$W"
mkdir -p "$W"
git -C "$ROOT/$U" archive HEAD | tar -x -C "$W"
cd "$W"

# Scan the archived sources before Lake adds dependencies. Challenge has placeholders.
python3 - <<'PY'
import json
import re
from pathlib import Path

# Conservative: these substrings anywhere (code, comments, strings, any case) outside Challenge fail,
# in Lean sources and Lake configuration. A false alarm is safe, a miss is not.
word = re.compile(r"sorry|admit|guard_msgs", re.IGNORECASE)
sources = [p for p in Path(".").rglob("*") if p.is_file() and (p.suffix == ".lean" or p.name.startswith("lakefile"))]
for path in sources:
    if path == Path("Challenge.lean"):
        continue
    if word.search(path.read_text(encoding="utf-8")):
        raise SystemExit(f"FAIL sorry/admit/guard_msgs in {path}")
print("PASS no sorry, admit or guard_msgs in Lean sources or Lake configuration outside Challenge.lean")

names = json.loads(Path("comparator.json").read_text(encoding="utf-8"))["theorem_names"]
if len(names) != 9 or len(set(names)) != 9:
    raise SystemExit("FAIL expected nine distinct theorem names in comparator.json")
modules = sorted(".".join(p.with_suffix("").parts) for p in sources
                 if p.suffix == ".lean" and p not in (Path("Challenge.lean"), Path("lakefile.lean")))
with open("CheckAxioms.lean", "w", encoding="utf-8") as scratch:
    print("import Lean", file=scratch)
    for module in modules:
        print(f"import {module}", file=scratch)
    for name in names:
        print(f"#print axioms {name}", file=scratch)
    print("def projectModules : Array Lean.Name := #[" +
          ", ".join("`" + module for module in modules) + "]", file=scratch)
PY

lake exe cache get
lake build RomanoffProfile Solution 2>&1 | tee build.log

# A non-module scratch file loads private declarations too. Use defining modules,
# since a declaration's namespace need not match the file that introduced it.
cat >> CheckAxioms.lean <<'LEAN'
run_elab do
  let env ← Lean.getEnv
  let mut checked : Nat := 0
  let mut failed := false
  for modName in projectModules do
    let some idx := env.getModuleIdx? modName | throwError "missing module {modName}"
    for decl in env.header.moduleData[idx]!.constNames do
      if env.getModuleIdxFor? decl != some idx then continue
      checked := checked + 1
      for ax in ← Lean.collectAxioms decl do
        unless #[`propext, `Quot.sound, `Classical.choice].contains ax do
          IO.println s!"FAIL {decl} uses {ax}"
          failed := true
  IO.println s!"Checked {checked} project declarations"
  unless checked == 472 do throwError "FAIL expected 472 project declarations at 6e2dc14, got {checked}"
  if failed then throwError "FAIL forbidden project axioms"
LEAN
lake env lean CheckAxioms.lean 2>&1 | tee axioms.log

python3 - <<'PY'
import re
from pathlib import Path

allowed = {"propext", "Quot.sound", "Classical.choice"}
decl = r"(?:«[^»\n]*»|[^\s«»])+"
marker = re.compile(r"depends on axioms|does not depend on any axioms")
report = re.compile(rf"'({decl})' (depends on axioms:|does not depend on any axioms)(.*)")

def check_reports(source, log, count):
    commands = Path(source).read_text(encoding="utf-8")
    names = re.findall(rf"^#print axioms ({decl})$", commands, re.M)
    missing = set(names)
    if len(names) != count or len(missing) != count:
        raise SystemExit(f"FAIL expected {count} distinct #print axioms commands in {source}")

    # Lake prefixes build messages with locations. Lean may wrap the axiom list.
    lines = iter(Path(log).read_text(encoding="utf-8").splitlines())
    for line in lines:
        if re.search(r"warning.*sorry", line):
            raise SystemExit(f"FAIL {line}")
        if not marker.search(line):
            continue
        match = report.search(line)
        if not match or marker.search(line, 0, match.start()):
            raise SystemExit(f"FAIL unexpected axiom report in {log}: {line}")
        name, kind, body = match.groups()
        if name not in missing:
            raise SystemExit(f"FAIL duplicate or unexpected axiom report in {log}: {name}")
        missing.remove(name)
        if kind == "does not depend on any axioms":
            if body.strip():
                raise SystemExit(f"FAIL malformed axiom report for {name}: {line}")
            continue

        while "]" not in body:
            part = next(lines, None)
            if part is None:
                raise SystemExit(f"FAIL truncated axiom list for {name}")
            if marker.search(part):
                raise SystemExit(f"FAIL unexpected axiom report in {log}: {part}")
            body += " " + part
        match = re.fullmatch(r"\s*\[([^\[\]]*)\]\s*", body)
        if not match:
            raise SystemExit(f"FAIL malformed axiom list for {name}: {body}")
        axioms = [item.strip() for item in match[1].split(",")]
        if not set(axioms) <= allowed or len(set(axioms)) != len(axioms):
            raise SystemExit(f"FAIL invalid axioms for {name}: {body}")

    if missing:
        raise SystemExit(f"FAIL missing axiom reports in {log}: {sorted(missing)}")
    print(f"PASS {count} axiom reports from {source}")

check_reports("RomanoffProfile/Certificate.lean", "build.log", 4)
check_reports("CheckAxioms.lean", "axioms.log", 9)
PY

if [ "$(uname -s)" = Linux ] && command -v bwrap >/dev/null; then
  bash scripts/verify-comparator.sh
else
  echo "PARTIAL: comparator skipped (needs Linux with bwrap)"
  exit 3
fi
finish
