"""Exclude two residual triples on an étale Tango sextic of three-rank-zero genus two.

Run once from the repository root with
    sage -python Proofs/cartier_and_spin/tango_sextic_collisions.py
The two charts are independent. See the accompanying proof for the local
equations and the coefficients of the binary octic used for the square test.
"""

from sage.all import GF, LaurentSeriesRing, PolynomialRing


def square_relations(octic):
    """If M=f^2 with deg f <= 4, then C*M^(3) is a polynomial in x^3."""
    assert octic.degree() <= 8
    x = octic.parent().gen()
    p, q, r = [sum(octic[3 * j + i] * x**j for j in range(3)) for i in range(3)]
    c = q**2 - p * r
    product = c * sum(octic[j] ** 3 * x**j for j in range(9))
    return [product[j] for i in (1, 2) for j in range(i, 12, 3)]


def exclude(equations, nonzero, steps):
    """Prove that a power of nonzero lies in the ideal, over the prime field."""
    ring = nonzero.parent()
    basis = ring.ideal(equations).groebner_basis()
    for _ in range(steps):
        if basis == [1]:
            break
        ideal = ring.ideal(list(basis)).quotient(ring.ideal(nonzero))
        basis = ideal.groebner_basis()
    assert basis == [1]


def at_infinity():
    ring = PolynomialRing(GF(3), names=("m", "D"), order="degrevlex")
    m, d = ring.gens()
    h = m**2 - d
    delta = m + m**9 * d
    k = delta**3
    b = m**3
    e = h**3 + m**6 - delta
    l2, l1 = d**3, m**3 * h**3
    l0 = h**3 * (m**6 - h**3) + h + m**10 * h - delta**2
    assert l2 - delta - e == h**3 and delta - m == m**9 * d

    # Recompute the local jets in z=1/x, choosing y/x^3 -> 1.
    z = LaurentSeriesRing(ring, "z", default_prec=28).gen()
    x = z**-1
    y = x**3 * (1 + z**5 + k * z**6).add_bigoh(28).sqrt()
    if y[-3] != 1:
        y = -y
    beta = 1 / y - y / x
    dy = x**2 / y
    q = x**3 - y
    p = -y * x**3 + b**3 * x**3 - x + e**3
    H = x**4 + b * y + l2 * x**2 + l1 * x + l0
    qz = q * dy**4
    rz = (-1 - q * beta) * dy**5
    pz = (p - beta**3) * dy**3
    hz = (H**3 + beta**6 + p * beta**3 + q * beta**2 - beta) * dy**6
    assert (qz - z**6 - k * z**7).valuation() >= 8
    assert (rz - k * z**6).valuation() >= 7
    assert (pz + qz * z + rz * z**2 - b**3 - (h**3 + m**6) ** 3 * z**3).valuation() >= 7
    assert (hz - (h**3 + l1 * z + (l0 + delta**2) * z**2) ** 3).valuation() >= 7

    line = PolynomialRing(ring, "x")
    x = line.gen()
    y = PolynomialRing(line, "y").gen()
    f = x**6 + x + k
    q = x**3 - y
    H = x**4 + b * y + l2 * x**2 + l1 * x + l0
    rho, lam, mu = -1, -x, b * x + e + x**2 + delta
    n = (rho**6 + q * rho**2 * (mu * rho - lam**2) + q**2 * H) % (y**2 - f)
    equations = square_relations(n[0] ** 2 - f * n[1] ** 2)

    # Replace m^3 by a free parameter. Cubing is bijective on the field.
    assert all(i % 3 == 0 for g in equations for i, j in g.dict())
    compressed = [
        ring({(i // 3, j): v for (i, j), v in g.dict().items()}) for g in equations
    ]
    exclude(compressed, d, 4)
    print("Infinity excluded", flush=True)


def finite_point():
    ring = PolynomialRing(GF(3), names=("R", "S", "a", "K"), order="degrevlex")
    r, s, a, k = ring.gens()
    b = -s - r**2
    j = r**9 - b**3 + a + a**2
    first = j * (r**2 - s) - a * ((a - 1) * r - a)
    second = k**3 - s**3 * (r**2 - s) ** 3 + a * (a - 1) * s - j * r * s
    t = b - r * s
    # Check the two cubed equations directly against the local expansion (1).
    aux = PolynomialRing(GF(3), names=("m", "h", "p"))
    m, h, p = aux.gens()
    z = PolynomialRing(aux, "z").gen()
    x, y = z**2 - z, 1 + z
    rho, lam = -(p**2) * x**2, p * (1 - x - y)
    b0 = -(h**3) - m**6
    mu = m**3 + b0 * x - p**3 * x**4
    rho2, lam2 = -(p**2), p**2 - p
    mu2 = b0 - p - p**2
    assert rho % z**3 == rho2 * z**2
    assert (lam - rho) % z**3 == lam2 * z**2
    assert (mu + lam + rho) % z**3 == m**3 - b0 * z + mu2 * z**2
    k0 = h**3 * (m**6 - h**3) - lam2 * h + (m**9 - mu2) * m * h
    local = (m**3, h**3, p**3, k0)
    assert first(*local) == ((m**9 - mu2) * (m**2 - h) - rho2 - lam2 * m) ** 3
    assert second(*local) == 0
    t0 = b0 - m**3 * h**3
    H = p**3 * (x**4 + x**3) + b0 * y + (k0 - t0) * x**2 + t0 * x + h**3 - b0
    assert H % z**3 == h**3 + m**3 * h**3 * z + k0 * z**2

    line = PolynomialRing(ring, "x")
    x = line.gen()
    y = PolynomialRing(line, "y").gen()
    f = 1 + x + a * x**6
    H = a * (x**4 + x**3) + b * y + (k - t) * x**2 + t * x + s - b
    q = x**3 - 1 + (1 + x) * y
    # n/a, then its norm with the known x^12 factor removed.
    n = (
        a**2 * x**12
        - a * q * x**4 * (x**2 * (r + b * x - a * x**4) + (1 - x - y) ** 2)
        + q**2 * H
    ) % (y**2 - f)
    octic, remainder = (n[0] ** 2 - f * n[1] ** 2).quo_rem(x**12)
    assert not remainder
    v = -s * (a - 1) ** 2 - r * a * (a - 1) - a**2
    assert octic[0] == r**2 * v
    assert octic[1] == (r**2 + (1 - r) * (r**2 - s)) * v

    equations = square_relations(octic)
    known = a * (r**2 - s)
    basis = ring.ideal(first, second, v).groebner_basis()
    reduced = [g.reduce(list(basis)) for g in equations]
    exclude(reduced + [first, second, v], known, 3)
    print("Finite point with V=0 excluded", flush=True)

    # V nonzero implies R nonzero. The first and last coefficients
    # in each residue class already suffice here.
    def cancel(g):
        for factor in (v, r, a, r**2 - s):
            while g and g % factor == 0:
                g = g // factor
        return g

    needed = [cancel(equations[i]) for i in (0, 4, 7, 3)]
    exclude(needed + [first, second], known * r * v, 2)
    print("Finite point with V nonzero excluded", flush=True)


if __name__ == "__main__":
    at_infinity()
    finite_point()
