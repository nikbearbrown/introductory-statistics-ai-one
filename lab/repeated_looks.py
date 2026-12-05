"""Exactly replay two fair-coin sampling plans; no simulation noise."""
from fractions import Fraction
from itertools import product
from math import comb

ALPHA = Fraction(1, 20)


def tail(n, heads):
    return Fraction(
        sum(comb(n, k) for k in range(n + 1)
            if abs(2 * k - n) >= abs(2 * heads - n)),
        2**n,
    )


def critical(n):
    return frozenset(k for k in range(n + 1) if tail(n, k) <= ALPHA)


def paired_counts(early_n, final_n=12):
    early_rejects, final_rejects = critical(early_n), critical(final_n)
    counts = {"early": 0, "final": 0, "both": 0, "either": 0}
    for path in product((0, 1), repeat=final_n):
        early = sum(path[:early_n]) in early_rejects
        final = sum(path) in final_rejects
        counts["early"] += early
        counts["final"] += final
        counts["both"] += early and final
        counts["either"] += early or final
    return counts


def main():
    for n in (5, 6, 12):
        print(f"At n={n}, critical counts: {sorted(critical(n))}")
    for early_n in (6, 5):
        counts = paired_counts(early_n)
        rate = counts["either"] / 2**12
        print(f"At {early_n} and 12: {counts}; reject under null {rate:.3%}")


if __name__ == "__main__":
    main()
