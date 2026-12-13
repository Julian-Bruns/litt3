# Proof by the divisor of the four differences

[Statement](../../Theorems/cartier_and_spin/all_generating_relations_of_length_six_by_curves_on_two_quadrics.md). Any relation as in the question is minimal. By [pair uniqueness](tango_pairs_and_five_term_relations_in_characteristic_three.md) four or fewer classes are independent. A relation on five could be subtracted after scaling so as to cancel at least three entries, leaving a shorter relation.

## Two triples

The [triple construction](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction) and pair uniqueness give the stated triples with
\[
            dt=(t-t^3)h,\qquad du=\epsilon(u-u^3)h .
\]
Their differences span \(1,t,u,t^2-\epsilon u^2\) times \(h\). Indeed the logarithmic derivatives in the frame \(h\) are \((-1-(t-j)^2)h\) and \(\epsilon(-1-(u-j)^2)h\). Minimality gives independence over the prime field, hence over the ground field by Cartier fixedness. The change to \(z,v\) gives the derivation of the table and \(zv=t^2-\epsilon u^2\). Differentiating the image equation proves the divisibility. The map to the normalization is separable by \(dt\ne0\).

Conversely for a nondegenerate invariant curve the derivation restricts to a nonzero derivation of its field. Neither displayed denominator can vanish identically, since then the derivation would kill both coordinates in the first case or one coordinate would be constant in the second. Similarly \(t,u\) are separating by their equations and nondegeneracy. The form \(h\) is the unique rational form dual to this derivation.

Regard the four forms as a rational homomorphism \(\mathcal O_Y(1,1)\to K_Y\), with coefficient \(h\) on the affine chart. Its poles there are at most simple by \(h=d\log(t^3-t)\), and require both denominators to vanish. At \(Z=1/z=0\) with \(v\) finite, \(zh\) equals \(dZ/(1-vZ^3)\) or \(dZ/(1-Z^2)\). The same check works with the roles reversed. At the corner put \(V=1/v\). The coefficient \(zvh\) is
\[
 \frac{dZ}{V-Z^3}=\frac{dV}{Z-V^3}
       \quad\text{or}\quad
 \frac{dZ}{V(1-Z^2)}=\frac{dV}{Z(1-V^2)}
\]
respectively. The smaller denominator order is \(\min(\operatorname{ord}Z,\operatorname{ord}V)\), giving the claimed bound on the pole. Away from all ten points the order is zero exactly when some chart coordinate has nonzero differential at the point. Indeed the two differentials are the coefficient times regular functions with no common zero there, by the chart formulas.

## The degree test

The homomorphism to \(K_Y(P)\) is now regular. It is an isomorphism exactly at the stated equality of degrees. A zero prevents generation on every separable pullback, since differentiation adds the effective different. A unit coefficient requires étaleness and a simple pole requires different equal to index. Such maps exist by [logarithmic pullback](../quotient_geometry/tame_covers/realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md).

After this pullback the triple order conditions follow as in the [six-class calculation](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#the-surface). Explicitly, at finite \(t,u\) the form \(h\) is a unit and the zeros of \(t-j,u-j\) have triple orders by regularity of their respective logarithmic forms \(d\log(t^3-t),d\log(u^3-u)\). At a pole of maximum order \(l\), the order of \(h\) is \(2l\) or \(2l-1\) by the equations and generation. In the first case all pole orders are multiples of three. In the second both orders are \(l\) and the leading squares cancel in \(t^2-\epsilon u^2\). For \(l>1\) the relative linear coefficients \(B,D\) of \(t,u\) in their Laurent expansions differ by generation. Comparing the next terms of \(dt/(t-t^3)\) and \(\epsilon\,du/(u-u^3)\) gives \((l-1)(B-D)=0\), so \(l\equiv1\bmod 3\). In all cases \(t\,dt,u\,du\) have triple orders. The triple construction gives the six classes. The displayed differences give distinctness, the relation and generation.

## Avoiding the ten points

The cofactor \((\partial F)/F\) has bidegrees at most \((2,2)\) and vanishes at the nine finite zeros. In the split case interpolate on the three by three grid. In the other case substitute \(v=z^3\) and use the nine roots of \(z^9-z\). The nine monomials become distinct degrees zero through eight. Thus \(\partial F=0\). Comparing degrees \(a+2\) in \(z\) and \(b+2\) in \(v\) gives divisibility by three. Nondegeneracy gives positivity. The chart calculation now proves the immersion test.

In the equal-sign case \(G\) is killed by \(\partial\) and is not a cube. Thus the constant field of the derivation is \(k(z^3,v^3,G)\), since the full extension over cubes has degree nine. Pulling \(F\) to the integral surface \(\pi:S\to Q\) defined by \(E^3=G\) therefore gives a cube. Here \(E\) is a fibre coordinate of \(\mathcal O(1,1)\), a constant times the fifth coordinate in the six-class model. The cube root is a regular section of \(\pi^*\mathcal O(m,n)\) by normality of this complete intersection with isolated singularities. The basis \(1,E,E^2\) of the finite algebra in local frames gives precisely the claimed expression.

On \(D\) the function \(G\) has zero differential by the nonzero restricted derivation, hence is a cube. Thus the reduced lift is birational to \(D\). Its multiplicity in \(\pi^*D\) is three by finite flatness and the unique point of the generic fibre. Consequently the cube root cuts out exactly that reduced lift. The surface has trivial dualizing line by adjunction. The lift misses its singularities, so adjunction gives arithmetic genus \(1+3mn\). Equality with the normalization genus forces \(2mn=m+n\), hence \(m=n=1\). Then the coefficient of \(E\) is a nonzero constant by integrality of \(D\), giving the smooth hyperplane section.
