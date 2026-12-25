# Proof of Frobenius instability and clump branching in four-point families

[Statement](../../Theorems/actions/frobenius_instability_and_clump_branching_in_four_point_families.md).

## Compatibility and nonvanishing of the Kodaira–Spencer class

Since \(S\to S_0=\mathbf P^1_{\lambda,k}\setminus\{0,1,r\}\) is finite étale, \(T_S\) is trivialized by the pullback of \(\partial_\lambda\). Let \(\pi_{\mathcal K}:\mathcal K\to S\) and \(\pi_{\mathcal Z}:\mathcal Z\to S\) be the smooth projective structure morphisms (of fibre genera \(q\ge3\) and \(q^2\ge9\)). The exact sequence
\[
  0\longrightarrow T_{\mathcal K/S}\longrightarrow T_{\mathcal K}\longrightarrow\pi_{\mathcal K}^*T_S\longrightarrow0
\]
defines the Kodaira–Spencer map \(\kappa_{\mathcal K}:T_S\to R^1\pi_{\mathcal K,*}T_{\mathcal K/S}\); since \(H^0(\mathcal K_s,T_{\mathcal K_s})=0\) on every fibre, \(R^1\pi_{\mathcal K,*}T_{\mathcal K/S}\) is locally free of rank \(3q-3\) and commutes with base change, and the same holds for \(\mathcal Z\to S\). Because \(f,g:\mathcal Z\to\mathcal K\) are finite étale \(S\)-morphisms of smooth \(k\)-surfaces, their differentials induce isomorphisms \(T_{\mathcal Z/S}\xrightarrow{\sim}f^*T_{\mathcal K/S}\) and \(T_{\mathcal Z}\xrightarrow{\sim}f^*T_{\mathcal K}\) (and likewise for \(g\)) over the identity on \(\pi_{\mathcal Z}^*T_S\). Consequently \(f^*\circ\kappa_{\mathcal K}=\kappa_{\mathcal Z}=g^*\circ\kappa_{\mathcal K}\). Evaluating on \(\partial_\lambda\in H^0(S,T_S)\) yields at every point \(s\in S\) (closed or geometric generic) a class \(v_s\in H^1(\mathcal K_s,T_{\mathcal K_s})\) with \(f_s^*v_s=g_s^*v_s\), classifying the restricted extension
\[
  0\longrightarrow T_{\mathcal K_s}\longrightarrow T_{\mathcal K}|_{\mathcal K_s}\longrightarrow\mathcal O_{\mathcal K_s}\longrightarrow0.
\]

To prove \(v_s\ne0\) at every closed point \(s\in S(k)\) (with \(\lambda_0=\lambda(s)\notin\{0,1,r\}\)), consider the cyclic Kummer projection \(\varpi:\mathcal K\to\mathbf P^1_z\times_k S\) of degree \(q+1\) (prime to \(p\)) with Galois group \(\Gamma=\mu_{q+1}\), totally ramified along the reduced preimage \(\mathcal R\) of the four disjoint sections \(\mathcal D=\{0,1,\lambda,\infty\}\subset\mathbf P^1_z\times_k S\). Because \(p\nmid(q+1)\), local coordinates \(x^{q+1}=z-\lambda\) near \(\mathcal R_\lambda\) (and similarly at \(0,1,\infty\)) show that \(d\varpi\) induces isomorphisms \(T_{\mathcal K/S}(-\mathcal R)\xrightarrow{\sim}\varpi^*T_{\mathbf P^1_z\times S/S}(-\mathcal D)\) and \(T_{\mathcal K}(-\mathcal R)\xrightarrow{\sim}\varpi^*T_{\mathbf P^1_z\times S}(-\mathcal D)\) compatibly with the projections to \(\pi_{\mathcal K}^*T_S\). Therefore \(v_s\) is the image of the logarithmic Kodaira–Spencer class \(\kappa_{\mathrm{log},s}\in H^1(\mathbf P^1_z,T_{\mathbf P^1_z}(-D_{\lambda_0}))\) of the moving divisor \(D_\lambda=[0]+[1]+[\lambda]+[\infty]\) under the composite
\[
  H^1\bigl(\mathbf P^1_z,T_{\mathbf P^1_z}(-D_{\lambda_0})\bigr)\xrightarrow{\ \varpi^*\ } H^1\bigl(K,T_K(-R)\bigr)\longrightarrow H^1(K,T_K),
\]
where \(K=\mathcal K_s=K_{q+1}(\lambda_0)\) and \(R=\mathcal R_s\).

On \(\mathbf P^1_z\), keeping \(0,1,\infty\) fixed on \(U_0=\mathbf P^1_z\setminus\{\lambda_0\}\) and keeping \(z-\lambda\) fixed on \(U_1=\mathbf P^1_z\setminus\{0,1,\infty\}\) represents \(\kappa_{\mathrm{log},s}\) by the Čech cocycle \(\partial_z\) on \(U_0\cap U_1\). Under Serre duality, pairing this cocycle with the quadratic differential \(\eta=(dz)^{\otimes2}/\bigl(z(z-1)(z-\lambda_0)\bigr)\in H^0(\mathbf P^1_z,\omega_{\mathbf P^1_z}^{\otimes2}(D_{\lambda_0}))\) yields
\[
  \operatorname{Res}_{z=\lambda_0}\frac{dz}{z(z-1)(z-\lambda_0)} = \frac{1}{\lambda_0(\lambda_0-1)}\ne0,
\]
so \(\kappa_{\mathrm{log},s}\ne0\) in every characteristic \(p\ge2\). Because \(p\nmid|\Gamma|\), taking \(\Gamma\)-invariants is exact, and \(\varpi^*\) maps \(H^1(\mathbf P^1_z,T_{\mathbf P^1_z}(-D_{\lambda_0}))\) isomorphically onto \(H^1(K,T_K(-R))^\Gamma\). Taking \(\Gamma\)-invariants of \(0\to T_K(-R)\to T_K\to T_K|_R\to0\) gives the exact sequence
\[
  0\longrightarrow H^0(K,T_K|_R)^\Gamma\longrightarrow H^1(K,T_K(-R))^\Gamma\longrightarrow H^1(K,T_K)^\Gamma.
\]
At each point \(P\in R\), a generator of \(\Gamma=\mu_{q+1}\) acts on a local uniformizer \(x\) by a primitive \((q+1)\)-st root of unity \(\zeta\ne1\), hence acts on \(T_{K,P}=k\cdot\partial_x\) by \(\zeta^{-1}\ne1\). Thus \(H^0(K,T_K|_R)^\Gamma=0\), so the composite \(H^1(\mathbf P^1_z,T_{\mathbf P^1_z}(-D_{\lambda_0}))\to H^1(K,T_K)\) is injective. Hence \(v_s\ne0\) for every \(s\in S(k)\), and therefore also at the geometric generic point \(\eta\) over \(K_0\).

## Generic strong semistability, cofinite instability, and clump branching

Because the Kodaira–Spencer class \(v_s\in W_1(Z_{q,r,\lambda(s)})\) is nonzero at every closed point \(s\in S(k)\), the classifying morphism \(S\to\mathcal H\) into the rigidified moduli scheme of common covers is unramified (hence separable) onto its one-dimensional reduced image \(T\subseteq\mathcal H\), and the restricted tangent bundle \(T_{\mathcal K}|_{\mathcal K_s}=E(\lambda(s))\) coincides with the Kodaira–Spencer extension along \(T\). By the [one-parameter family theorem](../partners/one_parameter_families_with_coreless_etale_self_correspondences.md), the geometric generic common cover \(Z_{q,r,\lambda}\) over \(K_0=\overline{\mathbf F_p(\lambda)}\) is clumpless (and coreless), and \(Z_{q,r,\lambda_0}\) is coreless for all but finitely many \(\lambda_0\in S_0(k)\).

Applying the [moduli dimension bound and clump dichotomy](moduli_dimension_and_clump_dichotomy_for_families_of_coreless_spans.md) directly to the one-parameter clumpless family \(\mathcal K\leftarrow\mathcal Z\to\mathcal K\) over \(S\) yields:

* strong semistability of \(E(\lambda)\) over \(K_0\);
* cofinite Frobenius instability of \(E(\lambda_0)\) over \(S_0(k)\) with least unstable pullback \(e(\lambda_0)\to\infty\) cofinitely, \(\dim W_1(Z_{q,r,\lambda_0})=1\), and unique matched clump \(S_K(\lambda_0)\) of exact size \((p^{e(\lambda_0)}-1)(q-1)\to\infty\) whenever \(Z_{q,r,\lambda_0}\) is coreless and \(p^{e(\lambda_0)}\ge4\);
* noncompactness of \(\operatorname{Aut}_k(M)\) for the branched tame orbifolds \((K_{q+1}(\lambda_0),mS_K(\lambda_0))\) for every integer \(m\ge2\) not divisible by \(p\) at every \(\lambda_0\in S_0(k)\) where \(Z_{q,r,\lambda_0}\) is coreless (by [tame branching along a clump](../towers/tame_branching_along_a_clump_preserves_noncompactness.md)).

Finally, if \(\lambda_0\in\mathbf F_q\setminus\{0,1,r\}\) and \(Z_{q,r,\lambda_0}\) is coreless, then by the [degree-\((q+1)\) four-point atlas classification](../partners/four_point_hyperelliptic_atlases_of_degree_q_plus_one.md) the preimage \(\pi^{-1}(\mathbf P^1(\mathbf F_q))\) is a matched clump of size \((q-1)^2\), which must coincide with the unique clump \(S_K(\lambda_0)\). Since \((q-1)^2\ge2(q-1)>q-1=a\), the [first-instability deformation bound](first_frobenius_instability_bounds_deformations_of_coreless_spans.md) gives \(W_1^0=0\), \(e(\lambda_0)\ge1\), and \((n+1)(q-1)^2=2(p^{e(\lambda_0)}-1)(q-1)\), i.e. \((n+1)(q-1)=2(p^{e(\lambda_0)}-1)\). For \(q\ge4\) this forces \(p^{e(\lambda_0)}-1\ge q-1\ge3\), hence \(p^{e(\lambda_0)}\ge4\), \(n=1\), and \(e(\lambda_0)=a\); for \(q=3\) (\(p=3,a=1\)) it gives \(n+1=3^{e(\lambda_0)}-1\), which again forces \(e(\lambda_0)=1=a\) (since \(e\ge2\) would force \(3^e\ge9\ge4\) and \(n=1\), giving \(2=3^e-1\)).
