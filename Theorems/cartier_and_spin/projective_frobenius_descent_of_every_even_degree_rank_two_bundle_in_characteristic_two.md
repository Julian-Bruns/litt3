# Projective Frobenius descent of every even-degree rank-two bundle in characteristic two

Let \(C\) be a smooth projective connected curve over an algebraically closed field of characteristic two. Use absolute Frobenius \(F\) to identify twists and write \(\theta=F_*\mathcal O_C/\mathcal O_C\), so \(\theta^2=\omega_C\).

For **every** rank-two bundle \(E\) of trivial determinant there is a rank-two bundle \(V\) with
\[
 E\simeq F^*V\otimes(\det V)^{-1},\qquad
 \deg V\equiv h^0(E\otimes\theta)\pmod2 .
\]
Thus every even-degree rank-two bundle descends projectively. More precisely, for \(E\) of trivial determinant there exists \(V_0\) of trivial determinant with \(F^*V_0\simeq E\) **if and only if** \(h^0(E\otimes\theta)\) is even. If \(E\) is stable or semistable, the corresponding property holds for the descents.

## Projective structures on curves

Take \(g(C)\ge2\). A level-\(e\) Frobenius-projective structure here means a rank-two bundle on the \(e\)-th twist with a line quotient of its Frobenius pullback whose local projective coordinate has nowhere vanishing derivative. We allow twisting by a line bundle. Equivalently use [orbits containing a local parameter at each point](../quotient_geometry/tame_covers/triple_ramification_by_elementary_modifications_in_characteristic_two.md#the-construction-at-higher-frobenius-levels), with \(q=2^e\).

* A level-two structure exists on every \(C\). A level-three structure exists **exactly when** the [a-number](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md) is even. This is also an existence criterion for a pencil with all nontrivial indices seven.
* On an ordinary curve there is a compatible sequence at every level, without changing the curve.
* In general, after one fixed finite étale change giving positive two-rank, a level-\(e\) structure exists on a connected étale cover of that level of degree at most \(2^{\max(0,e-2)}\). One can even require the defining bundle to have trivial determinant at the cost of at most one more doubling.

[Matching two such structures by ramified maps](../quotient_geometry/cubic_degree_bound_for_frobenius_matching_via_projective_structures.md) leaves the étale common-cover problem open.

[Proof](../../Proofs/cartier_and_spin/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md)
