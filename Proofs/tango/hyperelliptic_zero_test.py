"""Largest possible number of multiple zeros on a hyperelliptic model.

Run with sage -python. Count geometric F_3-lines of nonzero Cartier-fixed
regular differentials with floor(2(g-1)/3) distinct multiple zeros.
All decisions are on the input curve, before taking any etale covers.
"""

from hyperelliptic_branch_test import (
    cartier_matrix,
    genus,
    geometric_basis,
    multiple_count,
    projective,
    stable_subspace,
    standard_model,
)
from sage.all import GF, PolynomialRing


def section(f, i):
    """Coefficients of degree i mod 3, with no cube root on the scalars."""
    return f.parent()(f.list()[i::3])


def coefficient_cubes(f):
    return f.parent()([c**3 for c in f.list()])


def small_square(P):
    """Geometric square up to a nonzero scalar, on the affine chart."""
    degree = P.degree()
    if degree % 2:
        return False
    if degree == 0:
        return True
    if degree > 4:
        return all(m % 2 == 0 for p, m in P.factor())
    a, b, c = P[0], P[1], P[2]
    if degree == 2:
        return b * b == a * c
    d, e = P[3], P[4]
    if a:
        v = b * b - a * c
        return a * a * d == b * v and a**3 * e == v * v
    return not b and d * d == c * e


def fixed_descendant(f):
    """Test the invariant cube-root class on every etale level.

    Input is a squarefree binary branch form in an affine chart, g=1 mod 3.
    Return (c,s), with c the size of the odd branch subset and s the
    number of distinct multiple zeros divided by the degree of the step
    (1 when c=0, 2 otherwise). Use c=-2 for an exact class and c=-1 for
    failure. The resulting level is hyperelliptic precisely for c=0,2.
    """
    infinity = int(f.degree() % 2)
    b = (int(f.degree()) + infinity - 4) // 2
    if b <= 0 or b % 3:
        raise ValueError("the genus must be one modulo three and at least four")
    P = section(f, 2)
    if not P:
        return -2, 0
    drop = 2 * b // 3 - P.degree()
    if not infinity and drop % 2:
        return -1, 0
    odd = int(drop % 2)
    support = (2 - infinity) * int(drop > 0)
    # P(x^3)=-f''(x). An affine branch intersection is uncommon.
    if f.gcd(f.derivative(2)).degree():
        G = P.gcd(coefficient_cubes(f))
        support += int(G.degree())
        sign = 1
        while G.degree():
            odd += sign * int(G.degree())
            P = P // G
            G = P.gcd(G)
            sign = -sign
    if not small_square(P):
        return -1, 0
    support += 2 * sum(int(p.degree()) for p, m in P.factor())
    assert odd % 2 == 0 and 3 * support <= 2 * b
    return odd, support


def square_test(P, degree, F=None):
    """Is this binary form of degree 2*degree a geometric square?

    If F is supplied, require a squarefree square root disjoint from the
    branch form F, whose degree is even and which may vanish at infinity.
    """
    if not P or degree < 0:
        return False
    drop = 2 * degree - P.degree()
    if drop < 0 or drop % 2:
        return False
    if F is None:
        return small_square(P)
    if drop > 2 or (drop and F.degree() % 2) or P.gcd(F).degree():
        return False
    # In characteristic three, multiplicity two gives a simple gcd root.
    R = P.gcd(P.derivative()).monic()
    return R**2 == P.monic() and R.is_squarefree()


def tango_count(f):
    """Number of geometric Tango classes on this curve, allowing poles."""
    b = genus(f) - 1
    if b % 3:
        return 0
    P = section(f, 2)
    if not P:
        return 1
    return 2 if square_test(P, b // 3) else 0


def admissible(f, c, v, ell):
    """The affine polynomials c,v are normalized up to scalar.

    Their degrees as binary forms are implicit. A missing linear factor
    at infinity disappears on the affine chart.
    """
    if ell < 0:
        return False
    e, rem = f.quo_rem(c)
    assert not rem
    numerator = section(e * v, 2)
    denominator = coefficient_cubes(c * v)
    P, rem = numerator.quo_rem(denominator)
    return not rem and square_test(P, ell, coefficient_cubes(f))


def representatives(f, candidates):
    """One finite root per Galois orbit, in its own residue field."""
    k = f.base_ring()
    for p, _ in candidates.factor():
        d = int(p.degree())
        if d == 1:
            yield f, -p[0], d
        else:
            L, inc = k.extension(p, "u", map=True)
            yield f.map_coefficients(inc), L.gen(), d


def hasse_three(f):
    # Lucas' theorem gives binom(j,3) = floor(j/3) mod 3.
    return f.parent()([f[j] * (j // 3) for j in range(3, f.degree() + 1)])


def pair_candidates(f):
    """Finite branch roots admitting a possible second finite partner.

    For a root r and offset h=r-s, reduce f(r-h) modulo the quadratic
    A*h^2 - B*h + C. Its norm must vanish. Keep degenerate quadratics for
    a separate direct check, including the possibility s=infinity.
    """
    r = f.parent().gen()
    A = hasse_three(f)
    special = A.gcd(f)
    mod = f // special
    if not mod.degree():
        return special
    inv = A.inverse_mod(mod)
    beta = (-f.derivative(2) * inv) % mod
    gamma = (-f.derivative() * inv) % mod
    a = b = f.parent().zero()
    for coeff in reversed(f.list()):
        a, b = (r * a - gamma * b + coeff) % mod, ((r - beta) * b - a) % mod
    return special * (a**2 + a * b * beta - b**2 * gamma).gcd(mod)


def two_branch_lines(f, ell):
    """Count unordered pairs without constructing the full splitting field."""
    if ell < 0:
        return 0
    twice = 0
    for F, r, d in representatives(f, pair_candidates(f)):
        X = F.parent().gen()
        c = X - r
        E = F // c
        # The coefficients of E at r are the first three Hasse derivatives.
        e0 = E(r)
        E1 = (E - e0) // c
        e1 = E1(r)
        e2 = ((E1 - e1) // c)(r)
        if F.degree() % 2 and not e2 and admissible(F, c, F.parent().one(), ell):
            twice += 2 * d
        G = e2 * c**2 + e1 * c + e0
        # For a true pair the fields of the two points are nested, since
        # each is at most quadratic over the other. Count from the larger.
        for s in G.gcd(F).roots(multiplicities=False):
            if admissible(F, c * (X - s), F.parent().one(), ell):
                if d == 1 or s.minpoly().degree() == d:
                    twice += d
                else:
                    twice += 2 * d
    assert twice % 2 == 0
    return twice // 2


def unbranched_candidates(f, ell):
    """Screen the critical points r of f entirely over the base field.

    In the algebra of these points, A(T)-r B(T) must be a scalar times
    (T-r^3)*U(T)^2. Compare coefficients from the top. Retain the points
    where the leading coefficient vanishes for a direct check.
    """
    A, B = section(f, 1), section(f, 2)
    deg = max(A.degree(), B.degree())
    candidates = f.derivative().radical()
    r = f.parent().gen()
    lead = A[deg] - r * B[deg]
    special = candidates.gcd(lead)
    mod = candidates // special
    if mod.degree() == 0 or deg not in (2 * ell + 1, 2 * ell - 1):
        return special
    m = (deg - 1) // 2
    inv = lead.inverse_mod(mod)
    one = f.parent().one()
    previous = one
    u = [one]
    for j in range(1, deg):
        normalized = (A[deg - j] - r * B[deg - j]) * inv
        previous = (normalized + r**3 * previous) % mod
        convolution = sum(
            (u[i] * u[j - i] for i in range(max(1, j - m), min(j, m + 1))),
            f.parent().zero(),
        )
        if j <= m:
            # 2 = -1 in characteristic three.
            u.append((convolution - previous) % mod)
        else:
            mod = mod.gcd(previous - convolution)
            if not mod.degree():
                break
    return special * mod


def maximal_lines(f):
    """Exact geometric count on y^2=f. No enumeration cap or field-size cap."""
    b = genus(f) - 1
    ell, residue = divmod(b, 3)
    one = f.parent().one()
    if residue == 0:
        return int(admissible(f, one, one, ell))
    if residue == 2:
        total = int(f.degree() % 2 and admissible(f, one, one, ell))
        for F, r, d in representatives(f, f.gcd(hasse_three(f))):
            if admissible(F, F.parent().gen() - r, F.parent().one(), ell):
                total += d
        return total
    total = two_branch_lines(f, ell - 1)
    if not f.degree() % 2 and admissible(f, one, one, ell):
        total += 1
    for F, r, d in representatives(f, unbranched_candidates(f, ell)):
        if admissible(F, F.parent().one(), F.parent().gen() - r, ell):
            total += d
    return total


def exhaustive_lines(f, *, limit=80, max_rank=7):
    """Independent check by constructing all fixed forms geometrically."""
    f = standard_model(f)
    M = cartier_matrix(f)
    U = stable_subspace(M)
    if U.nrows() > max_rank:
        raise OverflowError("too many lines for the exhaustive scan")
    basis = geometric_basis(M, U, limit)
    if not basis:
        return 0
    R = PolynomialRing(basis[0].base_ring(), "x")
    F = R(f)
    bound = 2 * (M.nrows() - 1) // 3
    return sum(int(multiple_count(F, R(list(v))) == bound) for v in projective(basis))


def benchmark(cross_check):
    from collections import Counter
    from time import perf_counter

    from hyperelliptic_branch_test import sample_models

    models = list(sample_models())
    counts = Counter()
    start = perf_counter()
    results = []
    for r, g, _, f in models:
        n = maximal_lines(f)
        counts[g, bool(n)] += 1
        if cross_check and (g <= 5 or (g == 6 and (r == 1 or n))):
            results.append((n, f))
    print("genus, models reaching the bound, models below it")
    for g in sorted({k[0] for k in counts}):
        print(g, counts[g, True], counts[g, False])
    print("Test seconds", round(perf_counter() - start, 3), flush=True)
    if cross_check:
        start = perf_counter()
        skipped = 0
        for n, f in results:
            try:
                direct = exhaustive_lines(f, limit=60, max_rank=6)
            except OverflowError:
                skipped += 1
                continue
            assert n == direct, (f, n, direct)
        print(
            "Checked",
            len(results) - skipped,
            "skipped",
            skipped,
            "seconds",
            round(perf_counter() - start, 3),
        )


def survey():
    """Larger fixed-level survey, including the three possible Tango counts."""
    from collections import Counter
    from random import Random

    rng = Random(137100010)
    genera = (*range(3, 14), 16, 19, 25, 31, 49, 61, 97)
    print(
        "field degree, genus, models, reaching bound, one Tango class, two Tango classes"
    )
    for r in (1, 2, 5, 10):
        k = GF(3**r)
        R = PolynomialRing(k, "x")
        for g in genera:
            size = 500 if g <= 13 else 200 if g <= 31 else 50
            seen = set()
            classes = Counter()
            hits = 0
            while len(seen) < size:
                d = 2 * g + rng.choice([1, 2])
                f = R(
                    [k.from_integer(rng.randrange(int(k.order()))) for _ in range(d)]
                    + [k.one()]
                )
                if f in seen or not f.is_squarefree():
                    continue
                seen.add(f)
                n = maximal_lines(f)
                hits += bool(n)
                if g % 3 == 1:
                    t = tango_count(f)
                    classes[t] += 1
                    assert not n or t == 2
            print(r, g, len(seen), hits, classes[1], classes[2], flush=True)


def main():
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark", action="store_true")
    parser.add_argument("--cross-check", action="store_true")
    parser.add_argument("--survey", action="store_true")
    args = parser.parse_args()
    x = PolynomialRing(GF(3), "x").gen()
    for f, n in [
        (x**5 + x**4 + 2 * x**3 + x + 1, 4),
        (x**7 + 2 * x + 2, 0),
        (x**9 - x, 0),
        (x**11 + x, 10),
    ]:
        assert maximal_lines(f) == n == exhaustive_lines(f)
    assert tango_count(x**9 - x) == 1
    print("Fixed-level controls passed.", flush=True)
    if args.benchmark or args.cross_check:
        benchmark(args.cross_check)
    if args.survey:
        survey()


if __name__ == "__main__":
    main()
