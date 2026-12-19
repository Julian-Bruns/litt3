# Lifting modulo \(p^2\) is detected by the nonordinary fibres

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of odd characteristic \(p\). Consider a prime-to-\(p\) polarized abelian scheme of dimension \(r\), or a principally quasi-polarized \(p\)-divisible group of height \(2r\) and dimension \(r\). Assume the Kodaira–Spencer map \(\theta:E\to E^\vee\otimes\omega_X\) is invertible. Let \(B:E\to F^*E\) be the Hasse map. Exclude only the case \(4\mid r\) with \(B\) of constant rank \(r/2\).

**The following are equivalent.**

1. The polarized family lifts over some smooth marked \(W_2(k)\)-lift of \(X\).
2. At every nonordinary point the whole map \(B\) vanishes on the fibre, equivalently the \(a\)-number is \(r\).
3. The map \(B\) is generically invertible and the [matrix Cartier form](matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md) satisfies
   \[
             (B^{-1})^\vee\theta B^{-1}=h^{-2}F^*\theta
   \]
   for a section \(h\) of \(\omega_X^{(p-1)/2}\otimes\eta\) with simple zeros, where \(\eta^2=\mathcal O_X\) with a chosen trivialization.

In this case the lift is unique. The zeros of \(h\) are the reduced nonordinary divisor \(D\), of degree \((p-1)(g-1)\). Every elementary divisor exponent there is one. The section satisfies \(C_{X/k}(h^{p-2})=h^{(1)}\). The [rank-two factorization](all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md) describes the filtered flat bundle, including the twist \(\eta\).

## When do two families select the same lift?

For **any** two liftable families as above on \(X\), their marked base lifts coincide exactly when their reduced nonordinary divisors coincide. In particular this recovers the first Witt step of the [unique height-two lift](nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md). In height two the condition is also equivalent to the flat de Rham bundles agreeing up to a two-torsion twist with its canonical flat connection.

For a family splitting into Hodge lines on which Verschiebung acts by permuted partial Hasse maps, the test asks whether all the partial maps have the same zero set. Any endomorphism action then lifts with the family by [lifting homomorphisms](w2_subquotient_lifting_and_all_rank_collapse_of_w2_liftable_a1_families.md).

[Proof](../../Proofs/lifts/exact_equivalence_of_w2_liftability_and_pure_superspecial_jumps.md)
