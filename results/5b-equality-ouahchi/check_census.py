"""Independent data check for n <= 13: every connected census graph with 15 tau = 3n + 4m + 2 is listed or has a splitting edge.

The stored tau is trusted for graphs off equality (the census has its own brute-force check) and recomputed for equality cases.

    check_census.py CENSUS_DIR      (the census/ files of doi:10.5281/zenodo.25184124)
"""

import collections
import gzip
import json
import pathlib
import sys

import closure as c


def main(census):
    rows = map(json.loads, (pathlib.Path(__file__).parent / "primitives.jsonl").read_text().splitlines())
    listed = {c.canon(r["n"], [tuple(e) for e in r["edges"]]) for r in rows}
    res, total, bad, seen = collections.Counter(), 0, 0, set()
    for m in range(2, 12):
        with gzip.open(pathlib.Path(census) / f"m{m:02d}.jsonl.gz", "rt") as f:
            for line in f:
                r = json.loads(line)
                total += 1
                slack = 3 * r["n"] + 4 * m + 2 - 15 * r["tau"]
                bad += slack < 0
                if slack:
                    continue
                E = [tuple(e) for e in r["edges"]]
                assert len(E) == m and c.tau_sets(r["n"], E)[0] == r["tau"]
                k = c.canon(r["n"], E)
                split = c.has_join(r["n"], E)
                seen.add(k)
                bad += split == (k in listed)
                res[(r["n"], m, r["tau"]), "splitting edge" if split else "primitive"] += 1
    bad += total != 2602463 or sorted(res.values()) != [1, 5]
    bad += {k for k in listed if 3 < k[0] <= 13} - seen != set()
    print("census graphs read:", total)
    for key, cnt in sorted(res.items()):
        print(*key, cnt)
    print("FAIL" if bad else "PASS", "equality cases with n <= 13 agree with the list")
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
