# rubix: the Devil's number of the 2x2x2 cube

A **Devil's algorithm** is one fixed move sequence that solves any scrambled cube if you keep repeating it and stop when the cube is solved. The **Devil's number** is the length of the shortest one.

**Result.** With free orientation (all six faces turn, and the cube counts as solved in any of its 24 orientations), the Devil's number of the 2x2x2 Pocket Cube is **81,648**, in both the quarter-turn and the half-turn metric. With one corner fixed it is 102,061 in the quarter-turn metric (proved first by Ashley Khoo, 2024; reproved here) and 102,060 in the half-turn metric.

| Metric | Devil's number | Certificate |
|---|---|---|
| Free orientation, quarter-turn (all six faces, any orientation counts as solved) | **81,648** | `results/w_free.txt` |
| Free orientation, half-turn (adds U2, R2, F2, D2, L2, B2) | **81,648** | `results/w_free_htm.txt` |
| Quarter-turn, one corner fixed | **102,061**, first proved by Ashley Khoo (2024); independent proof and word here | `results/w.txt` |
| Half-turn, one corner fixed | **102,060** | `results/w_htm.txt` |

Each value matches a proven lower bound, and every word is checked by an independent sticker-level verifier. The free-orientation value 81,648 and the half-turn value 102,060 are, as far as we know, new; the fixed-corner quarter-turn value is Khoo's theorem, which we re-prove. See [REPORT.md](REPORT.md) for the proofs and method, and [LITERATURE.md](LITERATURE.md) for prior work and the novelty check.

**Write-up.** A short note is in [`paper/devils_number_2x2x2.pdf`](paper/devils_number_2x2x2.pdf) (LaTeX source alongside). Paper (Zenodo): https://doi.org/10.5281/zenodo.25320570

**Credit.** Ashley Khoo proved the fixed-corner quarter-turn Devil's number 102,061 first (project from 2022, set as the problem "Devil" in the contest Hello 2022 on codebreaker.xyz, written up in 2024: [blog post](https://errorgorn.github.io/2024/12/01/Devil.html), [code and word](https://github.com/errorgorn/Devil)), using the coset-and-voltage method we also use. Our verifier accepts Khoo's word after a relabelling (`check_khoo.py`). Michael Anttila posed the problem and conjectured 102,061. The order-45 bound of 81,648 for the free cube is due to Paul Kwiatkowski (recorded by Anttila) and, independently, Bruce Norskog. The existence of elements of order 45 is credited to David Singmaster (Anttila credits U R' D D to him). Norskog's Hamiltonian paths gave the previous upper bound.

## Reproduce

Tested with Python 3.13.18, NumPy 2.5.3 and Numba 0.68.1 (`pip install -r requirements.txt`). From the repository root:

```
python3 verify.py results/w.txt                 # fixed corner, QTM (about 7 min, incl. 200 scrambles)
python3 verify.py results/w_htm.txt             # fixed corner, HTM
python3 verify_free.py results/w_free.txt       # free orientation, QTM
python3 verify_free.py results/w_free_htm.txt   # free orientation, HTM
python3 certificate.py                          # writes results/certificate.json (about 2 min)
python3 cycle_types.py                          # order/parity counts by cycle type, cross-checked
python3 cycle_types.py --latex                  # regenerates paper/partitions.tex (appendix table)
python3 toy_test.py                             # toy puzzle: 7, and 126 words of length 7
python3 check_freeness.py                       # free model: <U R' D D> meets no conjugate of Rot
python3 cycle_types_333.py                      # 3x3x3: order-1260 elements are even on the corners

# Khoo's 2024 word (optional; needs network)
curl -sLO https://raw.githubusercontent.com/errorgorn/Devil/main/cpp/devil.txt
python3 check_khoo.py devil.txt khoo_word.txt   # relabel U,L,F (DRB fixed) to U,F,R (DBL fixed)
python3 verify.py khoo_word.txt                 # accepted: order 36, all 3,674,160 positions

python3 search.py 1 qtm                         # regenerates results/w.txt
python3 search.py 1 htm                         # regenerates results/w_htm.txt
python3 freesearch.py 1 0 qtm                   # regenerates results/w_free.txt
python3 freesearch.py 1 0 htm                   # regenerates results/w_free_htm.txt
```

With seed 1 the four searches regenerate the committed word files byte for byte (checked against the SHA-256 hashes in `results/certificate.json`). Each takes under a minute.

`results/certificate.json` records, for each word, its SHA-256, length, order of its value, voltage exponent k (value = g^k), and coverage count. It is produced from the independent verifiers only.

| File | Purpose |
|---|---|
| `cube2.py` | group engine (coordinates, move tables, element orders) |
| `analyze.py` | BFS validation, exhaustive order/parity table, lower bound |
| `cycle_types.py` | order/parity counts by cycle type (formula), cross-checked against the exhaustive tables |
| `check_freeness.py` | checks the facts behind the freeness argument (powers of U R' D D, orders of rotations) |
| `cycle_types_333.py` | 3x3x3 element orders by cycle type with corner parity (checks the group order; supports the 3x3x3 remark) |
| `toy_test.py` | half-turn-only cube sanity check (answer 7; 126 words of length 7) |
| `results/seeds/` | QTM search logs for seeds 1 to 3, with the seed 2 and 3 words and their verifier logs |
| `schreier.py`, `search.py` | coset graph and Hamiltonian-path search |
| `devil.py` | coverage checker |
| `verify.py` | independent verifier |
| `check_khoo.py` | relabels Khoo's published word into our notation for `verify.py` |
| `certificate.py` | machine-readable certificate from the verifiers (`results/certificate.json`) |
| `cube2free.py`, `freesearch.py` | free-orientation engine and search |
| `verify_free.py` | independent free-orientation verifier |
| `paper/` | short note (LaTeX + PDF) |

## Cite this

Taaha, M. The Devil's Number of the 2x2x2 Cube is 81,648. Zenodo, 2026.
https://doi.org/10.5281/zenodo.25320570

The code archive for v1.0.0 is https://doi.org/10.5281/zenodo.25320470.
