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

For every integer \(m\) there is a functorial identification
\[
  H^1_{\rm et}(T,\mathbf Z/m)
       =\operatorname{Hom}(J_T[m],\mathbf Z/m)
       =\operatorname{Hom}(\mu_m,J_T)
\]
using group schemes. Indeed the Abel map induces an [isomorphism on abelian fundamental groups](https://www.jmilne.org/math/articles/1986c.pdf#page=29) (Milne, Proposition 9.1). On an abelian variety the quotient of the fundamental group modulo \(m\) is \(J_T[m](k)\) by the Tate module description, including the étale part at the characteristic. Cartier duality gives the second identification. Pullback on characters acts by the Picard pullback.

Thus every character counted by \(S_m\) factors as a map \(\mu_m\to\ker u\). Its projection to \(\ker s\) has at most \(\nu\) possibilities by Cartier duality, since \((\ker s)^D(k)\) has order at most \(\nu\). Each fibre has size at most \(|\operatorname{Hom}(\mu_m,A)|=m_0^{2r}m_p^{\gamma_A}\). If \(r=0\), the same bound \(\nu\) holds on the union of all character orders by taking least common multiples.

If every character comes from the first side, comparison with \(m_0^{2g_Y}m_p^{\gamma_Y}\) and \(\gamma_A\le\gamma_Y\) forces \(r=g_Y\) when \(m_0^2>de\). For ordinary \(Y\) use \(\gamma_Y=g_Y,\ \gamma_A=r\) in positive characteristic. The one-sided rational trace bound makes the joint degree over \(X\) one, so \(g\) factors through \(f\). The converse follows by pullback. Applying this to the two largest étale intermediate covers gives the recovery assertions by the kernel criterion in the same theorem. In the least-genus assertion, factorization \(C\to A\to B\) of the second quotient gives an étale map \(A\to B\) by transitivity of ramification. Thus \(A\) already covers both endpoints, forcing \(A=C\).
