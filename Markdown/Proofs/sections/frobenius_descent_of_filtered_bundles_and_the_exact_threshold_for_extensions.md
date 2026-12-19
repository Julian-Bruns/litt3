# Proof by descending extensions with a prescribed splitting

[Statement](../../Theorems/sections/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md)

## The obstruction and its uniform vanishing

Put \(D_a=F_*^a\mathcal O/\mathcal O\). For any bundle \(N\), the projection formula gives
\[
       0\longrightarrow N\longrightarrow F_*^a F^{a*}N
                           \longrightarrow D_a\otimes N\longrightarrow0.
\]
It commutes with finite étale pullback. On passing to direct limits the cokernel on first cohomology is \(H^1_\infty(D_a\otimes N)\) with the Frobenius scalar convention. For a line \(N\) the [last jump](../../Theorems/sections/etale_line_slopes_under_frobenius_and_tensor_products.md#the-number-of-jumps) of \(D_a\otimes N\) is \(\lambda_X/q+\deg N\). The [positive filtration criterion](../../Theorems/sections/positive_line_filtrations_and_cohomology_on_the_etale_tower.md) gives the assertion including infinite dimension at equality.

For extensions of bundles split on \(Z\), the same assertion follows with \(N=\operatorname{Hom}(V,U)(-Z)\) by the splitting description below. The sufficient inequality uses the [tensor bound](etale_line_slopes_under_frobenius_and_tensor_products.md#products) for last jumps. A positive flag on a fixed auxiliary cover suffices also when preserving a finite action, by trace.

Here is the uniform version. Fix a rational \(h<\lambda_X/q\). By [descent by trace](changing_the_base_while_preserving_a_finite_etale_action.md#trace-and-independent-jets) we can obtain a flag of \(D_a\) by lines of normalized degree \(>h\) while keeping the entire prescribed finite action. Tensor with any \(N\) filtered by lines of normalized degrees at least \(-h\). The result has a positive filtration. The same base-change theorem kills the pullback on its first cohomology, uniformly in bounded rank. The flag of \(D_a\) persists when \(N\) is chosen on a later level. For data on \(X\) take \(qh\) to be the greatest integer strictly below \(\lambda_X\).

## Lifting the flag

Take the prescribed roots. Suppose the first \(j-1\) terms have been descended to \(W\) with the required basis over \(Z\). The next extension of \(L_j\) by \(F^{a*}W\) comes with a splitting on \(qZ\) from the prescribed \(j\)-th vector. Extensions with such a splitting, up to isomorphism fixing the ends and the splitting, are classified by
\[
               H^1\big(F^{a*}(W M_j^{-1}(-Z))\big).
\]
Indeed local splittings extending the prescribed one differ by homomorphisms vanishing along \(qZ\), and conversely their differences glue the split bundles. The same description downstairs uses \(Z\). Frobenius carries one description to the other since \(F^{a*}\mathcal O(-Z)=\mathcal O(-qZ)\).

Now \(N=W M_j^{-1}(-Z)\) has line factors of degrees \((\deg L_i-\deg L_j)/q-\deg Z\), all strictly above \(-\lambda_X/q\). The uniform argument lifts the class after étale pullback, with both ends and the prescribed splitting. Induct on \(j\). Successive levels each work for every possible preceding choice. This proves filtered descent with jets.

## From arbitrary bundles to flags

Apply the [bounded line flags](../../Theorems/sections/line_flags_with_bounded_degrees_on_finite_etale_covers.md) to the semistable factors in order of decreasing slopes. Every forward difference is at most the width of the common interval of errors. For ranks at most two this width can be taken arbitrarily close to \(b\), and for ranks at most three use the common interval \(b[-2/3,5/6]\) enlarged slightly. The strict improvement \(\lambda_X>3b/2\) in characteristic three follows from the [exact-form subline theorem](../../Theorems/sections/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md). The common interval of width arbitrarily close to \(w_r b\) gives the other assertions.

After constructing the flags, make the étale degree of the next step divisible by \(q\), possible also in the relative version. Divisibility of the Jacobian supplies the roots. To prescribe a determinant root choose the final line root as that determinant divided by the product of the preceding roots. Apply the filtered result on this fixed intermediate curve. All uniform assertions now follow.

## Rank two with a chosen line

The bundle \(E\otimes A^q\) has slope \(q\deg A>b/2\). It is generated on an étale level, so a general section is nowhere zero. For marked jets first make their total normalized length \(\deg Z\) small enough that
\[
            q\deg A-q\deg Z>b/2,\qquad 2q\deg A+q\deg Z<\lambda_X .
\]
Use the [interpolation and generation theorem](../../Theorems/sections/changing_the_base_while_preserving_a_finite_etale_action.md) for \(E\otimes A^q(-qZ)\). In a frame of \(A^{-1}\) over \(Z\) prescribe the first column as the image of its \(q\)-th power. Varying off the jets still gives a nowhere zero section. We now have a flag with factors \(A^{-q},A^q\). The determinant condition ensures the second column induces the required dual frame on the quotient. Filtered descent supplies the chosen bases and the assertion follows.
