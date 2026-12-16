"""Free-orientation 2x2x2: lower bound and Devil's-algorithm search.

Lower bound
-----------
Let w be a word with value h, m = ord(h), L = |w|. The prefixes of w^m are
h^j * p_i, so the states-up-to-rotation they reach number at most m*L. A Devil's
algorithm needs m*L >= 3,674,160. An exhaustive table of element orders over all
88,179,840 elements gives the bound.

Search
------
Fix h0 of maximal order m and H = <h0>. Left multiplication by H acts on the
states-up-to-rotation G/Rot. The quotient graph H \\ G / Rot has vertices = double
cosets H x Rot and edges x ~ x*s. It is well defined because Rot normalises the
set of face turns. A word w is a Devil's algorithm with <value(w)> = H iff its
prefixes meet every double coset and value(w) generates H.

If H acts freely on G/Rot, there are 3,674,160 / m double cosets. A Hamiltonian
cycle in the quotient graph whose lift w lies in H and generates H gives a Devil's
algorithm of length exactly 3,674,160 / m, matching the lower bound.

Run:  python3 freesearch.py [seed] [extra] [qtm|htm]
      (default extra=0 -> length 81,648; htm adds the six half turns)
"""
import json
import math
import os
import sys
import time

import numpy as np
import numba as nb

import cube2free as cf
from cube2free import lmul, rmul
from search import hamiltonian_path, rotate_until


@nb.njit(cache=True)
def label_double_cosets(gcp, gco, rpt, rtt, rgen, perms, twists, n):
    """Orbits of x -> g*x and x -> x*r (r in the rotation generators)."""
    label = np.full(n, -1, dtype=np.int32)
    reps = np.empty(n // 24 + 1, dtype=np.int32)
    stack = np.empty(4096, dtype=np.int32)
    bcp = np.empty(8, dtype=np.int8)
    bco = np.empty(8, dtype=np.int8)
    k = 0
    min_size = n
    max_size = 0
    for x in range(n):
        if label[x] >= 0:
            continue
        label[x] = k
        reps[k] = x
        sp = 0
        stack[sp] = x
        sp += 1
        size = 1
        while sp > 0:
            sp -= 1
            y = stack[sp]
            z = lmul(gcp, gco, y, perms, twists, bcp, bco)
            if label[z] < 0:
                label[z] = k
                stack[sp] = z
                sp += 1
                size += 1
            for j in rgen:
                z = rmul(y, j, rpt, rtt)
                if label[z] < 0:
                    label[z] = k
                    stack[sp] = z
                    sp += 1
                    size += 1
        if size < min_size:
            min_size = size
        if size > max_size:
            max_size = size
        k += 1
    return label, reps[:k], min_size, max_size


@nb.njit(cache=True)
def quotient_adj(label, reps, mpt, mtt, nm):
    k = reps.shape[0]
    adj = np.empty((k, nm), dtype=np.int32)
    for v in range(k):
        for m in range(nm):
            adj[v, m] = label[rmul(reps[v], m, mpt, mtt)]
    return adj


@nb.njit(cache=True)
def lift(path_closed, label, mpt, mtt, nm):
    """Lift a closed vertex walk (path_closed[0] == path_closed[-1]) to a word."""
    L = path_closed.shape[0] - 1
    word = np.empty(L, dtype=np.int64)
    x = 0
    for t in range(L):
        target = path_closed[t + 1]
        found = -1
        for m in range(nm):
            if label[rmul(x, m, mpt, mtt)] == target:
                found = m
                break
        if found < 0:
            return word, -1
        word[t] = found
        x = rmul(x, found, mpt, mtt)
    return word, x


@nb.njit(cache=True)
def free_coverage(word, mpt, mtt, rpt, rtt, n):
    """#distinct states-up-to-rotation among prefixes of w^m, and m."""
    seen = np.zeros(n, dtype=np.bool_)   # indexed by min over the rotation class
    x = 0
    count = 0
    reps = 0
    while True:
        for mv in word:
            c = x
            for j in range(24):
                y = rmul(x, j, rpt, rtt)
                if y < c:
                    c = y
            if not seen[c]:
                seen[c] = True
                count += 1
            x = rmul(x, mv, mpt, mtt)
        reps += 1
        if x == 0:
            return count, reps
        if reps > 1000:
            return -1, reps


def main(seed=1, extra=0, metric="qtm"):
    nm = cf.N_QTM if metric == "qtm" else cf.N_HTM
    suffix = "" if metric == "qtm" else "_htm"
    os.makedirs("results", exist_ok=True)
    t0 = time.time()
    out = {}
    mpt, mtt = cf.right_tables(cf.move_elements())
    rot, rgens = cf.rotations()
    rpt, rtt = cf.right_tables(rot + rgens)       # columns 0..23 rotations, 24..26 generators
    print(f"tables ({time.time()-t0:.0f}s)")

    # ---- exhaustive order / parity table
    orders = np.zeros(cf.N, dtype=np.int16)
    parity = np.zeros(cf.N, dtype=np.int8)
    cf.element_orders(cf.PERMS, cf.TWISTS, orders, parity)
    hist = {}
    for o in np.unique(orders):
        sel = orders == o
        odd = int(parity[sel].sum())
        hist[int(o)] = [int(sel.sum()) - odd, odd]
    print("order -> [even, odd]:", hist)
    out["order_parity_hist"] = {str(k): v for k, v in hist.items()}
    rows = []
    for o, (e, od) in hist.items():
        for p, cnt in ((0, e), (1, od)):
            if cnt and o > 1:
                L = math.ceil(cf.N_STATES / o)
                if metric == "qtm" and L % 2 != p:   # every quarter turn is odd
                    L += 1
                rows.append((L, o, p))
    rows.sort()
    out["lower_bound"] = rows[0][0]
    out["lower_bound_rows"] = rows[:6]
    print("lower bound rows (L, order, parity):", rows[:6])
    del orders, parity

    # ---- quotient graph for H = <U R' D D>
    gword = cf.parse("U R' D D")
    g = cf.word_value(gword)
    m = cf.order_of(g)
    gcp = np.array(g[0], dtype=np.int8)
    gco = np.array(g[1], dtype=np.int8)
    label, reps, smin, smax = label_double_cosets(
        gcp, gco, rpt, rtt, np.array([24, 25, 26]), cf.PERMS, cf.TWISTS, cf.N)
    nv = len(reps)
    print(f"double cosets {nv}, sizes {smin}..{smax} ({time.time()-t0:.0f}s)")
    assert smin == smax == m * 24, "H does not act freely"
    adj = quotient_adj(label, reps, mpt, mtt, nm)
    B = int(label[0])
    # Close the Hamiltonian path back to B in (1 + extra) moves, so the length is
    # 81,647 + 1 + extra. extra = 0 targets 81,648; extra = 2 targets 81,650.
    close = 1 + extra
    reach = {B}
    for _ in range(close):
        reach = {int(y) for x in reach for y in adj[x]}
    target = np.zeros(nv, dtype=np.bool_)
    target[list(reach)] = True
    print(f"closing steps {close}, target endpoints {int(target.sum())}")

    # H as a set, with discrete log
    bcp = np.empty(8, dtype=np.int8)
    bco = np.empty(8, dtype=np.int8)
    powers = [0]
    for _ in range(m - 1):
        powers.append(int(cf.lmul(gcp, gco, powers[-1], cf.PERMS, cf.TWISTS, bcp, bco)))
    dlog = {p: j for j, p in enumerate(powers)}

    path, pos, plen, it, rots = hamiltonian_path(adj, B, seed, 50_000_000)
    print(f"Hamiltonian path {plen}/{nv}, iterations {it}, rotations {rots} ({time.time()-t0:.0f}s)")
    if plen < nv:
        return None
    # Re-choose move labels on the last T path steps. In the free model, D and U (and
    # L/R, B/F) lead to the same state up to rotation but leave the cube in a
    # different orientation, so these choices steer the rotation part of value(w).
    # The first-choice lift alone only ever uses U, R, F; then DBL never moves and
    # value(w) can generate H only if g fixes DBL, which it does not.
    T = 10
    n = len(path)

    def tails(x, verts, i):
        """All label choices from element x along vertices verts[i:], then `close`
        free moves ending in base vertex B."""
        if i < len(verts):
            for mv_ in range(nm):
                y = int(cf.rmul(x, mv_, mpt, mtt))
                if label[y] == verts[i]:
                    for z, t in tails(y, verts, i + 1):
                        yield z, [mv_] + t
            return
        for tail in itertools.product(range(nm), repeat=close):
            z = x
            for mv_ in tail:
                z = int(cf.rmul(z, mv_, mpt, mtt))
            if label[z] == B:
                yield z, list(tail)

    import itertools
    for tries in range(1, 5001):
        if rotate_until(path, pos, adj, target, seed * 7919 + tries, 50_000_000) < 0:
            print("rotation budget exhausted")
            return None
        head = path[: n - T].astype(np.int32)
        word0, xmid = lift(head, label, mpt, mtt, nm)        # first-choice lift up to step n-T-1
        for x, tail in tails(int(xmid), path[n - T:], 0):
            k = dlog.get(x)
            if k is None or math.gcd(k, m) != 1:
                continue
            word = np.concatenate([word0, tail]).astype(np.int64)
            cnt, per = free_coverage(word, mpt, mtt, rpt, rtt, cf.N)
            print(f"try {tries}: length {len(word)}, value h^{k}, coverage {cnt}/{cf.N_STATES}, "
                  f"period {per}")
            if cnt == cf.N_STATES:
                fname = f"results/w_free{suffix}.txt"
                with open(fname, "w") as f:
                    f.write(cf.fmt(word) + "\n")
                out.update({"metric": metric, "length": int(len(word)), "h_word": cf.fmt(gword), "voltage_k": k,
                            "seed": seed, "tries": tries, "relabelled_tail_steps": T,
                            "seconds": time.time() - t0})
                json.dump(out, open(f"results/search_free{suffix}.json", "w"), indent=1)
                print(f"FOUND free-orientation Devil's algorithm of length {len(word)} "
                      f"({time.time()-t0:.0f}s)")
                return word
            break
        rotate_until(path, pos, adj, np.zeros(nv, dtype=np.bool_), seed + tries, 1 + tries % 5)
    print("no success within try budget")
    return None

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1,
         int(sys.argv[2]) if len(sys.argv) > 2 else 0,
         sys.argv[3] if len(sys.argv) > 3 else "qtm")
