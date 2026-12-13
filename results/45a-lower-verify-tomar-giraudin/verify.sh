#!/usr/bin/env bash
# Romanoff's constant, lower side: data of Tomar (hexagon:2611.00472v2) and Giraudin (hexagon:2611.00515v1).
# This script pins and checks the inputs our replay used (sha256 of Giraudin's four data files).
# Our evaluator of Tomar's Proposition 4.2 is not released yet (see README), so the bounds themselves
# are reported, not recomputed here. Needs: curl, unzip, python3.
source "$(dirname "$0")/../../lib/common.sh"
need curl unzip python3
W="$ROOT/work/45a-lower-verify-tomar-giraudin"; mkdir -p "$W"
[ -s "$W/gir.zip" ] || curl -sfL -o "$W/gir.zip" https://hexagonmath.org/src/2611.00515v1
[ -s "$W/tomar.zip" ] || curl -sfL -o "$W/tomar.zip" https://hexagonmath.org/src/2611.00472v2
unzip -oq "$W/gir.zip" -d "$W/giraudin"; unzip -oq "$W/tomar.zip" -d "$W/tomar"
A="$W/giraudin/anc"
expect "cert_E_27720.json"         "$(sha256_of "$A/cert_E_27720.json")"         17cd516984764a563129e6163e44804e2c416726993914f29a2c3354767c0d1d
expect "partial_sums_0_822.json"   "$(sha256_of "$A/partial_sums_0_822.json")"   0521d42c314a32cc00ebedb191831e96fea7c8f593ea5a41334a285adea8c1ed
expect "fac300_41e4cdd6.json"      "$(sha256_of "$A/fac300_41e4cdd6.json")"      41e4cdd65791f909e09eacf4df69ec2b4111d87e1343a74ab5d1901fab1d0c62
expect "fac1200_fdb_af082adc.json" "$(sha256_of "$A/fac1200_fdb_af082adc.json")" af082adca11b2489931e3e9ae1c5ec75257dfc37ac53657e3346761217fab072
finish
