# A gap for complete families of saturated sublines of Frobenius pencils

Let \(C\) be smooth projective connected of genus \(b_C+1\ge2\) over an algebraically closed field of positive characteristic. Use a [rank-two Frobenius pencil](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) \(F^*G\to L\) with independent first jets, for relative Frobenius of degree \(q\).

Take a nonconstant family parametrized by a smooth projective connected curve \(Z\), mapping to the [scheme \(I_t(G)\)](dimensions_and_maximal_lines_for_vector_bundles_on_curves.md), with **all** line maps saturated. Write \(r=\deg L-qt\), the degree of the adjoint zero divisor on \(C\). Let \(h\) be the degree of the map \(Z\to\mathbf P(G_x)\) giving the value of the subline at a point \(x\) of the Frobenius twist.

* \(h\) is independent of \(x\), \(h\ge3,\ r>0\), and \(g_Z\ge2\).
* The adjoint zero curve \(R\subset C\times Z\) is finite étale of degree \(r\) over \(Z\) and finite of degree \(h\) over \(C\). Put
  \[
                 c=\frac{r(g_Z-1)}{g_C-1}.
  \]
  Then \(c\) is at least the sum of the separable degrees of the components over \(C\). In particular
  \[
                   \boxed{c=1\quad\text{or}\quad c\ge2 .}
  \]
  In the first case \(h=p^a\) and a twist of \(R\to Z\) gives a finite étale map \(C\to Z^{(a)}\) of degree \(r\), where the twist is by the \(a\)-fold field Frobenius.

The [description by curves of pencils](curves_of_pencils_and_their_first_unstable_frobenius_pullback.md) recovers an étale map even without a bound on \(c\).

## The plane of exact forms in characteristic three

Now use \(G=B_{1,C}\), \(L=K_C,\ q=3\). A family gives exact classes with reduced remainders of degree \(r=2b_C-3t\).

At \(c=1\), every class in the family descends along \(C\to Z^{(a)}\) to one with **one** point of remainder. The target satisfies the [moving single-remainder condition](../cartier_and_spin/a_moving_single_remainder_and_the_last_nonzero_cartier_power.md). Conversely a finite étale map to any such target gives a family of cost \(c=1\).

The infimum of \(c\) over all these families for \(B_1\) on all connected finite étale levels \(C\to X\) is a common-cover invariant, with empty infimum \(+\infty\). It equals one exactly for towers sharing a cover with some curve satisfying the single-remainder condition. One can also fix \(h\) before taking the infimum. For [evaluation degree three](curves_of_pencils_and_their_first_unstable_frobenius_pullback.md#evaluation-degree-three) this gives a gap between the Fermat quartic class and all other towers.

[Proof](../../Proofs/jacobians/a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md)
