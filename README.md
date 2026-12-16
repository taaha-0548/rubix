# rubix: the Devil's number of the 2x2x2 cube

A **Devil's algorithm** is one fixed move sequence that solves any scrambled cube if you keep repeating it and stop when the cube is solved. The **Devil's number** is the length of the shortest one.

**Result.** For the 2x2x2 Pocket Cube:

| Metric | Devil's number | Certificate |
|---|---|---|
| Quarter-turn, one corner fixed | **102,061** (previous bounds: 102,060 to 2,886,840) | `results/w.txt` |
| Half-turn, one corner fixed | **102,060** | `results/w_htm.txt` |
| Free orientation (all six faces, any orientation counts as solved) | **81,648 or 81,650** (81,650 achieved; 81,648 conjectured impossible) | `results/w_free.txt` |

The first two match a proven lower bound. For free orientation, 81,650 is achieved against a proven lower bound of 81,648. Every word is checked by an independent sticker-level verifier. See [REPORT.md](REPORT.md) for the proofs and method, and [LITERATURE.md](LITERATURE.md) for prior work and the novelty check.

| File | Purpose |
|---|---|
| `cube2.py` | group engine (coordinates, move tables, element orders) |
| `analyze.py` | BFS validation, exhaustive order/parity table, lower bound |
| `toy_test.py` | half-turn-only cube sanity check (answer 7) |
| `schreier.py`, `search.py` | coset graph and Hamiltonian-path search |
| `devil.py` | coverage checker |
| `verify.py` | independent verifier |
| `cube2free.py`, `freesearch.py` | free-orientation engine and search |
| `verify_free.py` | independent free-orientation verifier |
| `obstruction.py` | diagnostic for why 81,648 seems unreachable |
