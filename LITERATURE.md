# Literature and priority check

Search date: 2026-12-16. Searches used Firecrawl: web search, the arXiv/paper index, and page scrapes.

## Devil's algorithm / Devil's number
| Source | What it says |
|---|---|
| M. Anttila, "The Devil's Algorithm", anttila.ca/michael/devilsalgorithm (2013) | Defines the Devil's number. 2x2x2 (corner fixed, QTM) bounds are **102,060 to 2,886,840**. Conjectures **102,061** from coverage heuristics. Exact value **7** for the 24-state half-turn-only cube. Uses no parity argument. |
| Bruce Norskog ("cuBer Bruce"), bruce.cubing.net and mersenneforum thread 16597 (2011–12) | Hamiltonian path for the 2x2x2 (3,674,159 moves) and its self-overlap, giving the 2,886,840 bound. Hamiltonian circuit for the 3x3x3 QTM Cayley graph. |
| cubing.co blog "The Devils Number"; ruwix.com | Popular accounts. Both say the 2x2x2 Devil's number is unknown and research has "stalled". |
| arXiv / paper-index search for Devil's algorithm or Devil's number | **No peer-reviewed paper found.** A restricted search over the past year found nothing new. |

## Related theory (methods)
- **Factor Group Lemma** (Witte and Gallian; e.g. Kutnar et al. 2012, "Hamiltonian cycles in Cayley graphs whose order has few prime factors", Cor. 2.8; Abedi et al. 2025, "Cayley graphs of order 8pq are Hamiltonian"). It lifts a Hamiltonian cycle in Cay(G/N) whose voltage generates a cyclic **normal** subgroup N. Our Lemma 2 is the same idea for a cyclic, **non-normal** C in the Schreier coset graph, with covering walks in place of cycles.
- D. Xiao and Z. Zhong, arXiv 2612.19857 (Dec 2026): voltage lifting for Lovász's conjecture on non-solvable groups, formalised in Lean 4. A template if we formalise these results.
- A. Merino and B. Subercaseaux, "A Demigod's Number for the Rubik's Cube", arXiv 2501.00144, FUN 2026. Shows the kind of venue that suits this result.
- Context on God's number: Rokicki et al. (20 HTM, 26 QTM for the 3x3x3).

## Not yet checked (do before publishing)
- [ ] Reddit r/Cubers thread "Finding the Devil's Number" (the scraper was blocked).
- [ ] Full mersenneforum thread 16597 and speedsolving.com threads on the Devil's algorithm.
- [ ] Ask on speedsolving.com, or contact T. Rokicki or B. Norskog, whether 102,061 has been shown before.
- [ ] Google Scholar for "Devil's number" Rubik.

## Novelty assessment
As far as the sources above show:
1. The exact value **102,061** (QTM, corner fixed) for the 2x2x2 Devil's number, with an explicit word, is new. It proves Anttila's conjecture.
2. The parity lower bound (102,060 is impossible) is new in written form.
3. The HTM value **102,060** is new. No prior bounds were found for HTM.
4. The coset/voltage characterisation of Devil's algorithms is new as applied here, though it is an elementary variant of the Factor Group Lemma.
5. Not new: that Devil's algorithms exist (Norskog).

Caveat: the search took seconds once the reformulation was in place. Someone could well have done this privately or in a forum we did not read, which is why the checklist above matters.
