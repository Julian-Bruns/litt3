#!/usr/bin/env python3
"""Try the first two precision layers of the normalized Frobenius pencil."""

import argparse
import json
from pathlib import Path

from sage.all import GF, Integers, Matrix, PolynomialRing, Qp, ZZ, cyclotomic_polynomial, euler_phi

from affine_roquette_rational_frobenius import normalized_rows, scaled_characteristic


def change_residue(matrix, ring):
    return Matrix(ring, matrix.nrows(), matrix.ncols(), [ring(int(a)) for a in matrix.list()])


def strip_constant_block(original, diagonal, level):
    """Remove a constant unit block and divide the remaining rows by five."""
    n = original.nrows()
    ring = original.base_ring()
    field = GF(5)
    residue = change_residue(original, field)
    pivot_cols = list(residue.pivots())
    rank = len(pivot_cols)
    pivot_rows = list(residue.matrix_from_columns(pivot_cols).transpose().pivots())
    row_order = pivot_rows+[i for i in range(n) if i not in pivot_rows]
    col_order = pivot_cols+[i for i in range(n) if i not in pivot_cols]
    constant = original.matrix_from_rows_and_columns(row_order, col_order)
    diagonal = diagonal.matrix_from_rows_and_columns(row_order, col_order)

    def blocks(matrix):
        return matrix[:rank, :rank], matrix[:rank, rank:], matrix[rank:, :rank], matrix[rank:, rank:]

    d, b, c, e = blocks(constant)
    _, b0, c0, _ = blocks(change_residue(constant, field))
    d1, b1, c1, e1 = blocks(diagonal)
    unit_inverse = change_residue(d, field).inverse()
    lift_inverse = change_residue(unit_inverse, ring)
    identity = Matrix.identity(ring, rank)
    inverse_precision = 1
    while inverse_precision < level+1:
        lift_inverse = lift_inverse*(2*identity-d*lift_inverse)
        inverse_precision *= 2
    remainder = e-c*lift_inverse*b
    assert all(int(entry) % 5 == 0 for entry in remainder.list())
    next_ring = Integers(5**level)
    lower_constant = Matrix(next_ring, n-rank, n-rank, [int(a)//5 for a in remainder.list()])
    lower_linear = e1-c1*unit_inverse*b0-c0*unit_inverse*b1+c0*unit_inverse*d1*unit_inverse*b0
    return rank, lower_constant, lower_linear


def residue_pencil(rows):
    n = len(rows)
    assert sorted(rows) == list(range(n))
    valuation = min(entry.valuation() for row in rows.values() for entry in row)
    scale = max(0, -valuation)
    ring = Integers(5**(scale+1))
    constant = Matrix(ring, [[ring(int((-5**scale*a).lift())) for a in rows[i]] for i in range(n)])
    linear = Matrix.identity(GF(5), n)
    ranks = []
    stripped = 0
    for level in range(scale, 0, -1):
        rank, constant, linear = strip_constant_block(constant, linear, level)
        ranks.append(rank)
        stripped += constant.nrows()
    return ranks, int(stripped), int(scale), change_residue(constant, GF(5)), linear


def approximate_gauss_polynomial(rows, scale):
    """Exact characteristic polynomial of an integer-scaled representative."""
    observed_scale, characteristic = scaled_characteristic(rows)
    assert observed_scale == scale
    coefficients = [c*5**(scale*i) for i, c in enumerate(characteristic.list())]
    valuation = min(c.valuation(5) for c in coefficients if c)
    ring = PolynomialRing(ZZ, "T")
    return int(valuation), ring([c//5**valuation for c in coefficients])


def polynomial_kernel_basis(constant, linear, degree):
    n = constant.nrows()
    field = GF(5)
    equations = Matrix(field, (degree+2)*n, (degree+1)*n)
    for k in range(degree+1):
        equations.set_block(k*n, k*n, constant)
        equations.set_block((k+1)*n, k*n, linear)
    return equations.right_kernel().basis_matrix()


def polynomial_kernel_lower_bound(constant, linear, degree):
    """Find independent polynomial null vectors of degree at most the given bound."""
    n = constant.nrows()
    field = GF(5)
    kernel = polynomial_kernel_basis(constant, linear, degree)
    return max(
        sum(
            (point**j * kernel[:, j*n:(j+1)*n] for j in range(degree+1)),
            Matrix(field, kernel.nrows(), n),
        ).rank()
        for point in field
    )


def row_scaled_pencil(rows, determinant_valuation, scale):
    """Use smaller scaling on individually integral rows."""
    field = GF(5)
    scales = [int(max(0, -min(a.valuation() for a in rows[i]))) for i in range(len(rows))]
    constant = Matrix(field, [
        [field(int((-5**power*a).lift()) % 5) for a in rows[i]]
        for i, power in enumerate(scales)
    ])
    linear = Matrix(field, len(scales), len(scales), lambda i, j: int(i == j and scales[i] == 0))
    valuation = determinant_valuation-scale*len(rows)+sum(scales)
    return valuation, constant, linear


def linear_pencil_polynomial(constant, linear, max_specializations):
    """Return the monic determinant polynomial, or zero for a singular pencil."""
    ring = PolynomialRing(GF(5), "T")
    if not constant.nrows():
        return ring.one()
    if linear.is_invertible():
        return (-linear.inverse()*constant).charpoly("T").monic()
    extension = GF(5**4, "u")
    c, b = constant.change_ring(extension), linear.change_ring(extension)
    for index, point in enumerate(extension):
        if index >= max_specializations:
            break
        specialization = c+point*b
        if specialization.is_invertible():
            transformed = specialization.inverse()*b
            characteristic = transformed.charpoly("T")
            n = c.nrows()
            reverse = characteristic.parent()([(-1)**j*characteristic[n-j] for j in range(n+1)])
            polynomial = reverse(reverse.parent().gen()-point).monic()
            coefficients = []
            for coefficient in polynomial.list():
                assert coefficient.polynomial().degree() <= 0
                coefficients.append(int(coefficient.polynomial()[0]))
            return ring(coefficients)
    return ring.zero()


def cyclotomic_candidates(polynomial):
    ring = polynomial.parent()
    variable = ring.gen()
    polynomial //= variable**polynomial.valuation()
    assert not (polynomial % (variable+1))
    polynomial //= variable+1
    bound = min(120, polynomial.degree())
    orders = []
    for order in range(1, 2*bound**2+1):
        if euler_phi(order) > bound:
            continue
        factor = ring(cyclotomic_polynomial(order).list())
        if order in (1, 2):
            factor **= 2
        if not (polynomial % factor):
            orders.append(order)
    return orders


def higher_precision_candidates(approximate, digits, orders):
    """Apply the monic divisibility tests to the certified Gauss approximation."""
    ring = PolynomialRing(Integers(5**digits), "T")
    polynomial, remainder = ring(approximate.list()).quo_rem(ring.gen()+1)
    assert not remainder
    survivors = []
    for order in orders:
        divisor = ring(cyclotomic_polynomial(order).list())
        if order in (1, 2):
            divisor **= 2
        if not (polynomial % divisor):
            survivors.append(order)
    return survivors


def multiplication_by_root_of_unity(order, field):
    """One local factor for each order dividing 60 with prime-to-five part dividing 12."""
    prime_to_five = order//5 if order % 5 == 0 else order
    fourth_root = field(-1).sqrt()
    third_root_matrix = Matrix(field, [[0, -1], [1, -1]])
    factors = {
        -4: Matrix(field, [[-fourth_root]]),
        1: Matrix(field, [[1]]),
        2: Matrix(field, [[-1]]),
        3: third_root_matrix,
        4: Matrix(field, [[fourth_root]]),
        6: -third_root_matrix,
        12: fourth_root*third_root_matrix,
    }
    target = factors[prime_to_five]
    if prime_to_five == order:
        return target
    fifth_root_matrix = Matrix(field, [
        [0, 0, 0, -1],
        [1, 0, 0, -1],
        [0, 1, 0, -1],
        [0, 0, 1, -1],
    ])
    return target.tensor_product(fifth_root_matrix)


def certified_corank(rows, target):
    """Upper-bound the nullity using only certified entrywise congruences."""
    n = len(rows)
    scale = int(max(0, -min(a.valuation() for row in rows.values() for a in row)))
    precision = int(min(a.precision_absolute() for row in rows.values() for a in row)) + scale
    ring = Integers(5**precision)
    base = Matrix(ring, [[ring(int((-5**scale*a).lift())) for a in rows[i]] for i in range(n)])
    dimension = target.nrows()
    matrix = Matrix(ring, dimension*n)
    identity = Matrix.identity(ring, n)
    for i in range(dimension):
        for j in range(dimension):
            scalar = ring(int((5**scale*target[i, j]).lift()))
            block = scalar*identity + (base if i == j else 0)
            matrix.set_block(i*n, j*n, block)
    ranks = []
    for level in range(precision-1, 0, -1):
        rank, matrix, _ = strip_constant_block(matrix, Matrix(GF(5), matrix.nrows()), level)
        ranks.append(rank)
        if not matrix.nrows():
            return ranks, 0
    ranks.append(change_residue(matrix, GF(5)).rank())
    return ranks, dimension*n-sum(ranks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rows", type=Path)
    parser.add_argument("--max-specializations", type=int, default=16)
    parser.add_argument("--kernel-degree", type=int, default=1)
    parser.add_argument("--test-small-roots", action="store_true")
    parser.add_argument("--orders", type=int, nargs="+")
    options = parser.parse_args()
    rows = normalized_rows(options.rows, Qp(5, prec=30), 1)
    assert all(entry.precision_absolute() >= 1 for row in rows.values() for entry in row)
    if options.test_small_roots or options.orders:
        orders = options.orders or (1, 2, 4)
        field = Qp(5, prec=30)
        for order in orders:
            target = multiplication_by_root_of_unity(order, field)
            pivots, corank = certified_corank(rows, target)
            print(json.dumps({
                "order": order,
                "local_degree": target.nrows(),
                "pivots": pivots,
                "corank_upper": corank//target.nrows(),
            }, default=int), flush=True)
        return
    ranks, stripped, scale, constant, linear = residue_pencil(rows)
    print(json.dumps({"constant_ranks": ranks, "remaining_dimension": constant.nrows(),
                      "linear_rank": linear.rank(), "constant_rank": constant.rank()}, default=int), flush=True)
    determinant_valuation, lift = approximate_gauss_polynomial(rows, scale)
    residue_ring = PolynomialRing(GF(5), "T")
    approximate = residue_ring([int(c) % 5 for c in lift.list()]).monic()
    entry_precision = int(min(a.precision_absolute() for row in rows.values() for a in row))
    excess = determinant_valuation-stripped
    assert excess >= 0
    print(json.dumps({
        "stripped_valuation": stripped,
        "approximate_determinant_valuation": determinant_valuation,
        "residual_kernel_needed": excess,
    }, default=int), flush=True)
    polynomial = approximate if excess == 0 else None
    digits = entry_precision if excess == 0 else 0
    if excess and all(entry.precision_absolute() >= 2 for row in rows.values() for entry in row):
        for degree in range(options.kernel_degree+1):
            lower_bound = polynomial_kernel_lower_bound(constant, linear, degree)
            assert lower_bound <= excess
            print(json.dumps({"polynomial_kernel_degree": degree, "rank_lower_bound": lower_bound}, default=int), flush=True)
            if lower_bound == excess:
                polynomial = approximate
                digits = entry_precision-1
                break
        if polynomial is None:
            bound, row_constant, row_linear = row_scaled_pencil(rows, determinant_valuation, scale)
            assert bound >= 0
            for degree in range(options.kernel_degree+1):
                lower_bound = polynomial_kernel_lower_bound(row_constant, row_linear, degree)
                assert lower_bound <= bound
                print(json.dumps({"row_scaled_kernel_needed": bound, "degree": degree, "rank_lower_bound": lower_bound}, default=int), flush=True)
                if lower_bound == bound:
                    polynomial = approximate
                    digits = entry_precision-1
                    break
    if polynomial is None and options.max_specializations:
        polynomial = linear_pencil_polynomial(constant, linear, options.max_specializations)
        digits = 1
    if polynomial:
        possible = cyclotomic_candidates(polynomial)
        survivors = higher_precision_candidates(lift, digits, possible) if digits > 1 else possible
        unit_polynomial = polynomial // polynomial.parent().gen()**polynomial.valuation()
        print(json.dumps({
            "normalized_gauss_valuation": determinant_valuation - scale*len(rows),
            "residual_zero_multiplicity": int(polynomial.valuation()),
            "residual_unit_polynomial": [[int(i), int(c)] for i, c in sorted(unit_polynomial.dict().items())],
            "certified_digits": digits,
            "cyclotomic_orders_mod_5": possible,
            "cyclotomic_orders": survivors,
        }))
    else:
        print("The residual pencil has no certificate at the available precision.")


if __name__ == "__main__":
    main()
