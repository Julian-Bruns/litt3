"""Check the Weil field of the degree-107 branch polynomial over F_5.

Run with sage -python genus_53_weil_field_check.py.
"""
from sage.all import GF, PolynomialRing, ZZ, pari


def check():
    finite = PolynomialRing(GF(5), "x")
    x = finite.gen()
    small = finite([1, 2, 3, 2, 4, 2, 3, 3, 1, 3, 1, 4, 4, 4, 3, 3, 4, 4, 1])
    large, remainder = (x**125 - x).quo_rem(small)
    assert not remainder and large.degree() == 107 and large.is_squarefree()
    ring = PolynomialRing(ZZ, "T")
    t = ring.gen()
    weil = ring(list(reversed(list(pari(large).hyperellcharpoly().Vec()))))
    assert weil.degree() == 106 and weil.leading_coefficient() == 1
    trace = ring.zero()
    remainder = weil
    for i in range(53, -1, -1):
        coefficient = remainder[53+i]
        trace += coefficient * t**i
        remainder -= coefficient * t**(53-i) * (t*t + 5)**i
    assert not remainder and trace.degree() == 53 and trace.is_irreducible()
    rank = max(i for i in range(107) if weil[106-i] % 5)
    assert rank == 45
    at83 = trace.change_ring(GF(83))
    assert at83.is_squarefree()
    assert sorted(k.degree() for k, _ in at83.factor()) == [2, 3, 9, 39]
    at31 = trace.change_ring(GF(31))
    assert at31.is_squarefree()
    signs = {int(v): 1 if (v*v-20).is_square() else -1 for v, _ in at31.roots()}
    assert signs == {18: 1, 17: -1, 4: -1}
    assert at31.resultant(at31.parent().gen()**2 - 20)
    print("genus 53; 5-rank 45; irreducible real trace polynomial of degree 53")
    print("at 83: 2, 3, 9, 39; at 31:", signs)


if __name__ == "__main__":
    check()
