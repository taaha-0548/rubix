"""Machine-readable certificate for the four Devil's algorithms.

Uses only the independent sticker verifiers (verify.py, verify_free.py), never
the search code. For each word it records the SHA-256 of the file, the length,
the order of its value, the voltage exponent k with val(w) = g^k for the
generator g named in the paper, and the coverage count of the prefixes of w^m
(up to rotation in the free model). It also re-derives the group size by
sticker BFS. The random-scramble checks stay in verify.py / verify_free.py.

Usage: python3 certificate.py    (writes results/certificate.json, about 2 min)
"""
import hashlib
import json
import platform
import time

import numpy as np

import verify
import verify_free

WORDS = [
    # file, model, metric, generator word g (paper, Section 5)
    ("results/w.txt", "fixed corner", "quarter-turn", "U U R' U F'"),
    ("results/w_htm.txt", "fixed corner", "half-turn", "U U R' U F'"),
    ("results/w_free.txt", "free orientation", "quarter-turn", "U R' D D"),
    ("results/w_free_htm.txt", "free orientation", "half-turn", "U R' D D"),
]
N = 3674160


def power_index(P, G, m):
    """Smallest k with G^k == P, where G has order m; None if P is not in <G>."""
    Q = np.arange(24)
    for k in range(m):
        if np.array_equal(Q, P):
            return k
        Q = Q[G]
    return None


def main():
    t0 = time.time()
    mv_fixed = verify.build_moves()
    mv_free = verify_free.build_moves()
    rots = verify_free.build_rotations()
    group = verify.group_size(mv_fixed)
    assert group == N
    out = {
        "group_size_sticker_bfs": group,
        "states_up_to_rotation_free": N,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "words": [],
    }
    for path, model, metric, gword in WORDS:
        data = open(path, "rb").read()
        tokens = data.decode().split()
        mv = mv_fixed if model == "fixed corner" else mv_free
        perms = [mv[t] for t in tokens]
        m, states = verify.prefix_states(perms)
        if model == "fixed corner":
            distinct = verify.unique_count(states)
        else:
            distinct = verify_free.distinct_up_to_rotation(states, rots)
        P = verify.value_perm(perms)
        Gp = verify.value_perm([mv[t] for t in gword.split()])
        g_order = verify.prefix_states([Gp])[0]
        k = power_index(P, Gp, g_order)
        entry = {
            "file": path,
            "sha256": hashlib.sha256(data).hexdigest(),
            "model": model,
            "metric": metric,
            "length": len(tokens),
            "half_turns": sum(t.endswith("2") for t in tokens),
            "order_of_value": m,
            "generator_g": gword,
            "order_of_g": g_order,
            "voltage_k": k,
            "gcd_k_order": int(np.gcd(k, g_order)) if k is not None else None,
            "prefixes_walked": int(len(states)),
            "distinct_prefixes": int(distinct),
            "coverage_required": N,
            "devils_algorithm": bool(distinct == N),
        }
        assert entry["devils_algorithm"] and entry["gcd_k_order"] == 1
        out["words"].append(entry)
        print(f"{path}: L={entry['length']} ord={m} k={k} coverage {distinct}/{N} "
              f"({time.time()-t0:.0f}s)")
    with open("results/certificate.json", "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print("wrote results/certificate.json")


if __name__ == "__main__":
    main()
