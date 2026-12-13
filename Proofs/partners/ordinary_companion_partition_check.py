"""Verify the finite partition calculation for étale doubles of the ordinary companion.

Run with SageMath: sage -python ordinary_companion_partition_check.py
All fields, branch points and orbit representatives are generated here.
"""
from collections import Counter

from sage.all import GF, PolynomialRing, cyclotomic_polynomial, matrix, prod


def indices(bits):
    while bits:
        lowest = bits & -bits
        yield lowest.bit_length() - 1
        bits ^= lowest


def combine(columns, selector):
    value = 0
    for i in indices(selector):
        value ^= columns[i]
    return value


def dependencies(columns):
    pivots = {}
    relations = []
    for i, value in enumerate(columns):
        relation = 1 << i
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value, relation
                break
            other, coefficients = pivots[pivot]
            value ^= other
            relation ^= coefficients
        else:
            relations.append(relation)
    return relations


def sign_graph():
    q = 5 ** 9
    ring = PolynomialRing(GF(5), "t")
    modulus = sorted(ring(cyclotomic_polynomial(189)).factor(),
                     key=lambda item: tuple(map(int, item[0].list())))[0][0]
    field = GF(q ** 2, name="z", modulus=modulus)
    z = field.gen()
    assert z.multiplicative_order() == 189
    roots = [z ** (sign + 3 * i) for sign in [1, -1] for i in range(63)]
    c = z - 1 / z
    points = [c * (x + 1) / (x - 1) for x in roots]
    assert len(set(points)) == 126 and all(t ** q == t for t in points)
    rows = [0] * len(points)
    for i, s in enumerate(points):
        for j in range(i):
            if (s - points[j]) ** ((q - 1) // 2) == -1:
                rows[i] |= 1 << j
                rows[j] |= 1 << i
    return [int(x) for x in modulus.list()], rows


def eighth_basis(rows, period):
    n = len(rows)
    assert n == 126 and 63 % period == 0
    lap = [row ^ ((row.bit_count() & 1) << i) for i, row in enumerate(rows)]
    jop = [row ^ combine(lap, row) for row in lap]
    full = (1 << n) - 1
    # The representative with even parity on each odd rotation orbit is unique.
    # Differences on each row of a period block span that entire subspace.
    basis = []
    for block in [0, 63]:
        columns = [sum(1 << (block + i) for i in range(r, 63, period))
                   for r in range(period)]
        basis.extend(c ^ columns[-1] for c in columns[:-1])
    images = [combine(jop, mask) for mask in basis]
    images = [image ^ full if image >> (n - 1) else image for image in images]
    return [combine(basis, x) for x in dependencies(images)]


def residue_action(value, period, frobenius):
    ans = 0
    for j in indices(value):
        block, i = divmod(j, period)
        if frobenius:
            sign = 1 - 2 * block
            pos = (1 - block) * period + (5 * i + 2 * sign) % period
        else:
            pos = block * period + (i + 1) % period
        ans |= 1 << pos
    return ans


def rotation_classes(basis, period):
    mask = (1 << period) - 1
    basis = [(b & mask) | (((b >> 63) & mask) << period) for b in basis]
    elems = [0]
    for b in basis:
        elems += [x ^ b for x in elems]
    reps, sizes = {}, {}
    for x in elems:
        if x in reps:
            continue
        orbit = [x]
        y = residue_action(x, period, False)
        while y != x:
            orbit.append(y)
            y = residue_action(y, period, False)
        rep = min(orbit)
        sizes[rep] = len(orbit)
        reps.update(dict.fromkeys(orbit, rep))
    assert len(reps) == len(elems) == 1 << len(basis)
    frob = {r: reps[residue_action(r, period, True)] for r in sizes}
    return sizes, frob


def expand(value, period):
    mask = (1 << period) - 1
    repeats = ((1 << 63) - 1) // mask
    return ((value & mask) * repeats) | ((value >> period) * repeats << 63)


def p_rank(mask, factors, field, ring):
    square = prod((factor for i, factor in enumerate(factors) if (mask >> i) & 1),
                  ring.one()) ** 2
    g = mask.bit_count() // 2 - 1
    # Frobenius-semilinear H^1(O) matrix, dual to inverse-semilinear Cartier.
    hw = matrix(field, g, g, [square[5 * j - i] if 0 <= 5 * j - i <= square.degree()
                             else field.zero() for i in range(1, g + 1)
                             for j in range(1, g + 1)])
    power = hw
    previous = g
    while True:
        rank = power.rank()
        if rank == previous:
            return int(rank)
        previous = rank
        power = hw * power.apply_map(lambda a: a ** 5)


def fixed_space_dimension(mask, graph):
    # D^2+D+I on the full permutation module has the same nullity as
    # on even vectors modulo the all-ones vector.
    places = list(indices(mask))
    columns = {}
    for i in places:
        row = graph[i] & mask
        columns[i] = row ^ ((row.bit_count() % 2) << i)
    test = []
    for i in places:
        image = (1 << i) ^ columns[i]
        for j in indices(columns[i]):
            image ^= columns[j]
        test.append(image)
    return len(dependencies(test))


def check():
    modulus, graph = sign_graph()
    spaces = {m: eighth_basis(graph, m) for m in (3, 7, 9, 21, 63)}
    assert [len(spaces[m]) for m in (3, 7, 9, 21, 63)] == [4, 6, 16, 10, 22]
    assert len(dependencies(spaces[7] + spaces[9])) == 0
    sizes7, frob7 = rotation_classes(spaces[7], 7)
    sizes9, frob9 = rotation_classes(spaces[9], 9)
    base = PolynomialRing(GF(5), "t")
    field = GF(5**18, "z", modulus=base(modulus))
    ring = PolynomialRing(field, "x")
    x, z = ring.gen(), field.gen()
    factors = [x - z**(sign + 3*i) for sign in (1, -1) for i in range(63)]
    assert prod(factors) == x**126 + x**63 + 1
    full = (1 << 126) - 1
    assert p_rank(full, factors, field, ring) == 62
    bolza = [x - a for a in range(5)] + [ring.one()]
    assert p_rank(63, bolza, field, ring) == 0

    seen = set()
    reasons = Counter()
    classes = 0
    for u in sorted(sizes7):
        for v in sorted(sizes9):
            if (u, v) in seen:
                continue
            i, j = u, v
            length = 0
            while (i, j) not in seen:
                seen.add((i, j))
                length += 1
                i, j = frob7[i], frob9[j]
            assert (i, j) == (u, v)
            classes += length * sizes7[u] * sizes9[v]
            small = expand(u, 7) ^ expand(v, 9)
            large = full ^ small
            if small.bit_count() > large.bit_count():
                small, large = large, small
            if not small:
                reasons["trivial class"] += 1
                continue
            g = small.bit_count() // 2 - 1
            first = g - p_rank(small, factors, field, ring)
            if first == 0:
                reasons["first part ordinary"] += 1
                continue
            second = 61 - g - p_rank(large, factors, field, ring)
            if second == 0:
                reasons["second part ordinary"] += 1
                continue
            if min(fixed_space_dimension(m, graph) for m in (small, large)) == 0:
                reasons["missing Frobenius eigenspace"] += 1
                continue
            assert first + second < 3, (hex(small), first, second)
            reasons["total p-rank deficit below three"] += 1
    assert classes == 2**22
    assert reasons == {"trivial class": 1, "first part ordinary": 4423,
                       "second part ordinary": 9, "missing Frobenius eigenspace": 2,
                       "total p-rank deficit below three": 1}
    print(classes, "classes in", sum(reasons.values()), "orbits")
    for label, count in reasons.items():
        print(f"{label}: {count}")


if __name__ == "__main__":
    check()
