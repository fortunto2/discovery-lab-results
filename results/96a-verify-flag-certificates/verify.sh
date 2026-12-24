#!/usr/bin/env bash
# 96a (Caccetta-Haggkvist, directed triangle): exact recomputation of six order-6 flag-algebra certificates by other
# authors. ~1 min plus the first build. Needs: cargo (Rust 1.82+), curl, python3 (standard library).
# Exit 0 only if every input hash, every exact maximum and every test matches.
source "$(dirname "$0")/../../lib/common.sh"
need cargo curl python3
HERE="$(cd "$(dirname "$0")" && pwd)"
W="$ROOT/work/96a-verify-flag-certificates"; I="$W/inputs"; mkdir -p "$I"
export CARGO_TARGET_DIR="${CARGO_TARGET_DIR:-$W/target}" FLAGCHECK_INPUTS="$I"

echo "== 1. inputs, pinned by commit and sha256"
RAW=https://raw.githubusercontent.com
X=$RAW/xccElephant/caccetta-haggkvist-f6/9e7d378a9abc53816c71663adf40506f0a810d36
T=$RAW/theslyprofessor/caccetta-haggkvist-c96a/9fe1c325f1efee17faaf3cd1c4adaeb6e888c052
S=$RAW/SonnyChecksIn/caccetta-haggkvist-96a-ub/d2355ba65ec856388fe1fb38408f588676f97e02
V=$RAW/theslyprofessor/opt-certs-2026-12/059163751e408b5b9ebebb0ce750ddda023480d0/C_96a_v2
fetch "$X/f6_basis_graphs.json.gz" 6ae33dffdedb2f21d28abc1be6a9cbde1daa0b4c0025854c44a5de848a796967 "$I/f6_basis_graphs.json.gz"
fetch "$X/cert_f6_monotone_ckls_0.3385.json.gz" 35a64c128c5b86588e79cc19e5402bf845b8f9cc0513e2128da04273b5a90106 "$I/cert_f6_monotone_ckls_0.3385.json.gz"
fetch "$X/cert_f6_monotone_css_0.3387.json.gz" 8aa4f9764e6f0233e728aff9900c9e261a944b6c189abc26fd9b959b8a55f5bc "$I/cert_f6_monotone_css_0.3387.json.gz"
fetch "$T/cert_f6_monotone_ckls_0.3384.json.gz" 39ae5ba514db958e2dd53ab98d9682109cb10070de73683daee0621c8bcf93bc "$I/cert_tir_0.3384.json.gz"
fetch "$S/cert_f6_monotone_ckls_0.3383991.json.gz" 2e6d6269029f927595c5cf7ae6f29bc679fe06c4a1e916946b53a2c61cffe8ac "$I/cert_son_0.3383991.json.gz"
fetch "$V/cert_c96a_v2.json.gz" 4f9891893cfb63fddd826c06f58d87450ad13995d978e13cc5059cbbf08160d6 "$I/cert_tir_v2_0.338396.json.gz"
expect "NW2026-96ab overlay (sha256 of the JSON)" \
  "$(python3 -I "$HERE/overlay.py" "$I/cert_tir_0.3384.json.gz" "$I/cert_nw96ab_0.3383996.json.gz")" \
  6b7cc871b48a3479bcc1299b9d38133b635e566a2e8a6fe1e30c2e6843937362

echo "== 2. the six rows, exact fractions"
(cd "$HERE" && cargo build --release --locked -q)
row() { # NAME CERT C MAX_F MAX_SLOPE; C is compared with the threshold the certificate itself declares
  local out rc=0
  out=$("$CARGO_TARGET_DIR/release/flagcheck" --basis "$I/f6_basis_graphs.json.gz" --cert "$I/$2") || rc=$?
  expect "$1" "exit $rc, $(grep -oE ' c=[0-9/]+' <<<"$out"), $(grep -o "max F=.*" <<<"$out"), $(grep -o 'violations=[0-9]*' <<<"$out")" \
    "exit 0,  c=$3, max F=$4 max F'=$5 F''=0 (affine), violations=0"
}
row Xia2026b-CKLS cert_f6_monotone_ckls_0.3385.json.gz 677/2000 "-715532298805654727/720000000000000000 H3408" "-545234465099377/18000000000000 H2379"
row Xia2026b-CSS cert_f6_monotone_css_0.3387.json.gz 3387/10000 "-1794753040121893757/1800000000000000000 H3408" "-890250329278387/40000000000000 H2342"
row Tir2026-96a cert_tir_0.3384.json.gz 423/1250 "-2415381652038943/150000000000000000 H5372" "-4999999999969/360000000000000 H4921"
row NW2026-96ab cert_nw96ab_0.3383996.json.gz 845999/2500000 "-388541/3000000000000000000 H1520" "-4999999999969/360000000000000 H4921"
row Son2026-96a cert_son_0.3383991.json.gz 3383991/10000000 "-45148952282122991/112500000000000000000 H6557" "-69300759417/1600000000000 H2379"
row Tir2026-96a-v2 cert_tir_v2_0.338396.json.gz 84599/250000 "-11707705766366917/3750000000000000000 H2423" "-31112954111/22500000000000 H6549"

echo "== 3. tests: known answers and planted errors that must be rejected"
if (cd "$HERE" && cargo test --release --locked -q) > "$W/test.txt" 2>&1; then rc=0; else rc=1; tail -30 "$W/test.txt"; fi
expect "tests" "exit $rc, $(grep -o '[1-9][0-9]* passed; [0-9]* failed' "$W/test.txt" | head -1)" "exit 0, 10 passed; 0 failed"
finish
