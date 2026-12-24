"""Exhaustive check on at most 11 vertices, over all linear F7-free 3-graphs and not only the sparse ones.

nauty's genbg lists every connected linear 3-graph with n vertices and m edges as an incidence graph. For each one without F7 we compute
tau, test 15 tau <= 3n + 4m + 2, and compare the equality cases with primitives.jsonl: each is listed or has a splitting edge.

    check_small.py [--genbg PATH] [--nmax 11] [--jobs 2]
"""

import argparse
import collections
import json
import multiprocessing
import pathlib
import subprocess
import sys

import closure as c


def edges(line, n, m):
    """Edges of a genbg graph6 line: vertices 0..n-1, edge nodes n..n+m-1."""
    assert line[0] - 63 == n + m < 63
    bits = [(ch - 63) >> (5 - k) & 1 for ch in line[1:] for k in range(6)]
    E, i = [[] for _ in range(m)], 0
    for b in range(1, n + m):
        for a in range(b):
            if bits[i]:
                assert a < n <= b
                E[b - n].append(a)
            i += 1
    assert all(len(e) == 3 for e in E)
    return [tuple(e) for e in E]


def cell(task):
    genbg, n, m = task
    out = subprocess.run([genbg, "-c", "-q", "-Z1", "-d1:3", f"-D{m}:3", str(n), str(m)], capture_output=True, check=True).stdout.split()
    free, low, tight = 0, 0, []
    for line in out:
        E = edges(line, n, m)
        assert c.linear(E) and c.components(n, E) == 1
        if c.has_f7(E):
            continue
        free += 1
        phi = 3 * n + 4 * m + 2 - 15 * c.tau_sets(n, E)[0]
        low += phi < 0
        if phi == 0:
            tight.append((c.canon(n, E), c.has_join(n, E)))
    return n, m, len(out), free, low, tight


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--genbg", default="genbg")
    ap.add_argument("--nmax", type=int, default=11)
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    rows = map(json.loads, (pathlib.Path(__file__).parent / "primitives.jsonl").read_text().splitlines())
    listed = {c.canon(r["n"], [tuple(e) for e in r["edges"]]) for r in rows}
    tasks = [(a.genbg, n, m) for n in range(3, a.nmax + 1) for m in range(n // 2, n * (n - 1) // 6 + 1)]
    total, free, bad, res, seen = 0, 0, 0, collections.Counter(), set()
    with multiprocessing.Pool(a.jobs) as pool:
        for n, m, k, f, low, tight in pool.imap_unordered(cell, tasks):
            total, free, bad = total + k, free + f, bad + low
            for key, split in tight:
                bad += split == (key in listed)
                seen.add(key)
                res[(n, m, (3 * n + 4 * m + 2) // 15), "splitting edge" if split else "primitive"] += 1
    bad += {k for k in listed if k[0] <= a.nmax} - seen != set()
    if a.nmax == 11:
        bad += (total, free) != (56426, 31742) or sorted(res.values()) != [1, 1, 5]
    print(f"connected linear 3-graphs with 3 <= n <= {a.nmax}: {total}, without F7: {free}")
    for key, cnt in sorted(res.items()):
        print(*key, cnt)
    print("FAIL" if bad else "PASS", f"the inequality holds and the equality cases with n <= {a.nmax} agree with the list")
    return int(bool(bad))


if __name__ == "__main__":
    sys.exit(main())
