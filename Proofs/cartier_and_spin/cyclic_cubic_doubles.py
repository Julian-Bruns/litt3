"""Tango pairs exchanged by the last double over a cyclic cubic in characteristic 3.

Input: a genus-two geometric key from genus_two_branch_sets.genus_two_key.
Output: the largest certified number in sixths from these towers, with the
type of one certificate. Includes a cyclic cubic attaining the maximum itself.
"""

from functools import lru_cache
from math import lcm

from hyperelliptic_zero_test import small_square
from sage.all import GF, PolynomialRing


@lru_cache(None)
def ring(n):
    return PolynomialRing(GF(3 ** int(n)), "z")


def conic(B, E, q):
    """The r=s=t=0 test, q=A^2. The two polynomials use X=x^3."""
    C = B - E
    if not B:
        return 4 if not q + C * C else 0
    U = B * B * (1 + B)
    gamma = B / (1 + B)
    a = q - U
    if not q + C * C - U:
        if not a:
            return 4
        branch = (gamma + C) * a * a - q * C * a - gamma * q * C * C
        return 4 if branch else 2
    # The binary quadratics H and J are proportional.
    if gamma * (C * C - U) + a * (gamma + C) or (q and gamma * C != a):
        return 0
    return 4


def two_planes(B, E, q):
    """The s=t=0 and r^2=B test, q=A^2."""
    if not B or B == 1 or (q and 1 - B + B * E):
        return 0
    return 4 if not q + B * (1 - B) ** 2 - B * B * (1 - B) * E + E * E else 0


def res32(a, b, c, d, e, f, g):
    """Binary resultant for a cubic and a quadratic, coefficients descending."""
    return (
        g * (a * g - c * e) ** 2
        + e * (b * g - d * e) ** 2
        + f
        * (
            (a * c * g + b * d * e) * f
            - a * d * f * f
            - (a * b * g * g + b * c * e * g + c * d * e * e)
        )
    )


def ruling(A, B, E, r, s, t):
    """Coefficients of a quartic on the z-line, each cubed."""
    R = ring(B.parent().degree())
    z = R.gen()
    j = r + (1 - B) * t
    p = res32(
        z**3 - z - A,
        1 - B,
        -(z**3) - (B + 1) * z,
        A * z**3 + (1 - B) * z**2 - E,
        -(t * t + 1) * z**2 + s * (t + 1) * z + 1 + B - s * s - j,
        s * (1 - t) * z**2 - (1 - B + s * s - r * t) * z + s * (r - 1),
        (1 + B - s * s + j) * z**2 - s * (r + 1) * z + B - r * r,
    )
    assert p and p.degree() <= 12 and not p.derivative()
    return R(p.list()[::3])


def x_push(A, B, E, r, s, t):
    R = ring(B.parent().degree())
    x = R.gen()
    P = PolynomialRing(R, "u")
    u = P.gen()
    F = u**3 + u**2 - u * x**2 + u - A * x**3 - (B - 1) * x**2 - E
    Q0 = B + (1 + B) * x**2 + u - u**2 - (r + s * x + t * u) ** 2
    Q1 = s + (r + (1 - B) * t) * x - s * u
    Q = (Q0**2 - (x**2 + u) * Q1**2) % F
    p = res32(F[3], F[2], F[1], F[0], Q[2], Q[1], Q[0])
    assert p and p.degree() <= 12 and not p.derivative()
    return R(p.list()[::3])


def via_projections(A, B, E, r, s, t):
    Z = ruling(A, B, E, r, s, t)
    if not small_square(Z):
        return 0
    V = ruling(-A, B, E, -r, s, -t)
    if not small_square(V) or not small_square(x_push(A, B, E, r, s, t)):
        return 0
    return 4 if Z[2] or V[2] else 2


def x_square(B, E, ell, r, s):
    """Fast necessary condition over the critical-value field with just cubic roots.

    Here r denotes r/t, ell=A/t. At x=t*X write the norm to X of
    Phi/omega^2 as H(X)+y*G(X) up to scalar. Its logarithmic derivative
    is B*dX/y, so H is determined by the three coefficients of G.
    """
    D = 1 + B
    BB = B * B
    z = r + 1 - B
    u = s * s
    a = s * r * (r - 1) * ((r + 1) * (u - 1) - r * B + BB)
    b = B * D * (r - 1) * (z * z - u)
    c = u**3 + (1 - B) * u * (u + D * D) + BB * D * z**3
    # (B*H)^2-B^2*f*G^2 in ascending powers of X^3.
    ab, ac, bc = a * b, a * c, b * c
    aa, bb, cc = a * a, b * b, c * c
    p = E * (bb * E - aa * BB)
    q = BB * ((ab + ac) * E - BB * (aa * ell + ab) - bb * E * ell)
    m = BB * (
        BB * (bb * (ell * ell - 1) + (ab + ac) * ell + (1 - B) * aa - bc)
        + E * (bc - cc - bb * B)
    )
    v = BB**2 * (B * (ab + ac - bb * ell) + (bc - cc) * ell - ac)
    w = BB**2 * (bb * BB + (bc - cc) * B + cc)
    if p:
        d = q * q - p * m
        return p * p * v == q * d and p**3 * w == d * d
    return not q and v * v == m * w


def as_pairs(B, E, ell, all_roots=False):
    """Solve simultaneously for r/t and s. Quotient by field Frobenius."""
    k = B.parent()
    n = int(k.degree())
    a = -(1 + B) * E / B
    b = -B * (1 + B) * ell
    h, l = map(int, (a.trace(), b.trace()))
    # Both cubics split in the same cubic extension, if needed.
    R = ring(n * (3 if h or l else 1))
    K = R.base_ring()
    z = R.gen()
    u = (z**3 - z - K(a)).any_root()
    w = (z**3 - z - K(b)).any_root()
    for i in range(1 if h and not all_roots else 3):
        for j in range(1 if l and not h and not all_roots else 3):
            yield K(B), K(E), K(ell), u + i, w + j


def lift(B, E, ell, r, s):
    n = int(B.parent().degree())
    K = ring(n * (1 if B.is_square() else 2)).base_ring()
    t = K(B).sqrt()
    return K(ell) * t, K(B), K(E), t * K(r), K(s), t


def triples(key):
    """Each marking B and origin c up to Frobenius and value permutations."""
    _, u, v, w = key
    k = w.parent()
    q = int(k.order())
    n = int(k.degree())
    z = ring(n).gen()
    f = z**4 - z**3 + u * z**2 + v * z + w
    d = lcm(*(int(p.degree()) for p, m in f.factor()))
    roots = [a for a, m in ring(n * d)(f).roots() for _ in range(m)]
    seen = set()
    for i, B in enumerate(roots):
        for j, c in enumerate(roots):
            if i == j or (B, c) in seen:
                continue
            seen.update((B ** (q**h), c ** (q**h)) for h in range(d))
            ell = next(a for h, a in enumerate(roots) if h not in (i, j)) - B + 1 - c
            yield B, c * B**2, ell


def cyclic_doubles(key, check=False):
    """Best certificate on a cyclic cubic or its connected doubles."""
    if not key[0]:
        return 0, None
    if key[0] == 1:
        return (4, "conic") if key[1] ** 2 + key[2] == 0 else (0, None)
    if key[1] - key[2] + key[3] == 1:
        return 4, "cyclic"
    best = (0, None)
    marked = {}
    for B, E, ell in triples(key):
        q = B * ell * ell
        a = conic(B, E, q)
        if a == 4:
            return 4, "conic"
        if a:
            best = (2, "conic")
        if two_planes(B, E, q):
            return 4, "planes"
        marked.setdefault(B, (E, ell))
    for B, (E, ell) in marked.items():
        for vals in as_pairs(B, E, ell, check):
            passed = x_square(*vals)
            if not (passed or check):
                continue
            data = lift(*vals)
            if check:
                audit(*data)
            a = via_projections(*data)
            if a == 4:
                return 4, "quartics"
            if a:
                best = (2, "quartics")
    return best


def shifted_pair_count(A, B, E, r, s, t):
    """Count zeros for the four cross differences with the deck translate.

    The return value divided by twelve is a lower bound for tau. All four
    attain the maximum iff it is eight. Count the roots of a quartic on
    the canonical genus-four curve, with the three collision corrections.
    """
    K = A.parent()
    R = ring(K.degree())
    x = R.gen()
    V = PolynomialRing(R, "T")
    T = V.gen()
    F = (T**3 - T) ** 2 - (x**6 + x**4 + A * x**3 + B * x**2 + E)

    def products(x, w, S, u, params):
        B, r, s, t = params

        def Q(S, u):
            return (
                B * w * w
                + (1 + B) * x * x
                + u * w
                - u * u
                - (r * w + s * x + t * u) ** 2
                + S * (s * w + (r + (1 - B) * t) * x - s * u)
            )

        q = Q(S, u)
        q1 = Q(S + w, u - S + w)
        delta = x + t * (w - S)
        return (delta * delta - q - q1) ** 2 - q * q1, q, q1, delta

    def fiber(F, W, q, q1, delta):
        def support(f):
            return sum(int(p.degree()) for p, _ in f.factor())

        D = F.gcd(W)
        return (
            support(D)
            + support(D.gcd(q * q1 * delta))
            + 2 * support(D.gcd(q).gcd(q1).gcd(delta))
        )

    W, *_ = products(V(x), V.one(), T, T * T - x * x, (B, r, s, t))
    p = F.resultant(W)
    assert p and p.degree() <= 24 and not p.derivative()
    total = 0
    for H, _ in p.factor():
        d = int(H.degree())
        D = ring(int(K.degree()) * d)
        L = D.base_ring()
        z = D(H).any_root()
        LS = PolynomialRing(L, "S")
        S = LS.gen()
        coeffs = products(
            LS(z), LS.one(), S, S * S - z * z, tuple(L(a) for a in (B, r, s, t))
        )
        f = (S**3 - S) ** 2 - (z**6 + z**4 + L(A) * z**3 + L(B) * z**2 + L(E))
        total += d * fiber(f, *coeffs)
    # Canonical coordinates [w:x:S:u] with w=0 and x=1.
    for sign in (-1, 1):
        total += fiber(
            x**3 - x - A, *products(R.one(), R.zero(), R(sign), x, (B, r, s, t))
        )
    assert 1 <= total <= 8
    return total


def shifted_pairs(key):
    """Second pass for an ordinary base where the first certificate was 2/6."""
    marked = set()
    best = 0
    for B, E, ell in triples(key):
        if conic(B, E, B * ell * ell) == 2:
            A, b, e, _, _, _ = lift(B, E, ell, 0, 0)
            z = A.parent().zero()
            best = max(best, shifted_pair_count(A, b, e, z, z, z))
        if B not in marked:
            marked.add(B)
            for args in as_pairs(B, E, ell):
                data = lift(*args)
                if via_projections(*data) == 2:
                    best = max(best, shifted_pair_count(*data))
        if best == 8:
            break
    assert best
    return best


def direct_projection(A, B, E, r, s, t, projection):
    """Independent check using the canonical equations in affine coordinates."""
    R = ring(B.parent().degree())
    T = R.gen()
    V = PolynomialRing(R, "w")
    W = V.gen()
    z, v = [(V(T), W), (W, V(T)), (W, W + T)][projection]
    S, x, u = -z - v, v - z, z * v
    F = u**3 + u**2 - u * x**2 + u - A * x**3 - (B - 1) * x**2 - E
    Q = (
        B
        + (1 + B) * x**2
        + u
        - u**2
        - (r + s * x + t * u) ** 2
        + S * (s + (r + (1 - B) * t) * x - s * u)
    )
    m, n = (3, 2) if projection != 2 else (6, 4)
    assert F.degree() <= m and Q.degree() <= n
    from sage.all import matrix

    M = matrix(
        R,
        [(W**i * F).padded_list(m + n) for i in range(n)]
        + [(W**i * Q).padded_list(m + n) for i in range(m)],
    )
    p = M.det()
    assert p and p.degree() <= 12 and not p.derivative()
    return R(p.list()[::3])


def check_projections(n=2):
    """Check all direct tests over F_(3^n), with known marked critical point."""
    from itertools import product

    k = GF(3 ** int(n))
    K = GF(3 ** int(2 * n))
    count = 0
    for B0, A0, E0 in product(k, repeat=3):
        if B0 == -1 or not E0:
            continue
        A, B, E = map(K, (A0, B0, E0))
        if (E + B * B * (B - 1)) ** 2 == B**3 * A**2:
            continue
        for r in [B.sqrt(), B * 0] if B else [B]:
            data = A, B, E, r, B * 0, B * 0
            quick = (two_planes if r else conic)(B, E, A * A)
            assert via_projections(*data) == quick
            if quick:
                audit(*data)
            count += 1
    return count


def audit(A, B, E, r, s, t):
    """Check all resultant shortcuts against three Sylvester determinants."""
    data = A, B, E, r, s, t
    polys = (ruling(*data), ruling(-A, B, E, -r, s, -t), x_push(*data))
    for j, P in enumerate(polys):
        assert direct_projection(*data, j).monic() == P.monic()
    if t:
        assert x_square(B, E, A / t, r / t, s) == small_square(polys[2])
