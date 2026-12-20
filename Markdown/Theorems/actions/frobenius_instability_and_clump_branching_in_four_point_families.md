# Frobenius instability and clump branching in four-point families

Fix **any** prime \(p\ge2\), a \(p\)-power \(q=p^a\ge3\) (so \(q\ge4\) when \(p=2\)), and \(r\in\mathbf F_q\setminus\{0,1\}\). Put \(k=\overline{\mathbf F}_p\), \(S_0=\mathbf P^1_{\lambda,k}\setminus\{0,1,r\}\), and \(K_0=\overline{\mathbf F_p(\lambda)}\). Let \(S\to S_0\) be the finite étale base cover carrying the smooth projective bi-étale family
\[
  \mathcal K\xleftarrow{\ f\ }\mathcal Z\xrightarrow{\ g\ }\mathcal K
\]
whose fibre at \(\lambda_0\in S_0(k)\) is the symmetric degree-\((q+1)\) self-span \(K_{q+1}(\lambda_0)\leftarrow Z_{q,r,\lambda_0}\to K_{q+1}(\lambda_0)\) from the [one-parameter family construction](../partners/one_parameter_families_with_coreless_etale_self_correspondences.md). For each fibre, let \(0\to T_{K_{q+1}(\lambda_0)}\to E(\lambda_0)\to\mathcal O_{K_{q+1}(\lambda_0)}\to0\) be the rank-two Kodaira–Spencer extension classified by the family's tangent direction \(\partial_\lambda\) (equivalently, the restriction of the total tangent bundle \(T_{\mathcal K}\) to the fibre).

1. **Nonvanishing tangent and generic strong semistability.** At every closed point \(\lambda_0\in S_0(k)\) and at the geometric generic point over \(K_0\), the Kodaira–Spencer class \(v(\lambda_0)\in H^1(K_{q+1}(\lambda_0),T_{K_{q+1}(\lambda_0)})\) is **nonzero** and satisfies \(f_{\lambda_0}^*v(\lambda_0)=g_{\lambda_0}^*v(\lambda_0)\). Over \(K_0\), the rank-two extension \(E(\lambda)\) is **strongly semistable** (all Frobenius pullbacks \(F^{e*}E(\lambda)\) are semistable).
2. **Cofinite Frobenius instability with unbounded threshold.** For all but finitely many closed points \(\lambda_0\in S_0(k)\), the span \(Z_{q,r,\lambda_0}\) is coreless and the specialized extension \(E(\lambda_0)\) is **not** strongly semistable: there is a least integer \(e(\lambda_0)\ge1\) for which \(F^{e(\lambda_0)*}E(\lambda_0)\) is unstable, and
\[
  e(\lambda_0)\longrightarrow\infty
\]
cofinitely as \(\lambda_0\) varies over \(S_0(k)\). Whenever \(Z_{q,r,\lambda_0}\) is coreless and \(p^{e(\lambda_0)}\ge4\) (which holds for all but finitely many \(\lambda_0\in S_0(k)\)), one has \(\dim W_1(Z_{q,r,\lambda_0})=1\) and \(Z_{q,r,\lambda_0}\) acquires a **unique** nonempty finite matched clump \(S_K(\lambda_0)\subset K_{q+1}(\lambda_0)(k)\) of exact cardinality
\[
  |S_K(\lambda_0)| = \bigl(p^{e(\lambda_0)}-1\bigr)(q-1)\longrightarrow\infty.
\]
Whenever \(\lambda_0\in\mathbf F_q\setminus\{0,1,r\}\) has \(Z_{q,r,\lambda_0}\) coreless, one has \(e(\lambda_0)=a\) and \(S_K(\lambda_0)=\pi^{-1}(\mathbf P^1(\mathbf F_q))\).
3. **Noncompact branched orbifolds.** For every \(\lambda_0\in S_0(k)\) where \(Z_{q,r,\lambda_0}\) is coreless (hence for all but finitely many \(\lambda_0\in S_0(k)\)) and every integer \(m\ge2\) not divisible by \(p\), the tame orbifold \(\bigl(K_{q+1}(\lambda_0),mS_K(\lambda_0)\bigr)\) has **noncompact** étale symmetry group \(\operatorname{Aut}_k(M)\) and infinitely many coreless normalized self-images at fixed finite prime support.

[Proof](../../Proofs/actions/frobenius_instability_and_clump_branching_in_four_point_families.md).
