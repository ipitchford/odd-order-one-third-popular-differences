#!/usr/bin/env python3
"""Semantic negative controls for the popular-difference checker."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction

from verify_counterexample import analyze, ordered_difference_counts, three_layer_set


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def main() -> int:
    mutations: dict[str, bool] = {}

    # Removing one middle-layer point drops the minimum below |A|/3.
    mutations["one-point-middle-layer"] = analyze(3, 7, (0,), Fraction(1, 3))["isCounterexample"]

    # In C_5 the five quotient layers fill the quotient, making A-A a subgroup.
    mutations["quotient-wraps-to-five"] = analyze(3, 5, (0, 1), Fraction(1, 3))["isCounterexample"]

    # The candidate attains 3/8 exactly, so a strict >3/8 claim must be rejected.
    mutations["strict-three-eighths-threshold"] = analyze(3, 7, (0, 1), Fraction(3, 8))["isCounterexample"]

    # An unordered-pair encoding is not the source representation function.
    subset = sorted(three_layer_set(3, 7, (0, 1)))
    ordered = ordered_difference_counts(set(subset), 3, 7)
    unordered = Counter()
    for left_index, left in enumerate(subset):
        for right in subset[left_index:]:
            difference = ((left[0] - right[0]) % 3, (left[1] - right[1]) % 7)
            unordered[difference] += 1
    mutations["unordered-representation-function"] = unordered == ordered

    leaked = [name for name, accepted in mutations.items() if accepted]
    require(not leaked, "mutations escaped rejection: " + ", ".join(leaked))
    print("PASS")
    for name in sorted(mutations):
        print(f"REJECTED\t{name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
