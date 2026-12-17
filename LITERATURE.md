# Literature and priority check

Search date: 2026-12-16. Searches used Firecrawl: web search, the arXiv/paper index, page scrapes, and a Reddit data provider.

## Devil's algorithm / Devil's number
| Source | What it says |
|---|---|
| **A. Khoo (GitHub errorgorn), "The Devil's Algorithm", errorgorn.github.io/2024/12/01/Devil.html (1 Dec 2024); code and word at github.com/errorgorn/Devil (MIT, commits 1 Dec 2024)** | **Proves the fixed-corner QTM Devil's number is exactly 102,061.** Model: corner DRB fixed, moves U, L, F (quarter turns). Lower bound: the Cayley graph is bipartite (each move is three 4-cycles on stickers), and every element of order 36 has the opposite parity to the identity, "by direct DFS" (a computer check). Upper bound: Hamiltonian path in the quotient by the cosets of ⟨x⟩ (x of order 36, e.g. U' L U L F'), found with a Pósa-like "reverse heuristic", closed with distance 2 to x^k, gcd(k,36)=1. Also general bounds (Euler-tour upper bound 2(ord(G)/meo(G) − 1) + God's number; S/meo lower bound; an asymptotic bound for n ≥ 14). Mentions Scherphuis's Floppy Cube Devil's algorithm and Anttila's page. The post says the work dates to 2022 (high-school research project); it was set as the problem "Devil" in the contest Hello 2022 (codebreaker.xyz/problem/devil). **No half-turn metric and no free orientation in the post.** The repo has `main_rot.cpp`, exploratory code that builds the 24 rotations and counts orbits of order-45 elements, but no free-orientation word or search. Our `verify.py` accepts Khoo's word `cpp/devil.txt` (sha256 438c0655…61c844) after relabelling L→F, F→R (`check_khoo.py`). We found this after finishing our own work. |
| J. Scherphuis, Floppy Cube page, jaapsch.net/puzzles/floppy.htm | Gives a Devil's algorithm for the 3x3x1 Floppy Cube; cited by Khoo. |
| M. Anttila, "The Devil's Algorithm", anttila.ca/michael/devilsalgorithm (updates to Feb 2013) | Defines the Devil's number. Works with one corner fixed, in the quarter-turn metric. Proves **102,060** as a lower bound (max element order 36; the short proof of the order bound is credited to Mark Eichenlaub). Upper bound **2,886,840**, due to Norskog. Predicts **102,061** ("I'm going to go out on a limb"), from the half-turn toy case and a coverage table. Exact value **7** for the 24-state half-turn-only cube (idea from Melinda Green). Uses no parity argument. A note credits **Paul Kwiatkowski** with pointing out the unstated fixed-corner assumption. Without it the max order is **45**, attained by **U R' D D** (credited to **David Singmaster**, via Randelshofer's site). That gives the lower bound **81,648**, and the page says "more work is required". |
| B. Norskog ("cuBerBruce"), mersenneforum thread 16597, post #13 (14 Aug 2012) | Announces the 2x2x2 Hamiltonian cycle (speedsolving thread 34318, Dec 2011). Its 787,320-move self-overlap gives the bound 2,886,840. Independently notes that the 36 bound assumes a fixed corner: with all six faces there are order-45 moves (cites R L2 U' from mzrg.com/rubik/orders), giving **81,648**. With a fixed corner, 102,060 is valid. Also gives the 3x3x3 upper bound 43,251,683,287,486,463,996. |
| mersenneforum thread 16597, posts #1–12 (henryzz et al., Mar 2012) | Asks for the 2x2x2 Devil's number and for better bounds. No answer in the thread. |
| speedsolving.com: "Hamiltonian circuit for the entire 2x2x2 cube group" (34318); "Devil Algorithm for 2x2x2 (R U moves)" (34303, Cubemir, Dec 2011, Hamiltonian cycle on the 29,160-state ⟨R,U⟩ group); "Calculating 'The Devil's Algorithm'" (37339, Jun 2012) | Hamiltonian paths and cycles, plus general discussion. None of them works on the minimal length. |
| Reddit r/Cubers: "Finding the Devil's Number" (5qyy98, Jan 2017, a video); "devils algorithm solved?!" (ccetbg, Jul 2019) | Read through a Reddit data provider, not on reddit.com, and not re-verified by the author. As returned, they repeat Anttila's bounds and the length-7 toy result, and point to Norskog's circuit. No new bounds. |
| J. Quan, N. Kim, B. Subercaseaux, J. Mackey, "Solving Small Rubik's Cubes as Slowly as Possible", FUN 2026, LIPIcs 366, 38:1–38:20, doi:10.4230/LIPIcs.FUN.2026.38 (full PDF read Dec 2026) | Proves the quarter-turn Cayley graph of the 2x2x2 (R, U, F, fixed corner) is Hamilton-laceable: a Hamiltonian path joins any two positions of opposite parity. Built from the ⟨R,U⟩ subgroup (index 126): the ⟨R,U⟩ graph is split into the cycles traced by repeating RU (order 15), these are stitched together, and the dense quotient on the 126 cosets is Hamilton-connected by Ore's theorem. Notes that R, U, F are odd (three 4-cycles on stickers), so the graph is bipartite. **Never mentions Devil's algorithms or the Devil's number.** Related work, not prior art: a Hamiltonian path is a Devil's algorithm of length 3,674,159, worse than 2,886,840. Cite it, and credit it for the bipartite observation used in our parity argument. |
| B. Norskog, "A Hamiltonian circuit for Rubik's Cube", bruce.cubing.net/ham333/rubikhamiltonexplanation.html (2012) | 3x3x3 QTM Hamiltonian circuit built from nested subgroups ⟨UR⟩ < ⟨U,R⟩ < ⟨U,R,D⟩ < ⟨U,R,D,L⟩ < G, joining cosets level by level. The base level is the cyclic group ⟨UR⟩ (order 105). One step strings 63 cosets of ⟨U,R⟩ together by repeating a path equivalent to R'D (order 63): the coset-of-a-cyclic-subgroup idea behind our Lemma 2, in an earlier setting. Any 3x3x3 Devil's-number construction should start from this. |
| cubing.co blog "The Devils Number"; ruwix.com | Popular accounts. Both say the 2x2x2 Devil's number is unknown and research has "stalled". |
| arXiv / paper-index search; web search for "102061" and "devil's number" 2x2x2 (2024–26) | **No peer-reviewed paper found.** The first pass found only Anttila's page and copies of it, and **missed Khoo's 2024 blog post** (above). |
| Second pass after finding Khoo (Dec 2026): web, developer index (GitHub, blogs), codebreaker.xyz; queries on free orientation, half-turn, 81,648, "devil's algorithm" 2x2x2 | Found Khoo's blog post, repo and the Hello 2022 problem; mersenneforum and Anttila again; a 2018 Steemit popular post that repeats Anttila and calls the question open. **Nothing on free orientation or the half-turn metric beyond the lower bounds.** The codebreaker statement PDF could not be read. |

### Notes from re-reading Anttila's page (Dec 2026)
- **Older origin.** Anttila says the Devil's algorithm had been named about 20 years before his page (so early 1990s). We did not find that source; Cube-Lovers is the likely place.
- **Unreachable references.** His four Yahoo Groups links (speedsolvingrubikscube messages 13440, 13969, 13973, 13976) died when Yahoo Groups closed in 2020.
- **His fixed corner.** He fixes UFL ("FUL") and we fix DBL. The groups are equivalent under a cube symmetry, so nothing changes.
- **Reading of the definition.** He counts a Hamiltonian path as a Devil's algorithm (his Theorem 4), so the state is checked after every move. Ours is the same reading.
- **Restricted cube, recomputed.** Distance distribution 1, 3, 6, 9, 5; max order 4; Devil's number 7 (126 words of length 7, none shorter). The counting bound 6 is not attained.
- **Coverage table.** He lists only odd lengths, and maximum coverage 36L for L ≥ 5. Both fit the parity theorem: only odd words have order 36.

## Related theory (methods)
- **Factor Group Lemma** (Witte and Gallian; e.g. Kutnar et al. 2012, "Hamiltonian cycles in Cayley graphs whose order has few prime factors", Cor. 2.8; Abedi et al. 2025, "Cayley graphs of order 8pq are Hamiltonian"). It lifts a Hamiltonian cycle in Cay(G/N) whose voltage generates a cyclic **normal** subgroup N. Our Lemma 2 is the same idea for a cyclic, **non-normal** C in the Schreier coset graph, with covering walks in place of cycles. The free-orientation case uses a double-coset version, ⟨g⟩\G/Rot.
- D. Xiao and Z. Zhong, arXiv 2612.19857 (Dec 2026): voltage lifting for Lovász's conjecture on non-solvable groups, formalised in Lean 4.
- A. Merino and B. Subercaseaux, "A Demigod's Number for the Rubik's Cube", arXiv 2501.00144, FUN 2026. Shows the kind of venue that suits this result.
- Context on God's number: Rokicki, Kociemba, Davidson and Dethridge (20 HTM for the 3x3x3, SIAM J. Discrete Math. 2013); Rokicki and Davidson (26 QTM, cube20.org/qtm, Aug 2014).

## Checklist
- [~] Reddit r/Cubers "Finding the Devil's Number" and "devils algorithm solved?!": read only through a data provider; no new bounds in what it returned. Not re-verified on reddit.com.
- [x] Khoo's blog post and repo: read in full; Khoo's word verified with our verifier.
- [x] Full mersenneforum thread 16597: Norskog's post #13 is the source of the 2,886,840 bound and an independent source of the 81,648 bound.
- [x] speedsolving.com threads 34303, 34318 and 37339: Hamiltonian paths and cycles only.
- [x] Web and paper-index search for "102061" and recent "Devil's number" 2x2x2: the first pass found nothing beyond Anttila and missed Khoo; the second pass found Khoo and nothing else.
- [x] Quan et al., FUN 2026: full text read; no Devil's-number content. Cited in the note.
- [x] Norskog's 3x3x3 construction page: read; cited for nested cosets.
- [x] Bibliography re-verified against the sources (Dec 2026): Quan et al., Kutnar et al., Merino and Subercaseaux (arXiv 2501.00144, FUN 2026), Xiao and Zhong (arXiv 2612.19857), Anttila's page. One error found and fixed: the 26 QTM result is Rokicki and Davidson (2014), not the SIAM paper. A fresh search for free-orientation and half-turn results found nothing new.
- [ ] Before formal submission: ask on speedsolving.com, and optionally ask B. Norskog or T. Rokicki whether anything unpublished exists.

## Who to credit
- **Ashley Khoo**: first proof of the fixed-corner QTM value **102,061** (2022 project, Hello 2022 problem, 2024 write-up), including the parity lower bound (by computer) and the coset/voltage construction we also use; published word and code.
- **Michael Anttila**: the Devil's-number framing for the 2x2x2, the bound 102,060, the **102,061 conjecture**, and the toy value 7. His page also records the **order-45 / 81,648 observation** for the free cube.
- **Paul Kwiatkowski**: pointed out to Anttila the fixed-corner assumption, and that the max order becomes 45 without it.
- **Bruce Norskog**: Hamiltonian paths and cycles; the bound 2,886,840; an independent statement of the order-45 bound 81,648 (Aug 2012); the nested-coset construction of the 3x3x3 circuit, including repeating a word whose value has order 63 to sweep 63 cosets.
- **Quan, Kim, Subercaseaux, Mackey (FUN 2026)**: Hamilton-laceability of the 2x2x2 Cayley graph, and the bipartite (parity) structure of the quarter-turn graph.
- **David Singmaster**: the order-45 sequence U R' D D.
- **Mark Eichenlaub**: the cycle-type proof that the order is at most 36 with a fixed corner.

## Novelty assessment
As far as the sources above show:
1. **Fixed corner, QTM: exactly 102,061.** **Not new: proved by Khoo (2024; work from 2022).** We give an independent proof and an independently found word, both checked by our verifier, which also accepts Khoo's word.
2. **The parity lower bound** (every order-36 element is odd, so 102,060 is impossible in QTM). **Not new: Khoo proves it, checking order-36 elements by computer.** Our proof is a cycle-type argument (type 4+3 is odd). The fact that quarter turns are odd (the QTM Cayley graph is bipartite) is stated by Khoo and by Quan et al.
3. **Fixed corner, HTM: exactly 102,060.** New as far as we found. No prior HTM bounds.
4. **Free orientation: exactly 81,648.** The lower bound was known (Kwiatkowski, Anttila, Norskog). The verified word of that length is new as far as we found, so the bound is tight. Khoo's repo has only exploratory orbit-counting code for rotations.
5. **Free orientation, half-turn metric: exactly 81,648.** New as far as we found.
6. **Coset/voltage method.** **Khoo's method** (cosets of a cyclic subgroup, Hamiltonian path in the quotient, voltage coprime to the order), close to the Factor Group Lemma and to Norskog's coset sweeps. What we add is the double-coset version ⟨g⟩\G/Rot for free orientation, and the observation that move labels in that quotient depend on the representative, so the lift must re-choose labels to reach a generating voltage (Figure 3 of the note).
7. **Also ours:** cycle-type proofs of the order and parity facts (with an exhaustive cross-check), and an independent sticker-level verifier with a machine-readable certificate.
8. Not new: that Devil's algorithms exist (Norskog's Hamiltonian cycles), and both lower bounds of the form |G|/max order.

Caveat: our first priority check missed Khoo's blog post, so absence of evidence here is weak. Once the reformulation is in place, the computations take seconds to minutes. Someone could have done the free-orientation or half-turn cases privately, which is why asking on speedsolving.com (and asking Khoo) is the next step before any formal submission.
