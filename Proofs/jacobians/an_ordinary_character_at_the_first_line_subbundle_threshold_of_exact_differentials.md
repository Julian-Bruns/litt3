# Proof by avoiding the whole Frobenius orbit

[Statement](../../Theorems/jacobians/an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md). The slope of \(B_1\) is \(g-1\) by the sequence for \(F_*\mathcal O\) and Euler characteristics. Apply the [multiplication-cover test](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) to \(G=B_1\). Keep \(Y,T\) from there. There is a proper divisor \(D\) of \(\operatorname{Pic}^0 X\) outside which \(u^*(B_1\otimes\alpha)\otimes T\) has no sections.

For a sufficiently large prime \(\ell\ne p\) choose a nonzero \(\ell\)-torsion point \(\alpha\) whose multiples by \(p^j\) all miss \(D\). Indeed the divisor contains at most \(O_D(\ell^{2g-2})\) such torsion points. Intersect with the pullbacks under \([\ell]\) of \(g-1\) general very ample hyperplanes through zero, cutting properly because the common base locus is finite. The intersection number scales by \(\ell^{2g-2}\). There are at most \(\ell-1\) units to avoid among \(\ell^{2g}\) points.

Take \(T'=T\otimes u^*\alpha\). Since \(p\equiv1\bmod m\), each \(p^j\)-power of \(T'\) still uses \(T\). The exact-forms bundle commutes with étale pullback. The sequence
\[
              0\to U\to F_*U^p\to B_{1,Y}\otimes U\to0
\]
for \(U=(T')^{p^j}\) therefore gives injectivity on first cohomology at every step. After one full period this is bijectivity. The simultaneous assertion for \(A\) follows by replacing \(A\) by \(A\otimes\alpha\) in the line assertion of the same test.

For the rank-two assertion Mukai–Sakai gives a saturated line of degree at least \((\deg E-g)/2\), hence nonnegative. In degree zero apply the [ordinary lifting argument](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) since \(g-1\ge d\). A positive line already suffices in the other case. The two successive uniform line covers there give the remaining conclusions.

For \(p=3\) in the alternative case pull the given line to any connected étale double. Its degree there is strictly above half the new genus minus one half. The [fourth-power construction](../quotient_geometry/tame_covers/one_branch_maps_of_break_four_or_two_from_exact_powers.md#fourth-powers-in-characteristic-three) gives the assertion. Its strict case uses only uniform positive line pullback and works over the stated field.
