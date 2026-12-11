# Genus-two atlases of the remaining tame signatures

The [normalized signatures](../../../Theorems/quotient_geometry/coprime_roquette_defects_bound_cored_span_degrees.md) and the [genus-two list](../../../Theorems/quotient_geometry/local_actions/genus_two_orbifold_bound_characteristic_five.md) give the eight tame signatures with at least four marks. For five of them the construction is an abelian cover of the rational coarse curve.

| Weights | Group | Local generators in additive notation |
|---|---|---|
| \((2,2,2,2,2,2)\) | \(C_2\) | Six copies of \(1\) |
| \((3,3,3,3)\) | \(C_3\) | \(1,1,2,2\) |
| \((2,2,2,2,2)\) | \(C_2\times C_2\) | \(u,u,u,v,u+v\) for independent \(u,v\) |
| \((2,2,4,4)\) | \(C_4\) | \(2,2,1,3\) |
| \((2,2,3,3)\) | \(C_6\) | \(3,3,2,4\) |

The local generators sum to zero and generate the indicated group. Kummer equations, one for each cyclic coordinate, give the connected cover for arbitrary distinct marked points. Its ramification is exactly the indicated weights, so it is an étale scheme atlas. Its degree is \(k\) in each row and its genus is two by Hurwitz.

For \((2,2,2,3)\), first take the rational double cover branched at two of the order-two marks. This leaves an orbifold of signature \((2,2,3,3)\), so the cyclic degree-six construction gives a degree-twelve atlas of the original core.

For \((2,2,2,4)\) and \((2,2,2,6)\), take the elliptic double cover branched at all four marks. The elliptic chart has one mark of order two or three, respectively. In the first case the [uniform elliptic double-fibre construction](../../../Theorems/quotient_geometry/one_marked_elliptic_atlases_and_bolza.md) gives a degree-four genus-two atlas over that chart, and hence degree eight over the core.

For the order-three mark, translate it to the elliptic origin and write
\[
E:\quad Y^2=(X^2-4)(X-\lambda),\qquad \lambda\ne\pm2 .
\]
Every elliptic curve in characteristic five admits this form by an affine change of its two-torsion abscissae and scaling the ordinate. Then
\[
C:\quad y^2=(x^2-4)(x^3-3x-\lambda),\qquad
X=x^3-3x,\quad Y=(x^2-1)y
\]
gives a separating degree-three map. The equation follows from
\((x^3-3x)^2-4=(x^2-4)(x^2-1)^2\). The five roots of the branch polynomial are distinct because \(\lambda\ne\pm2\). The unique point at infinity has index three, accounting for the whole different. Thus \(C\) is a degree-six atlas of the original core.

The [wild comparison](../../../Theorems/quotient_geometry/local_actions/coprime_wild_roquette_cores_lie_in_the_bolza_class.md) and the [triangle comparison](../../../Theorems/quotient_geometry/local_actions/tame_triangle_roquette_cores_reduce_to_two_genus_two_classes.md) supply the remaining cases. For the eight signatures above, choose a connected component of the fibre product of the genus-two atlas and each actual Roquette atlas over the core. Both projections are finite étale and the degree over the Roquette curve is at most \(k\). The two components used for the two endpoints may differ.

[Statement](../../../Theorems/quotient_geometry/local_actions/coprime_roquette_cores_reduce_to_bounded_genus_two_spans.md)
