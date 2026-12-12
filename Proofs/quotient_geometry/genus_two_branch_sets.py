"""Small-degree certificates for the H_{-1} component in characteristic three.

For a squarefree quintic or sextic f over a finite field, bridge_degree(f)
returns a proved common degree for y^2=f and H_{-1}, or None outside the
13-class component. The degree is not necessarily minimal.
"""

from itertools import combinations, permutations

from sage.all import GF, PolynomialRing, matrix


def ratio(t, a, b):
    """A projective coordinate with zero a and pole b, evaluated off both."""
    if a is None:
        return 1 / (t - b)
    if b is None:
        return t - a
    if t is None:
        return a.parent().one()
    return (t - a) / (t - b)


def canon(pts, i=0, j=1, k=2):
    """Send the indicated triple to 0, infinity, 1 and retain the other points."""
    a, b, c = (pts[t] for t in (i, j, k))
    n = ratio(c, a, b)
    return frozenset(
        ratio(t, a, b) / n for r, t in enumerate(pts) if r not in [i, j, k]
    )


def reps(pts):
    return frozenset(
        canon(pts, i, j, k) for i, j, k in permutations(range(len(pts)), 3)
    )


def from5(S):
    for i, j in combinations(range(5), 2):
        pts = []
        for r, t in enumerate(S):
            if r in [i, j]:
                continue
            u = ratio(t, S[i], S[j]).sqrt()
            pts.extend([u, -u])
        yield (i, j), tuple(pts)


def target_models():
    """Branch sets over a splitting field, with degree certificates."""
    k = GF(3**12)
    x = PolynomialRing(k, "x").gen()
    i = k(-1).sqrt()
    for f, d in [
        ((x**2 + 1) * (x**4 + 1), 1),
        (x**6 + x**4 + 1, 2),
        ((x**2 - 1) * (x**4 - i), 2),
    ]:
        yield tuple(f.roots(multiplicities=False)), d
    S = [k(0), None] + (x**3 + x**2 + x - 1).roots(multiplicities=False)
    for indices, P in from5(S):
        # A change of distinguished pair costs a double for each replaced entry.
        yield P, 3 * 2 ** len(set(indices) - {0, 1})


def genus_two_key(f):
    """Geometric isomorphism key in the input field, with 3-rank first."""
    k = f.base_ring()
    if not (
        k.is_field()
        and k.is_finite()
        and k.characteristic() == 3
        and f.degree() in (5, 6)
        and f.is_squarefree()
    ):
        raise ValueError(
            "use a squarefree quintic or sextic over a finite field of characteristic three"
        )
    x = f.parent().gen()
    m = f[2] * f[4] - f[1] * f[5]
    if m:
        D = f.derivative().monic()
        H = ((f[2] + f[5] * x**3) ** 3) % D
        g = (m * (f % D) * H.inverse_mod(D)) % D
        rows = []
        for _ in range(D.degree()):
            rows.append(g.padded_list(D.degree()))
            g = (x * g) % D
        P = matrix(k, rows).charpoly("t")
        if not f[5]:
            P *= P.parent().gen() - m * f[6] / f[4] ** 3
        assert P[3] == -1
        return 2, P[2], P[1], P[0]

    def cube_root(t):
        return t ** (3 ** (k.degree() - 1))

    # Move the critical point of multiplicity at least three to infinity.
    if f[4] or f[5]:
        p = cube_root(-f[2] / f[5] if f[5] else -f[1] / f[4])
        f = f(x + p).reverse(degree=6)
    assert not (f[4] or f[5])
    if f[2]:
        f = f(x + f[1] / f[2])
        return 1, f[6] * f[0] ** 2 / f[2] ** 3, f[3] ** 2 * f[0] / f[2] ** 3
    d = f[0] - f[3] ** 2 / f[6] + f[1] * cube_root(f[3] / f[6])
    return 0, f[6] * d**5 / f[1] ** 6


def bridge_degree(f):
    """Recognize the full primary and cubic component in the coefficient field."""
    rank, *values = genus_two_key(f)
    if rank == 1 and tuple(values) == (1, 0):
        return 2
    if rank != 2:
        return None
    u, v, w = values
    if not u and v == -1 and w == 1:
        return 1
    if u == -1 and v == -1 and w == 1:
        return 2
    if not u and v == 1 and w == -1:
        return 3
    if u**3 + u**2 + u == 1 and v == 1 - u and w == -(u**2):
        return 6
    if u**3 - u == -1:
        if v == u - u**2 and w == -1 - u:
            return 6
        if v == u**2 and w == -1 - u**2:
            return 12
    return None


if __name__ == "__main__":
    for marks, degree in target_models():
        K = GF(3**12)
        x = PolynomialRing(K, "x").gen()
        f = x.parent().one()
        for a in marks:
            if a is not None:
                f *= x - a
        assert bridge_degree(f) == degree
    # Independent finite sanity check of the geometric orbit sizes.
    from collections import Counter

    R = PolynomialRing(GF(3), "x")
    counts = Counter(
        genus_two_key(f)
        for d in (5, 6)
        for f in R.polynomials(of_degree=d)
        if f.is_monic() and f.is_squarefree()
    )
    assert Counter(row[0] for row in counts) == {0: 3, 1: 6, 2: 18}
    assert set(counts.values()) == {24}
    print("verified the thirteen target models and all 648 monic models over F3")
