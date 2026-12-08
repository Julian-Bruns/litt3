# Proof by inertia at both branch values and equivariance of the positive span

The full Roquette quotient has two marked fibres, with inertia of orders \(E\) and \(L\). In its compact normalizer take the stabilizer of the marked set, or of the projective system. Each is open since the datum exists at a finite level. A projective intertwiner on a common étale level preserves the ordinary locus, by uniqueness of the intertwiner and the arithmetic trace test in the [private-prime proof](../../jacobians/private_ramified_primes_separate_quaternionic_frobenius_fields.md). A stabilizer of the set preserves the virtual discriminant-six lift. At every tower point its finite pointed subgroups have order dividing four or six by the [finite-inertia theorem](finite_inertia_on_virtual_witt_lifts.md). Act with either downstairs inertia group on the cosets of the stabilizer. The stabilizer of a coset is such a pointed subgroup for the corresponding translate. Its order divides both the downstairs inertia order and twelve. Each orbit length is consequently divisible by the corresponding quotient in the statement. Summing over the same coset set twice gives the least common multiple. For 125 the two divisors are 7,750 and 21. The core of a level carrying the original span and the fine system gives one smooth connected étale refinement carrying every translate with both legs. Distinct translates give independent projective factors by [projective Goursat](area_bounds_virtual_projective_systems_on_roquette_towers.md).

**The positive control.** Write \(h^2=2\), choose \(b=h\), and set \(G=x^5-x\). The actual source \(V\) has \(y^2=G,\ z^2=1+G^4\); its degree-two map to \(R_{25}\) uses \(x,w=yz\). Its degree-22 map to Bolza has abscissa
\[
 U=(xz-hx^5G)/(z-hG).
\]
The four supersingular Bolza points have abscissae \(\pm h\). Their inverse image on \(V\) has size 88. On the quotient with coordinates \(x,z\) it has 44 points with distinct finite abscissae, the roots of \(P=P_hP_{-h}\), up to a scalar, where
\[
 P_t=(x-t)^2(1+G^4)-h^2G^2(x^5-t)^2.
\]
Indeed at every root of \(P_t\), \(x\ne t\) and \(z=hG(x^5-t)/(x-t)\). The denominator of \(U\) cannot vanish there: simultaneous vanishing of numerator and denominator would give \(G=0=z\), incompatible with the equation. Squarefreeness and degree 44 are checked below; none of the abscissae is a zero of \(G\). The cardinality on the étale source accounts for the complete fibre. [Explicit étale maps](../../../Theorems/quotient_geometry/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md) · [Triangle and its four-point fibre](../displacing_one_exceptional_set_suffices_for_finite_point_avoidance.md)

The involution over \(R_{25}\) sends \(z\) to \(-z\) and fails to preserve this set since every abscissa specifies one sign and at most twenty have \(z=0\). Inside the normal geometric deck group of \(R_{25}\), the tower-set stabilizer is therefore exactly the index-two deck group of \(V\). The full stabilizer must normalize that subgroup, hence acts on \(V\) over automorphisms of \(R_{25}\). The base projectivities preserving this double are exactly \(\operatorname{PGL}_2(5)\). Indeed the double adjoins the square root of the branch subset \(\mathbf P^1(\mathbf F_5)\) in the 26 hyperelliptic branch points. Two such squareclasses agree after the hyperelliptic extension precisely when their subsets agree or are complements, by the quadratic kernel of restriction in squareclasses. The complement has size twenty. Stabilizing the six-point subline is equivalent to having coefficients in \(\mathbf F_5\), by evaluation on three points.

For \(A(x)=(ax+c)/(dx+e)\) represented over \(\mathbf F_5\), lifts send \(z\) to \(s z/(dx+e)^{10}\), \(s=\pm1\). Indeed the transformations of \(x^5-x\) and \(x^{25}-x\) have the same determinant numerator and denominator exponents six and 26 respectively. Each sign admits two lifts to \(V\), differing by simultaneous negation of \(y,w\). The following Sage certificate tests the projected divisor, then proves a rational function identity for every surviving base transformation. The two choices of \(h\) are conjugate over \(\mathbf F_5\).

```sage
from itertools import product
F.<u> = GF(25)
h = next(t for t in F if t^2 == 2)
A.<x> = F[]
G = x^5-x
S = 1+G^4
P = prod((x-t)^2*S-h^2*G^2*(x^5-t)^2 for t in [h,-h]).monic()
assert P.degree() == 44 and gcd(P,P.derivative()) == 1 and gcd(P,G) == 1
rows = []
for a,c,d,e in product(range(5), repeat=4):
    if (a*e-c*d)%5 == 0 or next(j for j in (a,c,d,e) if j) != 1:
        continue
    N,D = a*x+c,d*x+e
    if sum(P[j]*N^j*D^(44-j) for j in range(45)).monic() == P:
        rows.append((a,c,d,e))
assert rows == [(1,0,0,1),(1,0,0,4),(1,2,1,1),
                (1,2,4,4),(1,3,1,4),(1,3,4,1)]
K = A.fraction_field()
L.<T> = K[]
H.<z> = L.quotient(T^2-K(S))
X = H(K(x))
def abscissa(X,z):
    g = X^5-X
    return (X*z-h*X^5*g)/(z-h*g)
v = abscissa(X,z)
for (a,c,d,e),s in zip(rows,[1,-1,-1,1,1,-1]):
    assert all((a*t+c)^2 == 2*(d*t+e)^2 for t in [h,-h])
    v1 = abscissa((a*X+c)/(d*X+e),s*z/(d*X+e)^10)
    assert v1*(d*v+e) == a*v+c
```

For each of the six projectivities one sign thus works, and the opposite sign fails because their quotient changes the sign of \(z\) over the identity abscissa. Each of the twelve lifts to \(V\) carries the Bolza map to its composite with a Bolza automorphism: the abscissa identity determines the ordinate up to sign by the quadratic equation. Each such target automorphism preserves the unordered pair \(\{h,-h\}\). The stabilizer of this pair in \(\operatorname{PGL}_2(5)\) has order twelve (the normalizer of the nonsplit torus); its preimage of order 24 is exactly the deck group of the tame Bolza triangle atlas, as described in the cited construction. Forgetting quaternionic level and the two Atkin–Lehner isogenies identify the virtual projective Tate systems on the two pulls from the triangle. More explicitly, on a common fine refinement the two quaternionic structures above the same triangle point differ by level choices and the finitely many indicated quaternionic isogenies. These identify the rational Morita Tate modules projectively (inner changes of the quaternionic action do not affect this multiplicity representation). This applies also to the deck group of \(V\). Hence the set stabilizer and projective stabilizer coincide inside this normalizer. The full normalizer index of the deck group of \(V\) is \(2|\operatorname{Aut}(R_{25})|=62,400\). Dividing by twelve gives 5,200.
