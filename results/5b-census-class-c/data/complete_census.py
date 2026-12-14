"""Completeness check of the class-C census against nauty's genbg, sharing no code with the generator (j13nn::census).

    python complete_census.py DATASET_DIR NMIN NMAX [--genbg PATH] [--jobs N]

genbg enumerates connected linear 3-graphs up to isomorphism as bipartite incidence graphs.
There are n vertex nodes of degree >= 1 and m edge nodes of degree 3. No two edge nodes share
two neighbours. From check_census we import connected, linear, has_f7, sparse_ok and cert. We keep graphs
in class C and compare their nauty certificate sets with the census for each (n, m).
The range is 5 <= n, floor(n/2) <= m <= n - 2 by connectivity and sparsity.
The single edge is handled outside this enumeration.
Python coordinates the check. The enumeration runs in nauty's C code.
"""

from __future__ import annotations

import argparse
import gzip
import json
import subprocess
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_census import cert, connected, has_f7, linear, sparse_ok  # ty: ignore[import-not-found]


def parse_g6(line: bytes, n: int, m: int) -> list[int]:
    """Edges (vertex bitmasks) of a genbg graph6 line: vertices 0..n-1, edge nodes n..n+m-1."""
    s = line.strip()
    N = s[0] - 63
    assert N == n + m, (N, n, m)
    bits = []
    for ch in s[1:]:
        v = ch - 63
        bits.extend((v >> (5 - k)) & 1 for k in range(6))
    E = [0] * m
    idx = 0
    for j in range(1, N):
        for i in range(j):
            if bits[idx] and j >= n > i:
                E[j - n] |= 1 << i
            idx += 1
    return E


def keep(args: tuple[bytes, int, int]) -> bytes | None:
    line, n, m = args
    E = parse_g6(line, n, m)
    assert all(e.bit_count() == 3 for e in E) and connected(n, E) and linear(E)
    if has_f7(E) or not sparse_ok(E):
        return None
    return cert(n, E)


def census_certs(D: Path, nmin: int, nmax: int) -> dict[tuple[int, int], set[bytes]]:
    out: dict[tuple[int, int], set[bytes]] = {}
    for m in range(2, nmax - 1):
        with gzip.open(D / "census" / f"m{m:02d}.jsonl.gz", "rt") as fh:
            for line in fh:
                g = json.loads(line)
                if nmin <= g["n"] <= nmax:
                    E = [1 << e[0] | 1 << e[1] | 1 << e[2] for e in g["edges"]]
                    out.setdefault((g["n"], m), set()).add(cert(g["n"], E))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset", type=Path)
    ap.add_argument("nmin", type=int)
    ap.add_argument("nmax", type=int)
    ap.add_argument("--genbg", default="genbg")
    ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    want = census_certs(a.dataset, a.nmin, a.nmax)
    fails = 0
    with Pool(a.jobs) as pool:
        for n in range(a.nmin, a.nmax + 1):
            raw = kept = 0
            before = fails
            for m in range(n // 2, n - 1):  # connected: n <= 2m + 1
                p = subprocess.run(
                    [a.genbg, "-c", "-q", "-Z1", "-d1:3", f"-D{n}:3", str(n), str(m)],
                    capture_output=True,
                    check=True,
                )
                lines = p.stdout.splitlines()
                raw += len(lines)
                got = {
                    c
                    for c in pool.imap_unordered(keep, ((s, n, m) for s in lines), chunksize=500)
                    if c
                }
                kept += len(got)
                w = want.get((n, m), set())
                if got != w:
                    fails += 1
                    print(
                        f"FAIL n={n} m={m}: genbg+filter {len(got)}, census {len(w)}, "
                        f"missing from census {len(got - w)}, not from genbg {len(w - got)}"
                    )
            ok = fails == before
            verdict = (
                "equal certificate sets with the census"
                if ok
                else f"{fails - before} cell(s) differ from the census"
            )
            print(
                f"{'PASS' if ok else 'FAIL'} "
                f"n={n}: {raw} connected linear 3-graphs from genbg, {kept} in C, {verdict}",
                flush=True,
            )
    print("== all checks passed" if fails == 0 else f"== {fails} cell(s) differ")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
