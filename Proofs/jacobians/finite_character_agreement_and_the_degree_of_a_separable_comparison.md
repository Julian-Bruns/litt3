# Proof by taking a quotient of the Jacobian

[Statement](../../Theorems/jacobians/finite_character_agreement_and_the_degree_of_a_separable_comparison.md). Use the [common character and trace theorem](../../Theorems/quotient_geometry/recovering_etale_maps_from_the_common_part_of_first_cohomology.md), with rational cohomology identified up to twist with Tate modules.

## The finite kernel

Let \(\pi:J_C\to Q=J_C/FJ_X\) be the quotient and put \(u=\pi G\). Write \(A=(\ker u)^0_{\mathrm{red}}\), \(R=J_Y/A\), \(B=\operatorname{im}u\). Factor
\[
            u:J_Y\xrightarrow{r_0}R\xrightarrow{s}B
                   \xrightarrow{i}Q .
\]
Then \(\deg s=\nu\). The common character theorem and injectivity of \(G\) on rational Tate modules give \(\dim A=r\).

The symmetric endomorphism \(d\,1-FF^\dagger\) of \(J_C\) kills \(FJ_X\), since \(F^\dagger F=d\,1\). Viewed as a map to the dual via the principal polarization, it factors integrally as \(\pi^\vee L\pi\) for a map \(L:Q\to Q^\vee\). Indeed it descends on the source by the quotient property and its image annihilates \(FJ_X\) by symmetry. Thus, writing \(\lambda_Y\) for the principal polarization,
\[
                     \lambda_Y N=u^\vee L u .
\]

On rational Tate modules \(N/(de)=1-G^\dagger P_f G/e\), where \(P_f=FF^\dagger/d\). Via \(G\), the complementary operator is the restriction of \(P_gP_fP_g\) to \(\operatorname{im}P_g\), with \(P_g=GG^\dagger/e\). The two are orthogonal projections in the positive real correspondence algebra as in the trace proof. In particular all eigenvalues of \(N\) lie in \([0,de]\), and the operator is semisimple. Its kernel is exactly the rational Tate module of \(A\). Indeed a vector fixed by \(P_gP_fP_g\) is fixed by both projections. This identity of kernels transfers from the faithful real left action because the polynomial projector onto the one-eigenspace has rational coefficients and is fixed under left multiplication by both projections.

## Determinant and characters

By the factorization above, the nonzero characteristic roots of \(N\) are the roots on \(R\) of
\[
      (r_0\lambda_Y^{-1}r_0^\vee)\ s^\vee\ (i^\vee L i)\ s .
\]
This follows by interchanging two rectangular factors on Tate modules. The dimension count shows this endomorphism is an isogeny. Its determinant is its degree, independent of the auxiliary prime. All the displayed factors are isogenies, so the degree contains the product \(\deg s^\vee\deg s=\nu^2\). The eigenvalue bound gives the upper estimate.

Identify characters with \(m\)-torsion by Kummer theory after a choice of primitive root of unity. A character in \(S_m\) lies in \(\ker u\). Its image under \(r_0\) lies in \(\ker s\), with at most \(m^{2r}\) possibilities in each fibre. This proves the estimates.

If \(m^2>de\) and every character comes from the first side, then \(m^{2g_Y}\le m^{2r}(de)^{g_Y-r}\) forces \(r=g_Y\). The one-sided rational trace bound makes the joint degree over \(X\) one, so \(g\) factors through \(f\). The converse follows by pullback. Applying this to the two largest étale intermediate covers gives the recovery assertions by the kernel criterion in the same theorem. In the least-genus assertion, factorization \(C\to A\to B\) of the second quotient gives an étale map \(A\to B\) by transitivity of ramification. Thus \(A\) already covers both endpoints, forcing \(A=C\).
