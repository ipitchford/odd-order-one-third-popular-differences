#!/usr/bin/env python3
"""Exact verifier for the odd-order one-third popular-difference candidate.

This program uses explicit failures rather than ``assert`` so ``python -O``
checks the same predicates.  It also verifies the general three-layer counting
formula on a bounded grid; that bounded regression is a software control, not
the proof of the general proposition.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Iterable


Element = tuple[int, int]


class VerificationError(RuntimeError):
    """Raised when a load-bearing candidate predicate fails."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise VerificationError(message)


def subtract(left: Element, right: Element, h: int, q: int) -> Element:
    return ((left[0] - right[0]) % h, (left[1] - right[1]) % q)


def three_layer_set(h: int, q: int, middle: Iterable[int]) -> set[Element]:
    middle_set = {value % h for value in middle}
    return (
        {(x, 0) for x in range(h)}
        | {(x, 1) for x in middle_set}
        | {(x, 2) for x in range(h)}
    )


def ordered_difference_counts(
    subset: set[Element], h: int, q: int
) -> Counter[Element]:
    return Counter(subtract(left, right, h, q) for left in subset for right in subset)


def crt_encode(element: Element, h: int, q: int) -> int:
    """Encode C_h x C_q as C_(hq); valid when h and q are coprime."""
    require(__import__("math").gcd(h, q) == 1, "CRT encoding requires coprime moduli")
    matches = [n for n in range(h * q) if n % h == element[0] and n % q == element[1]]
    require(len(matches) == 1, f"CRT encoding is not unique for {element}")
    return matches[0]


def divisors(number: int) -> list[int]:
    return [value for value in range(1, number + 1) if number % value == 0]


def cyclic_subgroup(order: int, subgroup_order: int) -> frozenset[int]:
    require(order % subgroup_order == 0, "subgroup order must divide group order")
    step = order // subgroup_order
    return frozenset((step * index) % order for index in range(subgroup_order))


def distinct_cosets(order: int, subgroup: frozenset[int]) -> list[frozenset[int]]:
    remaining = set(range(order))
    cosets: list[frozenset[int]] = []
    while remaining:
        representative = min(remaining)
        coset = frozenset((representative + value) % order for value in subgroup)
        cosets.append(coset)
        remaining.difference_update(coset)
    return cosets


def is_union_of_at_most_three_cosets(target: set[int], order: int) -> bool:
    for subgroup_order in divisors(order):
        cosets = distinct_cosets(order, cyclic_subgroup(order, subgroup_order))
        for count in range(1, min(3, len(cosets)) + 1):
            for selected in combinations(cosets, count):
                union = set().union(*selected)
                if union == target:
                    return True
    return False


def analyze(h: int, q: int, middle: Iterable[int], threshold: Fraction) -> dict:
    middle_values = sorted({value % h for value in middle})
    subset = three_layer_set(h, q, middle_values)
    counts = ordered_difference_counts(subset, h, q)
    difference_set = set(counts)
    minimum = min(counts.values())
    strict_popularity = minimum * threshold.denominator > len(subset) * threshold.numerator

    encoded_difference_set = {crt_encode(value, h, q) for value in difference_set}
    group_order = h * q
    is_subgroup = (
        0 in encoded_difference_set
        and all(
            (left - right) % group_order in encoded_difference_set
            for left in encoded_difference_set
            for right in encoded_difference_set
        )
    )
    three_cosets = is_union_of_at_most_three_cosets(encoded_difference_set, group_order)

    return {
        "group": f"C_{h} x C_{q}",
        "groupOrder": group_order,
        "middle": middle_values,
        "setSize": len(subset),
        "differenceSetSize": len(difference_set),
        "minimumRepresentationCount": minimum,
        "threshold": f"{threshold.numerator}/{threshold.denominator}",
        "strictPopularity": strict_popularity,
        "differenceSetIsSubgroup": is_subgroup,
        "differenceSetIsAtMostThreeCosets": three_cosets,
        "representationSpectrum": [
            {"count": count, "numberOfDifferences": multiplicity}
            for count, multiplicity in sorted(Counter(counts.values()).items())
        ],
        "isCounterexample": strict_popularity and not is_subgroup and not three_cosets,
    }


def verify_general_formula(max_h: int = 12, max_q: int = 10) -> int:
    cases = 0
    for h in range(2, max_h + 1):
        for q in range(7, max_q + 1):
            for middle_size in range(1, h):
                middle = range(middle_size)
                subset = three_layer_set(h, q, middle)
                counts = ordered_difference_counts(subset, h, q)
                expected_support = {
                    (u, layer % q)
                    for u in range(h)
                    for layer in (0, 1, -1, 2, -2)
                }
                require(set(counts) == expected_support, "three-layer support formula failed")
                for u in range(h):
                    require(counts[(u, 2 % q)] == h, "layer +2 count formula failed")
                    require(counts[(u, -2 % q)] == h, "layer -2 count formula failed")
                    require(counts[(u, 1 % q)] == 2 * middle_size, "layer +1 count formula failed")
                    require(counts[(u, -1 % q)] == 2 * middle_size, "layer -1 count formula failed")
                require(min(counts.values()) == min(h, 2 * middle_size), "minimum formula failed")
                require(len(subset) == 2 * h + middle_size, "set-size formula failed")
                cases += 1
    return cases


def verify_candidate() -> dict:
    result = analyze(3, 7, (0, 1), Fraction(1, 3))
    require(result["groupOrder"] == 21, "candidate group order changed")
    require(result["setSize"] == 8, "candidate set must have eight elements")
    require(result["differenceSetSize"] == 15, "candidate difference set must have 15 elements")
    require(result["minimumRepresentationCount"] == 3, "candidate minimum must be three")
    require(result["strictPopularity"], "candidate does not exceed the strict one-third threshold")
    require(not result["differenceSetIsSubgroup"], "candidate difference set is a subgroup")
    require(
        not result["differenceSetIsAtMostThreeCosets"],
        "candidate difference set is a union of at most three common-subgroup cosets",
    )
    require(result["isCounterexample"], "candidate conclusion did not pass")
    result["boundedGeneralFormulaCases"] = verify_general_formula()
    result["status"] = "PASS"
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--receipt", type=Path)
    arguments = parser.parse_args()
    try:
        result = verify_candidate()
    except VerificationError as error:
        print(json.dumps({"status": "FAIL", "error": str(error)}, indent=2))
        return 1
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(rendered, end="")
    if arguments.receipt:
        arguments.receipt.write_text(rendered, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
