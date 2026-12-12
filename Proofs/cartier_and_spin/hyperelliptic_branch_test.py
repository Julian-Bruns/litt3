"""Cartier-fixed planes on hyperelliptic curves in characteristic three.

Run with sage -python. All tests are geometric on the displayed curve.
They do not give upper bounds over its unbounded tower.
"""

from itertools import combinations, product

from sage.all import GF, PolynomialRing, matrix, vector


def frobenius(M, n=1):
    """Raise entries to 3**n, with negative n allowed."""
    r = M.base_ring().degree()
    if not n % r:
        return M
    return M.apply_map(lambda x: x.frobenius(n % r))


def genus(f):
    """Validate a hyperelliptic model and return its genus."""
    k = f.base_ring()
    g = (f.degree() - 1) // 2
    if (
        not k.is_field()
        or not k.is_finite()
        or k.characteristic() != 3
        or g < 2
        or not f.is_squarefree()
    ):
        raise ValueError(
            "use a squarefree polynomial of degree at least five over a finite field of characteristic three"
        )
    return g


def standard_model(f):
    """Place coefficients in the compatible tower used for geometric bases."""
    k = f.base_ring()
    genus(f)
    K = GF(k.cardinality())
    if k is K:
        return f
    embedding = K.coerce_map_from(k) or k.an_embedding(K)
    return f.map_coefficients(embedding)


def cartier_matrix(f):
    """Cartier on column vectors for x^j dx/y is v -> (Mv)^(1/3)."""
    k = f.base_ring()
    g = genus(f)
    return matrix(k, g, g, lambda i, j: f[3 * i + 2 - j] if 3 * i + 2 >= j else 0)


def pairs(g):
    return list(combinations(range(g), 2))


def exterior_square(M):
    P = pairs(M.nrows())
    return matrix(
        M.base_ring(),
        [[M[i, s] * M[j, t] - M[i, t] * M[j, s] for s, t in P] for i, j in P],
    )


def stable_subspace(M, U=None):
    """Rows span the largest bijective Cartier subspace inside U."""
    if U is None:
        U = M.row_ambient_module()
    while U.dimension():
        image = frobenius(U.basis_matrix() * M.transpose(), -1).row_space()
        W = U.intersection(image)
        if W.dimension() == U.dimension():
            break
        U = W
    return U.basis_matrix()


def branch_matrix(f, M, exponent):
    """Exterior evaluations modulo f, keeping the infinity branch separately."""
    g = M.nrows()
    x = f.parent().gen()
    N = M
    for _ in range(1, exponent):
        N = frobenius(N) * M
    k = f.base_ring()
    q = 3**exponent
    phi = [sum(x ** (q * r) * N[r, j] for r in range(g)) for j in range(g)]

    def row(i, j):
        remainder = (x**i * phi[j] - x**j * phi[i]) % f
        values = [remainder[t] for t in range(f.degree())]
        if f.degree() % 2:
            values.append(-N[g - 1, i] if j == g - 1 else k.zero())
        return values

    return matrix(k, [row(i, j) for i, j in pairs(g)]).transpose()


def candidates(f):
    """Exterior Cartier matrix and rows spanning the stable kernel of the branch test."""
    M = cartier_matrix(f)
    R = branch_matrix(f, M, 2)
    A = exterior_square(M)
    return A, stable_subspace(A, R.right_kernel())


def plane(p, g):
    """Recover the plane from a nonzero decomposable bivector."""
    H = matrix(p.base_ring(), g, g)
    for (i, j), a in zip(pairs(g), p):
        H[i, j], H[j, i] = a, -a
    if H.rank() != 2:
        return None
    return H.row_space().basis_matrix()


def passes(f, p, R3):
    K = p.base_ring()
    g = (f.degree() - 1) // 2
    U = plane(p, g)
    if U is None:
        return False
    R = PolynomialRing(K, "x")
    a, b = [R(list(row)) for row in U]
    if max(a.degree(), b.degree()) < g - 1 or a.gcd(b).degree() > 0:
        return False
    s = R3.change_ring(K) * p
    if f.degree() % 2 and not s[-1]:
        return False
    return R(list(s[: f.degree()])).gcd(R(f)).degree() == 0


def geometric_basis(M, B, limit):
    """Fixed columns in the span of the rows of B, over a splitting field."""
    k = M.base_ring()
    d = B.nrows()
    if not d:
        return []
    N = frobenius(B.transpose()).solve_right(M * B.transpose())
    G = N
    for _ in range(1, k.degree()):
        G = frobenius(G) * N
    m = int(G.multiplicative_order())
    r = int(k.degree() * m)
    if r > limit:
        raise OverflowError(
            f"fixed basis needs degree {r} over the prime field (limit {limit})"
        )
    L = k if m == 1 else GF(3**r)
    C = N.change_ring(L)
    V, embed, coord = L.vector_space(map=True)
    scalars = [embed(x) for x in V.basis()]
    rows = []
    for i in range(d):
        for a in scalars:
            cols = [(a**3 if j == i else L.zero()) - a * C[j, i] for j in range(d)]
            rows.append([t for z in cols for t in coord(z)])
    basis = matrix(GF(3), rows).left_kernel().basis()
    assert len(basis) == d
    out = []
    for b in basis:
        col = vector(L, [embed(V(b[i * r : (i + 1) * r])) for i in range(d)])
        w = col * B.change_ring(L)
        assert vector(L, [a**3 for a in w]) == M.change_ring(L) * w
        out.append(w)
    return out


def projective(basis):
    # Representatives of one-dimensional prime-field subspaces.
    for i, v in enumerate(basis):
        for extra in product(range(3), repeat=len(basis) - i - 1):
            w = v
            for a, u in zip(extra, basis[i + 1 :]):
                if a:
                    w = w + a * u
            yield w


def count_planes(f, *, limit=96, max_dim=10):
    """Count eligible planes, returning None when an enumeration cap intervenes."""
    f = standard_model(f)
    M = cartier_matrix(f)
    A, W = candidates(f)
    d = W.nrows()
    if not d:
        return 0
    if d > max_dim:
        return None
    R3 = branch_matrix(f, M, 1)
    if d == 1:
        return int(passes(f, W[0], R3))
    try:
        basis = geometric_basis(A, W, limit)
    except OverflowError:
        return None
    return sum(int(passes(f, p, R3)) for p in projective(basis))


def all_planes(basis):
    """Each prime-field two-plane once, in reduced echelon form."""
    for i, j in pairs(len(basis)):
        for tail in product(range(3), repeat=len(basis) - j - 1):
            w = basis[j]
            for a, u in zip(tail, basis[j + 1 :]):
                if a:
                    w = w + a * u
            for extra in product(range(3), repeat=len(basis) - i - 2):
                v = basis[i]
                for a, u in zip(extra, basis[i + 1 : j] + basis[j + 1 :]):
                    if a:
                        v = v + a * u
                yield v, w


def radical_degree(f):
    return sum(a.degree() for a, _ in f.factor())


def multiple_count(F, h):
    """Number of geometric multiple zeros of h(x) dx/y with y^2 = F."""
    b = (F.degree() - 3) // 2
    s = 0
    for v, e in h.factor():
        if F % v == 0:
            s += v.degree()
        elif e >= 2:
            s += 2 * v.degree()
    if F.degree() % 2:
        s += int(h.degree() < b)
    elif h.degree() <= b - 2:
        s += 2
    return s


def full_scan(f, *, limit=96, max_rank=5):
    """Return (max multiple zeros, max counted ramification, generating planes, hits).

    This is exhaustive on one curve, not over its covers. The second count is
    the numerator of the two-form fraction. Use zero for an empty maximum.
    """
    f = standard_model(f)
    g = (f.degree() - 1) // 2
    b = g - 1
    M = cartier_matrix(f)
    U = stable_subspace(M)
    if U.nrows() > max_rank:
        raise OverflowError("too many planes for the exhaustive scan")
    basis = geometric_basis(M, U, limit)
    if not basis:
        return (0, 0, 0, 0)
    L = basis[0].base_ring()
    R = PolynomialRing(L, "x")
    F = R(f)
    best = max(multiple_count(F, R(list(a))) for a in projective(basis))
    maximum = n_gen = hits = 0
    for a, c in all_planes(basis):
        h, w = R(list(a)), R(list(c))
        if max(h.degree(), w.degree()) < b or h.gcd(w).degree():
            continue
        n_gen += 1
        H = (h * h + w * w) * (h**4 + w**4)
        J = h * w.derivative() - w * h.derivative()
        assert J
        # Above affine P, a branch point contributes once, all others twice.
        S = H.gcd(F * J)
        count = 2 * radical_degree(S) - radical_degree(S.gcd(F))
        if H.degree() < 6 * b:
            if f.degree() % 2:
                count += 1
            elif J.degree() < 2 * b - 2:
                count += 2
        assert count <= 4 * b or count == 6 * b
        if F * J**2 == H:
            hits += 1
            assert count == 6 * b
        else:
            assert count <= 4 * b
        maximum = max(maximum, count)
    return (best, maximum, n_gen, hits)


def sample_models(
    *, per_group=100, genera=(2, 3, 4, 5, 6, 8, 10, 12), degrees=(1, 2, 5), seed=3112703
):
    """Deterministic models, without identifying isomorphic curves."""
    from random import Random

    rng = Random(seed)
    for r in degrees:
        k = GF(3**r)
        R = PolynomialRing(k, "x")
        field = list(k)
        for g in genera:
            seen = set()
            while len(seen) < per_group:
                d = 2 * g + rng.choice([1, 2])
                f = R([rng.choice(field) for _ in range(d)] + [k.one()])
                if f in seen or not f.is_squarefree():
                    continue
                seen.add(f)
                yield r, g, len(seen), f


def benchmark(cross_check=False):
    from collections import Counter
    from time import perf_counter

    counts = Counter()
    start = perf_counter()
    for _, g, index, f in sample_models():
        n = count_planes(f, max_dim=7)
        counts["unresolved" if n is None else "hit" if n else "excluded"] += 1
        if cross_check and g <= 4 and index <= 8:
            try:
                direct = full_scan(f, limit=60)
            except OverflowError:
                counts["cross_check_skipped"] += 1
            else:
                assert n is None or n == direct[-1], (f, n, direct)
                counts["cross_checked"] += 1
    print(dict(counts), "seconds", round(perf_counter() - start, 3))


def main():
    from argparse import ArgumentParser

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark", action="store_true")
    parser.add_argument("--cross-check", action="store_true")
    args = parser.parse_args()
    x = PolynomialRing(GF(3), "x").gen()
    target = (x**2 + 1) * (x**4 + 1)
    # The target, a source with a higher-degree map, a nonzero stable
    # kernel giving no map, and two negative controls.
    for f, expected in [
        (target, 1),
        (target(x**2), 1),
        (x**10 + x**9 + x**8 + x**6 + 2 * x**4 + 2 * x**2 + 2 * x + 2, 0),
        (x**5 + x**2 + 1, 0),
        (x**7 + 2 * x + 2, 0),
    ]:
        assert count_planes(f) == expected
        assert full_scan(f)[-1] == expected
    print("Fixed-level controls passed.")
    if args.benchmark or args.cross_check:
        benchmark(args.cross_check)


if __name__ == "__main__":
    main()
