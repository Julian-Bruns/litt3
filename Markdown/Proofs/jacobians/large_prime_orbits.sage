"""Exact Frobenius order checks for the mixed prime-support certificate."""
from itertools import combinations

base = GF(5)
R.<x> = PolynomialRing(base)
f = x^5+x^3+2*x+2
assert f.is_irreducible()

def point_count(field):
    ff = f.change_ring(field)
    return 1 + sum(1 if value == 0 else (2 if value.is_square() else 0)
                   for value in (ff(x0) for x0 in field))

assert (point_count(base), point_count(GF(25))) == (5,31)
Z.<T> = PolynomialRing(ZZ)
weil = T^4-T^3+3*T^2-5*T+25
assert weil[2] % 5
prime_orders = {
    79: 243438,
    131: 1115530,
    271: 1982934,
    311: 14991910,
    479: 54836638,
    491: 59065090,
    503: 127011020,
}
for ell, order in prime_orders.items():
    pell = weil.change_ring(GF(ell))
    assert pell.is_irreducible()
    E.<alpha> = GF(ell^4, modulus=pell)
    assert alpha^order == 1
    assert all(alpha^(order//r) != 1 for r in prime_divisors(order))
    S.<u> = PolynomialRing(Integers(ell^2))
    quotient = S.quotient(S(weil))
    delta = (quotient.gen()^order-1).lift()
    assert delta and all(ZZ(c)%ell==0 for c in delta.list())
    assert order.valuation(2)<=2
    assert all(value%ell for prime,value in prime_orders.items() if prime!=ell)

checks = 0
for k in range(1,len(prime_orders)+1):
    for sub in combinations(prime_orders,k):
        N = prod(sub)
        order = lcm(prime_orders[ell] for ell in sub)
        assert order//gcd(order,20)>4+6*N^2
        checks += 1
assert checks==127
print('Prime orders:',prime_orders)
print('Mixed-support inequalities:',checks)
