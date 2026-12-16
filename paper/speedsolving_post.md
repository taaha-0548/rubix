<!--
Draft forum post for speedsolving.com (Puzzle Theory subforum).
Before posting: make the GitHub repo public (or attach the word files), and
replace [name] with your forum name. speedsolving uses BBCode; the formatting
below is kept light so it pastes cleanly.
-->

**Title:** 2x2x2 Devil's number is 81,648 (all faces), and 102,061 with a fixed corner, proving Anttila's conjecture

Hi all,

In 2013 Michael Anttila asked for the **Devil's number** of the 2x2x2. That is the length of the shortest single algorithm which, repeated blindly, passes through the solved state from every scramble. His bounds were 102,060 to 2,886,840 (QTM, one corner fixed; the upper bound comes from cuBerBruce's Hamiltonian path), and he conjectured that the answer is **102,061**.

I think this is now settled. Explicit algorithms and independent checkers are here: https://github.com/taaha-0548/rubix

**Results (2x2x2)**

- QTM, one corner fixed (U, R, F quarter turns): **exactly 102,061**. Anttila's conjecture is correct.
- HTM, one corner fixed (adds U2, R2, F2): **exactly 102,060**.
- All six faces turn, solved in any orientation: **exactly 81,648**, both in QTM and in HTM.

**Why the lower bounds hold**

- Repeating an algorithm w with value g returns to the start after ord(g)·|w| moves. So |w|·ord(g) must be at least 3,674,160.
- The maximum order with a fixed corner is 36, so |w| ≥ 102,060. This is Anttila's bound.
- Every order-36 element has corner cycle type 4+3, which is an odd permutation. In QTM every move is odd, so the length of w has the same parity as g, which is odd. That rules out 102,060 and gives **102,061**.
- In HTM there is no parity obstruction, so the bound stays at 102,060.
- With all faces allowed, the maximum order is 45 (e.g. Singmaster's U R' D D), giving 81,648. Paul Kwiatkowski (via Anttila's page) and cuBerBruce (mersenneforum, 2012) already pointed this out.

**What is new here.** The lower bounds 102,060 and 81,648 were known. New are the parity step that raises 102,060 to 102,061, and the explicit algorithms that reach the bound in every case.

**How the algorithms were found**

The key reformulation: w is a Devil's algorithm exactly when the prefixes of w meet every coset of the cyclic group ⟨g⟩. So an optimal w is a Hamiltonian cycle in a quotient graph with about 100k vertices, whose "lift" must equal a generator of ⟨g⟩. With g = U U R' U F' (order 36), a rotation–extension heuristic finds such a cycle in about 10 seconds. The QTM version needs one extra move for parity, which gives 102,061. The free version uses g = U R' D D, and also needs the U/D, R/L, F/B labels chosen carefully, since they lead to the same state up to rotation but leave the cube in different orientations.

**Checking**

- A second program, sharing no code with the search, models the 24 stickers directly.
- It walks the ord(g)·|w| moves and confirms that all 3,674,160 positions appear (up to rotation for the free version).
- It also solves random scrambles by blindly repeating w.
- It reproduces Anttila's toy result (Devil's number 7 for the half-turn-only cube).
- Commands are in the README.

**Credit**

- Michael Anttila: the question, the 102,061 conjecture, the toy value 7, and recording the order-45 / 81,648 observation.
- Paul Kwiatkowski and cuBerBruce: the order-45 bound.
- cuBerBruce: the Hamiltonian paths/circuits behind the earlier upper bound.
- David Singmaster: U R' D D.

**Questions for the forum**

1. Has anyone shown any of these values before, in a thread or a private result I missed? I checked mersenneforum 16597, the speedsolving Hamiltonian-circuit threads, r/Cubers, and Anttila's page.
2. Please try the checkers and try to break them.
3. Natural next targets: Pyraminx, Skewb, Square-1. For the 3x3x3, every element of order 1260 is an even permutation of the corners (equivalently of the edges), so corner parity does not raise the bound |G|/1260, but it does rule out Anttila's guess |G|/1260 + 1 in QTM (each quarter turn is odd on the corners, so an odd-length QTM word has a value odd on the corners, and that length would need order 1260). A matching construction needs new ideas.

A short write-up (PDF) is in the repo under `paper/`.

[name]
