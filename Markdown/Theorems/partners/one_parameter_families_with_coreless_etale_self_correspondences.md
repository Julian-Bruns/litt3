# One-parameter families with coreless étale self-correspondences

Fix **any** prime \(p\ge2\), a \(p\)-power \(q=p^a\ge3\) (so \(q\ge4\) when \(p=2\)), and \(r\in\mathbf F_q\setminus\{0,1\}\). For \(\lambda\notin\{0,1,r\}\), let
\[
  K_{q+1}(\lambda)\xleftarrow{\ f_\lambda\ } Z_{q,r,\lambda}\xrightarrow{\ g_\lambda\ } K_{q+1}(\lambda)
\]
be the symmetric bi-étale self-span of degree \(q+1\) from the [degree-\((q+1)\) four-point atlas classification](four_point_hyperelliptic_atlases_of_degree_q_plus_one.md).

## Generic clumplessness, corelessness, and cofinite specialization

1. **Function-field base (clumpless and coreless).** Over \(K_0=\overline{\mathbf F_p(\lambda)}\), no nonempty finite subset of \(\mathbf P^1_z(K_0)\) is closed under the correspondence \(z_1\leftrightarrow z_2\) on \(C_{q,r,\lambda}\). Consequently, the connected bi-étale self-span \(Z_{q,r,\lambda}\) is both **clumpless** (it has no nonempty finite matched clump \(f_\lambda^{-1}(S)=g_\lambda^{-1}(S)\)) and **coreless** over \(K_0\).
2. **Cofinite specialization over \(\overline{\mathbf F}_p\).** For **all but at most finitely many** \(\lambda_0\in\overline{\mathbf F}_p\setminus\{0,1,r\}\), the specialized span \(Z_{q,r,\lambda_0}\) is **coreless**. In particular, for all but finitely many \(\lambda_0\in\overline{\mathbf F}_p\setminus\{0,1\}\), the common-cover class of the four-point orbifold \(\mathcal O_{q+1}(\lambda_0)\) has **noncompact** étale symmetry group \(\operatorname{Aut}_{\overline{\mathbf F}_p}(M)\), and every curve in this class admits infinitely many coreless normalized self-images with monodromy primes dividing \(|\mathrm{PSL}_2(\mathbf F_q)|\).

## Non-isotrivial families in every characteristic

The following non-isotrivial one-parameter families of smooth hyperelliptic curves lie in the common-cover class of \(\mathcal O_{q+1}(\lambda)\), and therefore have noncompact étale symmetry group generically over \(\overline{\mathbf F_p(\lambda)}\) and at all but finitely many closed points over \(\overline{\mathbf F}_p\):

* **Genus \(q\) in every characteristic \(p\ge2\):** both \(K_{q+1}(\lambda)\) and \(C_{q,r,\lambda}\) for every \(q=p^a\ge3\) (in particular, genus-four families in characteristic two).
* **Genus \((q+1)/2\) for every odd \(q\ge3\):** the finite étale double quotient \(C_{q,r,\lambda}/\langle\sigma^{\epsilon_1}\iota_1\rangle\), as well as every finite étale atlas of the one-marked elliptic orbifold \((E_\lambda,\frac{q+1}{2}[O])\). At \(q=3\) (\(r=-1\)), this gives the explicit genus-two family in characteristic three
\[
  W^2 = (t^2+1)\Bigl((t^2+1)\bigl((\lambda+1)t+\lambda-1\bigr)^2+\lambda\Bigr).
\]
* **Genus \((q+3)/4\) for every \(q\equiv1\pmod4\):** both the finite étale \(V_4\)-quotient \(C_{q,r,\lambda}/H\) and, setting \(n=(q+1)/2\) and \(c=2\lambda-1\), the Chebyshev family
\[
  X_{q,c}:\quad v^2 = (t^2-1)\bigl(T_n(t)-c\bigr),
\]
where \(T_n\bigl((s+s^{-1})/2\bigr)=(s^n+s^{-n})/2\). The curve \(X_{q,c}\) is a finite étale degree-\(n\) atlas of \((E_\lambda,n[O])\). At \(q=5\) (\(n=3\), \(T_3(t)=4t^3-3t\)), this gives two non-isotrivial one-parameter families of genus-two curves in characteristic five.

[Proof](../../Proofs/partners/one_parameter_families_with_coreless_etale_self_correspondences.md).
