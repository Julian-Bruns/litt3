# Covers of the normalized tame triangles

The [coprime genus-defect theorem](../../../Theorems/quotient_geometry/coprime_roquette_defects_bound_cored_span_degrees.md) gives \(\deg\omega_{\mathcal S}=2/k\) and requires each order to divide \(k\). The [genus-two signature list](../../../Theorems/quotient_geometry/local_actions/genus_two_orbifold_bound_characteristic_five.md) thus gives the sixteen triangles. In the proof, a map of marked lines or elliptic curves is finite étale in the orbifold sense when a target weight is the local degree times the source weight at every point.

## The triangles with ninth-order inertia

Let \(\mathcal T=(3,3,9)\), placing the order-nine mark at infinity and the others at zero and one. Taking \(t=s^3\) ramified at zero and infinity gives a degree-three étale map from the line with four marks of order three at \(\infty,1,\zeta,\zeta^2\), where \(\zeta\) is a primitive cube root of unity.

After normalizing three marks to \(0,1,\infty\), the fourth is \(\lambda=1+\zeta\), with \(\lambda^2-\lambda+1=0\). Take the cyclic cubic atlas \(E:v^3=t(t-1)\) of the three indicated marks. For the four-mark orbicurve it retains three marks of order three, the three points over \(t=\lambda\). Put \(Y=2t-1\) and \(X=\sqrt[3]{4}\,v\), so \(E:Y^2=X^3+1\). All three marked points have \(X^3=1\) and \(Y^2=2\). They have order three, since the doubling formula gives \(x(2P)=x(P)\) and \(2P=-P\). The three points are an orbit of the rotation \(\rho:(X,Y)\mapsto(\zeta X,Y)\). Since \((\rho-1)^2=-3\rho\), the differences of these three points belong to the order-three kernel of \(\rho-1\). Thus they form one coset of that kernel. The étale isogeny \(\rho-1\), followed by an origin translation, gives a degree-three étale map of marked elliptic curves to the once-marked supersingular elliptic curve of weight three.

That once-marked curve has an [étale Bolza level of atlas degree \(54\)](../../../Theorems/quotient_geometry/tame_covers/one_triple_elliptic_fibre_on_an_etale_bolza_level.md). Pull back this level along the isogeny and take a connected component. Its degree over the three-marked elliptic chart is at most \(54\), so it gives a Bolza level over \(\mathcal T\) of degree at most \(54\cdot3\cdot3=486\).

The triangle \(\mathcal T\) also maps to \((2,3,18)\) by the quotient interchanging its equal marks. It maps to \((2,3,9)\) by the degree-four intermediate quotient of the tetrahedral action of \(A_4\subset\operatorname{PSL}_2(\mathbf F_5)\) on a rational line. Indeed \(A_4\) has quotient of signature \((2,3,3)\), since the three involutions each fix two points and the four cyclic order-three subgroups each fix two points. Take the intermediate rational quotient by a cyclic subgroup of order three. Its three coarse fibre types are \((2,2),(3,1),(3,1)\) by the action of \(A_4\) on four cosets. Raising the target weight of the last mark to nine yields the source weights \(3,3,9\). The larger of the two resulting atlas bounds is \(486\cdot4=1944\).

## The other triangles with Bolza atlases

The following comparisons give the other twelve signatures. A triangle \((a,b,b)\) maps étale by the equal-mark involution to \((2,2a,b)\). For pullback along such a map the degree of a scheme atlas over the source is at most its original degree over the target.

| Signatures | Construction |
|---|---|
| \((2,4,6),(3,4,4),(2,6,6),(3,6,6)\) | The [degree-twenty-four Bolza atlas](../displacing_one_exceptional_set_suffices_for_finite_point_avoidance.md#the-quaternionic-and-bolza-maps) of \((2,4,6)\), and successive equal-mark involutions to it |
| \((2,3,12),(3,3,6)\) | The once-marked supersingular elliptic curve of weight two, followed by its order-six quotient. The [Bolza atlas](../../../Theorems/quotient_geometry/one_marked_elliptic_atlases_and_bolza.md) has degree four over the elliptic chart. The equal-mark involution treats \((3,3,6)\) |
| \((2,4,8)\) | The once-marked ordinary \(j=1728\) elliptic curve of weight two, followed by its order-four quotient. The [ordinary elliptic comparison](../../../Proofs/quotient_geometry/one_marked_elliptic_atlases_and_bolza.md#two-elliptic-classes-on-a-common-source) gives a Bolza level of atlas degree at most eight over it |
| \((2,3,8),(3,3,4)\) | The preimage of \(S_4\subset\operatorname{PGL}_2(\mathbf F_5)\) in \(\operatorname{Aut}(B)\), and the equal-mark involution from \((3,3,4)\) |
| \((2,8,8),(4,4,4)\) | The order-eight scaling subgroup and the quaternion subgroup of \(\operatorname{SL}_2(\mathbf F_5)\) acting on \(B\) |
| \((2,3,7)\) | The [Klein quartic atlas and its Bolza level](../../../Theorems/quotient_geometry/tame_covers/one_triple_elliptic_fibre_on_an_etale_bolza_level.md), of degrees \(168\) and \(9\) in succession |

For the order-forty-eight preimage of \(S_4\), the projective stabilizer at each of the six Weierstrass abscissae has order at most four, since it is prime to five and lies in the order-twenty affine stabilizer. Thus all six abscissae form one orbit and the lifted inertia is order eight. The quotient area \(1/24\) forces the other two weights to be two and three. For scaling by \(x\mapsto \xi^2 x,y\mapsto\xi y\), \(\xi\) of order eight, the two full-inertia points and the remaining Weierstrass orbit give weights eight, eight, and two. The projective quaternion group is Klein four and each of its involutions is split over \(\mathbf F_5\), fixing two distinct Weierstrass abscissae. These fixed pairs are disjoint because a tame subgroup of an affine point stabilizer is cyclic. Thus its lifted inertia gives three weights four. Hurwitz exhausts the differents in both order-eight cases.

## The signature \((2,4,12)\)

Put its orders four, twelve, and two at \(0,\infty,1\), respectively. The quadratic power map gives a rational cover with weights \((2,6,2,2)\) at \(0,\infty,1,-1\). Its elliptic double branched at all four points has \(j=1728\), and the order-six point leaves one mark of order three. The resulting once-marked elliptic curve has atlas \(C_*\) of degree three by the equations
\[
E:\quad Y^2=(X^2-4)X,\qquad
X=x^3-3x,\qquad Y=(x^2-1)y .
\]
The equation follows from \((x^3-3x)^2-4=(x^2-4)(x^2-1)^2\). The unique point over the elliptic origin has index three, accounting for the whole different. The composite \(C_*\to(2,4,12)\) has degree twelve.

In every case take a connected component of the fibre product of the chosen scheme atlas and the actual Roquette endpoint over the triangle. Its projection to that endpoint is finite étale of degree bounded by the chosen atlas degree. Its other projection, followed by the Bolza map when available, supplies the second finite étale leg.

[Statement](../../../Theorems/quotient_geometry/local_actions/tame_triangle_roquette_cores_reduce_to_two_genus_two_classes.md)
