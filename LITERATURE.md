# Literature and priority check

Search date: 2026-12-16. Searches used Firecrawl: web search, the arXiv/paper index, page scrapes, and a Reddit data provider.

## Devil's algorithm / Devil's number
| Source | What it says |
|---|---|
| M. Anttila, "The Devil's Algorithm", anttila.ca/michael/devilsalgorithm (updates to Feb 2013) | Defines the Devil's number. Works with one corner fixed, in the quarter-turn metric. Proves **102,060** as a lower bound (max element order 36; the short proof of the order bound is credited to Mark Eichenlaub). Upper bound **2,886,840**, due to Norskog. Predicts **102,061** ("I'm going to go out on a limb"), from the half-turn toy case and a coverage table. Exact value **7** for the 24-state half-turn-only cube (idea from Melinda Green). Uses no parity argument. A note credits **Paul Kwiatkowski** with pointing out the unstated fixed-corner assumption. Without it the max order is **45**, attained by **U R' D D** (credited to **David Singmaster**, via Randelshofer's site). That gives the lower bound **81,648**, and the page says "more work is required". |
| B. Norskog ("cuBerBruce"), mersenneforum thread 16597, post #13 (14 Aug 2012) | Announces the 2x2x2 Hamiltonian cycle (speedsolving thread 34318, Dec 2011). Its 787,320-move self-overlap gives the bound 2,886,840. Independently notes that the 36 bound assumes a fixed corner: with all six faces there are order-45 moves (cites R L2 U' from mzrg.com/rubik/orders), giving **81,648**. With a fixed corner, 102,060 is valid. Also gives the 3x3x3 upper bound 43,251,683,287,486,463,996. |
| mersenneforum thread 16597, posts #1–12 (henryzz et al., Mar 2012) | Asks for the 2x2x2 Devil's number and for better bounds. No answer in the thread. |
| speedsolving.com: "Hamiltonian circuit for the entire 2x2x2 cube group" (34318); "Devil Algorithm for 2x2x2 (R U moves)" (34303, Cubemir, Dec 2011, Hamiltonian cycle on the 29,160-state ⟨R,U⟩ group); "Calculating 'The Devil's Algorithm'" (37339, Jun 2012) | Hamiltonian paths and cycles, plus general discussion. None of them works on the minimal length. |
| Reddit r/Cubers: "Finding the Devil's Number" (5qyy98, Jan 2017, a video); "devils algorithm solved?!" (ccetbg, Jul 2019) | Popular discussion. They repeat Anttila's bounds and the length-7 toy result, and point to Norskog's circuit. No new bounds. |
| J. Quan, N. Kim, B. Subercaseaux, J. Mackey, "Solving Small Rubik's Cubes as Slowly as Possible", FUN 2026, LIPIcs 366, 38:1–38:20, doi:10.4230/LIPIcs.FUN.2026.38 (full PDF read Dec 2026) | Proves the quarter-turn Cayley graph of the 2x2x2 (R, U, F, fixed corner) is Hamilton-laceable: a Hamiltonian path joins any two positions of opposite parity. Built from the ⟨R,U⟩ subgroup (index 126): the ⟨R,U⟩ graph is split into the cycles traced by repeating RU (order 15), these are stitched together, and the dense quotient on the 126 cosets is Hamilton-connected by Ore's theorem. Notes that R, U, F are odd (three 4-cycles on stickers), so the graph is bipartite. **Never mentions Devil's algorithms or the Devil's number.** Related work, not prior art: a Hamiltonian path is a Devil's algorithm of length 3,674,159, worse than 2,886,840. Cite it, and credit it for the bipartite observation used in our parity argument. |
| B. Norskog, "A Hamiltonian circuit for Rubik's Cube", bruce.cubing.net/ham333/rubikhamiltonexplanation.html (2012) | 3x3x3 QTM Hamiltonian circuit built from nested subgroups ⟨UR⟩ < ⟨U,R⟩ < ⟨U,R,D⟩ < ⟨U,R,D,L⟩ < G, joining cosets level by level. The base level is the cyclic group ⟨UR⟩ (order 105). One step strings 63 cosets of ⟨U,R⟩ together by repeating a path equivalent to R'D (order 63): the coset-of-a-cyclic-subgroup idea behind our Lemma 2, in an earlier setting. Any 3x3x3 Devil's-number construction should start from this. |
| cubing.co blog "The Devils Number"; ruwix.com | Popular accounts. Both say the 2x2x2 Devil's number is unknown and research has "stalled". |
| arXiv / paper-index search; web search for "102061" and "devil's number" 2x2x2 (2024–26) | **No peer-reviewed paper found.** Only Anttila's page and copies of it mention 102061. |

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
- Context on God's number: Rokicki, Kociemba, Davidson and Dethridge (20 HTM, 26 QTM for the 3x3x3).

## Checklist
- [x] Reddit r/Cubers "Finding the Devil's Number" and "devils algorithm solved?!": no new bounds.
- [x] Full mersenneforum thread 16597: Norskog's post #13 is the source of the 2,886,840 bound and an independent source of the 81,648 bound.
- [x] speedsolving.com threads 34303, 34318 and 37339: Hamiltonian paths and cycles only.
- [x] Web and paper-index search for "102061" and recent "Devil's number" 2x2x2: nothing beyond Anttila.
- [x] Quan et al., FUN 2026: full text read; no Devil's-number content. Cited in the note.
- [x] Norskog's 3x3x3 construction page: read; cited for nested cosets.
- [ ] Before formal submission: ask on speedsolving.com, and optionally ask B. Norskog or T. Rokicki whether anything unpublished exists.

## Who to credit
- **Michael Anttila**: the Devil's-number framing for the 2x2x2, the bound 102,060, the **102,061 conjecture**, and the toy value 7. His page also records the **order-45 / 81,648 observation** for the free cube.
- **Paul Kwiatkowski**: pointed out to Anttila the fixed-corner assumption, and that the max order becomes 45 without it.
- **Bruce Norskog**: Hamiltonian paths and cycles; the bound 2,886,840; an independent statement of the order-45 bound 81,648 (Aug 2012); the nested-coset construction of the 3x3x3 circuit, including repeating a word whose value has order 63 to sweep 63 cosets.
- **Quan, Kim, Subercaseaux, Mackey (FUN 2026)**: Hamilton-laceability of the 2x2x2 Cayley graph, and the bipartite (parity) structure of the quarter-turn graph.
- **David Singmaster**: the order-45 sequence U R' D D.
- **Mark Eichenlaub**: the cycle-type proof that the order is at most 36 with a fixed corner.

## Novelty assessment
As far as the sources above show:
1. **Fixed corner, QTM: exactly 102,061**, with an explicit verified word. New. It proves Anttila's 2013 conjecture.
2. **The parity lower bound** (every order-36 element is odd, so 102,060 is impossible in QTM). New in written form. Anttila's coverage table hints at odd lengths but gives no proof. The ingredient that quarter turns are odd (the QTM Cayley graph is bipartite) is folklore and is stated by Quan et al.; what is new is that every order-36 element is odd.
3. **Fixed corner, HTM: exactly 102,060.** New. No prior HTM bounds were found.
4. **Free orientation: exactly 81,648.** New. The lower bound 81,648 was known from Kwiatkowski, Anttila and Norskog. The upper bound, a verified word of that length, is new, so the bound is tight.
5. **Free orientation, half-turn metric: exactly 81,648.** New. No prior bounds were found for this setting.
6. **Coset/voltage characterisation** of Devil's algorithms: Devil's number = min over cyclic C of a covering-walk problem on C\Cay(G,S), or on C\G/Rot with free orientation. New as applied here, though it is an elementary variant of the Factor Group Lemma, and Norskog's 3x3x3 circuit already sweeps cosets by repeating a word whose value has order 63.
7. Not new: that Devil's algorithms exist (Norskog's Hamiltonian cycles), and both lower bounds of the form |G|/max order.

Caveat: once the reformulation was in place, the computations took seconds to minutes. Someone could have done this privately, which is why asking on speedsolving.com is the next step before any formal submission.
