"""Check all etale doubles of the sextics in the three exceptional orbits.

Run with sage -python Proofs/cartier_and_spin/tetrahedral_doubles.py.
All fields contain a full basis fixed by Cartier, verified below.
"""

from itertools import product

from cyclic_cubic_doubles import via_projections
from sage.all import GF, PolynomialRing, matrix, vector

# Coefficients in ascending order and degree of a sufficient field.
CASES = (
    ([-1, -1, 0, -1, 1, -1, 1], 36),
    ([-1, -1, 1, 1, -1, 1, 1], 72),
    ([-1, 0, -1, -1, 0, 1, -1, 0, 1], 48),
)


def fibres(L, x0, A, B, E):
    """Ten complete affine fibres on C, away from branch and contact."""
    t = PolynomialRing(L, "S").gen()
    points = []
    for i in range(1, 1000):
        x = L.gen() ** i
        f = x**6 + x**4 + A * x**3 + B * x**2 + E
        if not f or x == x0 or not f.is_square():
            continue
        y = f.sqrt()
        if y.trace():
            continue
        S = (t**3 - t - y).any_root()
        points.append((x, [eps * (S + j) for eps in (1, -1) for j in (0, 1, -1)]))
        if len(points) == 10:
            return points
    raise AssertionError("too few split fibres")


def jets(x0, B, x, S):
    """Values of the three numerators, first derivatives and Cartier test."""
    m = (1 + B) / (1 - x0**2)
    y = S**3 - S
    T = 1 + S * S - x * x
    T1 = x * (T + 1 + B) / (T + 1 + x * x)
    T2 = (T + 1 + B - x * T1 - T1**2) / (T + 1 + x * x)
    Q = (1 + B) * (1 + x * x) - T * T
    Q1 = T * T1 - (1 + B) * x
    Q2 = T * T2 + T1 * T1 - 1 - B
    assert Q and y * Q1 == -x * S * Q
    X = x - x0
    H = T - m * (1 + x0 * x)
    H1 = T1 - m * x0
    f = y * y
    f1 = x**3 - B * x
    v = vector([Q, X * H, H**2])
    v1 = vector([Q1, X * H1 + H, -H * H1])
    v2 = vector([Q2, X * T2 - H1, -H * T2 - H1**2])
    cart = (B * Q - f * Q2 + f1 * Q1) * v + (f1 * Q + f * Q1) * v1 - f * Q * v2
    assert cart[0] == Q**3
    return v, v1, cart


def anti_lines(L, rows):
    """Solve v^3=Mv on three coefficients and check geometric completeness."""
    M = (
        matrix([v for v, _, _ in rows])
        .apply_map(lambda u: u**3)
        .solve_right(matrix([c for _, _, c in rows]))
    )
    n = int(L.degree())
    A = matrix(
        GF(3),
        [
            [
                t
                for i in range(3)
                for t in (L(int(i == j)) * a**3 - M[i, j] * a)._vector_()
            ]
            for j in range(3)
            for a in (L.gen() ** k for k in range(n))
        ],
    )
    V = [
        vector(L, [L(list(w[i * n : (i + 1) * n])) for i in range(3)])
        for w in A.left_kernel().basis()
    ]
    assert len(V) == 3 and matrix(V).rank() == 3
    assert all(M * v == vector([u**3 for u in v]) for v in V)
    return [
        a * V[0] + b * V[1] + c * V[2]
        for a, b, c in product((0, -1, 1), repeat=3)
        if (a, b, c) > (0, 0, 0)
    ]


def midpoints(L, A, B, E):
    """All 81 choices on C. Test the invariant part up to symmetry."""
    e = B.sqrt()
    H = PolynomialRing(L, "h").gen()
    s0 = (H**3 - H + (B + 1) * A * e).any_root()
    r0 = (H**3 - B * H + (B + 1) * E * e).any_root()
    choices = [
        (e * g, e * r + r0 * t, L(s) + s0 * t, e * t)
        for g, r, s, t in product((0, -1, 1), repeat=4)
    ]
    for g, r, s, t in choices:
        if t == e and not g:
            assert not via_projections(A, B, E, r, s, t)
        if not s and not t and r in (0, e):
            A1 = A + g**3 - g
            E1 = E + g**6 + g**4 + B * g**2 - A * g**3
            assert via_projections(A1, B, E1, r, s, t) == (2 if not g and not r else 0)
    return choices


def basis(x, S):
    """Sections of 4K_C relative to omega^4."""
    u = S * S - x * x
    return [
        x**i * S**j * u**k for j in range(2) for k in range(3) for i in range(5 - j - k)
    ]


def second_projection(xs, A, B, E, U, inv):
    """Interpolate on C, then take the norm to x+aS at nine arguments."""
    L = U.base_ring()
    mat = matrix(L, [basis(x, S) for x, Ss in xs for S in Ss])
    rows = mat.pivot_rows()
    invert = mat.matrix_from_rows(rows).inverse()
    a = L.gen()
    pred = []
    z = U.gen()
    for r, _ in xs[:9]:
        X = r - a * z
        ell = ((z**3 - z) ** 2 - (X**6 + X**4 + A * X**3 + B * X**2 + E)).monic()
        M = matrix(L, [(v % ell).padded_list(6) for v in basis(X, z)]).transpose()
        pred.append((ell, M * invert))

    def norm(vals):
        y = vector(L, [vals[i] for i in rows])
        assert mat * (invert * y) == vector(L, vals)
        ys = vector(L, [ell.resultant(U(list(mm * y))) for ell, mm in pred])
        return U(list(inv * ys))

    return norm


def square(P):
    return not P or P.monic().is_square()


def check(coeffs, degree):
    L = GF(3**degree)
    U = PolynomialRing(L, "z")
    s = U(coeffs).any_root()
    x0 = (s**3).sqrt()
    B = s**6 / (1 + s) ** 3
    c = -(s**2) * (1 - s) / (1 + s) ** 3
    A = -(c**3) * x0**3
    E = B - c**3
    xs = fibres(L, x0, A, B, E)
    lams = midpoints(L, A, B, E)
    rows = [jets(x0, B, x, S) for x, Ss in xs for S in Ss]
    hs = anti_lines(L, rows)
    V = matrix(L, [[(x**3) ** i for i in range(9)] for x, _ in xs])
    inv = V[:9, :].inverse()
    norm = second_projection(xs, A, B, E, U, inv)
    samples = []
    for x, Ss in xs:
        grid = []
        for S in Ss:
            v, v1, _ = rows[len(samples) * 6 + len(grid)]
            y = S**3 - S
            u = S * S - x * x
            iq = v[0] ** -1
            gdata = []
            for h in hs:
                G = h * v
                gdata.append((G * G * iq, G, x * S * G - y * (h * v1)))
            lamdata = []
            for g, r, s, t in lams:
                lam = (x + g) * S + r + s * x + t * u
                D = y * (S + s + t * x) + (x + g - t * S) * (x**3 - B * x)
                lamdata.append((B - lam * lam - D, lam))
            grid.append((iq, lamdata, gdata))
        samples.append(grid)
    hits = 0
    for i, lam in enumerate(lams):
        for j, h in enumerate(hs):
            ys = []
            vals = []
            for grid in samples:
                t = L.one()
                for iq, ld, gd in grid:
                    phi, mu = ld[i]
                    R, G, H = gd[j]
                    vals.append((phi - R) ** 2 - iq * (mu * G + H) ** 2)
                    t *= vals[-1]
                ys.append(t)
            cfs = inv * vector(L, ys[:9])
            assert V[9] * cfs == ys[9]
            if square(U(list(cfs))) and square(norm(vals)):
                assert (
                    not any(lam) and not any(h[1:]) and h[0] ** 2 == 1 and not any(vals)
                )
                hits += 1
    assert hits == 1
    print(coeffs, "only the original pair and its conjugates", flush=True)


if __name__ == "__main__":
    for case in CASES:
        check(*case)
