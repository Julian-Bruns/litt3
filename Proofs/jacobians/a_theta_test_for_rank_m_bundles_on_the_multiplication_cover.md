# Proof by the penultimate exterior power of a Picard bundle

[Statement](../../Theorems/jacobians/a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md). The cover is connected by the Abel universal property. Indeed a component would otherwise give a lift of \(i\) through the nontrivial isogeny obtained by dividing the source of \([m]\) by its stabilizer. Translating at the base point gives a splitting of this isogeny, impossible. We have \(\deg i^*H=g\) and \([m]^*H=H^{m^2}\), proving the assertions about \(L,T\).

Identify \(J\) with its dual by \(H\). Use the symmetric normalized transform \(\Phi\) as in the [genus-two calculation](the_even_theta_double_of_the_duplication_cover_detects_degree_one_lines.md#the-transform). The Raynaud bundle \(R=\Phi(H^{-m})[g]\) has rank \(m^g\) and
\[
   [m]^*R=(H^m)^{\oplus m^g},\qquad R\otimes\xi\simeq R
              \quad(\xi\in\widehat J[m]).
\]
The calculation there works verbatim by integrating along subtraction and translating \(H^{-m}\). The character decomposition of \(\pi_*\mathcal O_Y\) and \(i^*:\widehat J\simeq\operatorname{Pic}^0 X\) give
\[
      h^0(Y,\pi^*E\otimes j^*H^m)=m^g h^0(X,E\otimes i^*R).
\]

By inversion \(\Phi R=H^{-m}\), so \(R\) has a nonzero section. Every translate of \(R\) is a degree-zero twist of \(R\), by the transform of translations of \(H^{-m}\) and surjectivity of multiplication by \(m\). More precisely \(t_{mx}^*R\simeq R\otimes P_{\pm x}\) with the sign set by the polarization convention. A general translate of the section is nonzero at a fixed point of \(i(X)\). By semicontinuity \(i^*R\) has sections under **every** degree-zero twist. Take \(E=A L^{-1}\) and add effective divisors for higher degrees. This proves the line assertion and shows that a subline as in (1) gives (2).

## Excluding sections

Assume (1) fails. Put \(B=G L^{-1}\). No degree-zero twist of \(B\) has a section. Thus \(\mathcal F=\Phi(i_*B)[1]\) is a bundle of rank \(-\chi(B)=g\) by base change. Its determinant is \(H^m\) up to a degree-zero twist. To see this, filter \(B\) by lines. Adding or subtracting a point changes the determinant only by a degree-zero line on \(J\), since the transform of a point is a Poincaré line. For a line of degree \(g-1\), the determinant of the shifted transform is the theta line up to translation. Indeed the differential of an equal-rank two-term presentation cuts out the effective-line locus by its determinant. At a line with one section the determinant vanishes simply, since the obstruction to deforming the section pairs by duality with the nonzero product of it and its dual section. Such lines exist by choosing \(g-1\) points imposing independent conditions on canonical forms.

Write \(\alpha=i^*P_x\). Symmetry of the kernel and the projection formula give
\[
 H^0(X,B\otimes\alpha\otimes i^*R)
     = H^{g-1}(J,t_x^*\mathcal F\otimes H^{-m}).
\]
Translate back and dualize. The resulting space is
\[
   H^1(J,\bigwedge^{g-1}\mathcal F\otimes\beta_x),
   \qquad
   \beta_x=t_{-x}^*H^m\otimes(\det\mathcal F)^{-1}.
\]
Here \(\beta_x\) varies by multiplication by \(m\) up to sign and translation. Inversion gives \(\Phi\mathcal F=(-1)^*i_*B[1-g]\). The [polynomial support bound](polynomial_functors_preserve_the_sum_bound_on_fourier_mukai_support.md) confines the twists with nonzero cohomology to the sum of \(g-1\) copies of \(-i(X)\), a theta translate. This proves the exceptional-locus assertion and the converse.
