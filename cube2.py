"""2x2x2 Pocket Cube group engine (corner DBL held fixed).

Model
-----
Corners use Kociemba's numbering:
    URF=0 UFL=1 ULB=2 UBR=3 DFR=4 DLF=5 DBL=6 DRB=7
DBL (6) never moves, because the generators are U, R, F only.
A group element is (cp, co): cp[i] is the cubie at position i, co[i] its twist.

Product convention: (a*b).cp[i] = a.cp[b.cp[i]] and
(a*b).co[i] = (a.co[b.cp[i]] + b.co[i]) % 3. Applying move m to state s gives s*m,
so a word w1..wL evaluates to w1*w2*...*wL.

Coordinates
-----------
- perm  in [0, 5040): Lehmer rank of the 7 movable cubies (position 7 is mapped to 6).
- twist in [0, 729):  base-3 twists of positions 0..5. Position 7 is fixed by the
  sum-zero rule, and position 6 always has twist 0.
- index = perm * 729 + twist, so N = 3,674,160.

Twist and perm coordinates transform independently under moves, so the move
tables are just perm_move[5040, 6] and twist_move[729, 6].
"""
from __future__ import annotations

import itertools
import math
import numpy as np
import numba as nb

N_PERM = 5040
N_TWIST = 729
N = N_PERM * N_TWIST  # 3,674,160

MOVE_NAMES = ["U", "U'", "R", "R'", "F", "F'"]
MOVE_INDEX = {n: i for i, n in enumerate(MOVE_NAMES)}

# Quarter turns (clockwise), Kociemba definitions.
_BASIC = {
    "U": ([3, 0, 1, 2, 4, 5, 6, 7], [0, 0, 0, 0, 0, 0, 0, 0]),
    "R": ([4, 1, 2, 0, 7, 5, 6, 3], [2, 0, 0, 1, 1, 0, 0, 2]),
    "F": ([1, 5, 2, 3, 0, 4, 6, 7], [1, 2, 0, 0, 2, 1, 0, 0]),
}
_POS = [0, 1, 2, 3, 4, 5, 7]  # movable positions


def mul(a, b):
    acp, aco = a
    bcp, bco = b
    cp = [acp[bcp[i]] for i in range(8)]
    co = [(aco[bcp[i]] + bco[i]) % 3 for i in range(8)]
    return cp, co


IDENTITY = (list(range(8)), [0] * 8)


def _power(e, k):
    r = IDENTITY
    for _ in range(k):
        r = mul(r, e)
    return r


def move_elements():
    """Group elements of the six generators, in MOVE_NAMES order."""
    out = []
    for f in "URF":
        q = (list(_BASIC[f][0]), list(_BASIC[f][1]))
        out.append(q)
        out.append(_power(q, 3))
    return out


# ---------------------------------------------------------------- coordinates
def perm_rank(cp) -> int:
    seq = [6 if cp[p] == 7 else cp[p] for p in _POS]
    r = 0
    for i in range(7):
        smaller = sum(1 for j in range(i + 1, 7) if seq[j] < seq[i])
        r = r * (7 - i) + smaller
    return r


def perm_unrank(r: int):
    digits = []
    for base in range(1, 8):  # extract mixed-radix digits, least significant first
        digits.append(r % base)
        r //= base
    digits = digits[::-1]  # digits[i] has radix 7-i
    avail = list(range(7))
    seq = [avail.pop(d) for d in digits]
    cp = [0] * 8
    cp[6] = 6
    for p, v in zip(_POS, seq):
        cp[p] = 7 if v == 6 else v
    return cp


def twist_rank(co) -> int:
    t = 0
    for i in range(6):
        t = t * 3 + co[i]
    return t


def twist_unrank(t: int):
    co = [0] * 8
    for i in range(5, -1, -1):
        co[i] = t % 3
        t //= 3
    co[7] = (-sum(co[:6])) % 3
    return co


def encode(e) -> int:
    return perm_rank(e[0]) * N_TWIST + twist_rank(e[1])


def decode(idx: int):
    return perm_unrank(idx // N_TWIST), twist_unrank(idx % N_TWIST)


# ------------------------------------------------------------- move tables
def build_move_tables():
    mv = move_elements()
    pm = np.zeros((N_PERM, 6), dtype=np.int32)
    tm = np.zeros((N_TWIST, 6), dtype=np.int32)
    for r in range(N_PERM):
        cp = perm_unrank(r)
        for m in range(6):
            pm[r, m] = perm_rank([cp[mv[m][0][i]] for i in range(8)])
    for t in range(N_TWIST):
        co = twist_unrank(t)
        for m in range(6):
            mcp, mco = mv[m]
            tm[t, m] = twist_rank([(co[mcp[i]] + mco[i]) % 3 for i in range(8)])
    return pm, tm


def full_move_table(pm, tm):
    """move[x, m] = index(x * m), shape (N, 6), int32."""
    p = np.arange(N, dtype=np.int64) // N_TWIST
    t = np.arange(N, dtype=np.int64) % N_TWIST
    return (pm[p] * N_TWIST + tm[t]).astype(np.int32)


# --------------------------------------------------- full element arrays
def all_elements():
    """cp, co arrays of shape (N, 8), int8, for every index."""
    perms = np.array([perm_unrank(r) for r in range(N_PERM)], dtype=np.int8)
    twists = np.array([twist_unrank(t) for t in range(N_TWIST)], dtype=np.int8)
    cp = np.repeat(perms, N_TWIST, axis=0)
    co = np.tile(twists, (N_PERM, 1))
    return cp, co


@nb.njit(cache=True)
def _encode_arrays(cp, co, out):
    n = cp.shape[0]
    pos = np.array([0, 1, 2, 3, 4, 5, 7])
    seq = np.empty(7, dtype=np.int64)
    for k in range(n):
        for i in range(7):
            v = cp[k, pos[i]]
            seq[i] = 6 if v == 7 else v
        r = 0
        for i in range(7):
            s = 0
            for j in range(i + 1, 7):
                if seq[j] < seq[i]:
                    s += 1
            r = r * (7 - i) + s
        t = 0
        for i in range(6):
            t = t * 3 + co[k, i]
        out[k] = r * 729 + t


def encode_arrays(cp, co):
    out = np.empty(cp.shape[0], dtype=np.int32)
    _encode_arrays(cp, co, out)
    return out


@nb.njit(cache=True)
def _left_mul(gcp, gco, cp, co, out_cp, out_co):
    # (g*x).cp[i] = g.cp[x.cp[i]],  co[i] = (g.co[x.cp[i]] + x.co[i]) % 3
    n = cp.shape[0]
    for k in range(n):
        for i in range(8):
            j = cp[k, i]
            out_cp[k, i] = gcp[j]
            out_co[k, i] = (gco[j] + co[k, i]) % 3


def left_mul_table(g, cp, co):
    """L[x] = index(g * x) for every index x."""
    gcp = np.array(g[0], dtype=np.int8)
    gco = np.array(g[1], dtype=np.int8)
    ocp = np.empty_like(cp)
    oco = np.empty_like(co)
    _left_mul(gcp, gco, cp, co, ocp, oco)
    return encode_arrays(ocp, oco)


@nb.njit(cache=True)
def element_orders(cp, co, orders, parity):
    n = cp.shape[0]
    seen = np.zeros(8, dtype=np.bool_)
    for k in range(n):
        for i in range(8):
            seen[i] = False
        o = 1
        par = 0
        for i in range(8):
            if seen[i]:
                continue
            L = 0
            tw = 0
            j = i
            while not seen[j]:
                seen[j] = True
                tw += co[k, j]
                j = cp[k, j]
                L += 1
            par += L - 1
            c = L * (3 if tw % 3 != 0 else 1)
            a, b = o, c
            while b:
                a, b = b, a % b
            o = o // a * c
        orders[k] = o
        parity[k] = par & 1


def word_value(word):
    mv = move_elements()
    e = IDENTITY
    for m in word:
        e = mul(e, mv[m])
    return e


def order_of(e) -> int:
    o, x = 1, e
    while x != IDENTITY:
        x = mul(x, e)
        o += 1
    return o


def parse(s: str):
    return [MOVE_INDEX[t] for t in s.split()]


def fmt(word):
    return " ".join(MOVE_NAMES[m] for m in word)
