"""Tango cubics over an étale double of a genus-two curve.

Input to cubic_witnesses is the ordered list of eight branch points of an
even monic octic, arranged in opposite pairs. Each result records the type
of the Cartier-fixed trace, a split, whether the source is hyperelliptic
and three zero counts normalized to 36 times the distinct score.
Only existence and the maximum of these bounds are tracked. Conjugate
solutions are represented once, and the same cubic can occur repeatedly.

See all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md.
"""

from functools import lru_cache
from itertools import combinations

from sage.all import GF, PolynomialRing


@lru_cache(None)
def ring(n):
    return PolynomialRing(GF(3 ** int(n)), "x")


def from_roots(R, points):
    t = R.gen()
    p = R.one()
    for a in points:
        p *= t - a
    return p


def root_orbits(p):
    """One geometric root per orbit over the coefficient field."""
    n = int(p.base_ring().degree())
    for q, _ in p.factor():
        d = int(q.degree())
        if d == 1:
            yield -q[0] / q[1]
        else:
            yield ring(n * d)(q).any_root()


def square_root(a):
    if not a.is_square():
        a = ring(2 * a.parent().degree()).base_ring()(a)
    return a.sqrt()


def trace_lines(F, base=None):
    """Represent P by u*t^2+v*t+w and a scale whose square is a.

    The deck involution exchanges the two possible signs of v in a mixed
    line. We only take one. All eight marks are already rational here.
    """
    K = F.base_ring()
    one, zero = K.one(), K.zero()
    if F[4]:
        yield "elliptic", zero, one, zero, F[4]
    t = F.parent().gen()
    for x in (
        base if base is not None else root_orbits((F[6] + t) * t**3 - F[2] * t - F[0])
    ):
        L = x.parent()
        a = x + L(F[6])
        if not a:
            assert base is None
            continue
        assert a * x**3 == L(F[2]) * x + L(F[0])
        yield "base", L.one(), L.zero(), x, a
        if F[4] and L(F[4]) != a * x:
            z = square_root(L(F[4]) / a)
            M = z.parent()
            yield "mixed", M.one(), z, M(x), M(a)


def normalized(points, u, v, w):
    """Put the zeros of P at zero and infinity, and the trace at t dt/y."""
    if u:
        c = square_root(v * v - u * w)
        K = c.parent()
        r, s = (K(v) + c) / K(u), (K(v) - c) / K(u)
        line = [(K(t) - s) / (r - K(t)) for t in points]
    else:
        K = v.parent()
        line = [K(t) for t in points]
    G = from_roots(ring(K.degree()), line)
    assert G[0] and G[4] and not G[1] and not G[7]
    return G / G[4], line


def polar_solutions(F, A, hyper):
    """Solve the original polar equations by gcd in rho=s/r, with k=r^2."""
    B, rem = F.quo_rem(A)
    assert not rem
    R = F.parent()
    t = R.gen()
    d = int(A.degree()) // 2
    z = B[0] / (A[0] * F[8])
    roots = t**4 - z
    if d == 0:
        k = F[6] + t * F[8]
        residual = F[2] - t**2 * F[6]
    elif d == 1:
        k = B[4] + t * (B[1] / z)
        residual = t**2 * k - B[2] - t**3 * B[5]
    else:
        if hyper:
            for rho, k in [
                (R.base_ring().one(), B[2]),
                (-R.base_ring().one(), A[2] ** -1 if A[2] else None),
            ]:
                if k and k * k == -F[8] and z == 1:
                    yield A, B, rho, k
        roots //= roots.gcd(t**2 - 1)
        M = A[0] - A[1] * A[3]
        k = B[2] * (t + 1) ** 2 * t**2 / z
        residual = A[2] * B[2] * (t + 1) ** 2 - 1 + F[8] * (t + 1) ** 3 * M
    roots = roots.gcd(residual)
    if roots.degree():
        roots = roots.gcd(k * k + F[8])
    if roots.degree():
        for rho in root_orbits(roots):
            L = ring(rho.parent().degree())
            yield L(A), L(B), rho, L(k)(rho)


def support(f):
    """Geometric size of the affine support, including inseparable factors."""
    assert f
    return sum(int(p.degree()) for p, _ in f.factor())


def weighted_support(poly, degree, *marks):
    """Geometric support of a binary divisor with flags on its roots.

    None of the auxiliary marks vanishes at infinity. The multiplicity of
    a root of poly has no effect on the count.
    """
    assert poly and poly.degree() <= degree
    if poly.degree() < degree:
        yield 1, (False,) * len(marks)
    for p, _ in poly.factor():
        yield int(p.degree()), tuple(not f % p for f in marks)


def cross_counts(A, B, rho, k, u, v, n):
    """Scores times 36 of the aligned and shifted cross differences.

    n^3=k*(u^2*A-v^2*B), where u and v have been divided by r, k=r^2.
    If neither component splits, all nine differences are conjugate.
    """
    R = A.parent()
    t = R.gen()
    F = A * B
    d = int(A.degree()) // 2
    if d == 2 and rho * rho != 1:
        W, rem = (t * t * n * n + k * (u * u * A + v * v * B)).quo_rem(t**3)
        assert not rem
        count = sum(
            m * (4 - 2 * branch) * (4 if common else 1)
            for m, (branch, common) in weighted_support(W, 6, F, n)
        )
        return count, count

    def aligned(G, n, F):
        t = n.parent().gen()
        e, rem = (t * t - n - G).quo_rem(t)
        assert not rem
        count = sum(
            m * (2 - branch) * (1 + common)
            for m, (branch, common) in weighted_support(e, 2, F, n)
        )
        return 6 * count, e

    if d == 0:
        # g/r=rho/t+c+t on the line. All solutions of k*c^3-c=u_3
        # are needed, but conjugate choices have the same zero count.
        best = 0
        for c in root_orbits(k * t**3 - t - u[3]):
            L = ring(c.parent().degree())
            p = L([rho, c, 1])
            score, _ = aligned(c.parent()(k) * p * p, L(n), L(F))
            best = max(best, score)
        return best, best
    if d == 1:
        G = k * (rho + t) ** 2 * A
    elif rho == 1:
        G = k * A
    else:
        A, B, n = B, A, -n
        G = A / k
    central, e = aligned(G, n, F)
    shifted = sum(
        m * (2 - branch) * (1 + common) * (1 + (vanishes and not on_A))
        for m, (branch, common, vanishes, on_A) in weighted_support(
            (e - t) ** 2 - G, 4, B, n, G, A
        )
    )
    return central, 3 * shifted


def verify_and_score(A, B, rho, k):
    """Reconstruct u/r and v/r, check the differential equation, count zeros."""
    R = A.parent()
    t = R.gen()
    d = int(A.degree()) // 2
    F = A * B
    assert k**2 == -F[8] and rho**4 * k**2 * A[0] == -B[0]
    v = [R.base_ring().zero()] * (d + 3)
    v[0], v[-1] = rho * A[0], -R.base_ring().one()
    v[1] = B[1] * v[0] / B[0]
    v[-2] = -B[7 - 2 * d] / F[8]
    if d == 2:
        v[2] = (rho**2 * k - B[2]) / (rho**3 * k**2)
    v = R(v)
    u, rem = (B * v.derivative() - B.derivative() * v).quo_rem(t)
    assert not rem and A * u.derivative() - A.derivative() * u == t * v
    assert u[0] == rho**3 * k * A[0] and u[6 - d] == k
    N = u * u * A - v * v * B
    assert N[0] and N.degree() == 12 and not N.derivative()
    common = u.gcd(v)
    primary = support(N) + support(common) - support(common.gcd(F))
    assert 1 <= primary <= 4
    n = (k * N).nth_root(3)
    central, shifted = cross_counts(A, B, rho, k, u, v, n)
    assert 0 < central <= 24 and 0 < shifted <= 24
    return 6 * primary, central, shifted


def quartic(points, i, j, k, l):
    a, b, c, d = points[i], points[j], points[k], points[l]
    x, y, z, t = a + b, c + d, a * b, c * d
    return (z * t, -x * t - y * z, z + t + x * y, -x - y)


def quartic_ratio(a):
    """Coefficients of R_A/a_2^2 on w^2,vw,uv,u^2,Delta (uw coefficient 1)."""
    j = a[2] ** -1
    return (j, a[3] * j, a[1] * j, a[0] * j, (a[1] * a[3] - a[0]) * j * j)


def evaluate(c, w2, vw, uv, u2, disc):
    return c[0] * w2 + c[1] * vw + c[2] * uv + c[3] * u2 + c[4] * disc


def hyperelliptic_split(A, B, u, v, w, disc):
    """Divisibility of B_2^2 A + Delta B or its exchange by P."""

    def passes(A, B):
        if not B[2]:
            return False
        j = B[2] * B[2]
        c0, c1, c2, c3, c4 = (
            A[0] * j + B[0] * disc,
            A[1] * j + B[1] * disc,
            A[2] * j + B[2] * disc,
            A[3] * j + B[3] * disc,
            j + disc,
        )
        if not u:  # P=t
            return not c0 and not c4
        # P=t^2+vt+w
        d = c3 - v * c4
        e = c2 - w * c4 - v * d
        return not (c0 - w * e) and not (c1 - w * d - v * e)

    return passes(A, B) or passes(B, A)


def splits(F, points, check, hyper):
    """Prepare both complementary-split invariants before choosing h."""
    pairs, quartics = [], []
    f0, f2, f6 = F[0], F[2], F[6]
    for I in combinations(range(8), 2):
        i, j = I
        l, d = -points[i] - points[j], points[i] * points[j]
        b0, b5 = f0 / d, -l
        b1 = -l * b0 / d
        b2, b4 = (f2 - b0 - l * b1) / d, f6 - d + l * l
        D = b1 * b5 - b2 * b4
        pairs.append((I, I <= (i ^ 1, j ^ 1), l, d, D, D * D))
    for J in combinations(range(1, 8), 3):
        I = (0, *J)
        remaining = tuple(i for i in range(8) if i not in I)
        A = quartic(points, *I)
        B = quartic(points, *remaining)
        product = A[2] * B[2]
        if not product and not (check or hyper):
            continue
        neg = tuple(sorted(i ^ 1 for i in (I if 1 in I else remaining)))
        a = b = None
        if product:
            a, b = quartic_ratio(A), quartic_ratio(B)
        quartics.append((I, I <= neg, product, a, b, A, B))
    return pairs, quartics


def filters(F, points, data, u, v, w, a, check, hyper):
    """Yield the surviving splits, or all splits with the verdict in check mode."""
    pairs, quartics = data
    disc = a * (v * v - u * w)
    delta3 = disc**3
    delta6 = delta3 * delta3
    assert disc
    values = [u * x * x + v * x + w for x in points]
    N = a**4
    for z in values:
        N *= z
    assert N
    c = F[4] * (F[2] * F[6] - F[0])
    ok = delta6 * (c * c + N) ** 2 == N * (c * delta3 - N) ** 2
    if ok or check:
        yield (), ok
    mixed = bool(u and v)
    for I, rep, l, d, D, D2 in pairs:
        if not (mixed or rep or check):
            continue
        i, j = I
        U = a * values[i] * values[j]
        T = U * U
        L = w + l * v + d * u
        ok = (N + D2 * T) ** 2 * T * delta6 == N * (N * a * L * L + D * T * delta3) ** 2
        if ok or check:
            yield I, ok
    terms = (a * w * w, a * v * w, a * u * v, a * u * u, disc)
    uw = a * u * w
    for I, rep, product, c1, c2, A, B in quartics:
        if not (mixed or rep or check):
            continue
        ok = False
        if product:
            x = evaluate(c1, *terms) + uw
            y = evaluate(c2, *terms) + uw
            ok = x + y + disc == product and x * y == disc * disc
        if hyper and hyperelliptic_split(A, B, u, v, w, disc):
            ok += 2
        if ok or check:
            yield I, ok


def cubic_witnesses(points, check=False, base=None, hyper=True):
    """Enumerate witness data. With check=True, bypass every exclusion."""
    F = from_roots(ring(points[0].parent().degree()), points)
    assert len(points) == 8 and all(points[i] == -points[i ^ 1] for i in range(8))
    groups = {}
    for kind, u, v, w, a in trace_lines(F, base):
        K = u.parent()
        if K not in groups:
            pts = [K(t) for t in points]
            poly = F if K is F.base_ring() else from_roots(ring(K.degree()), pts)
            groups[K] = poly, pts, splits(poly, pts, check, hyper)
        chart = None
        for I, passed in filters(*groups[K], u, v, w, a, check, hyper):
            if chart is None:
                chart = normalized(groups[K][1], u, v, w)
            G, line = chart
            A = from_roots(G.parent(), (line[i] for i in I))
            hits = list(polar_solutions(G, A, hyper))
            assert not hits or passed, (F, kind, u, v, w, I)
            seen = 0
            for args in hits:
                hyp = bool(len(I) == 4 and args[2] ** 2 == 1)
                seen |= 2 if hyp else 1
                yield kind, I, hyp, *verify_and_score(*args)
            if len(I) == 4:
                assert seen == passed, (F, kind, u, v, w, I, seen, passed)
