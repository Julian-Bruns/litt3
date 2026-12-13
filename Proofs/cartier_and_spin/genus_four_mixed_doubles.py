"""Étale doubles of hyperelliptic genus four in characteristic three.

mixed_doubles(f) returns the number of mixed (4,6) partitions and the number
where an anti-invariant fixed form has all zeros triple. One projective
fixed line on the base counts a pair of conjugate anti-invariant lines on
the double. See the accompanying quadratic test for the proof.
"""

from cartier_line_algebra import line_algebra
from hyperelliptic_branch_test import cartier_matrix, standard_model


def square_locus(modulus, coefficients):
    """Filter geometric points where a nonzero binary quartic is a square."""
    a, b, c, d, e = coefficients
    special = modulus.gcd(a)
    rest = modulus // special
    if special.degree():
        special = special.gcd(b).gcd(d * d - c * e)
    delta = b * b - a * c
    rest = rest.gcd(a * a * d - b * delta)
    if rest.degree():
        rest = rest.gcd(a**3 * e - delta * delta)
    return special * rest


def norm_quartic(f, matrix, A):
    # All products have t^2 = T, and cubing a fixed column equals matrix
    # times that column. The five entries are coefficients of x^(3i).
    T = A[0].parent().gen()
    zero = T.parent().zero()
    a, b, c, d = A
    fixed = [sum(row[j] * A[j] for j in range(4)) for row in matrix.rows()]
    extracted = [f[2], f[5], f[8]]
    square = [a * a, -a * d - b * c, d * d]
    theta = [b * b, b * c, c * c]
    out = []
    for i in range(5):
        varying = zero
        if i < 4:
            varying += a * fixed[i]
        if i:
            varying += d * fixed[i - 1]
        constant = extracted[0].parent().zero()
        for j in range(3):
            if 0 <= i - j < 3:
                varying += extracted[j] * square[i - j]
                constant += extracted[j] * extracted[i - j]
            if 3 * i >= j:
                varying -= f[3 * i - j] * theta[j]
        out.append(T * varying + constant)
    return out


def mixed_doubles(f):
    f = standard_model(f)
    if f.degree() not in (9, 10):
        raise ValueError("use a genus-four branch polynomial")
    m = cartier_matrix(f)
    algebra = line_algebra(m)
    if algebra is None:
        return 0, 0
    modulus, A = algebra
    modulus = modulus // modulus.gcd(A[1]).gcd(A[2])
    if not modulus.degree():
        return 0, 0
    coeffs = norm_quartic(f, m, A)
    hits = square_locus(modulus, coeffs)
    n = int(hits.degree())
    return n, n - int(hits.gcd(coeffs[2]).degree())
