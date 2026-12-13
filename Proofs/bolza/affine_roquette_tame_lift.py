#!/usr/bin/env python3
"""Lift the tame projection of the degree-621 affine Roquette quotient."""

import argparse
import json

from sage.all import GF, Integers, PolynomialRing


def lift_monic_factor(polynomial, seed, precision):
    """Lift a coprime monic factor from F5 to Z/(5**precision)."""
    ring = polynomial.parent()
    quotient, remainder = seed.parent()(polynomial).quo_rem(seed)
    assert not remainder
    inverse = quotient.inverse_mod(seed)
    factor = ring(seed.list())
    for digits in range(1, precision):
        remainder = polynomial % factor
        place = 5**digits
        assert all(int(value) % place == 0 for value in remainder.list())
        error = seed.parent()([int(value) // place for value in remainder.list()])
        correction = (error * inverse) % seed
        factor += place * ring(correction.list())
    assert not polynomial % factor
    return factor


def affine_model():
    ring = PolynomialRing(GF(5), "Z")
    z = ring.gen()
    rational = (3 * z + 3 * z**25) / (2 - z**124) - z
    return rational.numerator(), rational.denominator()


def critical_value_certificate(numerator, denominator):
    critical = numerator.derivative() * denominator - numerator * denominator.derivative()
    assert critical.degree() == 240
    assert critical.gcd(critical.derivative()) == 1
    ring = PolynomialRing(GF(5), names=("z", "t"))
    z, t = ring.gens()
    resultant = critical(z).resultant(numerator(z) - t * denominator(z), z)
    value_ring = PolynomialRing(GF(5), "t")
    values = value_ring({j: scalar for (i, j), scalar in resultant.dict().items() if i == 0}).monic()
    assert values.degree() == 240
    assert values.gcd(values.derivative()) == 1
    t = value_ring.gen()
    assert values.gcd(t + t**5 + t**25) == 1
    assert values.gcd(t**4 - 3) == 1
    return sorted(int(factor.degree()) for factor, _ in values.factor())


def tame_lift(precision):
    numerator, denominator = affine_model()
    z = numerator.parent().gen()
    value_degrees = critical_value_certificate(numerator, denominator)
    lift_ring = PolynomialRing(Integers(5**precision), "Z")
    lift_num = lift_ring(numerator.list())
    lift_den = lift_ring(denominator.list())
    marked = lift_num * lift_den**24 + lift_num**5 * lift_den**20 + lift_num**25
    canceled = lift_num**4 - 3 * lift_den**4
    b_zeros = lift_monic_factor(marked, z**125 - z, precision)
    b_extra_poles = lift_monic_factor(canceled, z**4 - 3, precision)
    return {
        "modulus": 5**precision,
        "critical_value_factor_degrees": value_degrees,
        "A_numerator": list(map(int, lift_num.list())),
        "A_denominator": list(map(int, lift_den.list())),
        "b_numerator": list(map(int, (-b_zeros).list())),
        "b_denominator": list(map(int, (lift_den * b_extra_poles).list())),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=4)
    options = parser.parse_args()
    if options.precision < 1:
        parser.error("precision must be positive")
    print(json.dumps(tame_lift(options.precision), indent=2))


if __name__ == "__main__":
    main()
