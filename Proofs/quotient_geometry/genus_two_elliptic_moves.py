"""Tame genus-two moves via marked elliptic curves in characteristic three.

Run with sage -python genus_two_elliptic_moves.py for the symbolic and
finite checks. certified_degree(key) returns a realized common degree
with H_{-1} or None outside the component specified in the theorem.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd

from genus_two_branch_sets import (
    bridge_from_key,
    from5,
    genus_two_key,
    model_from_key,
    ratio,
    target_models,
)
from sage.all import GF, PolynomialRing


def parameter(r):
    return (r**3 - r) ** 2


def triple_parameter(T):
    """The affine class of three distinct finite marks. None for a progression."""
    s = sum(T)
    return parameter((T[1] - T[2]) / s) if s else None


def five(r):
    k = r.parent()
    return [k(-1), k(1), r, r + 1, r - 1]


def reverse_triple(r):
    """All inverse doubles of T(W) before the choice of a pair."""
    T = [r.parent()(1), r, -r]
    for a in T:
        b, c = [(s - a).sqrt() for s in T if s != a]
        yield [None, b, -b, c, -c]


def key_from_points(points):
    k = next(x for x in points if x is not None).parent()
    R = PolynomialRing(k, "x")
    f = R.one()
    for a in points:
        if a is not None:
            f *= R.gen() - a
    return genus_two_key(f)


def pair_keys(sets):
    return {key_from_points(P) for S in sets for _, P in from5(S)}


@lru_cache(None)
def target_labels():
    """Generate the table geometrically, once, in a splitting field."""
    F = GF(3**24)
    x = PolynomialRing(F, "x").gen()
    ans = {(0, F.zero()): 15}
    for P, degree in target_models():
        key = key_from_points(P)
        assert bridge_from_key(key) == degree
        ans[(key[0], *(F(c) for c in key[1:]))] = degree
    assert len(ans) == 14

    def add(keys, size, degree):
        assert len(keys) == size and keys.isdisjoint(ans)
        ans.update(dict.fromkeys(keys, degree))

    for r, size, degree in [
        (F(-1).sqrt(), 11, 16),
        ((x**3 - x - 1).any_root(), 15, 24),
    ]:
        add(pair_keys(reverse_triple(r)), size, degree)
    for lam in (x**2 + x - 1).roots(multiplicities=False):
        S = [None, F(0)] + (x**3 + x**2 + x - lam).roots(multiplicities=False)
        add(pair_keys([S]), 10, 192)
    assert len(ans) == 60
    return ans


@lru_cache(None)
def labels_over(k):
    """Descend to the input field, including fields with custom generators."""
    if k.characteristic() != 3 or not k.is_finite() or not k.is_field():
        raise ValueError("use a finite field of characteristic three")
    F = GF(3**24)
    h = gcd(12, int(k.degree()))
    # Use small subfields. The largest orbit in this particular table has length six.
    ans = {}
    for d in (1, 2, 3, 4, 6):
        if h % d:
            continue
        L = GF(3**d)
        if d == 1:
            lift = {F(i): k(i) for i in range(3)}
        else:
            a = PolynomialRing(k, "z")(L.gen().minpoly()).any_root()
            lift = {F(t): k(t.polynomial()(a)) for t in L}
        for key, degree in target_labels().items():
            if all(c in lift for c in key[1:]):
                ans[(key[0], *(lift[c] for c in key[1:]))] = degree
    return ans


def certified_degree(key):
    """Common degree with H_{-1} for a geometric key over a finite field."""
    return labels_over(key[1].parent()).get(tuple(key))


def new_presentations(S):
    """Test a five-set for presentations as five(r)."""
    for i, j in combinations(range(5), 2):
        a, b, c = [x for t, x in enumerate(S) if t not in (i, j)]
        h = ratio(c, a, b)
        u, v = (ratio(S[t], a, b) / h for t in (i, j))
        if not (1 + u) * (1 + v):
            continue
        x, y = (1 - u) / (1 + u), (1 - v) / (1 + v)
        yield (i, j), (x - y) ** 2 - 1, parameter(x + y)


def cyclic_presentations(S):
    for a, b in permutations(S, 2):
        x, y, z = [ratio(t, a, b) for t in S if t not in (a, b)]
        e = x + y + z
        yield e**2 - x * y - y * z - z * x, -x * y * z / e**3 if e else None


def involutions(S):
    for t in S:
        a, b, c, d = [1 / (u - t) for u in S if u != t]
        for x, y, z in [(b, c, d), (c, b, d), (d, b, c)]:
            yield a + x - y - z, triple_parameter([a - a, (a - x) ** 2, (y - z) ** 2])


def check_elimination():
    R = PolynomialRing(GF(3), "r")
    r = R.fraction_field()(R.gen())
    S, W = five(r), parameter(r)

    def zeros(expressions):
        result = set()
        for value in expressions:
            assert value
            result.update(
                f.monic() for f, _ in value.numerator().factor() if f.degree() > 1
            )
        return result

    C = W**3 + W**2 + W - 1
    assert zeros(t for t, _ in involutions(S)) == zeros([(W + 1) * C])
    assert zeros(t for t, _ in cyclic_presentations(S)) == zeros([(W**2 - 1) * C])
    assert zeros(t for ij, t, _ in new_presentations(S) if ij != (0, 1)) == zeros(
        [(W + 1) * C * (W**2 + W - 1)]
    )
    assert next(new_presentations(S))[1:] == (0, W)

    F = GF(3**12)
    poly = PolynomialRing(F, "r")(((W**2 - 1) * C * (W**2 + W - 1)).numerator())
    roots = poly.roots(multiplicities=False)
    assert len(roots) == poly.degree() == 42
    for r in roots:
        S, w = five(r), parameter(r)
        H = {u for t, u in cyclic_presentations(S) if not t}
        T = {u for t, u in involutions(S) if not t}
        Q = {u for _, t, u in new_presentations(S) if not t}
        if w == -1:
            assert (H, T, Q) == ({w}, {None}, {w})
        elif w == 1:
            assert (H, T, Q) == ({w}, set(), {w})
        elif w**3 + w**2 + w == 1:
            assert (H, T, Q) == ({w**9}, {w**9}, {w})
        else:
            assert w**2 + w == 1 and (H, T, Q) == (set(), set(), {w, w**3})


def check_cubics():
    from genus_two_cubic_collisions import lower, tri

    k = GF(9)
    a = k.gen()
    R = PolynomialRing(GF(3**24), "x")
    for key in [(2, a, 2 + a, 2 + 2 * a), (1, a, k(0))]:
        f = R(model_from_key(key))
        P = f.roots(multiplicities=False)
        if f.degree() == 5:
            P.append(None)
        assert len(P) == 6
        S = lower(P)
        T = tri(S)
        if key[0] == 2:
            w = triple_parameter(T)
            assert w**2 - w == 1
        else:
            assert T is None and all(t for _, t, _ in new_presentations(S))


def check_labels():
    labels = target_labels()

    def orbit(key):
        return next(
            d for d in (1, 2, 3, 4, 6) if all(c ** (3**d) == c for c in key[1:])
        )

    assert Counter(map(orbit, labels)) == {1: 6, 2: 14, 3: 18, 4: 16, 6: 6}
    assert all(labels[(k[0], *(c**3 for c in k[1:]))] == n for k, n in labels.items())
    for d, n in [(1, 6), (2, 20), (3, 24), (4, 36), (6, 44), (12, 60)]:
        assert len(labels_over(GF(3**d))) == n
    k = GF(9, "a", modulus=[1, 0, 1])
    x = PolynomialRing(k, "x").gen()
    assert len(labels_over(k)) == 20
    assert certified_degree(genus_two_key(x**5 - x**3 - x)) == 16
    for a, n in [(k(1), 3), (k.gen(), 2)]:
        f = x**6 - x**4 + a * x**3 - x**2 + 1
        assert bridge_from_key(genus_two_key(f)) == n


if __name__ == "__main__":
    check_elimination()
    check_cubics()
    check_labels()
    print("verified the exceptional parameters, cubic incidences and 60 labels")
