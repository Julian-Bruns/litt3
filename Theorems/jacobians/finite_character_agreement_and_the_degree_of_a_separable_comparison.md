# Finite character agreement and the degree of a separable comparison

Let \(f:C\to X,\ g:C\to Y\) be finite separable maps of smooth projective connected curves over an algebraically closed field with \(g_X,g_Y\ge2\). Use the degrees \(d=\deg f,\ e=\deg g\) on the **given source**, and any integer \(m>1\). Write \(m=m_0 m_p\), with \(m_0\) invertible and \(m_p\) the characteristic part (one in characteristic zero). Define
\[
  S_m=\{\chi\in H^1_{\mathrm{et}}(Y,\mathbf Z/m):
                  g^*\chi\in f^* H^1_{\mathrm{et}}(X,\mathbf Z/m)\}.
\]
Write \(r\) for the genus of the curve with field \(k(X)\cap k(Y)\), setting \(r=0\) for a constant intersection. Then
\[
                 |S_m|\ \le\ m_0^{2r}m_p^{r}(de)^{g_Y-r}.
\]

In particular for \(m_0>\sqrt{de}\), **all** characters from \(Y\) come from \(X\) on \(C\) exactly when \(g\) factors through \(f\). Equality of the two pulled-back character spaces then means the two targets are the same quotient up to isomorphism. For ordinary \(Y\) the one-sided test only needs \(m_0^2 m_p>de\). These tests hold on every étale change, using the degrees and ordinarity there. They apply even when a degree has a common factor with \(m\).

## A finite test for extracting an étale span

Lift \(f,g\) to their largest intermediate étale covers of \(X,Y\), respectively. On the same source compare characters of these two lifted targets with any **invertible** \(m\) above the threshold for the lifted degrees.

* Equality detects exactly when the original maps factor together through a genuine common étale cover.
* Inclusion in the displayed direction detects exactly when the joint normalization is étale over \(X\).

Thus invertible \(m>\sqrt{de}\) for the original degrees also suffices. If the original maps are themselves an étale span of **least genus**, no two proper intermediate quotients on the two sides can give either inclusion above the threshold. In fact for intermediate quotients \(A,B\) with \(A\to X,\ B\to Y\), inclusion of the characters from \(B\) in those from \(A\) forces \(A=C\).

For [independent comparisons with arbitrarily small different](../quotient_geometry/arbitrarily_small_relative_different_from_two_branch_values.md), any fixed finite character agreement away from the characteristic can still be imposed after changing the source and equalizing the genera of the preliminary levels. The degree threshold changes with the source.

## Integral bound

Put \(F=f^*,\ G=g^*\) on Jacobians and take adjoints for the canonical polarizations. Let
\[
   N=de\,1-(F^\dagger G)^\dagger(F^\dagger G)\quad\text{on }J_Y .
\]
Let \(\nu\) be the length of the kernel of \(J_Y\xrightarrow{G}J_C\to J_C/FJ_X\) modulo its reduced identity component. This component \(A\) has dimension \(r\). Write \(\gamma_A\) for its \(p\)-rank in positive characteristic and use zero in characteristic zero. The product \(\Delta\) of the nonzero eigenvalues of \(N\) on a rational Tate module, with multiplicity, satisfies
\[
              \nu^2\mid\Delta,\qquad
              1\le\Delta\le(de)^{2(g_Y-r)},\qquad
              |S_m|\le m_0^{2r}m_p^{\gamma_A}\nu .
\]
The product over no eigenvalues is one. In particular with no positive-genus core the torsion shared across **all** orders has bounded size on a fixed comparison.

[Proof](../../Proofs/jacobians/finite_character_agreement_and_the_degree_of_a_separable_comparison.md) · [Rational characters and the trace formula](../quotient_geometry/recovering_etale_maps_from_the_common_part_of_first_cohomology.md)
