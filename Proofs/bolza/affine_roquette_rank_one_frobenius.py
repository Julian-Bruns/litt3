#!/usr/bin/env python3
"""Prototype rank-one Frobenius for the affine Roquette spectrum."""

import argparse
import json
from math import factorial
from pathlib import Path

from sage.all import GF, Matrix, PolynomialRing, QQ, Qp, binomial

from ramified_modular_polynomials import QuarticRamifiedPolynomialRing, RamifiedPolynomial, RamifiedPolynomialRing


def uniformizer_times_rational(pi, exponent, value):
    blocks, remainder = divmod(exponent, 4)
    return pi**remainder * ((-5)**blocks * value)


def splitting_coefficients(pi, cutoff):
    """Return the indicated initial terms of exp(pi*(z-z**5))."""
    coefficients = []
    for degree in range(cutoff + 1):
        scalar = sum(
            QQ(1) / (5**j * factorial(j) * factorial(degree - 5 * j))
            for j in range(degree // 5 + 1)
        )
        coefficients.append(uniformizer_times_rational(pi, degree, scalar))
    return coefficients


class ControlConnection:
    """Reduce rational differentials modulo d - pi dz + db/(2b)."""

    def __init__(self, precision):
        base = Qp(5, prec=precision)
        variable = PolynomialRing(base, "u").gen()
        self.field = base.extension(variable**4 + 5, names="pi")
        self.pi = self.field.gen()
        self.ring = PolynomialRing(self.field, "z")
        self.z = self.ring.gen()
        self.b = self.z * (self.z**4 - 4) * (self.z**4 - 3)
        self.db = self.b.derivative()
        gcd, inverse, _ = self.db.xgcd(self.b)
        assert gcd.degree() == 0
        self.inverse_db = inverse / gcd[0]
        self.half = self.field(1) / 2

    def polynomial_reduction(self, polynomial):
        low = self.ring.zero()
        for degree in range(polynomial.degree(), -1, -1):
            primitive = -polynomial[degree] / self.pi * self.z**degree
            quotient, remainder = (self.half * self.db * primitive).quo_rem(self.b)
            polynomial -= primitive.derivative() - self.pi * primitive + quotient
            assert polynomial[degree] == 0
            polynomial = self.ring(polynomial.list()[:degree])
            low -= remainder
        return low

    def reduce(self, numerator, order):
        polynomial, numerator = numerator.quo_rem(self.b**order)
        for k in range(order, 1, -1):
            leading = numerator % self.b
            rate = self.half - (k - 1)
            primitive = (self.inverse_db * (leading / rate)) % self.b
            numerator -= (primitive.derivative() - self.pi * primitive) * self.b
            numerator -= rate * self.db * primitive
            numerator, remainder = numerator.quo_rem(self.b)
            assert not remainder
        return numerator + self.polynomial_reduction(polynomial)

    def frobenius(self, cutoff, binomial_terms):
        z, b = self.z, self.b
        theta = self.ring(splitting_coefficients(self.pi, cutoff))
        delta = b(z**5) - b**5
        series_num = b ** (5 * binomial_terms)
        coefficient = self.field.one()
        for k in range(1, binomial_terms + 1):
            coefficient *= (-self.half - k + 1) / k
            series_num += coefficient * delta**k * b ** (5 * (binomial_terms - k))
        order = 3 + 5 * binomial_terms
        common = 5 * z**4 * theta * series_num
        rows = []
        for i in range(b.degree()):
            result = self.reduce(z ** (5 * i) * common, order)
            rows.append([result[j] for j in range(b.degree())])
        return Matrix(self.field, rows)


def inverse_mod(polynomial, modulus):
    if isinstance(polynomial, RamifiedPolynomial):
        return polynomial.inverse_mod(modulus)
    gcd, inverse, _ = polynomial.xgcd(modulus)
    assert gcd.degree() == 0
    return inverse / gcd[0]


def powers_mod(polynomial, modulus, degree):
    values = [modulus.parent().one()]
    for _ in range(degree):
        values.append((values[-1] * polynomial) % modulus)
    return values


def power_mod(polynomial, exponent, modulus):
    result = modulus.parent().one()
    while exponent:
        if exponent & 1:
            result = (result * polynomial) % modulus
        exponent //= 2
        if exponent:
            polynomial = polynomial**2 % modulus
    return result


class AffineConnection:
    """Pole reduction in d + pi*dA + d(PF)/(2*PF)."""

    def __init__(self, precision, packed=False, quartic=False):
        base = Qp(5, prec=precision)
        variable = PolynomialRing(base, "u").gen()
        self.field = base.extension(variable**4 + 5, names="pi")
        self.packed = packed or quartic
        if quartic:
            self.ring = QuarticRamifiedPolynomialRing(precision)
        elif packed:
            self.ring = RamifiedPolynomialRing(precision)
        else:
            self.ring = PolynomialRing(self.field, "z")
        self.pi = self.ring.uniformizer() if self.packed else self.field.gen()
        self.z = self.ring.gen()
        residue_ring = PolynomialRing(GF(5), "z")
        z = residue_ring.gen()
        a = (3*z + 3*z**25)/(2-z**124) - z
        self.p = self.ring(list(map(int, a.denominator().list())))
        self.n = -self.z * self.p + self.ring(list(map(int, (a.numerator() + z*a.denominator()).list())))
        self.f = (self.z**125 - self.z) * (self.z**4 - 3)
        self.b = self.p * self.f
        self.half = QQ(1) / 2
        self.dp, self.df = self.p.derivative(), self.f.derivative()
        self.square_p = self.p**2
        self.a_derivative = self.n.derivative()*self.p - self.n*self.dp
        self.regular_p = self.pi*(self.a_derivative+self.square_p) + self.half*self.p*self.dp
        self.regular_f = self.half*self.df
        self.inverse_wild = inverse_mod(-self.n*self.dp, self.p)
        self.inverse_tame = inverse_mod(self.df, self.f)

    def homogeneous_theta(self, cutoff):
        p, n = self.p, self.n
        theta = splitting_coefficients(self.pi, cutoff)
        theta_num = theta[-1]
        p_power = self.ring.one()
        for coefficient in reversed(theta[:-1]):
            p_power *= p
            theta_num = -n*theta_num + coefficient*p_power
        return theta_num

    def frobenius_deltas(self):
        z, p, n, b = self.z, self.p, self.n, self.b
        p_fifth = p.subst_fifth() if self.packed else p(z**5)
        b_fifth = b.subst_fifth() if self.packed else b(z**5)
        n_fifth = n.subst_fifth() if self.packed else n(z**5)
        return p_fifth-p**5, b_fifth-b**5, n_fifth*p**5-n**5*p_fifth

    def frobenius_multiplier(self, cutoff, binomial_terms, correction_terms):
        z, p, b = self.z, self.p, self.b
        theta_num = self.homogeneous_theta(cutoff)
        delta_p, delta_b, phase_delta = self.frobenius_deltas()
        phase = self.ring.zero()
        for j in range(correction_terms+1):
            exponential = uniformizer_times_rational(self.pi, j, QQ(1)/factorial(j)) * phase_delta**j
            for k in range(correction_terms+1-j):
                phase += (
                    binomial(-j-1, k) * exponential * delta_p**k
                    * p**(10*correction_terms-10*j-5*k)
                )
        kummer = sum(
            binomial(-QQ(1)/2, j) * delta_b**j * b**(5*(binomial_terms-j))
            for j in range(binomial_terms+1)
        )
        return (
            5*z**4 * theta_num * phase * kummer,
            8+cutoff+10*correction_terms+5*binomial_terms,
            3+5*binomial_terms,
        )

    def weighted_multiplier(self, weight_cutoff):
        """Keep the terms 4*m + 25*(j+k+s) < weight_cutoff."""
        delta_p, delta_b, phase_delta = self.frobenius_deltas()
        degree = (weight_cutoff-1)//25
        cutoffs = [(weight_cutoff-1-25*t)//4 for t in range(degree+1)]
        wild_power = max(10*t+cutoff for t, cutoff in enumerate(cutoffs))
        tame_power = 5*degree
        phases = []
        for t in range(degree+1):
            numerator = self.ring.zero()
            for j in range(t+1):
                k = t-j
                numerator += (
                    uniformizer_times_rational(self.pi, j, QQ(binomial(-j-1, k))/factorial(j))
                    * phase_delta**j * delta_p**k * self.p**(5*k)
                )
            phases.append(numerator)
        kummer = [binomial(-QQ(1)/2, s)*delta_b**s for s in range(degree+1)]
        numerator = self.ring.zero()
        for t, cutoff in enumerate(cutoffs):
            grouped = sum(
                phases[t-s] * kummer[s] * self.p**(5*s) * self.f**(5*(t-s))
                for s in range(t+1)
            )
            numerator += (
                self.homogeneous_theta(cutoff) * grouped
                * self.p**(wild_power-10*t-cutoff) * self.f**(tame_power-5*t)
            )
        return 5*self.z**4*numerator, 8+wild_power, 3+tame_power

    def prepare_reduction(self, p_order, f_order):
        p, f = self.p, self.f
        p_powers, f_powers = [self.ring.one()], [self.ring.one()]
        for _ in range(p_order):
            p_powers.append(p_powers[-1]*p)
        for _ in range(f_order):
            f_powers.append(f_powers[-1]*f)
        inv_f = inverse_mod(f, p)
        order = 1
        while order < p_order:
            order = min(2*order, p_order)
            inv_f = (inv_f * (2-f*inv_f)) % p_powers[order]
        return (
            p_powers,
            f_powers,
            power_mod(inv_f, f_order, p_powers[-1]),
            powers_mod(inverse_mod(p, f), f, p_order),
            powers_mod(inverse_mod(f, self.square_p), self.square_p, f_order),
        )

    def split_form(self, numerator, reduction):
        p_powers, f_powers, inverse_full, _, _ = reduction
        polynomial, proper = numerator.quo_rem(p_powers[-1]*f_powers[-1])
        wild = (proper * inverse_full) % p_powers[-1]
        tame = (proper-wild*f_powers[-1]) // p_powers[-1]
        return polynomial, wild, tame

    def advance_form(self, parts, reduction):
        polynomial, wild, tame = parts
        p_powers, f_powers, _, _, _ = reduction
        shift = self.z**5
        p_polynomial, wild = (shift*wild).quo_rem(p_powers[-1])
        f_polynomial, tame = (shift*tame).quo_rem(f_powers[-1])
        return shift*polynomial+p_polynomial+f_polynomial, wild, tame

    def reduce(self, parts, reduction):
        p, f, pi = self.p, self.f, self.pi
        p_powers, f_powers, _, inverse_p, inverse_f = reduction
        polynomial, wild, tame = parts
        extra_tame = self.ring.zero()
        for k in range(len(p_powers)-1, 2, -1):
            primitive = ((wild % p) * self.inverse_wild) % p
            primitive /= pi
            wild -= (primitive.derivative()-pi*primitive)*self.square_p
            wild -= (self.regular_p-(k-2)*p*self.dp)*primitive
            cross = self.regular_f * primitive
            residue = (cross * inverse_p[k-2]) % f
            extra_tame -= residue
            wild -= (cross*self.square_p-residue*p_powers[k]) // f
            wild, remainder = wild.quo_rem(p)
            assert not remainder
        for k in range(len(f_powers)-1, 1, -1):
            rate = self.half-(k-1)
            primitive = (((tame % f) * self.inverse_tame) % f) / rate
            tame -= (primitive.derivative()-pi*primitive)*f + rate*self.df*primitive
            cross = self.regular_p * primitive
            residue = (cross * inverse_f[k-1]) % self.square_p
            wild -= residue
            tame -= (cross*f-residue*f_powers[k]) // self.square_p
            tame, remainder = tame.quo_rem(f)
            assert not remainder
        tame += extra_tame
        for degree in range(polynomial.degree(), -1, -1):
            primitive = -polynomial[degree] / pi * self.z**degree
            q_p, r_p = (self.regular_p*primitive).quo_rem(self.square_p)
            q_f, r_f = (self.regular_f*primitive).quo_rem(f)
            polynomial -= primitive.derivative()-pi*primitive+q_p+q_f
            assert not polynomial[degree]
            polynomial = polynomial.truncate(degree)
            wild -= r_p
            tame -= r_f
        return wild*f + tame*self.square_p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=60)
    parser.add_argument("--theta", type=int, default=90)
    parser.add_argument("--binomial", type=int, default=9)
    parser.add_argument("--affine", action="store_true")
    parser.add_argument("--correction", type=int, default=2)
    parser.add_argument("--rows", type=int, default=2)
    parser.add_argument("--start-row", type=int, default=0)
    parser.add_argument("--trace-powers", type=int, default=0)
    parser.add_argument("--save", type=Path)
    parser.add_argument("--packed", action="store_true")
    parser.add_argument("--quartic", action="store_true")
    parser.add_argument("--output-precision", type=int)
    parser.add_argument("--weight-cutoff", type=int)
    options = parser.parse_args()
    if options.affine:
        connection = AffineConnection(options.precision, packed=options.packed, quartic=options.quartic)
        if options.weight_cutoff:
            multiplier, p_order, f_order = connection.weighted_multiplier(options.weight_cutoff)
        else:
            multiplier, p_order, f_order = connection.frobenius_multiplier(options.theta, options.binomial, options.correction)
        reduction = connection.prepare_reduction(p_order, f_order)
        print(f"prepared pole orders {p_order}, {f_order}", flush=True)
        dimension = (connection.square_p * connection.f).degree()
        end = options.start_row + options.rows
        if not 0 <= options.start_row < end <= dimension:
            parser.error("row interval exceeds the affine connection dimension")
        if options.trace_powers and (options.start_row != 0 or end != dimension):
            parser.error("trace powers require the whole matrix")
        parts = connection.split_form(connection.z**(5*options.start_row)*multiplier, reduction)
        rows = []
        for index in range(options.start_row, end):
            result = connection.reduce(parts, reduction)
            row = (
                [result.coefficient(j, connection.field) for j in range(dimension)]
                if connection.packed else [result[j] for j in range(dimension)]
            )
            raw_precision = min(value.precision_absolute() for value in row)
            if options.output_precision:
                assert all(value.precision_absolute() >= options.output_precision for value in row)
                row = [value.add_bigoh(options.output_precision) for value in row]
            if index in (options.start_row, end-1) or (index+1) % 10 == 0:
                precision = min(value.precision_absolute() for value in row)
                print(f"row {index}: degree {result.degree()}, pi precision {precision} (raw {raw_precision})", flush=True)
            if options.trace_powers:
                rows.append(row)
            if options.save:
                serial = [[str(x.lift()) for x in value.polynomial().list()] for value in row]
                with options.save.open("a") as stream:
                    print(json.dumps({
                        "row": index,
                        "pi_precision": min(int(value.precision_absolute()) for value in row),
                        "coefficients": serial,
                    }), file=stream)
            if index+1 < end:
                parts = connection.advance_form(parts, reduction)
        if options.trace_powers:
            matrix = Matrix(connection.field, rows)
            print("prime Frobenius trace", matrix.trace(), flush=True)
            square = matrix**2
            for j, expected in enumerate((8, 40, 104)[:options.trace_powers], 1):
                computed = (square**j).trace()
                print(f"trace of power {2*j}: error valuation {(computed-expected).valuation()}", flush=True)
        return
    connection = ControlConnection(options.precision)
    frobenius = connection.frobenius(options.theta, options.binomial)
    square = frobenius**2
    for j, expected in enumerate((-3, 65, 309), 1):
        computed = (square**j).trace()
        print(f"trace of power {2*j}: expected {expected}; error valuation {(computed-expected).valuation()}", flush=True)


if __name__ == "__main__":
    main()
