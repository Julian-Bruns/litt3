# A common wild quotient for the Klein quartic, Fermat seven and an ordinary genus-two curve

Over an algebraically closed field of characteristic two the following curves share a common finite étale cover. In fact each is a [curve atlas](../../../Definitions/orbifolds.md) of the **same** quotient of the line.

| Curve | Model | Degree to the quotient |
|---|---|---|
| Ordinary genus two \(H\) | \(y^2+y=t+1/t+1/(t+1)\) | 84 |
| Ordinary Klein quartic \(B\) | \((X^2+XY+Y^2)^2+Z^4+(X^2+XY+Y^2)Z^2+XY(X+Y)Z=0\) | 168 |
| Genus three of two-rank zero \(C_7\) | \(u^7=t(t+1)\) | 168 |
| Fermat seven | \(u^7+v^7=1\) | 1176 |

The quotient is \([B/\mathrm{GL}_3(\mathbf F_2)]\). Its coarse coordinate \(R\) has two branch values, zero with tame index seven and infinity with \(A_4\) inertia and completed field
\[
                        T^3=R,\qquad w^4+w=T.
\]
On \(H\) use \(R=(I+1)^7/I^4\), \(I=(t^2+t+1)^3/(t^2+t)^2\). A single genus-29 source has étale maps of degrees \(28,14,14,2\) to the four curves in table order.

For **any** smooth projective connected hyperbolic \(Y\), sharing a cover with this class is equivalent to either requirement on some connected finite étale level over \(Y\).

* A separating map to the line with exactly the two stated completed fields on every sheet and no further ramification.
* A map to the line ramified only over \(0,1,\infty\) with index seven on **every** sheet there.

The second condition is stronger than [having all nontrivial indices seven](../../cartier_and_spin/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md). The first also admits a [test by a sextic differential](../../cartier_and_spin/a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md).

[Proof](../../../Proofs/quotient_geometry/tame_covers/a_common_wild_quotient_for_the_klein_quartic_fermat_seven_and_an_ordinary_genus_two_curve.md)
