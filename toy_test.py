"""Phase 3: the restricted pocket cube (half turns only). Known answer: 7."""
import numpy as np
import cube2 as c2
import devil

pm, tm = c2.build_move_tables()
move = c2.full_move_table(pm, tm)
half = np.stack([move[move[:, 2 * f], 2 * f] for f in range(3)], axis=1)
full = np.concatenate([move, half], axis=1)   # columns 6,7,8 = U2,R2,F2
names = c2.MOVE_NAMES + ["U2", "R2", "F2"]
res = devil.brute_force_devil(full, [6, 7, 8], max_len=10)
L, word, n = res
print("group size", n, "Devil's number", L, "word", " ".join(names[m] for m in word))
assert n == 24 and L == 7

# Count all Devil's algorithms of length 7 over the three half turns
# (repeated letters allowed). The paper quotes 126 of 3^7 = 2187.
import itertools
states = sorted(devil.reachable(full, [6, 7, 8]))
rl = {s: i for i, s in enumerate(states)}
small = np.array([[rl[int(full[s, g])] for g in (6, 7, 8)] for s in states], dtype=np.int32)
count = sum(devil.coverage(small, np.array(w, dtype=np.int64), n)[0] == n
            for w in itertools.product(range(3), repeat=7))
print("Devil's algorithms of length 7:", count, "of", 3 ** 7)
assert count == 126
