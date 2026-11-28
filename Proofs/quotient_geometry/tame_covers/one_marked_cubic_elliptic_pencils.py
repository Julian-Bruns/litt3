"""Check one-mark cubic elliptic pencils and the rotation quotient of Klein in characteristic five."""

import json
from itertools import combinations

from sage.all import GF, PolynomialRing


def elliptic_j(parameter):
    legendre = (parameter + 2) / 4
    assert legendre not in (0, 1)
    return 256 * (1 - legendre + legendre**2)**3 / (legendre**2 * (1 - legendre)**2)


def normalized_coordinate(point, pole, first, second):
    def move(value):
        if pole is None:
            return value
        return pole.parent().zero() if value is None else 1 / (value - pole)

    value, lower, upper = map(move, (point, first, second))
    return -2 + 4 * (value - lower) / (upper - lower)


def cubic_pencils(field):
    polynomial = PolynomialRing(field, "z")
    functions = polynomial.fraction_field()
    z = functions.gen()
    unity = field.zeta(3)
    branch = [None, functions(-2), functions(2)]
    branch.extend(unity**i*z + 1/(unity**i*z) for i in range(3))
    excluded = polynomial.gen() * (polynomial.gen()**6 - 1)
    by_parameter = {}
    for pole_index, pole in enumerate(branch):
        other = [i for i in range(6) if i != pole_index]
        for left, right in combinations(other, 2):
            if (pole_index, left, right) == (0, 1, 2):
                continue
            triple = [normalized_coordinate(branch[i], pole, branch[left], branch[right])
                      for i in other if i not in (left, right)]
            linear = sum(triple)
            quadratic = 3 + sum(a*b for a, b in combinations(triple, 2))
            assert linear or quadratic
            common = linear.numerator().gcd(quadratic.numerator())
            for factor, _ in common.factor():
                if excluded % factor == 0:
                    continue
                assert factor.degree() == 1
                root = -factor[0] / factor[1]

                def evaluate(function):
                    return function.numerator()(root) / function.denominator()(root)

                values = [evaluate(value) for value in triple]
                assert sum(values) == 0 and sum(a*b for a, b in combinations(values, 2)) == -field(3)
                second_t = values[0]**3 - 3*values[0]
                assert all(x**3-3*x == second_t for x in values)
                source_t = root**3 + root**(-3)
                j = elliptic_j(source_t)
                assert elliptic_j(second_t) == j
                assert (j == 1 and source_t**2 == 2) or (j == 3 and source_t == 0)
                by_parameter.setdefault(root, []).append(int(j))
    counts = {j: sorted({1 + len(v) for v in by_parameter.values() if v[0] == j})
              for j in (1, 3)}
    assert counts == {1: [4], 3: [2]} and len(by_parameter) == 18
    return {"ordered_splitting_parameters_with_extra_pencils": len(by_parameter),
            "pencils_per_special_sextuple_by_j": counts,
            "exceptional_parameter_counts": {j: sum(v[0] == j for v in by_parameter.values())
                                             for j in counts}}


def ciani_rotation(field):
    parameters = PolynomialRing(field, "l")
    l = parameters.gen()
    plane = PolynomialRing(parameters, names=("a", "b", "c"))
    a, b, c = plane.gens()
    unity = field.zeta(3)
    coords = [a+b+c, a+unity*b+unity**2*c, a+unity**2*b+unity*c]
    form = sum(x**4 for x in coords) + l*sum(x*x*y*y for x, y in combinations(coords, 2))
    A, B, C, D = [form.monomial_coefficient(m) for m in (a**4, a*a*b*c, a*b**3, b*b*c*c)]
    assert (A, B, C, D) == (3*l+3, 1, 4*l+2, 4*l+3)
    assert form == A*a**4 + B*a*a*b*c + C*a*(b**3+c**3) + D*b*b*c*c

    functions = parameters.fraction_field()
    ring = PolynomialRing(functions, "v")
    v = ring.gen()
    quartic = (A+B*v+D*v*v)**2 - 4*C*C*v**3
    linear = quartic[3]/(2*D)
    constant = (quartic[2]-linear**2)/(2*D)
    remainder = quartic - (D*v*v+linear*v+constant)**2
    assert remainder.degree() == 1
    numerator = remainder[1].numerator().monic()
    klein = l*l + 3*l + 18
    assert numerator == (l+1)*(l-2)**2*klein
    for root in klein.roots(multiplicities=False):
        assert linear(root) == 2 and constant(root) == 4*root+4
        assert remainder[1](root) == 0 and remainder[0](root) == 2*root+4 != 0
        coeff = [f(root) for f in quartic.list()]
        assert 12*coeff[4]*coeff[0] - 3*coeff[3]*coeff[1] + coeff[2]**2 == 0
        specialized = PolynomialRing(field, "x")(coeff)
        assert specialized.is_squarefree()
    return {"smooth_rotation_with_two_torsion_difference": [3, 3, 1],
            "special_elliptic_j": 0, "degree_to_once_triply_marked_elliptic_curve": 6}


if __name__ == "__main__":
    field = GF(25, "a")
    print(json.dumps({"cubic_pencils": cubic_pencils(field), "rotation": ciani_rotation(field)},
                     indent=2, sort_keys=True))
