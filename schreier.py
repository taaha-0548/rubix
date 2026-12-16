"""Schreier coset graph  C \\ Cay(G, S)  for a cyclic subgroup C = <g>.

Cosets are orbits of left multiplication by g: C*x = {g^j * x}.
Edges: C*x --m--> C*(x*m). This is well defined because left and right
multiplication commute.
"""
import numpy as np
import numba as nb

import cube2 as c2


@nb.njit(cache=True)
def _orbits(L, n):
    coset = np.full(n, -1, dtype=np.int32)
    rep = np.empty(n, dtype=np.int32)
    k = 0
    for x in range(n):
        if coset[x] >= 0:
            continue
        y = x
        while coset[y] < 0:
            coset[y] = k
            y = L[y]
        rep[k] = x
        k += 1
    return coset, rep[:k]


def build(g, move, cp, co):
    Lg = c2.left_mul_table(g, cp, co)
    coset, rep = _orbits(Lg, c2.N)
    nc = len(rep)
    adj = coset[move[rep]]          # (nc, 6): neighbour coset via each move
    return coset, rep, adj.astype(np.int32), Lg


def find_order36_word(max_len=8):
    """Shortest word (lexicographically first) whose value has order 36."""
    import itertools
    for L in range(1, max_len + 1):
        for w in itertools.product(range(6), repeat=L):
            if any(w[i] == (w[i + 1] ^ 1) for i in range(L - 1)):
                continue
            if c2.order_of(c2.word_value(list(w))) == 36:
                return list(w)
    return None
