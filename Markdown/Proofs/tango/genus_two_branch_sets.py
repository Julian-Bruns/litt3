"""Genus-two moduli coordinates and certificates for H_{-1} in characteristic three.

moduli_representatives(r) enumerates keys of exact orbit length r.
model_from_key(key) realizes them without searching over sextics.

For a squarefree quintic or sextic f over a finite field, bridge_degree(f)
returns a proved common degree for y^2=f and H_{-1}, or None outside the
13-class component. The degree is not necessarily minimal.
"""

from functools import lru_cache
from itertools import chain, combinations, permutations, product
from math import lcm

from sage.all import GF, PolynomialRing, matrix, vector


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


def ordered_field(k):
    if k.degree() == 1:
        return sorted(k, key=int)
    return sorted(
        k, key=lambda x: tuple(map(int, x.polynomial().padded_list(k.degree())))
    )


def moduli_representatives(r, ranks=(0, 1, 2)):
    """One exact field-of-moduli orbit per geometric class, up to 3-Frobenius."""
    k = GF(3**r)
    letters = ordered_field(k)
    ids = {a: i for i, a in enumerate(letters)}
    cubed = [ids[a**3] for a in letters]
    q = len(letters)
    for rank in ranks:
        if rank == 0:
            it = product(range(q))
        elif rank == 1:
            it = product(range(1, q), range(q))
        elif rank == 2:
            it = product(range(q), range(q), range(1, q))
        else:
            raise ValueError("the 3-rank must be 0, 1 or 2")
        for a in it:
            b = a
            for _ in range(1, r):
                b = tuple(cubed[i] for i in b)
                if b <= a:
                    break
            else:
                yield (rank,) + a, (rank,) + tuple(letters[i] for i in a)


def cycles(f, L):
    """Roots ordered in consecutive q-Frobenius cycles, with multiplicity."""
    q = int(f.base_ring().order())
    R = PolynomialRing(L, "x")
    for p, m in sorted(f.factor(), key=lambda z: z[0].degree()):
        z = R(p).any_root()
        orbit = []
        for _ in range(p.degree()):
            orbit.append(z)
            z = z**q
        assert z == orbit[0]
        # any_root may choose different conjugates between runs. Begin
        # each cycle at the same element so saved chart indices reproduce.
        if len(orbit) > 1:
            i = min(
                range(len(orbit)),
                key=lambda j: tuple(map(int, orbit[j].polynomial().list())),
            )
            orbit = orbit[i:] + orbit[:i]
        for _ in range(m):
            yield from orbit


@lru_cache(None)
def critical_templates(k):
    """One possible derivative for each Frobenius permutation on the four critical points."""
    R = PolynomialRing(k, "x")
    ans = {}
    # Adding a cube leaves the critical quartic unchanged.
    letters = ordered_field(k)
    prefix = list(
        dict.fromkeys(
            [
                k.zero(),
                k.one(),
                -k.one(),
                k.gen(),
                k.gen() + 1,
                k.gen() - 1,
                k.gen() ** 2,
            ]
        )
    )
    for a, b, c, d in chain(product(prefix, repeat=4), product(letters, repeat=4)):
        if not (b * c - a * d):
            continue
        f = R([0, a, b, 0, c, d])
        W = f.derivative()
        shape = tuple(
            sorted(
                [int(p.degree()) for p, e in W.factor()]
                + ([1] if W.degree() == 3 else [])
            )
        )
        if shape not in ans:
            ans[shape] = f
            if len(ans) == 5:
                return ans
    raise AssertionError("a twist of the critical quartic is missing")


@lru_cache(None)
def linear_template(k, shape):
    f = critical_templates(k)[shape]
    W = f.derivative()
    L = GF(3 ** (int(k.degree()) * lcm(*shape)))
    roots = ([None] if W.degree() == 3 else []) + list(cycles(W, L))
    M = f[2] * f[4] - f[1] * f[5]
    rows = []
    scale = []
    const = []
    for z in roots[:3]:
        if z is None:
            rows.append([0, 0, 1])
            scale.append(L(f[4] ** 3 / M))
            const.append(L.zero())
        else:
            rows.append([1, z**3, z**6])
            scale.append((L(f[2]) + L(f[5]) * z**3) ** 3 / L(M))
            const.append(L(f[1]) * z + L(f[2]) * z**2 + L(f[4]) * z**4 + L(f[5]) * z**5)
    inv = matrix(L, rows).inverse()
    return f, L, inv, scale, const, {L(t): t for t in k}


def model_from_key(key):
    """Realize a geometric key over Sage's standard GF(3**r) in that field."""
    rank, *a = key
    k = a[0].parent()
    R = PolynomialRing(k, "x")
    if rank == 0:
        (u,) = a
        f = R([1, 1, 0, 0, 0, 0, u]) if u else R([0, 1, 0, 0, 0, 0, 1])
    elif rank == 1:
        u, v = a
        f = R([v, 0, 1, 1, 0, 0, u / v**2]) if v else R([1, 0, 1, 0, 0, 0, u])
    else:
        u, v, w = a
        P = R([w, v, u, -1, 1])
        shape = tuple(sorted(int(p.degree()) for p, e in P.factor() for _ in range(e)))
        f0, L, inv, scale, const, descend = linear_template(k, shape)
        vals = list(cycles(P, L))
        coeff = inv * vector(L, [a * c - b for a, b, c in zip(scale, const, vals)])
        a, b, c = map(descend.__getitem__, coeff)
        f = f0 + R([a, 0, 0, b, 0, 0, c])
    assert genus_two_key(f) == key, (key, f)
    return f


def bridge_degree(f):
    """Recognize the full primary and cubic component in the coefficient field."""
    return bridge_from_key(genus_two_key(f))


def bridge_from_key(key):
    """Proved degree to H_{-1} from a precomputed geometric key, if recognized."""
    rank, *values = key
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
