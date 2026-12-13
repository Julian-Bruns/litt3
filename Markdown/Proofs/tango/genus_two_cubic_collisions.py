"""Exact certificate for common non-Galois cubic sources in characteristic 3.

Run with sage -python genus_two_cubic_collisions.py. No stored curve data.
Use --pairs to print one pair of critical-value tuples per Frobenius orbit.
"""

import argparse
from collections import Counter
from itertools import permutations

from sage.all import GF, PolynomialRing, matrix, vector

from genus_two_branch_sets import from5, genus_two_key, ratio, reps


def common():
    """A point is the residual single point of a branch fibre in both pencils."""
    A = PolynomialRing(GF(3), names="C,D,E,H,K,c,d,e,h,k,z")
    x = PolynomialRing(A, "x").gen()
    C, D, E, H, K, c, d, e, h, k, z = A.gens()

    def source(c, d, e, h, k):
        # Coefficients in ascending order, reduced using c^2 = de.
        result = x.parent()(
            [
                d**3,
                -c * d**2,
                d**2 * h,
                -c * d * e,
                d * (e**2 + c + k),
                -c * e * h + d * (e - h) + c * k,
                e * (c + k),
                e * h - c + k,
                e + h,
                1,
            ]
        )

        P = x**3 - c * x + d
        expanded = (x**3 + e * x**2 + c * x + d) * (P**2 + h * x**2 * P + k * x**4)
        assert all(not a.quo_rem(c**2 - d * e)[1] for a in (expanded - result).list())
        return result

    F = source(C, D, E, H, K)(x + 1) - source(c, d, e, h, k)
    equations = [C**2 - D * E, c**2 - d * e, z * C * D * c * d - 1] + F.list()[::-1]
    # Remove repeated target points and intersections with the critical values.
    U = D * x**3 + C**2 * x**2 + C**3
    V = x**2 + H * x + K
    return A.ideal(equations), [H**2 - K, U.resultant(V)]


def disjoint(i, j):
    """The two four-element sets of singles are disjoint."""
    A = PolynomialRing(GF(3), names="P,Q,R,S,T,p,q,r,s,t,z")
    x = PolynomialRing(A, "x").gen()
    v = A.gens()

    def pencil(a, kind):
        p, q, r, s, t = a
        P = x**2 + p * x + q
        Q = x**3 + r * x**2 + s * x + t
        U = p * x**2 + (q + r * p - s) * x + r * q - t
        V = q * x**2 + (r * q - t) * x + s * q - t * p
        W = P * (x**2 + r * x + s) if kind else (x + p) * Q
        return p**2 - q, U**2 - P * V, W, t if kind else q

    D, R, W, H = pencil(v[:5], i)
    d, r, w, h = pencil(v[5:10], j)
    equations = (
        [H, v[i] - 1, h] + (R - D * w).list() + (r - d * W).list() + [v[-1] * D * d - 1]
    )
    return A.ideal(equations), [
        W.resultant(W.derivative()),
        w.resultant(w.derivative()),
        W.resultant(w),
        W[0] * w[0],
    ]


def standard(I):
    return I.ring().ideal(list(I.groebner_basis(algorithm="libsingular:std")))


def saturate(I, units):
    J = standard(I)
    A = I.ring()
    u = A.one()
    for f in units:
        u = J.reduce(u * J.reduce(f))
    while True:
        H = standard(J.quotient(A.ideal(u)))
        if all(not J.reduce(f) for f in H.gens()):
            return J
        J = H


def geometric_points(J, field):
    """Triangular solution. Check complete splitting, counting root multiplicities."""
    assert J.dimension() == 0
    G = J.transformed_basis("fglm")
    v = G[0].parent().gens()
    assert tuple(map(str, v)) == tuple(map(str, J.ring().gens()))
    R = PolynomialRing(field, "t")
    level = [[]]
    for i in range(len(v) - 1, -1, -1):
        equations = [p for p in G if all(p.degree(x) == 0 for x in v[:i])]
        new = []
        for row in level:
            args = [R.zero()] * i + [R.gen()] + list(map(R, row))
            q = R.zero()
            for p in equations:
                q = q.gcd(R(p(*args)))
            assert q
            roots = q.roots()
            assert sum(m for _, m in roots) == q.degree()
            new.extend([t] + row for t, _ in roots)
        level = new
    assert all(not f(*point) for f in J.gens() for point in level)
    return level


def target(a, shared):
    x = PolynomialRing(a[0].parent(), "x").gen()
    if shared:
        c, d, _, h, k = a
        f = (d * x**3 + c**2 * x**2 + c**3) * (x**2 + h * x + k)
    else:
        p, q, r, s, t = a
        B, C, D = r - x, s - x * p, t - x * q
        f = x * (B**2 * C**2 - C**3 - B**3 * D)
    assert f.degree() == 5 and f.is_squarefree()
    return f.monic()


def collisions():
    field = GF(3**12)
    cases = [
        ("common", common(), 26, 24),
        ("00", disjoint(0, 0), 2, 2),
        ("01", disjoint(0, 1), 4, 4),
        ("11", disjoint(1, 1), 20, 16),
    ]
    for label, (I, open_set), length, count in cases:
        J = saturate(I, open_set)
        assert J.vector_space_dimension() == length
        points = geometric_points(J, field)
        assert len(points) == count
        print(label, "length", length, "points", count, flush=True)
        for v in points:
            assert all(f(*v) for f in open_set)
            yield (
                label,
                target(v[:5], label == "common"),
                target(v[5:10], label == "common"),
            )


def invols(P):
    # matrices acting on (x,1)
    k = next(t for t in P if t is not None).parent()

    def vec(t):
        return (k(1), k(0)) if t is None else (t, k(1))

    def chart(i, j, l):
        a, b, c = (vec(P[d]) for d in (i, j, l))
        d, e = (c[0] * b[1] - c[1] * b[0]), (c[0] * a[1] - c[1] * a[0])
        return matrix(k, [[d * a[1], -d * a[0]], [e * b[1], -e * b[0]]])

    M = chart(0, 1, 2)
    for g in permutations(range(len(P)), 3):
        if g == (0, 1, 2):
            continue
        U = chart(*g).inverse() * M
        if U.trace():
            continue
        images = []
        for x in P:
            a, b = U * vector(k, vec(x))
            t = a / b if b else None
            if t not in P:
                break
            images.append(P.index(t))
        else:
            yield U, images


def lower(P):
    for U, imgs in invols(P):
        if any(i == j for i, j in enumerate(imgs)):
            continue
        k = U.base_ring()
        x = PolynomialRing(k, "x").gen()
        a, b, c, d = U.list()
        roots = (c * x**2 + (d - a) * x - b).roots(multiplicities=False)
        if not c:
            roots.append(None)
        assert len(roots) == 2
        i, j, m = [v for v in range(6) if imgs[v] > v]

        def u(t, i=i, j=j, imgs=imgs):
            return ratio(t, P[i], P[j]) * ratio(t, P[imgs[i]], P[imgs[j]])

        return tuple([u(t) for t in roots] + [k(0), None, u(P[m])])


def lams(S):
    for a, b in permutations(S, 2):
        x, y, z = [ratio(c, a, b) for c in S if c not in {a, b}]
        if (x + y + z) ** 2 == x * y + x * z + y * z:
            assert x + y + z
            yield -(x * y * z) / (x + y + z) ** 3


def tri(S):
    for U, images in invols(S):
        i = next(i for i, j in enumerate(images) if i == j)
        a = S[i]
        vals = [
            (U.base_ring()(0) if t == S[(i + 1) % 5] else ratio(t, S[(i + 1) % 5], a))
            for t in S
            if t != a
        ]
        h = sum(vals)  # 4=1
        return list({(v - h) ** 2 for v in vals}) + [h - h]


def terminal(P):
    """Terminal 2-primary label and all possible H-parameters in its class."""
    S = lower(P)
    if S is None:
        key = reps(P)
        assert len(key) == 120  # trivial projective stabilizer
        return ("six", key), set()
    t = tri(S)
    if t is None:
        key = reps(S)
        assert len(key) == 60
        return ("five", key), set(lams(S))
    ratios = frozenset((a - b) / (c - b) for a, b, c in permutations(t, 3))
    assert len(ratios) == 6  # not an arithmetic progression
    parameters = set()
    reverse = set()
    for a in t:
        x, y = ((b - a).sqrt() for b in t if b != a)
        marks = [None, x, -x, y, -y]
        parameters.update(lams(marks))
        reverse.update(reps(branch) for _, branch in from5(marks))
    assert len(reverse) == 15
    return ("triple", ratios), parameters


def branch_points(f, K):
    roots = PolynomialRing(K, "x")(f).roots(multiplicities=False)
    assert len(roots) == 5
    return tuple(roots + [None])


def orbit_table(pairs, show):
    """Output one critical-value description per simultaneous Frobenius orbit."""
    visited = set()
    counts = Counter()
    for label, f, g in pairs.values():
        u, v = genus_two_key(f), genus_two_key(g)
        edge = frozenset((u, v))
        if edge in visited:
            continue

        def twist(key, n):
            return (key[0], *(c ** (3**n) for c in key[1:]))

        r = next(i for i in range(1, 13) if twist(u, i) == u and twist(v, i) == v)
        assert r in (2, 3, 4)
        orbit = {frozenset((twist(u, i), twist(v, i))) for i in range(r)}
        visited.update(orbit)
        counts[label, r] += 1
        if show:
            k = GF(3**r)
            digits = {
                GF(3**12)(y): "".join(str(t) for t in y.polynomial().padded_list(r))
                for y in k
            }
            print(
                label,
                k.gen().minpoly(),
                [digits[a] for a in u[1:]],
                [digits[a] for a in v[1:]],
                len(orbit),
            )
    assert counts == {
        ("common", 2): 1,
        ("common", 3): 1,
        ("common", 4): 1,
        ("01", 2): 1,
        ("11", 2): 1,
    }
    assert visited == {
        frozenset((genus_two_key(f), genus_two_key(g))) for _, f, g in pairs.values()
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", action="store_true")
    args = parser.parse_args()
    K = GF(3**48)
    markings = {}
    pairs = {}
    loops = set()
    keys = {}
    for label, f, g in collisions():
        P, Q = branch_points(f, K), branch_points(g, K)
        i, j = reps(P), reps(Q)
        markings[i], markings[j] = P, Q
        for k, model in [(i, f), (j, g)]:
            value = genus_two_key(model)
            assert keys.setdefault(k, value) == value
        if i == j:
            loops.add(i)
            continue
        key = frozenset([i, j])
        if key in pairs:
            assert pairs[key][0] == label
        pairs[key] = (label, f, g)
    assert len(set(keys.values())) == len(keys)
    assert len(pairs) == 9
    orbit_table(pairs, args.pairs)
    vertices = set().union(*pairs)
    assert len(vertices) == 18 and len(loops) == 11 and len(loops & vertices) == 2
    labels = Counter()
    for edge, (label, f, g) in pairs.items():
        labels[label] += 1
    assert labels == {"common": 6, "01": 2, "11": 1}
    print(
        "non-loop edges",
        dict(labels),
        "loops",
        len(loops),
        "also on an edge",
        len(loops & vertices),
    )
    terminals = set()
    types = Counter()
    for edge, (label, _, _) in pairs.items():
        (A, L), (B, M) = [terminal(markings[i]) for i in edge]
        assert A[0] == B[0]
        if A == B:
            assert A[0] == "five" and L == M and len(L) == 1
            r = next(iter(L))
            assert r**2 + r - 1 == 0
            kind = "already joined"
        else:
            assert not L and not M
            kind = A[0]
        assert A not in terminals and B not in terminals
        terminals.update([A, B])
        types[label, kind] += 1
    print(dict(types))
    assert types == {
        ("common", "six"): 3,
        ("common", "triple"): 1,
        ("common", "already joined"): 2,
        ("01", "six"): 2,
        ("11", "five"): 1,
    }


if __name__ == "__main__":
    main()
