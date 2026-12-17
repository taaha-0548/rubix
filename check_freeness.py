"""Check the facts behind the freeness argument in Section 5 (free orientation).

Claim: H = <g>, g = U R' D D, meets no conjugate of Rot nontrivially, so every
double coset H x Rot has exactly 45 * 24 = 1080 elements.

Proof (Section 5): every nonidentity rotation has order 2, 3 or 4 and moves
some corner; conjugation preserves the cycle type of the corner permutation, so
every nonidentity element of a conjugate of Rot moves some corner and has order
2, 3 or 4. As |H| = 45 is odd, such an element of H would have order 3, so it
would be g^15 or g^30. Both fix every corner (they only twist), a contradiction.

This script checks each fact the proof uses:
  1. ord(g) = 45, and g has corner cycle type 5+3.
  2. For k = 1..44, the order and corner permutation of g^k; the only powers of
     order <= 4 are g^15 and g^30, both of order 3 with trivial permutation.
  3. Every nonidentity rotation moves at least one corner and has order 2, 3 or 4.
As a sanity check of the conclusion, it also counts |H x Rot| = 1080 for random x.

Usage: python3 check_freeness.py
"""
import random

from cube2free import IDENTITY, mul, order_of, parse, rotations, word_value


def cycle_type(cp):
    seen, out = set(), []
    for i in range(8):
        if i not in seen:
            k, j = 0, i
            while j not in seen:
                seen.add(j)
                j = cp[j]
                k += 1
            out.append(k)
    return tuple(sorted(out, reverse=True))


def fmt_type(t):
    return "+".join(str(k) for k in t)


def main():
    g = word_value(parse("U R' D D"))
    assert order_of(g) == 45, order_of(g)
    assert cycle_type(g[0]) == (5, 3), cycle_type(g[0])
    print("g = U R' D D: order 45, corner cycle type 5+3")

    print("\nk   order  corner cycle type  corner perm trivial")
    small = []
    x = IDENTITY
    for k in range(1, 45):
        x = mul(x, g)
        o = order_of(x)
        trivial = x[0] == tuple(range(8))
        print(f"{k:2d}  {o:5d}  {fmt_type(cycle_type(x[0])):>17}  {trivial}")
        if o <= 4:
            small.append((k, o, trivial))
    assert small == [(15, 3, True), (30, 3, True)], small
    print("\nonly powers of order <= 4: g^15 and g^30, order 3, corner permutation trivial")

    rot, _ = rotations()
    for r in rot:
        if r == IDENTITY:
            continue
        assert r[0] != tuple(range(8)), r          # moves at least one corner
        assert order_of(r) in (2, 3, 4), r
    orders = sorted(order_of(r) for r in rot if r != IDENTITY)
    print("nonidentity rotations: 23, each moves a corner; orders",
          {o: orders.count(o) for o in sorted(set(orders))})

    # Sanity check of the conclusion: |H x Rot| = 45 * 24 for random x.
    H = [IDENTITY]
    for _ in range(44):
        H.append(mul(H[-1], g))
    rng = random.Random(1)
    moves = parse("U U' R R' F F' D D' L L' B B'")
    for _ in range(200):
        x = word_value([rng.choice(moves) for _ in range(40)])
        size = len({mul(mul(h, x), r) for h in H for r in rot})
        assert size == 1080, size
    print("|H x Rot| = 1080 for 200 random x")
    print("\nOK: H meets no conjugate of Rot nontrivially")


if __name__ == "__main__":
    main()
