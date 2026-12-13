#!/usr/bin/env python3
"""Trace one odd nontrivial translation character on an affine Roquette level."""

import argparse
import json

from sage.all import GF, QQ


def additive_trace_histogram(q, extension):
    field = GF(5**extension, name="u")
    character_exponent = (field.order() - 1) // 2
    k = field(2) ** (-(q - 1) // 4)
    inverse_fifth_root = 1 / k
    counts = [0] * 5
    for z in field:
        denominator = k - z ** (q - 1)
        if not denominator:
            continue
        s = 3 * k / denominator
        b = z * (s - 1)
        if not b:
            continue
        character = 1 if b**character_exponent == 1 else -1
        rhs = (3 * z + inverse_fifth_root * z ** (q // 5)) * s - z
        shift = inverse_fifth_root * z ** (q // 5) * s
        assert rhs == b * (s**2 - s + 1) ** 2 - (shift**5 - shift)
        counts[int(rhs.trace())] -= character
    assert counts[1] == counts[4] and counts[2] == counts[3]
    return counts


def normalized_trace(counts, extension):
    zero, square, nonsquare, _, _ = counts
    if extension % 2 == 0:
        assert square == nonsquare
        return QQ(zero - square) / 5 ** (extension // 2)
    assert 2 * zero == square + nonsquare
    return QQ(square - nonsquare) / (2 * 5 ** (extension // 2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exponent", type=int, choices=range(1, 10, 2), required=True)
    parser.add_argument("--traces", type=int, default=3)
    parser.add_argument("--normalized", action="store_true", help="use one character over F5 and divide its eigenvalues by sqrt(5)")
    options = parser.parse_args()
    q = 5**options.exponent
    for extension in range(1, options.traces + 1):
        if options.normalized:
            counts = additive_trace_histogram(q, extension)
            trace = normalized_trace(counts, extension)
            result = {"q": q, "extension_over_F5": extension, "normalized_trace": str(trace)}
        else:
            counts = additive_trace_histogram(q, 2 * extension)
            assert counts[1] == counts[2]
            result = {"q": q, "extension_over_F25": extension, "trace": counts[0] - counts[1]}
        print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
