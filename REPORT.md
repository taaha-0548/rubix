# The Devil's number of the 2x2x2 Pocket Cube

## Results
Model: corner DBL held fixed, generators U, R, F. N = |G| = 3,674,160.

| Metric | Previous bounds | This work |
|---|---|---|
| Quarter-turn (U, U', R, R', F, F') | 102,060 to 2,886,840 (Anttila 2013) | **exactly 102,061** |
| Half-turn (adds U2, R2, F2) | none found | **exactly 102,060** |
| Free orientation (all 6 faces, solved in any orientation) | 81,648 lower bound noted by Anttila | **81,648 or 81,650**; 81,650 achieved |

Both are proved by a matching lower bound (Theorem 1) and an explicit word, independently verified: `results/w.txt` and `results/w_htm.txt`.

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

Equivalently, w traces a closed walk in the Schreier coset graph Γ_C = C\Cay(G, S) that visits all N/|C| cosets, and whose lift value(w) generates C. This is a covering-walk version of the Factor Group Lemma from Cayley-graph Hamiltonicity, for non-normal C.

## Construction (Theorem 2)
1. Take g = U U R' U F' (order 36). Γ_C has 102,060 vertices and degree 6 (9 in HTM).
2. Find a Hamiltonian path from the base coset C. The method is Pósa rotation-extension with a Warnsdorff rule (`search.py`), taking about 10 s.
3. Rotate the far endpoint until it can return to C:
   - in QTM, by a 2-move route y → x → C, giving 102,059 + 2 = **102,061** moves;
   - in HTM, by a 1-move route, giving **102,060** moves.
4. Check that the lifted word is g^k with gcd(k, 36) = 1. Lemma 2 then makes it a Devil's algorithm.

Found voltages: QTM g^11, HTM g^31.

Seeds 1, 2 and 3 all succeed in QTM within about 2 to 20 seconds. The problem is not delicate once Lemma 2 is in place.

## Verification
`verify.py` is a separate implementation. It shares no code with the search and models the 24 stickers from 3D rotations. It checks:
1. Sticker BFS: |G| = 3,674,160.
2. The order of w is 36, and the 36·L prefixes of w^36 contain exactly 3,674,160 distinct states (Lemma 1).
3. 200 random 200-move scrambles are each solved by repeating w within 36·L moves.

Logs: `results/verify_qtm.log`, `results/verify_htm.log`.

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

**Result: the Devil's number is 81,648 or 81,650, and 81,650 is achieved** (`results/w_free.txt`).

- **Lower bound 81,648 (proven).** The exhaustive order table over all 88,179,840 elements gives max order **45**, and every order-45 element is an even permutation. So a word of value order 45 has even length >= 3,674,160 / 45 = 81,648, which rules out 81,649. All other orders give >= 102,061.
- **Upper bound 81,650 (verified).**
  - Construction: H = ⟨U R' D D⟩ (order 45) acts freely on states-up-to-rotation, so H\G/Rot has exactly 81,648 vertices (double cosets of size 1080).
  - A Hamiltonian path from the base vertex, closed in 3 moves, gives a closed walk of 81,650 moves that meets every vertex. Its lift is h^k with gcd(k, 45) = 1.
  - Found in about 25 s.
  - `verify_free.py` independently confirms: order 45, all 3,674,160 states up to rotation reached, and 30 random scrambles in random orientations solved.
- **Why not 81,648? Obstruction observed, not yet proven.**
  - Length 81,648 needs a Hamiltonian *cycle* of H\G/Rot whose lift lies in H and generates H.
  - In every Hamiltonian cycle sampled (hundreds, three seeds; `obstruction.py`), the lift h = g^k·r has its rotation part r fixed by k mod 15.
  - r is the identity only when k is 0, 15 or 30, so the lift never generates H.
  - Non-Hamiltonian walks escape this: the length-4 walk U R' D D has lift (k=1, r=e). So the rule appears specific to Hamiltonian cycles.
  - Proving it for **all** Hamiltonian cycles would settle the free-orientation Devil's number at exactly **81,650**. A promising route is the projection to the corner permutations (S8), where the quotient has only 112 vertices.

## Open next steps
- **Other puzzles:** Pyraminx, Skewb, Square-1 and other small groups, where the same pipeline should settle the Devil's number.
- **3x3x3.** Theorem 1's counting plus parity gives a lower bound. Γ_C has about 3.4·10^16 vertices, so the construction needs new ideas, for example nested coset lifts.
- **Formalise** Lemmas 1 and 2 and the certificate check in Lean.
