"""Finite certifiers for points of 2-power residue degree and Jacobian order."""
from functools import lru_cache

integers.<U> = PolynomialRing(ZZ)
weil = U^4-U^3+3*U^2-5*U+25

@lru_cache(None)
def jacobian_order(extension_degree):
    return ZZ(weil.resultant(U^extension_degree-1))

def power_of_two(n):
    return n >= 1 and n == 2^ZZ(n).valuation(2)

def adjoining_root(field, pol):
    """Use one root of an irreducible polynomial and a specified embedding."""
    e = pol.degree()
    if e == 1:
        return field, field.hom([field.gen()],field), -pol[0]/pol[1]
    total_degree = field.degree()*e
    target = GF(5^total_degree, 'b', modulus='random')
    t_ring = PolynomialRing(target,'Z')
    alpha = t_ring(field.modulus()).roots(multiplicities=False)[0]
    emb = field.hom([alpha],target)
    pol_target = t_ring([emb(c) for c in pol.list()])
    root = pol_target.roots(multiplicities=False)[0]
    return target, emb, root

def extension_for_square(field,z):
    R = PolynomialRing(field,'r')
    roots = (R.gen()^2-z).roots(multiplicities=False)
    if roots:
        return field, field.hom([field.gen()],field), roots[0]
    return adjoining_root(field,R.gen()^2-z)

@lru_cache(None)
def curve_ring(field):
    R = PolynomialRing(field,'X')
    x = R.gen()
    f = x^5+x^3+2*x+2
    J = HyperellipticCurve(f).jacobian()(field)
    return R,f,J

def is_two_primary(field, coeffs_u, coeffs_v):
    R,f,J = curve_ring(field)
    u, v = R(coeffs_u), R(coeffs_v)
    point = J([u,v])
    exponent = 2^jacobian_order(field.degree()).valuation(2)
    return exponent * point == J(0)

def test_mumford_u(field, u_s, u_t, v0, v1, scalar_sq):
    """Test a direction v0+v1*x whose square is scaled by scalar_sq."""
    if scalar_sq == 0:
        return False
    E, emb, scale = extension_for_square(field, scalar_sq)
    return is_two_primary(E,[emb(u_t),-emb(u_s),1],[scale*emb(v0),scale*emb(v1)])

def bivariate_eval(poly, s_value, t_value, embed):
    return sum(embed(c)*s_value^i*t_value^j for (i,j),c in poly.dict().items())

def bivariate_2_power_points(K, p, q):
    """One representative of each orbit with both coordinate degrees 2-primary."""
    R = p.parent()
    s,t = R.gens()
    assert p and q and gcd(p,q).degree() == 0
    resultant = p.resultant(q,t)
    if not resultant:
        raise ValueError('projection had a common component')
    A = PolynomialRing(K,'s0')
    ut = A({i:c for (i,j),c in resultant.dict().items() if j == 0})
    for s_factor, mult in ut.factor():
        if not power_of_two(s_factor.degree()):
            continue
        F, emb1, s1 = adjoining_root(K,s_factor)
        B = PolynomialRing(F,'t0')
        sp = sum(emb1(c)*s1^i*B.gen()^j for (i,j),c in p.dict().items())
        sq = sum(emb1(c)*s1^i*B.gen()^j for (i,j),c in q.dict().items())
        common = gcd(sp,sq)
        assert common
        for t_factor, nmult in B(common).factor():
            if not power_of_two(t_factor.degree()):
                continue
            E, emb2, t2 = adjoining_root(F,t_factor)
            yield E, emb2*emb1, emb2(s1), t2
