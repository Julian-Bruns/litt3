"""Filter double-zero directions on the degree-twelve Bolza control."""

import json
from itertools import product

from sage.all import GF, PolynomialRing


def check():
    field = GF(25, name="a")
    ring = PolynomialRing(field, "z")
    z = ring.gen()
    marked = z - z**5
    branch = marked**2 + 3
    elements = list(field)
    projective_count = infinity_count = 0
    survivors = set()
    for pivot in range(4):
        for tail in product(elements, repeat=3 - pivot):
            vector = (field.zero(),) * pivot + (field.one(),) + tail
            a, b, c, d = vector
            projective_count += 1
            p = a + c * z
            q = 2 * (b - c / 4 + d * z)
            if not p + q or not p - q:
                continue
            infinity_count += 1
            norm = (p * marked + c)**2 - q**2 * branch
            assert norm
            if all(exponent % 2 == 0 or marked % factor == 0
                   for factor, exponent in norm.factor()):
                survivors.add(vector)
    for ordinate_shift in (field.zero(), 1 / field(2)):
        for point in GF(5):
            vector = (-field(point), ordinate_shift, field.one(), field.zero())
            lead = next(coefficient for coefficient in vector if coefficient)
            assert tuple(coefficient / lead for coefficient in vector) in survivors
    assert (1, 0, 0, 0) in survivors
    assert len(survivors) == 36 and all(vector[-1] == 0 for vector in survivors)
    return {
        "projective_directions": projective_count,
        "after_infinity_check": infinity_count,
        "after_norm_check": len(survivors),
        "survivor_directions": sorted([list(map(str, vector)) for vector in survivors]),
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
