# The Devil's number of the 2x2x2 Pocket Cube

## Results
Model: corner DBL held fixed, generators U, R, F. N = |G| = 3,674,160.

| Metric | Previous bounds | This work |
|---|---|---|
| Quarter-turn (U, U', R, R', F, F') | 102,060 to 2,886,840 (Anttila 2013); **exactly 102,061, Khoo 2024** | **exactly 102,061** (independent proof and word) |
| Half-turn (adds U2, R2, F2) | none found | **exactly 102,060** |
| Free orientation (all 6 faces, solved in any orientation) | lower bound 81,648 (Kwiatkowski via Anttila 2013; Norskog 2012) | **exactly 81,648** |
| Free orientation, half-turn (adds the six half turns) | none found | **exactly 81,648** |

Both are proved by a matching lower bound (Theorem 1) and an explicit word, independently verified: `results/w.txt` and `results/w_htm.txt`.

**Priority.** The quarter-turn fixed-corner value 102,061 was proved first by Ashley Khoo (blog post 1 Dec 2024, https://errorgorn.github.io/2024/12/01/Devil.html; code and word at https://github.com/errorgorn/Devil; the work dates to 2022 and was set as the problem "Devil" in Hello 2022 on codebreaker.xyz). Khoo's lower bound checks the parity of order-36 elements by computer; ours is the cycle-type argument below. Khoo's construction is the same coset/voltage method as Lemma 2. We found Khoo's work after finishing ours. `check_khoo.py` relabels Khoo's word (U, L, F with DRB fixed) into our frame (L→F, F→R, a rotation about U), and `verify.py` accepts it (`results/verify_khoo.log`). New here: the half-turn value 102,060, both free-orientation values 81,648, the double-coset extension and the label subtlety in it, the cycle-type proofs, and the independent verifier and certificate.

A **Devil's algorithm** is a word w such that, from every starting position, repeating w passes through the solved state. Solvedness is checked after every move, including move 0. The **Devil's number** is the length of the shortest one.

## Lemma 1 (prefix criterion)
Let g = value(w), m = ord(g), L = |w|, and let p_0 = e, p_1, ..., p_{mL-1} be the prefixes of w^m. Then w is a Devil's algorithm iff {p_i} = G.

*Proof.* From start s, the state after prefix p is s·p, which is solved iff s = p^-1. Because w^m = e, the prefixes of w^∞ repeat with period mL. So w solves every s iff {p_i^-1} = G, which holds iff {p_i} = G. ∎

## Theorem 1 (lower bounds)
- **Counting.** By Lemma 1, a Devil's algorithm needs L·ord(g) ≥ N.
- **Orders.** An exhaustive computation over all N elements (`analyze.py`) gives a maximum element order of **36**. All 204,120 elements of order 36 are **odd** permutations of the corners (cycle type 4+3, with the 3-cycle twisted). The next largest order is 30.
- **QTM.** Every quarter turn is a 4-cycle, hence odd, so L ≡ parity(g) (mod 2).
  - If ord(g) = 36, then L ≥ N/36 = 102,060 and L is odd, so L ≥ 102,061.
  - If ord(g) ≤ 30, then L ≥ 122,472.
  - Hence D_QTM ≥ **102,061**.
- **HTM.** Half turns are even, so parity gives nothing and D_HTM ≥ ⌈N/36⌉ = **102,060**.

## Lemma 2 (coset form; used to search)
Let C = ⟨g⟩ and P_0 = {p_0, ..., p_{L-1}}. The prefixes of w^m are g^j·P_0, which is the union of the cosets C·p for p in P_0. So w is a Devil's algorithm iff **P_0 meets every coset C·x**.

Equivalently, w traces a closed walk in the Schreier coset graph Γ_C = C\Cay(G, S) that visits all N/|C| cosets, and whose lift value(w) generates C. The lifting step is Lemma 2.6 of Kutnar et al. (2012), which already allows any cyclic subgroup, normal or not (the normal case is the Factor Group Lemma, their Corollary 2.8). What differs here is that the walk need only meet every coset, so it may revisit cosets.

## Construction (Theorem 2)
1. Take g = U U R' U F' (order 36). Γ_C has 102,060 vertices and degree 6 (9 in HTM).
2. Find a Hamiltonian path from the base coset C. The method is Pósa rotation-extension with a Warnsdorff rule (`search.py`), taking about 10 s.
3. Rotate the far endpoint until it can return to C:
   - in QTM, by a 2-move route y → x → C, giving 102,059 + 2 = **102,061** moves;
   - in HTM, by a 1-move route, giving **102,060** moves.
4. Check that the lifted word is g^k with gcd(k, 36) = 1. Lemma 2 then makes it a Devil's algorithm.

Found voltages: QTM g^11, HTM g^31.

Seeds 1, 2 and 3 all succeed in QTM in about 13 to 18 seconds, with voltages g^11, g^1 and g^25. Seed 1 reproduces `results/w.txt` byte for byte. Logs, the seed 2 and 3 words and their `verify.py` logs are in `results/seeds/`. The problem is not delicate once Lemma 2 is in place.

## Verification
`verify.py` is a separate implementation. It shares no code with the search and models the 24 stickers from 3D rotations. It checks:
1. Sticker BFS: |G| = 3,674,160.
2. The order of w is 36, and the 36·L prefixes of w^36 contain exactly 3,674,160 distinct states (Lemma 1).
3. 200 random 200-move scrambles are each solved by repeating w within 36·L moves.

Logs: `results/verify_qtm.log`, `results/verify_htm.log`.

`certificate.py` calls only the verifiers' functions and writes `results/certificate.json`: for each of the four words, its SHA-256, length, order of its value, the exponent k with value = g^k (it finds k = 11, 31, 14, 34 independently, matching the searches), and the coverage count. Full commands, versions and hashes are in the README and in Section 6 of the paper.

## Reproduce
```
pip install -r requirements.txt
python3 analyze.py               # engine checks, BFS tables, order/parity table, lower bound
python3 toy_test.py              # half-turn-only cube: Devil's number 7 (matches Anttila)
python3 search.py 1 qtm          # writes results/w.txt
python3 search.py 1 htm          # writes results/w_htm.txt
python3 verify.py results/w.txt  # independent check
```

## Free-orientation model
Model: all six faces turn (12 quarter turns), and "solved" means solved in any of the 24 orientations. |G| = 88,179,840; states up to rotation = 3,674,160. Engine: `cube2free.py`; search: `freesearch.py`; independent check: `verify_free.py`.

**Result: the free-orientation Devil's number is exactly 81,648** (`results/w_free.txt`).

- **Lower bound 81,648.** An exhaustive order table over all 88,179,840 elements gives max order **45**. This bound was already known: Paul Kwiatkowski pointed it out to Anttila, whose page records it with the order-45 sequence U R' D D (Anttila credits this to Singmaster; Randelshofer's page credits Singmaster with the order-45 sequence B² R' F D' F), and Bruce Norskog stated it independently on mersenneforum (Aug 2012). Every order-45 element is even, so the parity of 81,648 is consistent. All other orders give >= 102,061.
- **Matching word.**
  - H = ⟨U R' D D⟩ acts freely on states-up-to-rotation, so H\G/Rot has exactly 81,648 vertices (double cosets of size 1080).
  - A Hamiltonian cycle of this graph, lifted to a word whose value generates H, is a Devil's algorithm of length 81,648 (Lemma 2 with C replaced by H acting on G/Rot).
  - Found in about 30 s. `verify_free.py` independently confirms: order 45, all 3,674,160 states up to rotation reached, and 30 random scrambles in random orientations solved.
- **Key detail: choosing move labels.**
  - In this model D and U (likewise L/R, B/F) lead to the same state up to rotation, but leave the cube in a different orientation.
  - Lifting a cycle with U, R, F only never moves corner DBL, so the value can never generate H. g = U R' D D moves DBL, so the only reachable powers are g^0, g^15, g^30.
  - Re-choosing the labels on the last 10 steps fixes this.
  - An earlier commit wrongly reported this as a possible obstruction to 81,648. It was an artifact of the lift always taking the first matching label. An intermediate 81,650-move word found that way is superseded.

### Free orientation, half-turn metric
Same group and same solved set; the moves are the 12 quarter turns plus the 6 half turns (`python3 freesearch.py 1 0 htm`).
- **Lower bound 81,648.** Half turns are elements of the same group, so the max order is still 45 and |w| ≥ 3,674,160/45 = 81,648. Parity gives nothing extra, since half turns are even and 81,648 is even anyway.
- **Matching word** `results/w_free_htm.txt`: the same quotient graph H\G/Rot with H = ⟨U R' D D⟩, now of degree 9. Hamiltonian path plus one closing move, value h^34 (gcd(34, 45) = 1), found on the second try in about 27 s.
- `verify_free.py` (now also models half turns) independently confirms it: `results/verify_free_htm.log`.

So the free-orientation Devil's number is 81,648 in both metrics. Allowing half turns does not help, because the bottleneck is the element order, not the move set.

## Open next steps
- **Other puzzles:** Pyraminx, Skewb, Square-1 and other small groups, where the same pipeline should settle the Devil's number.
- **3x3x3.** (`python3 cycle_types_333.py` enumerates corner and edge cycle types with twists and flips, checks the total against |G|, and confirms the following.) Every element of order 1260 is an even permutation of the corners (equivalently of the edges; on the 3x3x3 the two parities are equal), and |G|/1260 is even, so corner parity does not raise the counting bound |G|/1260. It does rule out Anttila's conjectured |G|/1260 + 1 in QTM: that length would need value order > 1259, so exactly 1260, so a value even on the corners, but each quarter turn is odd on the corners (and on the edges), so an odd-length QTM word has a value odd on the corners. (Parity of the permutation of all 20 pieces would not work: every quarter turn is even there.) So the QTM Devil's number is |G|/1260 or at least |G|/1260 + 2. Γ_C has about 3.4·10^16 vertices, so the construction needs structure rather than search. Norskog's 3x3x3 Hamiltonian circuit (bruce.cubing.net/ham333) is already built from nested subgroups ⟨UR⟩ < ⟨U,R⟩ < ⟨U,R,D⟩ < ⟨U,R,D,L⟩ < G, joining cosets level by level, and is the natural starting point.
- **Formalise** Lemmas 1 and 2 and the certificate check in Lean.
