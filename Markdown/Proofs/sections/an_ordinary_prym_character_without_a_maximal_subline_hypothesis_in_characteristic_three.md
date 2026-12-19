# Proof by choosing the dimension of a Prym

[Statement](../../Theorems/sections/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md). Use any \(a\) as in the last assertion. For the unconditional thresholds set \(a=\lfloor b\rho\rfloor\). We construct a connected degree-four étale cover \(C\to X\) with an involution whose quotient \(C\to Z\) is branched at \(8a\) points. Riemann–Hurwitz then gives
\[
 b_C=4b,\qquad g_Z-1=2b-2a,\qquad
                  \dim P=2s,\quad s=b+a .
\]

## Choosing the double

For \(a=0\) take a cyclic étale cover of degree four and its deck involution. For \(a>0\) first construct an étale double \(X'\to X\) and a branched double \(X'\to U'\).

* If \(g_U>0\) pull back along a connected étale double \(U'\to U\). The product is connected by ramification. The double over \(U'\) has \(4r\) branch points.
* If \(U\) is the line, take a double of the line branched at two of the branch points and normalize the product. The common quadratic ramification cancels at those two values, so the map to \(X\) is étale. The double over the new line has \(2(2b+4-2)=4b+4\) branch points.

Choose \(4a\) of the branch points over \(U'\). Take \(Z\to U'\) a double branched precisely at the **remaining** points. Such a cover exists by divisibility of the Jacobian. If none remain then \(g_{U'}>0\), and we choose a connected étale double. Let \(C\) normalize \(X'\times_{U'}Z\). This product is connected since the quadratic fields have different branch sets. The map \(C\to X'\) is étale by cancellation, while \(C\to Z\) branches over the two lifts of each of the chosen \(4a\) points.

## Sections and improvement

Apply the [Prym theorem](a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md) to \(C\to Z\) when \(T_C+\nu_C\le b_C-s=3b-a\). This always holds for \(a\le b/3\) since \(T_C+\nu_C\le\lceil 2b_C/3\rceil\) by the [Frobenius pencil bound](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md). If the condition fails then \(T_C\ge3b-a\) with equality forcing \(\nu_C=1\). In the final example the only larger degree possible is \(8b/3\), exactly the Tango case.

For the pullback of a line \(A\) one needs
\[
                       4\deg A>4b-s=3b-a .
\]
This follows from the asserted inequality. Indeed the only rounding issue is \(b\rho=b/3\) with \(b=3k+1\) or \(3k+2\), when \(3b-a=8k+3\) or \(8k+6\), neither divisible by four. The order assertion is the [ordinary orbit criterion](an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md).

If \(X\) carries a Tango class, its line \(N\subset B_X\) has degree \(2b/3\). A twisted section for \(N\) would give a section of \(B_Y\otimes T\), contradicting ordinariness.

Use [ordinary character lifting](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) for the uniform positive lines and filtrations on rank-two bundles. The preliminary tower has solvable Galois closure over \(X\), since its stages are doubles, abelian covers and the Kummer and elementary abelian covers in the lifting proof. Apply [uniform interpolation after a preliminary cover](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) to the filtrations. In particular for the normalized plane \(B_XN^{-1}\) the quotient by the trivial subline has degree \(2b-2t\). The given bound on \(t\) is exactly the line threshold on this quotient. Twist the resulting positive line back and use the residual formula \(2-3t/b\).

For the strict bound take a connected étale double so that \(b\) on the new level is even. By [Mukai–Sakai](https://projecteuclid.org/journals/arkiv-for-matematik/volume-43/issue-1/Mukai-Sakai-bound-for-equivariant-principal-bundles/10.1007/BF02383614.pdf#page=1) a maximal subline has degree at least \((2b-g)/2=(b-1)/2\), hence at least \(b/2\). In case of equality apply the improvement with \(\rho=0\).
