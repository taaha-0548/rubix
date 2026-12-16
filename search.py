"""Phase 4: search for a Devil's algorithm of length 102,061.

Pick an order-36 element g and C = <g>. In the coset graph C\\Cay (102,060
vertices), find a Hamiltonian path P starting at the base coset B = C. It must
end at some y with a 2-step route y -> x -> B. The closed walk P + (y->x->B)
then has 102,059 + 2 = 102,061 steps and visits every coset. Lift it to a word
w. Then w is in C, and if w generates C, the prefixes of w^36 cover all of G.

Method: Pósa rotation-extension with a Warnsdorff extension rule (numba).
Rotations at the far end keep the start fixed, so they are reused to move the
endpoint until the target and voltage conditions hold.

Run:  python3 search.py [seed] [qtm|htm]
"""
import json
import math
import os
import sys
import time

import numpy as np
import numba as nb

import cube2 as c2
import devil
import schreier


@nb.njit(cache=True)
def _rotate(path, pos, i, plen):
    # reverse path[i+1 .. plen-1]
    a, b = i + 1, plen - 1
    while a < b:
        va, vb = path[a], path[b]
        path[a], path[b] = vb, va
        pos[vb], pos[va] = a, b
        a += 1
        b -= 1


@nb.njit(cache=True)
def hamiltonian_path(adj, start, seed, max_iter):
    np.random.seed(seed)
    n, d = adj.shape
    path = np.empty(n, dtype=np.int32)
    pos = np.full(n, -1, dtype=np.int32)
    unv = np.zeros(n, dtype=np.int32)   # number of unvisited neighbour slots
    for v in range(n):
        unv[v] = d
    path[0] = start
    pos[start] = 0
    for k in range(d):
        unv[adj[start, k]] -= 1
    plen = 1
    it = 0
    rotations = 0
    while plen < n and it < max_iter:
        it += 1
        end = path[plen - 1]
        best = -1
        bestdeg = 1 << 30
        for k in range(d):
            u = adj[end, k]
            if pos[u] < 0:
                key = unv[u] * 8 + np.random.randint(8)
                if key < bestdeg:
                    bestdeg = key
                    best = u
        if best >= 0:
            path[plen] = best
            pos[best] = plen
            plen += 1
            for k in range(d):
                unv[adj[best, k]] -= 1
            continue
        # rotation: pick a random in-path neighbour v != predecessor, != end
        for _t in range(20):
            k = np.random.randint(d)
            v = adj[end, k]
            if v != end and pos[v] != plen - 2:
                _rotate(path, pos, pos[v], plen)
                rotations += 1
                break
    return path, pos, plen, it, rotations


@nb.njit(cache=True)
def rotate_until(path, pos, adj, target, seed, max_rot):
    """Random rotations (start fixed) until target[end]. Returns #rotations or -1."""
    np.random.seed(seed)
    n, d = adj.shape
    for r in range(max_rot):
        end = path[n - 1]
        if target[end]:
            return r
        for _t in range(20):
            k = np.random.randint(d)
            v = adj[end, k]
            if v != end and pos[v] != n - 2:
                _rotate(path, pos, pos[v], n)
                break
    return -1


def lift(path, adj, rep, move):
    """Word for consecutive cosets in path (first matching label each step)."""
    word = []
    for a, b in zip(path[:-1], path[1:]):
        row = adj[a]
        ms = np.nonzero(row == b)[0]
        word.append(int(ms[0]))
    return word


def main(seed=1, metric="qtm"):
    os.makedirs("results", exist_ok=True)
    t0 = time.time()
    pm, tm = c2.build_move_tables()
    move = c2.full_move_table(pm, tm)
    names = list(c2.MOVE_NAMES)
    if metric == "htm":
        half = np.stack([move[move[:, 2 * f], 2 * f] for f in range(3)], axis=1)
        move = np.ascontiguousarray(np.concatenate([move, half], axis=1))
        names += ["U2", "R2", "F2"]
    goal = math.ceil(c2.N / 36)
    if metric == "qtm" and goal % 2 == 0:
        goal += 1   # parity: order-36 elements are odd, every quarter turn is odd
    close_steps = goal - (c2.N // 36 - 1)   # steps after the Hamiltonian path
    fmt = lambda w: " ".join(names[m] for m in w)
    cp, co = c2.all_elements()

    gw = schreier.find_order36_word()
    g = c2.word_value(gw)
    print("g =", c2.fmt(gw), "order", c2.order_of(g))
    coset, rep, adj, Lg = schreier.build(g, move, cp, co)
    nc = len(rep)
    B = int(coset[0])
    print(f"cosets {nc}, loops {(adj == np.arange(nc)[:, None]).sum()}, ({time.time()-t0:.1f}s)")
    # discrete log table on C: g^j index
    powers = [0]
    for _ in range(35):
        powers.append(int(Lg[powers[-1]]))
    dlog = {p: j for j, p in enumerate(powers)}

    # target endpoints y: a route of exactly close_steps moves from y to B
    nm = adj.shape[1]
    target = np.zeros(nc, dtype=np.bool_)
    reach = {B}
    for _ in range(close_steps):      # graph is symmetric (generator set closed under inverse)
        reach = set(int(y) for x in reach for y in adj[x])
    for y in reach:
        target[y] = True
    print(f"metric {metric}, goal length {goal}, closing steps {close_steps}")
    print("target endpoints:", int(target.sum()))

    path, pos, plen, it, rots = hamiltonian_path(adj, B, seed, 50_000_000)
    print(f"path length {plen}/{nc}, iterations {it}, rotations {rots} ({time.time()-t0:.1f}s)")
    if plen < nc:
        print("no Hamiltonian path found")
        return None

    tries = 0
    while tries < 2000:
        tries += 1
        r = rotate_until(path, pos, adj, target, seed * 100003 + tries, 10_000_000)
        if r < 0:
            print("rotation budget exhausted")
            return None
        y = int(path[-1])
        base_word = lift(path, adj, rep, move)
        # all ways to close from y to B in exactly close_steps moves
        import itertools
        for tail in itertools.product(range(nm), repeat=close_steps):
            x = y
            for m in tail:
                x = int(adj[x, m])
            if x != B:
                continue
            if True:
                word = base_word + list(tail)
                assert len(word) == goal
                e = 0
                for m in word:
                    e = int(move[e, m])
                k = dlog.get(e)
                assert k is not None, "lift not in C?"
                if math.gcd(k, 36) != 1:
                    continue
                cnt, mrep = devil.coverage(move, np.array(word, dtype=np.int64), c2.N)
                print(f"try {tries}: closing via {fmt(tail)}, "
                      f"voltage g^{k}, coverage {cnt}/{c2.N}, period {mrep}")
                if cnt == c2.N:
                    suffix = "" if metric == "qtm" else "_" + metric
                    with open(f"results/w{suffix}.txt", "w") as f:
                        f.write(fmt(word) + "\n")
                    json.dump({"metric": metric, "length": len(word), "g_word": c2.fmt(gw),
                               "voltage_k": k, "seed": seed, "tries": tries,
                               "seconds": time.time() - t0},
                              open(f"results/search{suffix}.json", "w"), indent=1)
                    print(f"FOUND Devil's algorithm of length {len(word)} ({time.time()-t0:.1f}s)")
                    return word
        # perturb: one random rotation so the next search starts elsewhere
        rotate_until(path, pos, adj, np.zeros(nc, dtype=np.bool_), seed + tries, 1 + tries % 7)
    return None


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1,
         sys.argv[2] if len(sys.argv) > 2 else "qtm")
