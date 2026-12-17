"""Element orders of the 3x3x3 cube group by cycle type, with corner parity.

A position is a corner arrangement (8 corners, twists mod 3, total 0) and an
edge arrangement (12 edges, flips mod 2, total 0) whose permutations have the
same parity. A corner k-cycle has order k if its twists sum to 0 and 3k
otherwise; an edge k-cycle has order k if its flips sum to 0 and 2k otherwise.
This script enumerates every combination of cycle types and cycle twists or
flips, counts the elements, checks the total against |G|, and reports the
maximum order and the corner parity of the elements that attain it.

Usage: python3 cycle_types_333.py
"""
from collections import defaultdict
from itertools import product
from math import factorial, gcd, lcm


def partitions(n, largest=None):
    largest = n if largest is None else largest
    if n == 0:
        yield ()
        return
    for k in range(min(n, largest), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def perms_of_type(lam):
    n = sum(lam)
    denom = 1
    for k in set(lam):
        m = lam.count(k)
        denom *= k ** m * factorial(m)
    return factorial(n) // denom


def piece_table(n, mod):
    """(order, parity) -> number of arrangements of n pieces with orientation mod `mod`."""
    table = defaultdict(int)
    for lam in partitions(n):
        nperm = perms_of_type(lam)
        parity = sum(k - 1 for k in lam) % 2
        for sums in product(range(mod), repeat=len(lam)):
            if sum(sums) % mod:
                continue
            ways = 1
            order = 1
            for k, t in zip(lam, sums):
                ways *= mod ** (k - 1)  # orientations of a k-cycle with given sum
                order = lcm(order, k if t == 0 else mod * k)
            table[(order, parity)] += nperm * ways
    return table


def main():
    corners = piece_table(8, 3)
    edges = piece_table(12, 2)
    assert sum(corners.values()) == factorial(8) * 3 ** 7
    assert sum(edges.values()) == factorial(12) * 2 ** 11
    by_order = defaultdict(lambda: [0, 0])  # order -> [even, odd] (corner parity)
    for (oc, pc), nc in corners.items():
        for (oe, pe), ne in edges.items():
            if pc == pe:
                by_order[lcm(oc, oe)][pc] += nc * ne
    G = factorial(8) * 3 ** 7 * factorial(12) * 2 ** 11 // 2
    assert sum(a + b for a, b in by_order.values()) == G
    print("|G| =", G, "(checked)")
    top = sorted(by_order, reverse=True)[:5]
    for o in top:
        even, odd = by_order[o]
        print(f"order {o}: {even} even, {odd} odd (corner parity = edge parity)")
    m = top[0]
    assert by_order[m][1] == 0, "some maximum-order element is odd"
    q, r = divmod(G, m)
    print(f"max order {m}; every element of order {m} is even on the corners")
    print(f"|G|/{m} = {q} (remainder {r}), which is {'even' if q % 2 == 0 else 'odd'}")


if __name__ == "__main__":
    main()
