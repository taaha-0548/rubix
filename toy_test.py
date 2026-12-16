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
