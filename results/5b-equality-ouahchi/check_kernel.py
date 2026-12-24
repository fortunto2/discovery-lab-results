"""Tests of closure.py by direct computation, on random placements with members of every size.

(1) For (O1) and (O2): the program's grouped test "some tau-set of the members meets all new edges" against tau computed from the
    edges of the finished graph, and the sets of new edges met by the tau-sets of each member, recomputed one by one. (2) For (O3): the program's formula for tau of the glued graph against tau from the edges.
(3) Known positives: every listed graph is taken apart along (O1), (O2), (O3) in all ways, and the tests must accept each way.
(4) The tau and F7 routines against brute force on small random graphs. Fixed seed.
"""

import collections
import itertools
import json
import pathlib
import random
import sys

import closure as c


def tau(n, E):
    return c.tau_sets(n, E)[0]


def f7_brute(n, E):
    S = {frozenset(e) for e in E}
    F = [(1, 2, 3), (4, 5, 6), (0, 1, 4), (0, 2, 5), (0, 3, 6)]
    return any(all(frozenset(p[x] for x in e) in S for e in F) for p in itertools.permutations(range(n), 7))


def test(pieces, conn, pairs):
    """One placement: conn = connector as a vertex of each piece or None, pairs = [((piece, x), (piece, y)), ...].

    Returns (grouped test of closure.py says blocked, vertex count, edges)."""
    off = [0, pieces[0].n, pieces[0].n + pieces[1].n]
    N = sum(p.n for p in pieces) + 1
    fam = []
    for i, P in enumerate(pieces):
        ends = [(k, x) for k, q in enumerate(pairs, start=conn is not None) for j, x in sorted(q) if j == i]
        cons = tuple([0] * (conn is not None) + [k for k, _ in ends])
        slot = ([] if conn is None else [conn[i]]) + [x for _, x in ends]
        found = [f for f, a in P.types(cons, conn is not None).items() if (a == slot).all(axis=1).any()]
        assert len(found) == 1
        # the same family straight from the minimum transversals, without the grouping
        hits = {sum(1 << k for k in set(cons) if any(t >> x & 1 for x, q in zip(slot, cons, strict=True) if q == k)) for t in P.M}
        assert found[0] == sum(1 << h for h in range(16) if any(g & h == h for g in hits))
        fam.append(found[0])
    E = [tuple(x + o for x in e) for p, o in zip(pieces, off, strict=True) for e in p.E]
    E += [tuple(x + o for x, o in zip(conn, off, strict=True))] if conn else []
    E += [(*(x + off[i] for i, x in q), N - 1) for q in pairs]
    return not c.join(c.join(fam[0], fam[1]), fam[2]) >> 15 & 1, N, E


def place(rng, pieces, npairs):
    """Arguments of test() for a random placement as in attach(), or None if it is not admissible."""
    conn = [rng.randrange(P.n) for P in pieces] if npairs == 3 else None
    owner = [i for i in range(3) for _ in range(1 if conn else 2)]
    owner += [rng.randrange(3) for _ in range(2 * npairs - len(owner))]
    rng.shuffle(owner)
    if any(owner.count(i) > P.n for i, P in enumerate(pieces)):
        return None
    xs = [iter(rng.sample(range(P.n), owner.count(i))) for i, P in enumerate(pieces)]
    ends = [(i, next(xs[i])) for i in owner]
    pairs = list(zip(ends[::2], ends[1::2], strict=True))
    if any(i == j and pieces[i].adj[x, y] for (i, x), (j, y) in pairs):
        return None
    return pieces, conn, pairs


def split(n, E, at):
    """Components of the edge set E as pieces, with a map vertex -> (piece, label); None unless there are three, all tight and primitive."""
    comps = []
    for e in E:
        hit = [q for q in comps if any(set(e) & set(f) for f in q)]
        comps = [q for q in comps if q not in hit] + [[e, *(f for q in hit for f in q)]]
    if len(comps) != 3 or not at <= {x for e in E for x in e}:
        return None
    pieces, where = [], {}
    for i, q in enumerate(comps):
        vs = sorted({x for e in q for x in e})
        where |= {x: (i, j) for j, x in enumerate(vs)}
        F = [tuple(where[x][1] for x in e) for e in q]
        if 15 * tau(len(vs), F) != 3 * len(vs) + 4 * len(F) + 2 or c.has_join(len(vs), F):
            return None
        pieces.append(c.Piece(len(vs), F))
    return pieces, where


def undo(P):
    """All ways in which (O1) or (O2) gives the graph P, as arguments of test()."""
    for v in range(P.n):
        star = [[x for x in e if x != v] for e in P.E if v in e]
        rest = [e for e in P.E if v not in e]
        at = {x for q in star for x in q}
        for f in rest if len(star) == 3 else [None] * (len(star) == 4):
            got = split(P.n, [e for e in rest if e != f], at | set(f or ()))
            if got and (f is None or {got[1][x][0] for x in f} == {0, 1, 2}):
                pieces, where = got
                yield pieces, f and [x for _, x in sorted(where[x] for x in f)], [tuple(where[x] for x in q) for q in star]


def unglue(P, listed):
    """All ways in which (O3) gives the 17-vertex graph P: (D, e, C, vertices of C identified with e)."""
    for q in itertools.combinations(P.E, 7):
        rest = [f for f in P.E if f not in q]
        vq, vr = {x for f in q for x in f}, {x for f in rest for x in f}
        if len(vq) != 10 or len(vq & vr) > 3:
            continue
        for more in itertools.combinations(sorted(vq - vr), 3 - len(vq & vr)):  # vertices of e that are leaves of D
            e = tuple(sorted(vq & vr | set(more)))
            a, b = ({x: i for i, x in enumerate(sorted(vs))} for vs in (vr | set(e), vq))
            D, C = [tuple(a[x] for x in f) for f in [*rest, e]], [tuple(b[x] for x in f) for f in q]
            if len(a) == 10 and c.linear(D) and c.canon(10, D) in listed and c.canon(10, C) in listed:
                yield c.Piece(10, D), tuple(a[x] for x in e), c.Piece(10, C), [b[x] for x in e]


def glued(D, e, C, tr):
    """(formula of closure.py says tight, formula equals tau of the finished graph, vertex count, edges)."""
    rest = [f for f in D.E if f != tuple(sorted(e))]
    best = min(
        c.excess(D, {e[j] for j in S}, rest) + c.excess(C, frozenset(tr[j] for j in S)) - len(S)
        for r in range(4)
        for S in itertools.combinations(range(3), r)
    )
    mp = dict(zip(tr, e, strict=True))
    for x in range(C.n):
        mp.setdefault(x, D.n + len(mp) - 3)
    E = rest + [tuple(mp[x] for x in f) for f in C.E]
    return best == D.tau + C.tau - 1, tau(D.n + C.n - 3, E) == best, D.n + C.n - 3, E


def main():
    rng = random.Random(20261224)
    rows = map(json.loads, (pathlib.Path(__file__).parent / "primitives.jsonl").read_text().splitlines())
    members = [c.Piece(r["n"], [tuple(e) for e in r["edges"]]) for r in rows]
    res = collections.Counter()
    small, big = [P for P in members if P.n <= 10], [P for P in members if P.n > 10]
    jobs = [(q, None) for q in (3, 4) for _ in range(150)]  # members with at most 10 vertices, single edge often
    jobs += [(q, b) for q in (3, 4) for b in rng.sample(big, 6)]  # one member with 17 vertices, a few seconds each
    for npairs, extra in jobs:
        got = None
        while got is None:
            pieces = [rng.choice(small[:1] * 3 + small) for _ in range(2)]
            pieces.append(extra or rng.choice(small[:1] * 3 + small))
            got = place(rng, pieces, npairs)
        blocked, N, E = test(*got)
        size = "with 17-vertex member" if extra else "small members"
        t0 = sum(P.tau for P in pieces)
        res[f"(O{npairs - 2}) placements, {size}", "blocked" if blocked else "open", tau(N, E) == t0 + blocked] += 1
    big = [P for P in members if P.n > 3]
    for _ in range(120):
        D, C = rng.choice(big), rng.choice(big)
        tight, ok, _, _ = glued(D, rng.choice(D.E), C, rng.sample(range(C.n), 3))
        res["(O3) glues", "tight" if tight else "not tight", ok] += 1
    listed, whole = {c.canon(P.n, P.E) for P in members}, []
    for P in big:  # known positives: take the listed graphs apart in every way and put them together again
        ways = 0
        for args in undo(P):
            blocked, N, E = test(*args)
            ok = blocked and N == P.n and c.canon(N, E) == c.canon(P.n, P.E)
            res[f"(O{len(args[2]) - 2}) listed graph rebuilt", "blocked" if blocked else "open", ok] += 1
            ways += 1
        for args in unglue(P, listed) if P.n == 17 else ():
            tight, ok, N, E = glued(*args)
            ok = ok and tight and c.canon(N, E) == c.canon(P.n, P.E)
            res["(O3) listed graph rebuilt", "tight" if tight else "not tight", ok] += 1
            ways += 1
        whole += [] if ways else [P]
    res["listed graphs that no operation gives", "T and Z expected", {c.canon(P.n, P.E) for P in whole} == {c.canon(10, c.T), c.canon(10, c.Z)}] += len(whole)
    k = 0
    while k < 24:
        n = 7 if k % 2 else 8
        E = []
        for e in rng.sample(tr3 := list(itertools.combinations(range(n), 3)), len(tr3)):
            if all(len(set(e) & set(f)) <= 1 for f in E):
                E.append(e)
        t = min(len(X) for r in range(n + 1) for X in itertools.combinations(range(n), r) if all(set(X) & set(f) for f in E))
        res["tau and F7 by brute force", "F7" if c.has_f7(E) else "no F7", c.has_f7(E) == f7_brute(n, E) and tau(n, E) == t] += 1
        k += 1
    for key, cnt in sorted(res.items(), key=str):
        print("PASS" if key[2] else "FAIL", *key[:2], cnt)
    return int(not all(key[2] for key in res))


if __name__ == "__main__":
    sys.exit(main())
