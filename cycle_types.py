"""Element orders of the corner groups by cycle type, by counting (no enumeration).

A corner arrangement is a permutation plus twists with total twist 0 (mod 3). A k-cycle
whose twists sum to s has order k if s = 0 and 3k otherwise. For each cycle type we
count the elements of each (order, parity) class:
  #permutations of the type = n! / prod(k^m_k * m_k!), and
  #twist vectors on a k-cycle with a given sum = 3^(k-1).

Models:
  fixed : 7 movable corners (DBL fixed), |G| = 7! * 3^6
  free  : all 8 corners,                 |G| = 8! * 3^7
The totals must equal the exhaustive histograms in results/analysis.json and
results/search_free.json. Prints a LaTeX-ready summary of the top cycle types.
"""
import itertools
import json
from collections import Counter, defaultdict
from math import factorial, gcd


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def lcm(a, b):
    return a * b // gcd(a, b)


def analyse(n):
    hist = Counter()                 # (order, parity) -> count
    by_type = defaultdict(Counter)   # type -> Counter(order -> count)
    for lam in partitions(n):
        mult = Counter(lam)
        nperm = factorial(n)
        for k, m in mult.items():
            nperm //= k ** m * factorial(m)
        parity = sum(k - 1 for k in lam) % 2
        for sums in itertools.product(range(3), repeat=len(lam)):
            if sum(sums) % 3:
                continue
            order = 1
            ntw = 1
            for k, s in zip(lam, sums):
                order = lcm(order, k * (3 if s else 1))
                ntw *= 3 ** (k - 1)
            hist[(order, parity)] += nperm * ntw
            by_type[lam][order] += nperm * ntw
    return hist, by_type


def check(hist, path):
    data = json.load(open(path))["order_parity_hist"]
    exh = Counter()
    for o, (even, odd) in data.items():
        if even:
            exh[(int(o), 0)] = even
        if odd:
            exh[(int(o), 1)] = odd
    assert +hist == +exh, f"mismatch with {path}"
    return sum(exh.values())


def main():
    for name, n, path in (("fixed corner", 7, "results/analysis.json"),
                          ("free", 8, "results/search_free.json")):
        hist, by_type = analyse(n)
        total = check(hist, path)
        print(f"== {name}: {total} elements; counts by cycle type match the exhaustive table")
        top = sorted({o for o, _ in hist}, reverse=True)[:4]
        for o in top:
            for lam, c in by_type.items():
                if c.get(o):
                    lam_s = "+".join(str(k) for k in lam if k > 1) or "1"
                    fixed = sum(1 for k in lam if k == 1)
                    par = "odd" if sum(k - 1 for k in lam) % 2 else "even"
                    print(f"  order {o:3d}: type {lam_s:8s} (+{fixed} fixed)  {par:4s}  {c[o]:>10,}")


if __name__ == "__main__":
    main()
