# rubix: the Devil's number of the 2x2x2 cube

A **Devil's algorithm** is one fixed move sequence that solves any scrambled cube if you keep repeating it and stop when the cube is solved. The **Devil's number** is the length of the shortest one.

**Result.** For the 2x2x2 Pocket Cube:

| Metric | Devil's number | Certificate |
|---|---|---|
| Quarter-turn, one corner fixed | **102,061** (previous bounds: 102,060 to 2,886,840) | `results/w.txt` |
| Half-turn, one corner fixed | **102,060** | `results/w_htm.txt` |
| Free orientation, quarter-turn (all six faces, any orientation counts as solved) | **81,648** | `results/w_free.txt` |
| Free orientation, half-turn (adds U2, R2, F2, D2, L2, B2) | **81,648** | `results/w_free_htm.txt` |

Each value matches a proven lower bound, and every word is checked by an independent sticker-level verifier. See [REPORT.md](REPORT.md) for the proofs and method, and [LITERATURE.md](LITERATURE.md) for prior work and the novelty check.

**Write-up.** A short note is in [`paper/devils_number_222.pdf`](paper/devils_number_222.pdf) (LaTeX source alongside), and a draft forum post is in [`paper/speedsolving_post.md`](paper/speedsolving_post.md).

**Credit.** Michael Anttila posed the problem and conjectured 102,061. The order-45 bound of 81,648 for the free cube is due to Paul Kwiatkowski (recorded by Anttila) and, independently, Bruce Norskog. The order-45 move U R' D D is due to David Singmaster. Norskog's Hamiltonian paths gave the previous upper bound.

| File | Purpose |
|---|---|
| `cube2.py` | group engine (coordinates, move tables, element orders) |
| `analyze.py` | BFS validation, exhaustive order/parity table, lower bound |
| `cycle_types.py` | order/parity counts by cycle type (formula), cross-checked against the exhaustive tables |
| `toy_test.py` | half-turn-only cube sanity check (answer 7; 126 words of length 7) |
| `results/seeds/` | QTM search logs for seeds 1 to 3, with the seed 2 and 3 words and their verifier logs |
| `schreier.py`, `search.py` | coset graph and Hamiltonian-path search |
| `devil.py` | coverage checker |
| `verify.py` | independent verifier |
| `cube2free.py`, `freesearch.py` | free-orientation engine and search |
| `verify_free.py` | independent free-orientation verifier |
| `paper/` | short note (LaTeX + PDF) and speedsolving.com post draft |
