"""Independent check of the class-C census package (dataset-c13), written without j13nn on purpose.

    python check_census.py DATASET_DIR [--jobs N] [--max-m M]

This independent Python implementation uses NumPy and pynauty. It shares no code with the Rust
generator (j13nn::census). For the selected census/mMM.jsonl.gz files it checks the following.

- Each graph is connected, with 5 <= n <= 13 and m = MM distinct triples covering 0..n-1.
- Class C requires linearity, no F7 subgraph (edges 012 034 056 135 246) and
  |V(S)| >= |S| + 2 for every nonempty edge set S.
- The fields n, m, tau, free and maxwit must be JSON integers.
  Brute force over all vertex subsets gives tau, free and maxwit.
- No two census graphs share a nauty certificate of the two-colour incidence graph.
- Turcotte's I11, 3n + 2m >= 11 tau, and J13, 3n + 3m + 1 >= 13 tau, hold throughout.
  Each has five (10, 7, 4) equality cases if M >= 7 and none otherwise.
- The marginal counts by m match counts.json. Full mode also compares the total, counts by n and
  counts with phi_I <= 2 by n. It prints joint (n, m) counts. Only complete_census.py compares
  the census with an independent enumeration by (n, m).

For the 16 known connected J13-tight graphs in C, the script checks shape, connectivity,
class C, equality using recomputed tau and pairwise non-isomorphism. It compares the (n, m)
multiset with fixed counts and counts.json. In full mode the five (10, 7) certificates must
match both census equality sets. The single edge is separate.

Prints one PASS/FAIL line per check and a JSON summary. Exits 1 on any failure.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import itertools
import json
import sys
from collections import Counter
from functools import partial
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pynauty

PC = np.array([i.bit_count() for i in range(1 << 17)], dtype=np.int8)
TIGHT_COUNTS = {(3, 1): 1, (10, 7): 5, (17, 13): 10}


def popcount(x: int) -> int:
    return x.bit_count()


def connected(n: int, E: list[int]) -> bool:
    seen, frontier = 1, 1
    while frontier:
        new = 0
        for e in E:
            if e & frontier:
                new |= e
        frontier = new & ~seen
        seen |= new
    return seen == (1 << n) - 1


def linear(E: list[int]) -> bool:
    return all(popcount(a & b) <= 1 for a, b in itertools.combinations(E, 2))


def has_f7(E: list[int]) -> bool:
    """F7 as a subgraph: a centre v on three edges v a1 a2, v b1 b2, v c1 c2 and two disjoint edges, each with one vertex
    from every pair, covering the six. Needs linearity (checked before)."""
    Es = set(E)

    def bits(e: int) -> list[int]:
        return [i for i in range(17) if e >> i & 1]

    for v in range(17):
        through = [e & ~(1 << v) for e in E if e >> v & 1]
        for p, q, r in itertools.combinations(through, 3):
            P, Q, R = bits(p), bits(q), bits(r)
            for x in P:
                for y in Q:
                    for z in R:
                        t = 1 << x | 1 << y | 1 << z
                        if t in Es and ((p | q | r) & ~t) in Es:
                            return True
    return False


def sparse_ok(E: list[int]) -> bool:
    """|V(S)| >= |S| + 2 for every nonempty edge set S (2^m unions by a doubling table)."""
    U = np.zeros(1, dtype=np.int64)
    for e in E:
        U = np.concatenate([U, U | e])
    sizes = PC[np.arange(len(U))] if len(U) <= len(PC) else None
    assert sizes is not None
    return bool(np.all(PC[U[1:]] >= sizes[1:] + 2))


def cover_stats(n: int, E: list[int]) -> tuple[int, int, int]:
    """tau, free, maxwit by brute force over all 2^n vertex subsets."""
    T = np.arange(1 << n, dtype=np.int64)
    cov = np.ones(len(T), dtype=bool)
    for e in E:
        cov &= (T & e) != 0
    sizes = PC[T]
    tau = int(sizes[cov].min())
    mins = T[cov & (sizes == tau)]
    U = int(np.bitwise_or.reduce(mins))
    free = n - popcount(U)
    W = [
        int(np.bitwise_or.reduce(mins[(mins >> v) & 1 == 1])) if U >> v & 1 else 0 for v in range(n)
    ]
    adj = 0
    for e in E:
        for a, b in itertools.combinations([i for i in range(n) if e >> i & 1], 2):
            adj |= 1 << (a * n + b) | 1 << (b * n + a)
    mw = 0
    for a, b in itertools.combinations(range(n), 2):
        if adj >> (a * n + b) & 1:
            continue
        mw = max(mw, popcount(U & ~(W[a] | W[b]) & ~(1 << a | 1 << b)))
    return tau, free, mw


def cert(n: int, E: list[int]) -> bytes:
    """nauty certificate of the incidence graph: vertices 0..n-1, edge nodes n..n+m-1, two colour classes."""
    m = len(E)
    adj = {n + j: [i for i in range(n) if e >> i & 1] for j, e in enumerate(E)}
    g = pynauty.Graph(
        n + m,
        directed=False,
        adjacency_dict=adj,
        vertex_coloring=[set(range(n)), set(range(n, n + m))],
    )
    return hashlib.blake2b(pynauty.certificate(g), digest_size=16).digest()


def parse_edges(n: int, m: int, edges: object) -> tuple[list[int], str | None]:
    """Validate the declared sizes and triples before converting to bitmasks."""
    if type(n) is not int or type(m) is not int or not (3 <= n <= 17 and 1 <= m <= 13):
        return [], "shape"
    if (
        not isinstance(edges, list)
        or len(edges) != m
        or any(
            not isinstance(e, list)
            or len(e) != 3
            or any(type(v) is not int for v in e)
            or len(set(e)) != 3
            for e in edges
        )
    ):
        return [], "shape"
    if {v for e in edges for v in e} != set(range(n)):
        return [], "vertex set"
    E = [1 << e[0] | 1 << e[1] | 1 << e[2] for e in edges]
    if len(set(E)) != m:
        return [], "repeated edge"
    return E, None


def check_one(rec: dict, file_m: int) -> tuple[tuple, bytes, int, str | None]:
    """(n, m), certificate digest, recomputed tau, error or None."""
    n, m = rec.get("n"), rec.get("m")
    if type(n) is not int or not 5 <= n <= 13 or m != file_m:
        return (n, m), b"", 0, "shape"
    E, err = parse_edges(n, m, rec.get("edges"))
    if err:
        return (n, m), b"", 0, err
    for field in ("tau", "free", "maxwit"):
        if type(rec.get(field)) is not int:
            return (n, m), b"", 0, f"{field} must be a JSON integer"
    if not connected(n, E):
        return (n, m), b"", 0, "disconnected"
    if not linear(E):
        return (n, m), b"", 0, "not linear"
    if has_f7(E):
        return (n, m), b"", 0, "contains F7"
    if not sparse_ok(E):
        return (n, m), b"", 0, "sparsity"
    tau, free, mw = cover_stats(n, E)
    if (tau, free, mw) != (rec["tau"], rec["free"], rec["maxwit"]):
        return (
            (n, m),
            b"",
            0,
            f"stats got {(tau, free, mw)} file {(rec['tau'], rec['free'], rec['maxwit'])}",
        )
    return (n, m), cert(n, E), tau, None


def check_lines(lines: list[str], file_m: int) -> list[tuple[tuple, bytes, int, str | None]]:
    return [check_one(json.loads(s), file_m) for s in lines]


def int_leaves(x: object) -> bool:
    """Every number in a JSON value is an int (JSON true/false and floats are rejected)."""
    if isinstance(x, dict):
        return all(int_leaves(v) for v in x.values())
    if isinstance(x, list):
        return all(int_leaves(v) for v in x)
    return type(x) is int


def chunks(path: Path, size: int = 2000):
    buf = []
    with gzip.open(path, "rt") as fh:
        for line in fh:
            buf.append(line)
            if len(buf) == size:
                yield buf
                buf = []
    if buf:
        yield buf


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("dataset", type=Path)
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument(
        "--max-m",
        type=int,
        choices=range(2, 12),
        help="check census files m02..mMAX only (quick runs)",
    )
    a = ap.parse_args()
    full = a.max_m is None
    max_m = 11 if full else a.max_m
    D = a.dataset
    fails = 0

    def expect(name: str, got, want) -> None:
        nonlocal fails
        ok = got == want
        fails += not ok
        print(
            f"{'PASS' if ok else 'FAIL'} {name}: {got}" + ("" if ok else f" (want {want})"),
            flush=True,
        )

    counts = json.loads((D / "counts.json").read_text())
    expect("counts.json numbers are JSON integers", int_leaves(counts), True)
    byn, bym, low, errors, phis = Counter(), Counter(), Counter(), Counter(), Counter()
    joint, i_zero, j_zero = Counter(), Counter(), Counter()
    i_certs, j_certs = set(), set()
    j_violations = 0
    seen: dict[tuple[int, int], set[bytes]] = {}
    dups = 0
    with Pool(a.jobs) as pool:
        for m in range(2, max_m + 1):
            path = D / "census" / f"m{m:02d}.jsonl.gz"
            for res in pool.imap(partial(check_lines, file_m=m), chunks(path), chunksize=1):
                for (n, mm), c, tau, err in res:
                    if err:
                        errors[err.split(" got")[0]] += 1
                        if errors[err.split(" got")[0]] <= 3:
                            print(f"  m={m} n={n}: {err}", file=sys.stderr)
                        continue
                    s = seen.setdefault((n, mm), set())
                    dups += c in s
                    s.add(c)
                    byn[n] += 1
                    bym[mm] += 1
                    joint[n, mm] += 1
                    phi = 3 * n + 2 * mm - 11 * tau
                    j_slack = 3 * n + 3 * mm + 1 - 13 * tau
                    j_violations += j_slack < 0
                    if phi == 0:
                        i_zero[n, mm, tau] += 1
                        i_certs.add(c)
                    if j_slack == 0:
                        j_zero[n, mm, tau] += 1
                        j_certs.add(c)
                    low[n] += phi <= 2
                    phis[phi] += 1
            print(f"  m={m:02d}: {bym[m]} graphs checked", flush=True)
    expect("graphs failing a per-graph check", sum(errors.values()), 0)
    if errors:
        print("  " + json.dumps(errors))
    expect("duplicate certificates", dups, 0)
    expect("I11 violations (3n + 2m - 11 tau < 0)", sum(v for k, v in phis.items() if k < 0), 0)
    expect("J13 violations (3n + 3m + 1 - 13 tau < 0)", j_violations, 0)
    expected_zero = {(10, 7, 4): 5} if max_m >= 7 else {}
    expect("I11 slack 0 by (n, m, tau)", dict(i_zero), expected_zero)
    expect("J13 slack 0 by (n, m, tau)", dict(j_zero), expected_zero)
    print(f"  phi_I distribution, smallest values: {sorted(phis.items())[:4]}")
    want_m = counts["by_m"]
    if not full:
        want_m = {k: v for k, v in want_m.items() if int(k) <= max_m}
    expect("graphs per m vs counts.json", {str(k): v for k, v in sorted(bym.items())}, want_m)
    if full:
        print(f"  graphs per (n, m): {dict(sorted(joint.items()))}")
        expect(
            "graphs per n vs counts.json",
            {str(k): v for k, v in sorted(byn.items())},
            counts["by_n"],
        )
        expect(
            "phi_I <= 2 per n vs counts.json",
            {str(k): v for k, v in sorted(low.items()) if v},
            counts["phi_I_le_2_by_n"],
        )
        expect("total", sum(bym.values()), counts["graphs_with_n_le_13_m_ge_2"])

    tight = [json.loads(s) for s in (D / "tight" / "tight_in_c.jsonl").read_text().splitlines()]
    bad, tcerts, missing = 0, set(), 0
    tight_counts, tight_five = Counter(), set()
    for g in tight:
        n, m = g.get("n"), g.get("m")
        E, err = parse_edges(n, m, g.get("edges"))
        if err:
            bad += 1
            continue
        tight_counts[n, m] += 1
        if not (connected(n, E) and linear(E) and not has_f7(E) and sparse_ok(E)):
            bad += 1
            continue
        tau = cover_stats(n, E)[0]
        bad += 3 * n + 3 * len(E) + 1 != 13 * tau
        c = cert(n, E)
        tcerts.add(c)
        if (n, m) == (10, 7):
            tight_five.add(c)
        if full and len(E) >= 2 and n <= 13 and c not in seen.get((n, len(E)), set()):
            missing += 1
    tight_total = sum(TIGHT_COUNTS.values())
    expect("tight graphs by (n, m)", dict(sorted(tight_counts.items())), TIGHT_COUNTS)
    expect(
        "tight graphs vs counts.json tight_in_c",
        [[list(cell), count] for cell, count in sorted(tight_counts.items())],
        sorted(counts["tight_in_c"]),
    )
    expect(
        "tight graphs: in C, connected, 3n+3m+1 = 13 tau",
        f"{len(tight) - bad}/{len(tight)}",
        f"{tight_total}/{tight_total}",
    )
    expect("tight graphs pairwise non-isomorphic", len(tcerts), len(tight))
    if full:
        expect("tight graphs with 2 <= m, n <= 13 missing from the census", missing, 0)
        expect(
            "I11 and J13 equality certificates equal the five tight (10, 7) certificates",
            len(tight_five) == 5 and i_certs == j_certs == tight_five,
            True,
        )
    print(
        json.dumps(
            {
                "checked": sum(bym.values()),
                "by_n": dict(sorted(byn.items())),
                "errors": errors,
                "dups": dups,
                "phi_I": dict(sorted(phis.items())),
            }
        )
    )
    print("== all checks passed" if fails == 0 else f"== {fails} check(s) failed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
