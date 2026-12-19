# Proof by the Prym projection

[Statement](../../Theorems/sections/a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md). The connected kernel \(P\) of the norm is orthogonal to the image of \(J_Z\) by pullback, since pullback and norm are dual. The restriction of the Jacobian polarization to \(P\) has kernel their intersection, killed by two since the norm of a pullback is doubling. The induced map \(J_C/P\to J_Z\) is an isogeny. By properness and dimension, filling \(\operatorname{Pic}^s Z\) by norms is therefore equivalent to meeting every coset of \(P\).

Apply the [abelian cover test](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) with \(e=m=2\). The [rank-two dimension formula](dimensions_and_maximal_lines_for_vector_bundles_on_curves.md) gives
\[
  \dim W_s(G)=\min\{b+1,\max\{T_G-s+\nu_G,b-2s\}\}
\]
when \(s\le T_G\), with empty locus otherwise. Since \(g_Z=b+1-2s\), the first criterion follows.

Saturating a line map writes its domain as \(M(-D)\) with \(M\) saturated of degree \(t\) and \(D\) effective of degree \(t-s\). Every such divisor downstairs lifts under pushforward. Hence the norm image is the union of the \(S_t\) minus the effective loci of degrees \(t-s\) (in the Picard group law). Subtracting one Abel curve increases the dimension of any nonempty proper closed locus by one, since its differences generate the Jacobian. Applying this to closures proves the formula. The term \(t=T_G\) gives both fullness assertions. In the remaining case \(T_G-s=h-1\), and the rank-two bound at \(t\ge s\) gives \(\dim S_t\le T_G-t+1\).

For \(B_C\) the [Frobenius pencil bound](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) gives \(T_G+\nu_G\le\lceil2b/3\rceil\), sufficient for \(s\le b/3\). Use the [ordinary orbit criterion](an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md) with \(\epsilon=-1\).
