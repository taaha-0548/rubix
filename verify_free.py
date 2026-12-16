"""Independent verifier for FREE-ORIENTATION 2x2x2 Devil's algorithms.

Shares no code with cube2free.py / freesearch.py; it borrows only the geometry
helpers of verify.py. All six faces turn; a state is solved iff every face is
one colour (any orientation).

Checks:
  1. Walk the prefixes of w^m from solved until the stickers are exactly solved
     again (m repeats). Canonicalise each prefix state up to the 24 whole-cube
     rotations and count distinct classes. This must be 3,674,160
     (= 8! * 3^7 / 24, also the fixed-corner group size verified by sticker BFS
     in verify.py).
  2. From random scrambles in random orientations, repeating w reaches a
     monochrome-faces state.

Usage: python3 verify_free.py results/w_free.txt
"""
import itertools
import random
import sys
import time

import numpy as np

from verify import STICKERS, SIDX, SOLVED, keys, prefix_states

N_STATES = 3674160
FACES = {"U": (1, 1), "D": (1, -1), "R": (0, 1), "L": (0, -1), "F": (2, 1), "B": (2, -1)}


def rot_about(v, axis, quarter_turns_cw_from_plus):
    """Rotate v clockwise (viewed from +axis) by the given number of quarter turns."""
    for _ in range(quarter_turns_cw_from_plus % 4):
        x, y, z = v
        if axis == 0:
            v = (x, z, -y)
        elif axis == 1:
            v = (-z, y, x)
        else:
            v = (y, -x, z)
    return v


def perm_for(pred, axis, q):
    perm = list(range(24))
    for i, (pos, nrm) in enumerate(STICKERS):
        if pred(pos):
            j = SIDX[(rot_about(pos, axis, q), rot_about(nrm, axis, q))]
            perm[j] = i
    return np.array(perm, dtype=np.int64)


def build_moves():
    mv = {}
    for f, (axis, side) in FACES.items():
        q = 1 if side == 1 else 3   # clockwise seen from outside the face
        p = perm_for(lambda pos, a=axis, s=side: pos[a] == s, axis, q)
        mv[f] = p
        mv[f + "'"] = p[p[p]]
        mv[f + "2"] = p[p]
    return mv


def build_rotations():
    gens = [perm_for(lambda pos: True, a, 1) for a in range(3)]
    ident = np.arange(24)
    rots = {tuple(ident)}
    frontier = [ident]
    while frontier:
        nxt = []
        for r in frontier:
            for g in gens:
                c = r[g]
                if tuple(c) not in rots:
                    rots.add(tuple(c))
                    nxt.append(c)
        frontier = nxt
    assert len(rots) == 24
    return [np.array(r) for r in rots]


FACE_STICKERS = [[i for i, (_, n) in enumerate(STICKERS) if n[a] == s]
                 for a in range(3) for s in (1, -1)]


FACE_ARR = np.array(FACE_STICKERS)


def monochrome(state):
    f = state[FACE_ARR]
    return bool((f == f[:, :1]).all())


def distinct_up_to_rotation(states, rots):
    """Number of distinct states after canonicalising each one: its key is the
    smallest key among the 24 rotated copies state[r], r in Rot."""
    best_hi = best_lo = None
    for r in rots:
        hi, lo = keys(states[:, r])
        if best_hi is None:
            best_hi, best_lo = hi, lo
        else:
            better = (hi < best_hi) | ((hi == best_hi) & (lo < best_lo))
            best_hi = np.where(better, hi, best_hi)
            best_lo = np.where(better, lo, best_lo)
    return len(np.unique(np.stack([best_hi, best_lo], axis=1), axis=0))


def main(path):
    t0 = time.time()
    mv = build_moves()
    rots = build_rotations()
    # sanity: opposite faces commute, and R L' is a whole-cube rotation
    for a, b in (("U", "D"), ("R", "L"), ("F", "B")):
        assert np.array_equal(SOLVED[mv[a]][mv[b]], SOLVED[mv[b]][mv[a]])
    assert monochrome(SOLVED[mv["R"]][mv["L'"]])
    word = open(path).read().split()
    perms = [mv[t] for t in word]
    L = len(word)
    print("word length", L)

    m, states = prefix_states(perms)
    distinct = distinct_up_to_rotation(states, rots)
    print(f"order of w: {m}; prefixes walked: {len(states)}; distinct states up to rotation: "
          f"{distinct} ({time.time()-t0:.0f}s)")
    assert distinct == N_STATES, "NOT a Devil's algorithm"

    rng = random.Random(2026)
    names = list(mv)
    worst = 0
    for trial in range(30):
        s = SOLVED.copy()
        for _ in range(200):
            s = s[mv[rng.choice(names)]]
        s = s[rots[rng.randrange(24)]]
        steps = 0
        while not monochrome(s):
            s = s[perms[steps % L]]
            steps += 1
            assert steps <= m * L
        worst = max(worst, steps)
    print(f"30 random scrambles (random orientation) solved by repeating w; max moves {worst} "
          f"(<= {m*L}) ({time.time()-t0:.0f}s)")
    print("VERIFIED: free-orientation Devil's algorithm of length", L)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results/w_free.txt")
