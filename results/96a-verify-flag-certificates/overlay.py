"""Build the certificate of the row [NW2026-96ab] from [Tir2026-96a], as D. Wright's README describes it.

Usage: python3 overlay.py CERT_TIR.json.gz OUT.json.gz
One signed out-regularity multiplier changes (index 162, + 21081833867) and c becomes 845999/2500000.
Prints the sha256 of the uncompressed JSON: gzip bytes depend on the zlib version, the JSON does not.
"""

import gzip
import hashlib
import json
import sys

with gzip.open(sys.argv[1]) as f:
    cert = json.load(f)
cert["out_reg_b"][162] += 21081833867
cert["c"] = [845999, 2500000]
raw = json.dumps(cert).encode()
with gzip.GzipFile(sys.argv[2], "wb", mtime=0) as f:
    f.write(raw)
print(hashlib.sha256(raw).hexdigest())
