"""Closure of the primitive equality cases of 15 tau <= 3n + 4m + 2c for linear F7-free 3-graphs.

Starts from the single edge and the graphs T and Z of the note, applies operations (O1), (O2), (O3) until a round gives
nothing new, runs checks (a) and (b) of the note and compares the result with primitives.jsonl. Exit code 0 only if all agree.

    closure.py [--jobs N]
"""


import argparse
import collections
import functools
import itertools
import json
import multiprocessing
import pathlib
import sys
import time

import numpy as np
import pynauty


def tau_sets(n, E):
    """All minimum transversals as bitmasks (iterative deepening on an uncovered edge)."""
    em = [sum(1 << x for x in e) for e in E]
    for k in range(n + 1):
        out = set()

        def rec(T, left, banned, k=k, out=out):
            for e in em:
                if not e & T:
                    if left == 0:
                        return
                    b = banned
                    x = e & ~banned
                    while x:
                        v = x & -x
                        rec(T | v, left - 1, b)
                        b |= v
                        x &= x - 1
                    return
            out.add(T)

        rec(0, k, 0)
        if out:
            return k, sorted(out)
    raise AssertionError


def linear(E):
    s = [frozenset(e) for e in E]
    return all(len(e) == 3 for e in s) and all(
        len(a & b) <= 1 for a, b in itertools.combinations(s, 2)
    )


def has_f7(E):
    """F7 = {123, 456, u14, u25, u36}: two disjoint edges matched by three edges through one vertex."""
    inc = collections.defaultdict(list)
    for e in E:
        for x in e:
            inc[x].append(frozenset(e) - {x})
    S = {frozenset(e) for e in E}
    for p in inc.values():
        for a, b, c in itertools.combinations(p, 3):
            for x in a:
                for y in b:
                    for z in c:
                        if frozenset((x, y, z)) in S and (a - {x}) | (b - {y}) | (c - {z}) in S:
                            return True
    return False


def canon(n, E):
    m = len(E)
    g = pynauty.Graph(
        n + m,
        adjacency_dict={n + i: list(e) for i, e in enumerate(E)},
        vertex_coloring=[set(range(n)), set(range(n, n + m))],
    )
    return n, m, pynauty.certificate(g)


def components(n, E):
    p = list(range(n))

    def f(x):
        while p[x] != x:
            x = p[x]
        return x

    for e in E:
        for x in e[1:]:
            p[f(x)] = f(e[0])
    return len({f(x) for x in range(n)})


def has_join(n, E):
    return any(components(n, E[:i] + E[i + 1 :]) == 3 for i in range(len(E))) and len(E) > 1


# the two graphs that no operation gives (Proposition 'The remaining graphs')
T = [(1, 2, 3), (0, 1, 4), (0, 2, 5), (0, 3, 6), (4, 8, 9), (5, 7, 9), (6, 7, 8)]
Z = [(4, 5, 6), (0, 2, 5), (0, 3, 6), (0, 1, 4), (1, 2, 7), (1, 3, 8), (7, 8, 9)]


class Piece:
    def __init__(self, n, E):
        self.n, self.E = n, [tuple(sorted(e)) for e in E]
        self.tau, self.M = tau_sets(n, self.E)
        assert 15 * self.tau == 3 * n + 4 * len(E) + 2
        self.inT = np.array([[t >> x & 1 for x in range(n)] for t in self.M], dtype=np.uint8)
        self.adj = np.zeros((n, n), bool)
        for e in self.E:
            for a, b in itertools.permutations(e, 2):
                self.adj[a, b] = True
        c = self.inT.astype(int).T @ self.inT.astype(int)
        self.inc = [(a, b) for a, b in itertools.combinations(range(n), 2) if c[a, b] == 0]
        self.cache = {}

    def types(self, cons, qslot):
        """cons = constraint of each slot (slot 0 is the connector's when qslot). -> {hit-set family: tuples}."""
        key = cons, qslot
        if key not in self.cache:
            s = len(cons)
            ends = list(range(1 if qslot else 0, s))
            ar = np.array(
                list(itertools.permutations(range(self.n), len(ends))), dtype=np.int16
            ).reshape(-1, len(ends))
            if qslot:
                q = np.repeat(np.arange(self.n, dtype=np.int16), len(ar))
                ar = np.column_stack([q, np.tile(ar, (self.n, 1))])
            ok = np.ones(len(ar), bool)
            for i, j in itertools.combinations(ends, 2):
                if cons[i] == cons[j]:  # a pair of v inside the piece: non-adjacent, one order only
                    ok &= ~self.adj[ar[:, i], ar[:, j]] & (ar[:, i] < ar[:, j])
            ar = ar[ok]
            fam = np.zeros(len(ar), dtype=np.uint32)
            down = np.array(
                DOWN, dtype=np.uint32
            )  # only the maximal hit sets matter: at most 168 families
            for t in self.inT:
                hit = np.zeros(len(ar), dtype=np.uint32)
                for j, c in enumerate(cons):
                    hit |= t[ar[:, j]].astype(np.uint32) << c
                fam |= down[hit]
            order = np.argsort(fam, kind="stable")
            u, st = np.unique(fam[order], return_index=True)
            self.cache[key] = (
                dict(zip(u.tolist(), np.split(ar[order], st[1:]), strict=True)) if len(u) else {}
            )
        return self.cache[key]


DOWN = [sum(1 << s for s in range(16) if s | h == h) for h in range(16)]


@functools.cache
def hits(f):
    """Maximal hit sets of a down-closed family: enough to decide whether three families can cover everything."""
    hs = [h for h in range(16) if f >> h & 1]
    return [h for h in hs if not any(h != g and h | g == g for g in hs)]


@functools.cache
def join(f, g):
    """Down-closed family of the unions of a member of f and a member of g."""
    r = 0
    for x in hits(f):
        for y in hits(g):
            r |= DOWN[x | y]
    return r


def attach(pieces, npairs, need, found, stats):
    """v joined by npairs pairs to three pieces; with npairs = 3 the pieces are first joined by a connector edge."""
    conn = npairs == 3
    kinds = [(a, b) for a in range(3) for b in range(a, 3)]
    off = [0, pieces[0].n, pieces[0].n + pieces[1].n]
    N = sum(p.n for p in pieces) + 1
    base = [tuple(x + o for x in e) for p, o in zip(pieces, off, strict=True) for e in p.E]
    tau0 = sum(p.tau for p in pieces)
    for pat in itertools.combinations_with_replacement(kinds, npairs):
        cons = [[0] if conn else [] for _ in range(3)]
        for c, (a, b) in enumerate(pat, start=1 if conn else 0):
            cons[a].append(c)
            cons[b].append(c)
        if any(len(c) - conn < need for c in cons):
            continue
        ty = [p.types(tuple(c), conn) for p, c in zip(pieces, cons, strict=True)]
        for f1, a1 in ty[0].items():
            for f2, a2 in ty[1].items():
                f12 = join(f1, f2)
                if f12 >> 15 & 1:
                    continue
                for f3, a3 in ty[2].items():
                    if join(f12, f3) >> 15 & 1:
                        continue
                    stats["blocked types"] += 1
                    for t1, t2, t3 in itertools.product(a1.tolist(), a2.tolist(), a3.tolist()):
                        stats["blocked placements"] += 1
                        slot = [list(t) for t in (t1, t2, t3)]
                        pr = collections.defaultdict(list)
                        for i in range(3):
                            for x, c in zip(slot[i], cons[i], strict=True):
                                pr[c].append(x + off[i])
                        E = base + [
                            tuple(pr[c]) if conn and c == 0 else (*pr[c], N - 1) for c in sorted(pr)
                        ]
                        if linear(E) and not has_f7(E):
                            record(N, E, tau0 + 1, found, stats)


def record(n, E, tau, found, stats):
    k = canon(n, E)
    if k in found:
        return
    E = [tuple(sorted(e)) for e in E]
    P = Piece(n, E)  # recomputes tau from scratch and asserts tightness
    assert P.tau == tau and components(n, E) == 1
    if has_join(n, E):
        stats["had a join edge"] += 1
        return
    found[k] = P


def excess(P, X, E=None):
    """Minimum size of a transversal of E (default: all of P) containing the vertex set X."""
    left = [f for f in (P.E if E is None else E) if not X & set(f)]
    return len(X) + (tau_sets(P.n, left)[0] if left else 0)


def glue(D, C, found, stats):
    """Replace an edge e of D by C, three vertices of C identified with e (all ordered triples)."""
    subs = [frozenset(j for j in range(3) if S >> j & 1) for S in range(8)]
    cost = {
        X: excess(C, X)
        for r in range(4)
        for X in map(frozenset, itertools.combinations(range(C.n), r))
    }
    for e in D.E:
        rest = [f for f in D.E if f != e]
        dc = [excess(D, {e[j] for j in S}, rest) for S in subs]
        for tr in itertools.permutations(range(C.n), 3):
            stats["glues"] += 1
            best = min(
                d + cost[frozenset(tr[j] for j in S)] - len(S)
                for d, S in zip(dc, subs, strict=True)
            )
            if best != D.tau + C.tau - 1:
                assert best < D.tau + C.tau - 1
                continue
            mp = dict(zip(tr, e, strict=True))
            for x in range(C.n):
                if x not in mp:
                    mp[x] = D.n + len(mp) - 3
            E = rest + [tuple(mp[x] for x in f) for f in C.E]
            if linear(E) and not has_f7(E):
                record(D.n + C.n - 3, E, D.tau + C.tau - 1, found, stats)


def single_piece_checks(P):
    """(a) triples of disjoint non-adjacent pairs blocked in P with P + v in the class (must be none: k would be 0);
    (b) a vertex with two non-adjacent incompatible partners (the last case of Proposition 15 needs one)."""
    pairs = {
        (a, b): sum(1 << i for i, t in enumerate(P.M) if t >> a & 1 or t >> b & 1)
        for a, b in itertools.combinations(range(P.n), 2)
        if not P.adj[a, b]
    }
    bad = 0
    for tr in itertools.combinations(pairs, 3):
        if not pairs[tr[0]] & pairs[tr[1]] & pairs[tr[2]] and len({x for q in tr for x in q}) == 6:
            E = [*P.E, *((*q, P.n) for q in tr)]
            bad += linear(E) and not has_f7(E)
    nb = collections.defaultdict(set)
    for a, b in P.inc:
        nb[a].add(b)
        nb[b].add(a)
    op4 = sum(not P.adj[b, c] for x in nb for b, c in itertools.combinations(nb[x], 2))
    return bad, op4


def work(task):
    """All primitive graphs that one choice of members gives: three members for (O1) and (O2), two for (O3)."""
    found, stats = {}, collections.Counter()
    if len(task) == 3:
        attach(task, 3, 1, found, stats)
        attach(task, 4, 2, found, stats)
    else:
        glue(*task, found, stats)
    return {k: P.E for k, P in found.items()}, stats


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=3)
    jobs = ap.parse_args().jobs
    t0 = time.time()
    L = {}
    record(3, [(0, 1, 2)], 1, L, collections.Counter())
    for E in (T, Z):
        assert linear(E) and not has_f7(E)
        record(10, E, 4, L, collections.Counter())
    done = set()
    closed = False
    with multiprocessing.Pool(jobs) as pool:
        for rnd in range(1, 9):
            keys = sorted(L)
            tasks = [*itertools.combinations_with_replacement(keys, 3)]
            tasks += [t for t in itertools.product(keys, repeat=2) if t[0][0] > 3 and t[1][0] > 3]
            tasks = [t for t in tasks if t not in done]
            done.update(tasks)
            new, stats = {}, collections.Counter()
            for found, st in pool.imap(work, [tuple(L[k] for k in t) for t in tasks], chunksize=4):
                stats += st
                new.update({k: Piece(k[0], E) for k, E in found.items() if k not in L})
            cells = dict(collections.Counter(k[:2] for k in new))
            print(f"round {rnd}: {len(L)} in, {len(new)} new", cells, dict(stats), f"{time.time() - t0:.0f}s", flush=True)
            L.update(new)
            if not new:
                closed = True
                break
    print("final list (n, m, tau):", dict(collections.Counter((k[0], k[1], P.tau) for k, P in L.items())))
    ok = {"closed": closed}
    ok["checks (a) and (b) empty"] = all(single_piece_checks(P) == (0, 0) for P in L.values())
    ok["every member is sparse"] = all(
        len(set().union(*s)) >= r + 2
        for P in L.values()
        for r in range(1, len(P.E) + 1)
        for s in itertools.combinations(P.E, r)
    )
    ok["2 tau - m = 1"] = all(2 * P.tau - len(P.E) == 1 for P in L.values())
    rows = (pathlib.Path(__file__).parent / "primitives.jsonl").read_text().splitlines()
    listed = [canon(r["n"], [tuple(e) for e in r["edges"]]) for r in map(json.loads, rows)]
    ok["equal to primitives.jsonl"] = len(listed) == len(set(listed)) and set(listed) == set(L)
    for name, good in ok.items():
        print("PASS" if good else "FAIL", name)
    return int(not all(ok.values()))


if __name__ == "__main__":
    sys.exit(main())
