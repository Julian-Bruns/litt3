# Models for the normalized wild signatures

Use the [coprime genus-defect theorem](../../../Theorems/quotient_geometry/coprime_roquette_defects_bound_cored_span_degrees.md). The common orbicurve is rational with one wild mark and at most one other mark, which is tame. Write \(e\) for the full wild inertia order, \(N\) for the tame order with \(N=1\) if absent, \(k\) for the normalized degree, and \(b\) for the lower break when the wild group is cyclic of order five. Its proof reduces to the numerical genus-two equations on the normalized fibre counts. In the weak branch \(Q=5\), the equations \(2=3x-y\), \(5cx=Ny\) with \(c\mid4\) give the four corresponding entries in the [genus-two list](../../../Theorems/quotient_geometry/local_actions/genus_two_orbifold_bound_characteristic_five.md). The nonweak rows of the normalized proof give the other entries of that list, with the cyclic one-mark break-two entry already excluded.

For \(e=5c\), the degree-\(r\) Kummer map \(t=s^r\), with \(r=\gcd(c,N)\), gives a finite étale representable orbifold cover with local orders \(5c/r,N/r\). Indeed the completed fields at zero and infinity are the corresponding tame subextensions. The lower break \(b\) is unchanged because the wild subgroup is unchanged. For the cyclic order-five group, the resulting signatures are as follows.

| \(b\) | Original \((e,N;k)\) | Reduced \((e,N;k)\) |
|---|---|---|
| 1 | \((5,2;20),(10,4;40),(20,8;80)\) | \((5,2;20)\) |
| 1 | \((20,7;280)\) | \((20,7;280)\) |
| 2 | \((10,2;10),(20,4;20),(40,8;40)\) | \((5,1;5)\) |
| 2 | \((20,3;120),(40,6;240)\) | \((20,3;120)\) |
| 3 | \((10,1;20),(20,2;40),(30,3;60),(60,6;120)\) | \((10,1;20)\) |

These reduced signatures determine the whole orbicurve. Place the wild mark at infinity and the tame one at zero. Over the tame subfield \(z^c=1/t\), a reduced Artin–Schreier representative has leading term \(a z^{-b}\). All its negative exponents are congruent to \(b\bmod c\), since the cyclic tame factor acts on the cyclic wild quotient by a scalar in \(\mathbf F_5^\times\). For the two-mark reduced profiles this leaves only the leading term, which can be adjusted by scaling \(t\). The one-mark profiles with \(c=1,b=2\) and \(c=2,b=3\) have a possible linear term that is removed by translating \(t\). The [completed-local characterization](../../../Theorems/quotient_geometry/local_actions/completed_local_orbifold_rigidity.md) gives the isomorphism assertion. It also identifies the two remaining wild profiles, with wild group of order \(125\), as the full special and full projective unitary quotients of the Hermitian sextic. That sextic has an [étale degree-nine map to Bolza](../../../Theorems/examples/hermitian_genus_two_test.md).

## The cyclic wild models

For \((5,1;5)\) use the quotient of Bolza by the translations in \(x\), with coarse coordinate \(y\). For \((20,3;120)\) use \([B/\operatorname{SL}_2(\mathbf F_5)]\). The latter action is
\[
(x,y)\longmapsto
\left(\frac{a x+b}{c x+d},\,\frac{y}{(c x+d)^3}\right),\qquad ad-bc=1 .
\]
There are six Weierstrass points with stabilizers of order twenty and lower break two. Away from the branch set, an abscissa with a nontrivial stabilizer lies in \(\mathbf F_{25}\setminus\mathbf F_5\), where the nonsplit projective torus in \(\operatorname{PSL}_2(\mathbf F_5)\) has order three. The central involution exchanges the two points in each such fibre, so their stabilizer order is three. The forty resulting points form one tame orbit.

For \((10,1;20)\) use the [genus-four \(A_5\) quotient](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md). Its subgroup of order three acts freely, and the quotient is superspecial of genus two. Such a curve in characteristic five is Bolza by the [genus-two Cartier calculation](../../../Proofs/cartier_and_spin/cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md).

For \((20,7;280)\) use the Hermitian sextic \(H\) with an \(A_7\) subgroup of \(\operatorname{PSU}_3(\mathbf F_5)\), by [Montanucci–Zini, Theorem 2.1](https://backend.orbit.dtu.dk/ws/portalfiles/portal/216803560/JACO_Montanucci_Zini.pdf#page=4). A Sylow five group on \(H\) fixes one point. Its stabilizer there equals its order-twenty normalizer in \(A_7\), since the wild subgroup at a point is normal. This gives one orbit of length \(126\) with different exponent at least \(23\). The order-seven elements each fix three points by [Montanucci–Zini, Theorem 2.3(6)](https://backend.orbit.dtu.dk/ws/portalfiles/portal/216803560/JACO_Montanucci_Zini.pdf#page=5). A point with an order-seven stabilizer is tame, and its stabilizer is cyclic of order seven, since \(A_7\) has no larger cyclic subgroup containing this one. There are \(120\) Sylow seven groups and the orbit has \(360\) points. These two contributions exhaust Hurwitz, since \(126\cdot23+360\cdot6=2\cdot2520+18\). Thus the break is one and there are no other marks. A Sylow three group acts freely, and its degree-nine quotient is a superspecial genus-two curve, hence Bolza. Superspeciality of \(H\) also follows from the Fermat Dieudonné description since \(5\equiv-1\bmod6\).

For \((5,2;20)\) globalize the weak Artin–Schreier quotient of the coarse rational line, with its single simple pole. It gives a finite étale orbifold cover of degree five with five double marks in an affine \(\mathbf F_5\) coset and no other marks. Denote this marked line by \(\mathcal E\). The [once-marked elliptic comparison](../../../Proofs/quotient_geometry/one_marked_elliptic_atlases_and_bolza.md#two-elliptic-classes-on-a-common-source) gives a scheme atlas over \(\mathcal E\) with an étale Bolza map. For a degree bound, the involution of \(\mathcal E\) and the involution of the five-mark Bolza chart in that proof both give quotients with a once-marked \(j=1728\) elliptic double atlas. Pull back the degree-eight Bolza map along the elliptic double and then along the degree-two map from \(\mathcal E\) to its involution quotient. A connected component gives an atlas of degree at most sixteen over \(\mathcal E\). Its degree over the original weak orbicurve, including the Artin–Schreier cover and the initial Kummer map, is at most \(16\cdot5\cdot4=320\).

In the other cases the degrees over the original orbicurve are at most \(k\), including the unitary cases where the degree-nine Bolza quotient of the sextic is already an atlas. In all cases a connected component of the fibre product of the given endpoint atlas and the constructed scheme atlas has both projections finite étale. Composing with the atlas's Bolza map gives the claimed span.

[Statement](../../../Theorems/quotient_geometry/local_actions/coprime_wild_roquette_cores_lie_in_the_bolza_class.md)
