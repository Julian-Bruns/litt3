"""Arithmetic of the geometric prime-field lines in a Cartier-fixed space.

For columns p with p^(3) = M p, parametrize the nonzero solutions modulo
sign by one squarefree polynomial with no extension to a splitting field.
The vectors t*A_i(t^2) recover both signs at each root t^2 of the polynomial.
"""

from hyperelliptic_branch_test import frobenius, stable_subspace
from sage.all import GF, PolynomialRing, matrix, vector


def cyclic_row(c, row):
    field = c.base_ring()
    rows = []
    for _ in range(c.nrows()):
        rows.append(row)
        row = vector(field, [a**3 for a in row]) * c
    system = matrix(field, rows)
    if not system.is_invertible():
        return None
    inverse = system.inverse()
    return inverse, row * inverse


def separating_row(c):
    k = c.base_ring()
    d = c.nrows()
    for i in range(d):
        parts = cyclic_row(c, vector(k, [int(i == j) for j in range(d)]))
        if parts is not None:
            return parts
    # Each projective fixed line excludes at most d-1 parameter values.
    bound = (d - 1) * (3**d - 1) // 2
    if k.cardinality() <= bound:
        n = int(k.degree())
        e = 2
        while 3 ** (n * e) <= bound:
            e += 1
        k = GF(3 ** (n * e))
        c = c.change_ring(k)
    for i in range(1, bound + 1):
        a = k.from_integer(i)
        parts = cyclic_row(c, vector(k, [a**j for j in range(d)]))
        if parts is not None:
            return parts
    raise AssertionError("exhausted all separating rows")


def line_algebra(m):
    """Return (modulus, entries of A) or None for the empty projective space.

    Use compatible finite fields in characteristic three, as in standard_model.
    """
    if m.is_invertible():
        change = None
        c = m
    else:
        change = stable_subspace(m).transpose()
        if change.ncols() == 0:
            return None
        c = frobenius(change).solve_right(m * change)
    inverse, relation = separating_row(c)
    k = inverse.base_ring()
    if change is not None:
        inverse = change.change_ring(k) * inverse
    ring = PolynomialRing(k, "T")
    d = c.nrows()
    indices = [(3**i - 1) // 2 for i in range(d)]

    def encode(row):
        return ring(dict(zip(indices, row)))

    modulus = ring.gen() ** ((3**d - 1) // 2) - encode(relation)
    return modulus, [encode(row) for row in inverse.rows()]
