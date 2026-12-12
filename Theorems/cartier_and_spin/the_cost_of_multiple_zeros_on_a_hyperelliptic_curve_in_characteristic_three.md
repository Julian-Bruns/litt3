# The cost of multiple zeros on a hyperelliptic curve in characteristic three

Fix genus \(g=b+1\ge2\) in characteristic three. For every \(0\le s\le\lfloor2b/3\rfloor\) the locus of hyperelliptic curves admitting a nonzero regular Cartier-fixed form with at least \(s\) distinct multiple zeros has **codimension \(\lceil s/2\rceil\)**. This is a geometric condition on the curve itself. Codimension means that of the closure.

More precisely, use the [binary form description](hyperelliptic_cartier_fixed_forms_by_the_residual_divisor.md). With \(b=3\ell+2m+n\), \(\ell,m,n\ge0\), the locus for the given degrees of \(u,c,v\) is nonempty and irreducible of codimension \(m+\ell\). Requiring \(u,c,v\) squarefree with pairwise disjoint roots and \(u\) disjoint from \(f\) preserves the dimension. The resulting profile has \(m\) zeros of order four, \(2\ell\) of order three and \(2n\) simple zeros.

## Finite fields

For a uniform monic squarefree \(f\) of either degree \(2g+1\) or \(2g+2\) over \(\mathbf F_Q\), the probability of the condition is at most
\[
                        A^g Q^{-\lceil s/2\rceil}
\]
for an absolute \(A\). This allows **geometric** forms with no prescribed field of definition.

When \(b=3\ell\), even asking for a single pair of Tango classes has probability at most
\[
                  \frac{Q^{\ell+1}-1}{(1-Q^{-1})Q^{2\ell+1}}.
\]
Full single-form mass on the model requires such a pair. A low value on the model gives no upper bound on the [escaping mass](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) over its tower.

[Proof](../../Proofs/cartier_and_spin/the_cost_of_multiple_zeros_on_a_hyperelliptic_curve_in_characteristic_three.md) · [The dimension in full moduli](../deformations/deforming_cartier_eigenforms_with_prescribed_zero_orders.md#characteristic-three)
