"""Independent verifier for a 2x2x2 Devil's algorithm.

Shares NO code with cube2.py / search.py. The cube is modelled from 3D geometry:
24 stickers, each a (cubie position, outward normal) pair. U, R, F are
clockwise 90-degree rotations of the y>0, x>0, z>0 layers about the face's
outward axis. Corner DBL = (-1,-1,-1) never moves.

Checks:
  1. BFS over sticker states: the group has exactly 3,674,160 states.
  2. Walk the prefixes of w^m from solved, where m is the first repeat with
     w^m = solved. The number of distinct prefix states must equal the group
     size. That is exactly the Devil's condition: from start s the cube is
     solved after prefix p iff s = p^-1.
  3. Directly simulate the definition from random scrambles.

Usage: python3 verify.py results/w.txt
"""
import itertools
import random
import sys
import time

import numpy as np

# ---- geometry -----------------------------------------------------------
AXIS = {"U": (1, 1), "R": (0, 1), "F": (2, 1)}  # (axis index, +side)


def rot_cw(v, axis):
    """Clockwise 90 deg about the +axis direction, viewed from outside (= -90 deg)."""
    x, y, z = v
    if axis == 0:   # about +x: (x, y, z) -> (x, z, -y)
        return (x, z, -y)
    if axis == 1:   # about +y: (x, y, z) -> (-z, y, x)
        return (-z, y, x)
    return (y, -x, z)  # about +z: (x, y, z) -> (y, -x, z)


STICKERS = []
for pos in itertools.product((-1, 1), repeat=3):
    for a in range(3):
        nrm = [0, 0, 0]
        nrm[a] = pos[a]
        STICKERS.append((pos, tuple(nrm)))
SIDX = {s: i for i, s in enumerate(STICKERS)}
assert len(STICKERS) == 24


def face_perm(face):
    axis, side = AXIS[face]
    # new_state[dest] = old_state[src] for stickers moved by the turn
    perm = list(range(24))
    for i, (pos, nrm) in enumerate(STICKERS):
        if pos[axis] == side:
            j = SIDX[(rot_cw(pos, axis), rot_cw(nrm, axis))]
            perm[j] = i
    return np.array(perm, dtype=np.int64)


def build_moves():
    mv = {}
    for f in "URF":
        p = face_perm(f)
        mv[f] = p
        mv[f + "'"] = p[p[p]]  # three quarter turns (perm composition)
        mv[f + "2"] = p[p]     # half turn (used by half-turn-metric words)
    return mv


def color_of(n):
    return {(0, 1): 0, (0, -1): 1, (1, 1): 2, (1, -1): 3, (2, 1): 4, (2, -1): 5}[
        next((a, n[a]) for a in range(3) if n[a] != 0)]


SOLVED = np.array([color_of(n) for _, n in STICKERS], dtype=np.uint8)


def apply(state, perm):
    return state[perm]


def keys(states):
    """Pack (k, 24) uint8 colours (values < 6) into 72-bit keys as (hi, lo) uint64."""
    s = states.astype(np.uint64)
    lo = np.zeros(len(s), dtype=np.uint64)
    hi = np.zeros(len(s), dtype=np.uint64)
    for i in range(21):
        lo = lo * np.uint64(6) + s[:, i]
    for i in range(21, 24):
        hi = hi * np.uint64(6) + s[:, i]
    return hi * np.uint64(1 << 40) + (lo >> np.uint64(24)), lo & np.uint64((1 << 24) - 1)


def unique_count(states):
    hi, lo = keys(states)
    arr = np.stack([hi, lo], axis=1)
    return len(np.unique(arr, axis=0))


def group_size(mv):
    frontier = SOLVED[None, :]
    seen = set()
    hi, lo = keys(frontier)
    seen.update(zip(hi.tolist(), lo.tolist()))
    while len(frontier):
        nxt = np.concatenate([frontier[:, mv[k]] for k in mv if not k.endswith("2")])
        hi, lo = keys(nxt)
        new_idx = []
        for i, k in enumerate(zip(hi.tolist(), lo.tolist())):
            if k not in seen:
                seen.add(k)
                new_idx.append(i)
        frontier = nxt[new_idx]
    return len(seen)


def prefix_states(perms):
    """Colour states of all prefixes of w^m from solved, where m = ord(val(w))."""
    states = []
    s = SOLVED.copy()
    m = 0
    while True:
        for p in perms:
            states.append(s)
            s = s[p]
        m += 1
        if np.array_equal(s, SOLVED):
            return m, np.array(states)
        assert m <= 1000


def value_perm(perms):
    """Sticker permutation P of a word: the state after the word is SOLVED[P]."""
    P = np.arange(24)
    for p in perms:
        P = P[p]
    return P


def main(path):
    t0 = time.time()
    mv = build_moves()
    # sanity: every quarter turn has order 4 and the three faces generate
    for f in "URF":
        s = SOLVED
        for _ in range(4):
            s = apply(s, mv[f])
        assert np.array_equal(s, SOLVED)
    word = open(path).read().split()
    perms = [mv[t] for t in word]
    L = len(word)
    print("word length", L)

    G = group_size(mv)
    print(f"group size from sticker BFS: {G} ({time.time()-t0:.0f}s)")
    assert G == 3674160

    # walk prefixes of w^m
    m, states = prefix_states(perms)
    distinct = unique_count(states)
    print(f"order of w: {m}; prefixes walked: {len(states)}; distinct: {distinct} "
          f"({time.time()-t0:.0f}s)")
    assert distinct == G, "NOT a Devil's algorithm"

    # direct check of the definition from random scrambles
    rng = random.Random(12345)
    names = [k for k in mv if not k.endswith("2")]
    worst = 0
    for trial in range(200):
        s = SOLVED.copy()
        for _ in range(200):
            s = s[mv[rng.choice(names)]]
        steps = 0
        while not np.array_equal(s, SOLVED):
            s = s[perms[steps % L]]
            steps += 1
            assert steps <= m * L
        worst = max(worst, steps)
    print(f"200 random scrambles solved by repeating w; max moves used {worst} "
          f"(<= {m*L}) ({time.time()-t0:.0f}s)")
    print("VERIFIED: Devil's algorithm of length", L)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results/w.txt")
