"""Verify the Klein Hessian, its quotient signature, and the degree-nine triangle map."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json
from pathlib import Path
import sys

from sage.all import GF, PolynomialRing, matrix


def main():
    k = GF(25, name="a", modulus=[2, 1, 1])
    a = k.gen()
    plane = PolynomialRing(k, names=("x", "y", "z"))
    x, y, z = plane.gens()
    klein = x**3*y + y**3*z + z**3*x
    sextic = x*y**5 + y*z**5 + z*x**5
    hessian = matrix(plane, [[klein.derivative(u).derivative(v) for v in plane.gens()]
                             for u in plane.gens()])
    assert hessian.det() == -54*sextic
    omega = k.multiplicative_generator()**8
    assert omega.multiplicative_order() == 3
    transform = [x+y+z, x+omega*y+omega**2*z, x+omega**2*y+omega*z]
    diagonal = sextic(*transform)
    pure_powers = [(6, 0, 0), (0, 6, 0), (0, 0, 6)]
    coefficients = {tuple(exponents): c for exponents, c in diagonal.dict().items()}
    assert set(coefficients) == set(pure_powers)
    signatures = []
    for triple in combinations_with_replacement((2, 3, 4, 7), 3):
        if 1 - sum(Fraction(1, n) for n in triple) == Fraction(18, 168):
            signatures.append(list(triple))
    assert signatures == [[2, 4, 7]]

    ring = PolynomialRing(k, "t")
    t = ring.gen()
    num = 27*t*(t-1)*(49*t-31-13*a)**7
    den = 49*(7203*t**3 + (9947*a-5831)*t**2 - (9947*a+2009)*t + 275-87*a)**3
    assert num.gcd(den) == 1 and max(num.degree(), den.degree()) == 9
    fibres = []
    for polynomial in (num, num-den, den):
        orders = [int(e) for factor, e in polynomial.factor() for _ in range(factor.degree())]
        if polynomial.degree() < 9:
            orders.append(int(9-polynomial.degree()))
        fibres.append(sorted(orders))
    assert fibres == [[1, 1, 7], [1, 2, 2, 2, 2], [3, 3, 3]]
    assert sum(e-1 for fibre in fibres for e in fibre) == 16
    # Trace-two lifts of nonidentity projective unipotents in SL_2(F_7).
    unipotents = [(u,v,w,t) for u,v,w,t in product(range(7), repeat=4)
                  if (u+t)%7 == 2 and (u*t-v*w)%7 == 1 and (u,v,w,t) != (1,0,0,1)]
    count = sum((u*r+v*k+w*s+t*h)%7 == 0
                for u,v,w,t in unipotents for r,s,k,h in unipotents)
    assert len(unipotents) == 48 and count == 336
    result = {"trace_zero_unipotent_pairs_in_PSL2_7": count, "field": "F5[a]/(a^2+a+2)", "diagonal_Hessian_coefficients":
              [str(coefficients[monomial]) for monomial in pure_powers],
              "Hermitian_quotient_signature": signatures[0], "degree_nine_fibres": fibres}
    output = json.dumps(result, indent=2) + "\n"
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(output)
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
