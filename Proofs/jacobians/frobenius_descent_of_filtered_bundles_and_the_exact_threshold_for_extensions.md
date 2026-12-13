# Proof by descending extensions with a prescribed splitting

[Statement](../../Theorems/jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md)

## The obstruction and its uniform vanishing

Put \(D_a=F_*^a\mathcal O/\mathcal O\). For any bundle \(N\), the projection formula gives
\[
       0\longrightarrow N\longrightarrow F_*^a F^{a*}N
                           \longrightarrow D_a\otimes N\longrightarrow0.
\]
It commutes with finite étale pullback. On passing to direct limits the cokernel on first cohomology is \(H^1_\infty(D_a\otimes N)\) with the Frobenius scalar convention. For a line \(N\) the [last jump](../../Theorems/jacobians/etale_line_slopes_under_frobenius_and_tensor_products.md#the-number-of-jumps) of \(D_a\otimes N\) is \(\lambda_X/q+\deg N\). The [positive filtration criterion](../../Theorems/jacobians/positive_line_filtrations_and_cohomology_on_the_etale_tower.md) gives the assertion including infinite dimension at equality.

Here is the uniform version. For a fixed rational \(h<\lambda_X/q\), pull back until \(D_a\) has a filtration by lines of normalized degree \(>h\). Tensor with a bundle \(N\) filtered by lines of normalized degrees at least \(-h\). The result has a positive line filtration. A bounded number of [uniform positive-line steps](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) kills the pullback on its first cohomology, uniformly in bounded rank. Indeed first kill the image in the last quotient, then a lift from the preceding subbundle, and continue. The filtration of \(D_a\) persists when \(N\) is chosen on a later level. For data on \(X\) take \(qh\) to be the greatest integer strictly below \(\lambda_X\).

When \(h<pb/(q(p-1))\) we can work throughout by [base change preserving the finite actions](../../Theorems/jacobians/changing_the_base_while_preserving_a_finite_etale_action.md). Filter \(D_a\) by \(F_*^i B_1\) for \(0\le i<a\) and \(N\) by its lines \(M\). By projection formula it suffices to kill pullback on \(H^1(B_1\otimes M^{p^i})\) for each factor. This is a [semistable bundle](../../Theorems/cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md#uniform-lifts-with-coefficients) of rank \(p-1\) and normalized slope at least \(b-p^i h\) if \(h\ge0\), and greater than \(b\) otherwise. Its degree exceeds \((p-2)b\), as required by the base-change theorem. Use one uniform step per factor. In this version choose \(qh\) just below the elementary bound, allowing all integral differences strictly below it.

## Lifting the flag

Take the prescribed roots. Suppose the first \(j-1\) terms have been descended to \(W\) with the required basis over \(Z\). The next extension of \(L_j\) by \(F^{a*}W\) comes with a splitting on \(qZ\) from the prescribed \(j\)-th vector. Extensions with such a splitting, up to isomorphism fixing the ends and the splitting, are classified by
\[
               H^1\big(F^{a*}(W M_j^{-1}(-Z))\big).
\]
Indeed local splittings extending the prescribed one differ by homomorphisms vanishing along \(qZ\), and conversely their differences glue the split bundles. The same description downstairs uses \(Z\). Frobenius carries one description to the other since \(F^{a*}\mathcal O(-Z)=\mathcal O(-qZ)\).

Now \(N=W M_j^{-1}(-Z)\) has line factors of degrees \((\deg L_i-\deg L_j)/q-\deg Z\), all strictly above \(-\lambda_X/q\). The uniform argument lifts the class after étale pullback, with both ends and the prescribed splitting. Induct on \(j\). Successive levels each work for every possible preceding choice. This proves filtered descent with jets.

## From arbitrary bundles to flags

Apply the [bounded line flags](../../Theorems/jacobians/line_flags_with_bounded_degrees_on_finite_etale_covers.md) to the semistable factors in order of decreasing slopes. Every forward difference is at most the width of the common interval of errors. For ranks at most two this width can be taken arbitrarily close to \(b\), and for ranks at most three use the common interval \(b[-2/3,5/6]\) enlarged slightly. The strict improvement \(\lambda_X>3b/2\) in characteristic three follows from the [exact-form subline theorem](../../Theorems/quotient_geometry/tame_covers/exact_fourth_powers_and_uniform_break_four_on_every_tower_in_characteristic_three.md). The general symmetric bound gives the other assertions.

After constructing the flags, make the étale degree of the next step divisible by \(q\), possible also in the relative version. Divisibility of the Jacobian supplies the roots. To prescribe a determinant root choose the final line root as that determinant divided by the product of the preceding roots. Apply the filtered result on this fixed intermediate curve. All uniform assertions now follow.

## Rank two with a chosen line

The bundle \(E\otimes A^q\) has slope \(q\deg A>b/2\). It is generated on an étale level, so a general section is nowhere zero. For marked jets first make their total normalized length \(\deg Z\) small enough that
\[
            q\deg A-q\deg Z>b/2,\qquad 2q\deg A+q\deg Z<\lambda_X .
\]
Use the [interpolation and generation theorem](../../Theorems/jacobians/changing_the_base_while_preserving_a_finite_etale_action.md) for \(E\otimes A^q(-qZ)\). In a frame of \(A^{-1}\) over \(Z\) prescribe the first column as the image of its \(q\)-th power. Varying off the jets still gives a nowhere zero section. We now have a flag with factors \(A^{-q},A^q\). The determinant condition ensures the second column induces the required dual frame on the quotient. Filtered descent supplies the chosen bases and the assertion follows.
