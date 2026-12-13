"""Exact theta membership and the boundary of the degree-two Mumford chart."""
def residue_block(poly, residue):
    ring = poly.parent()
    return ring([poly[j] for j in range(residue, poly.degree() + 1, 5)])

def on_theta(f, u, v):
    """Test locally exact differentials with vanishing divisor at least 5D."""
    ring = f.parent()
    x = ring.gen()
    field = ring.base_ring()
    degree = u.degree()
    max_a = (2 + 5*degree)//2
    max_b = (2 + 5*degree-5)//2
    columns = []
    branch = gcd(u, f)
    unramified = u // branch
    for a, b in [(x^j,ring(0)) for j in range(max_a+1)] + [(ring(0),x^j) for j in range(max_b+1)]:
        numerator = a*f^2
        shape = [numerator[j] for j in range(4, max_a+11, 5)]
        if branch.degree() > 0:
            rem_a = a % branch^3
            rem_b = b % branch^2
            shape += [rem_a[j] for j in range(3*branch.degree())]
            shape += [rem_b[j] for j in range(2*branch.degree())]
        if unramified.degree() > 0:
            modulus = unramified^5
            rem = (numerator+b*v^5) % modulus
            shape += [rem[j] for j in range(modulus.degree())]
        columns.append(shape)
    constraint = matrix(field, columns).transpose()
    return constraint.rank() < constraint.ncols()

def boundary_polynomials(f):
    """Give finite residue candidates with a Weierstrass point in D."""
    ring = f.parent()
    x = ring.gen()
    candidates = []
    for branch in [None] + [root for root, multiplicity in f.roots()]:
        # None is the chart D=P+infinity, written as a single point.
        if branch is None:
            cols = [(x^j, ring(0)) for j in range(4)] + [(ring(0), x^j) for j in range(2)]
            cap = 13
        else:
            cols = [((x-branch)^3*x^j, ring(0)) for j in range(4)]
            cols += [(ring(0), (x-branch)^2*x^j) for j in range(2)]
            cap = 16
        constraints = []
        for a,b in cols:
            numerator = a*f^2
            constraints.append([numerator[j] for j in range(4,cap+1,5)] +
                               [residue_block(numerator, i)+b[i] for i in range(4)])
        mat = matrix(ring,constraints).transpose()
        pol = gcd(mat.minors(6))
        assert pol
        candidates.append((branch,pol.monic()))
    return candidates

def boundary_divisors(f, branch, residue_root):
    """Recover possible points once a boundary-polynomial root is given."""
    ring = f.parent()
    x = ring.gen()
    field = ring.base_ring()
    # The boundary matrix uses t=z^5, with b scaled by the nonzero y(z)^5.
    z = field(residue_root).frobenius(-1)
    if f(z) == 0:
        return []
    V = [(y, mult) for y, mult in (x^2-f(z)).roots()]
    result = []
    for value, _ in V:
        if branch is None:
            u, v = x-z, ring(value)
        else:
            a = field(branch)
            u, v = (x-a)*(x-z), value*(x-a)/(z-a)
        if on_theta(f,u,v):
            result.append((u,v))
    return result
