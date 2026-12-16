"""Phase 1 and Phase 2: validate the engine, then derive the lower bound.

Run:  python3 analyze.py
Writes results/analysis.json.
"""
import json
import math
import os
import random
import time
from collections import Counter

import numpy as np
import numba as nb

import cube2 as c2

KNOWN_QTM = [1, 6, 27, 120, 534, 2256, 8969, 33058, 114149, 360508,
             930588, 1350852, 782536, 90280, 276]


@nb.njit(cache=True)
def bfs(move, moves_used):
    n = move.shape[0]
    dist = np.full(n, -1, dtype=np.int8)
    dist[0] = 0  # index 0 must be the identity (checked by the caller)
    frontier = np.zeros(n, dtype=np.int32)
    frontier[0] = 0
    fsize = 1
    nxt = np.zeros(n, dtype=np.int32)
    d = 0
    while fsize > 0:
        nsize = 0
        for k in range(fsize):
            x = frontier[k]
            for m in moves_used:
                y = move[x, m]
                if dist[y] < 0:
                    dist[y] = d + 1
                    nxt[nsize] = y
                    nsize += 1
        frontier, nxt = nxt, frontier
        fsize = nsize
        d += 1
    return dist


def main():
    os.makedirs("results", exist_ok=True)
    out = {}
    t0 = time.time()

    # --- coordinate round trip
    assert c2.encode(c2.IDENTITY) == 0, "identity must be index 0"
    for _ in range(2000):
        i = random.randrange(c2.N)
        assert c2.encode(c2.decode(i)) == i
    pm, tm = c2.build_move_tables()
    move = c2.full_move_table(pm, tm)
    # move table agrees with group multiplication
    mv = c2.move_elements()
    for _ in range(2000):
        i = random.randrange(c2.N)
        m = random.randrange(6)
        assert move[i, m] == c2.encode(c2.mul(c2.decode(i), mv[m]))
    # inverse pairs
    for m in range(6):
        assert np.array_equal(move[move[:, m], m ^ 1], np.arange(c2.N, dtype=np.int32))
    print(f"engine ok ({time.time()-t0:.1f}s)")

    # --- QTM BFS
    dist = bfs(move, np.arange(6))
    qtm = np.bincount(dist).tolist()
    print("QTM distribution:", qtm)
    assert qtm == KNOWN_QTM, "QTM distance table mismatch"
    out["qtm_distribution"] = qtm

    # --- HTM BFS (add half turns as extra columns)
    half = np.stack([move[move[:, 2 * f], 2 * f] for f in range(3)], axis=1)
    move_htm = np.concatenate([move, half], axis=1)
    dist_h = bfs(move_htm, np.arange(9))
    htm = np.bincount(dist_h).tolist()
    print("HTM distribution:", htm, "God's number", len(htm) - 1)
    assert len(htm) - 1 == 11
    out["htm_distribution"] = htm

    # --- element orders and parity, exhaustive over all 3,674,160 elements
    cp, co = c2.all_elements()
    enc = c2.encode_arrays(cp, co)
    assert np.array_equal(enc, np.arange(c2.N, dtype=np.int32))
    orders = np.zeros(c2.N, dtype=np.int32)
    parity = np.zeros(c2.N, dtype=np.int8)
    c2.element_orders(cp, co, orders, parity)
    # brute-force cross-check of the cycle-type formula on a sample
    for _ in range(300):
        i = random.randrange(c2.N)
        assert c2.order_of(c2.decode(i)) == orders[i]
    # parity of a word = its length mod 2 (every quarter turn is a 4-cycle)
    assert all(parity[move[0, m]] == 1 for m in range(6))
    hist = {}
    for o, p in zip(orders.tolist(), parity.tolist()):
        hist.setdefault(o, [0, 0])[p] += 1
    hist = dict(sorted(hist.items()))
    print("order -> [even count, odd count]")
    for o, (e, od) in hist.items():
        print(f"  {o:3d}: {e:8d} {od:8d}")
    out["order_parity_hist"] = {str(k): v for k, v in hist.items()}

    # --- lower bound.  A Devil's algorithm w with value g, order m and length L
    # covers at most L*m states, and L = parity(g) (mod 2).
    lb_rows = []
    for o, (e, od) in hist.items():
        for p, cnt in ((0, e), (1, od)):
            if cnt == 0 or o == 1:
                continue
            L = math.ceil(c2.N / o)
            if L % 2 != p:
                L += 1
            lb_rows.append((L, o, p))
    lb_rows.sort()
    print("smallest admissible lengths (L, order, parity):", lb_rows[:6])
    out["lower_bound"] = lb_rows[0][0]
    out["lower_bound_rows"] = lb_rows[:10]

    # --- order-36 elements: conjugacy classes of cyclic subgroups.
    idx36 = np.nonzero(orders == 36)[0]
    out["n_order36"] = int(len(idx36))
    print("order-36 elements:", len(idx36), "cyclic subgroups:", len(idx36) // 12)
    json.dump(out, open("results/analysis.json", "w"), indent=1)
    print(f"done ({time.time()-t0:.1f}s)")


if __name__ == "__main__":
    main()
