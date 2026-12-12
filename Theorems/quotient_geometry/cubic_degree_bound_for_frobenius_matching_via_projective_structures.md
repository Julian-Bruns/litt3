# Cubic degree bound for Frobenius matching via projective structures

Let \(X,Y\) be smooth projective connected hyperbolic curves over an algebraically closed field of **odd** characteristic \(p\). Put \(q=p^e>1\), \(a=g_X-1,\ b=g_Y-1\).

There is a smooth projective connected common source with finite separable projections of degrees
\[
 d_X\le 2(pq)^3 b,\qquad d_Y\le 2(pq)^3 a
\]
whose [Frobenius algebras agree at \(q\)](frobenius_algebras_and_the_degree_cost_of_matched_ramification.md). One can specify a [level-\(e\) Frobenius-projective structure](tame_covers/triple_ramification_by_elementary_modifications_in_characteristic_two.md#the-construction-at-higher-frobenius-levels) on each endpoint. The two rational orbits agree after pullback to the source, and the change of charts is an **integral** projectivity over local \(q\)-th powers everywhere. Equivalently in local projective parameters \(x,y\) their pullbacks satisfy
\[
 A^q+B^q x+C^q y+D^q xy=0,\qquad AD-BC\text{ a unit}
\]
with regular coefficients. This imposes more than matching rational orbits.

The [construction for arbitrary characteristic](matching_frobenius_algebras_at_any_fixed_level_by_complete_intersections.md) uses a variety of dimension \(q+1\) for a pair. Here the extra structures allow a single four-dimensional incidence variety regardless of \(q\). Its three cutting equations give the cubic bound. It remains far above the scale \(d_Xd_Y+d_X a<q\) that would ensure an étale pair.

## Characteristic two

If both endpoints have level-\(e\) structures with even-degree defining bundles the same construction works, replacing \(p\) by \(8\) in the bound. In particular the degree growth is cubic on ordinary endpoints. For arbitrary endpoints in characteristic two it is **at most quintic** for fixed \(X,Y\) as \(q\) grows. Indeed the [projective descent theorem](../cartier_and_spin/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md) gives étale levels of respective degrees \(h_X,h_Y=O(q)\) carrying the required structures. Apply the construction there, then compose with the étale projections. The bound on the first degree is \(2(8q)^3 h_X h_Y b\) and likewise on the second with \(a\). The algebras at \(q\) stay matched.

[Proof](../../Proofs/quotient_geometry/cubic_degree_bound_for_frobenius_matching_via_projective_structures.md)
