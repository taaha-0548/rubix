"""Translate Khoo's published 102,061-move word into our notation.

Khoo (2024), https://github.com/errorgorn/Devil, file cpp/devil.txt, writes the
word as digits 0-5 meaning U, U', L, L', F, F' with corner DRB fixed. A
whole-cube rotation about U takes L to F and F to R, so in our frame (corner
DBL fixed, moves U, R, F) the digits read U, U', F, F', R, R'.

Usage:
    curl -sLO https://raw.githubusercontent.com/errorgorn/Devil/main/cpp/devil.txt
    python3 check_khoo.py devil.txt results/khoo_word.txt
    python3 verify.py results/khoo_word.txt
"""
import hashlib
import sys

MAP = {"0": "U", "1": "U'", "2": "F", "3": "F'", "4": "R", "5": "R'"}


def main():
    src, dst = sys.argv[1], sys.argv[2]
    raw = open(src, "rb").read()
    digits = raw.decode().strip()
    assert set(digits) <= set(MAP), set(digits)
    print("source sha256:", hashlib.sha256(raw).hexdigest())
    print("length:", len(digits))
    with open(dst, "w") as f:
        f.write(" ".join(MAP[c] for c in digits) + "\n")
    print("wrote", dst)


if __name__ == "__main__":
    main()
