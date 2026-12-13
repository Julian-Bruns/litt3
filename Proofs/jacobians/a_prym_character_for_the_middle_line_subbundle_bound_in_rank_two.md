# Proof by the Prym projection

[Statement](../../Theorems/jacobians/a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md). The connected kernel \(P\) of the norm is orthogonal to the image of \(J_Z\) by pullback, since pullback and norm are dual. The restriction of the Jacobian polarization to \(P\) has kernel their intersection, killed by two since the norm of a pullback is doubling. The induced map \(J_C/P\to J_Z\) is an isogeny. By properness and dimension, filling \(\operatorname{Pic}^s Z\) by norms is therefore equivalent to meeting every coset of \(P\).

Apply the [abelian cover test](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) with \(e=m=2\). The [rank-two dimension formula](dimensions_and_maximal_lines_for_vector_bundles_on_curves.md) gives
\[
  \dim W_s(G)=\min\{b+1,\max\{T_G-s+\nu_G,b-2s\}\}
\]
when \(s\le T_G\), with empty locus otherwise. Since \(g_Z=b+1-2s\), the first criterion follows.

If \(T_G>b-s\), subtracting \(T_G-s\ge g_Z\) points from a maximal line realizes every norm. Indeed every effective divisor on \(Z\) lifts under pushforward and Riemann–Roch applies. If the norms vary at \(T_G=b-s\), adding a curve of norms to the negative effective locus of degree \(g_Z-1\) fills the Picard variety, since a theta divisor has finite stabilizer. This includes \(g_Z=1\).

For \(B_C\) the [Frobenius pencil bound](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) gives \(T_G+\nu_G\le\lceil2b/3\rceil\), sufficient for \(s\le b/3\). Use the [ordinary orbit criterion](an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md) with \(\epsilon=-1\).
