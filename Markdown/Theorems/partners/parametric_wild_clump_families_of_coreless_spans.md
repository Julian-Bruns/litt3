# Parametric wild Artin–Schreier clump families of coreless spans

Let \(k\) be an algebraically closed field of arbitrary characteristic \(p\ge2\). Let
\[
  X \xleftarrow{\ f\ } Z \xrightarrow{\ g\ } Y
\]
be a connected bi-étale span of smooth projective connected curves of genera \(g_X,g_Y,g_Z\ge2\) over \(k\), and let \(S_Z=f^{-1}(S_X)=g^{-1}(S_Y)\) be a nonempty finite matched clump (\(S_X\subset X(k)\), \(S_Y\subset Y(k)\)). Choose local uniformizers \(u_P\) at \(P\in S_X\) and \(v_Q\) at \(Q\in S_Y\), and suppose that all first-order transition coefficients \(c_z\in k^\times\), defined by
\[
  g^*v_{g(z)} \equiv c_z\,f^*u_{f(z)} \pmod{(f^*u_{f(z)})^2}\qquad (z\in S_Z),
\]
lie in a finite subfield \(\mathbf F_{q_0}\subset k\). **(When \(k=\overline{\mathbf F}_p\), this holds automatically for every choice of uniformizers and all sufficiently large \(q_0\).)**

Fix any integer \(d\ge1\), and let
\[
  U_d := \mathbf A^d_k \setminus \bigcup_{0\ne(c_1,\dots,c_d)\in\mathbf F_{q_0}^d}\Bigl\{\sum_{j=1}^d c_j\theta_j=0\Bigr\}
\]
be the complement of all \(\mathbf F_{q_0}\)-linear hyperplanes.

1. **Smooth projective \(d\)-parameter lift of the span (all \(p\ge2\), \(d\ge1\)).** There exist a smooth irreducible affine \(d\)-dimensional variety \(S'/k\) equipped with a finite étale morphism \(S'\to U_d\), and a smooth projective connected bi-étale family
   \[
     \mathcal X \xleftarrow{\ \tilde f\ } \mathcal Z \xrightarrow{\ \tilde g\ } \mathcal Y
   \]
   over \(S'\) lying finitely over \((X\xleftarrow{f}Z\xrightarrow{g}Y)\times_k S'\), such that:
   * The projections \(\mathcal X\to X\times_k S'\) and \(\mathcal Y\to Y\times_k S'\) are fibrewise Galois of degree \(q_0^d\) with elementary abelian group \((\mathbf F_{q_0})^d\), unramified outside \(S_X\times_k S'\) (respectively \(S_Y\times_k S'\)), and totally ramified at every point of \(S_X\) (respectively \(S_Y\)) with all nontrivial characters of conductor jump \(1\) (different exponent \(2(q_0^d-1)\)), giving constant fibre genera
     \[
       g(\mathcal X_s) = 1 + q_0^d\bigl(g_X-1+|S_X|\bigr) - |S_X|,\qquad
       g(\mathcal Y_s) = 1 + q_0^d\bigl(g_Y-1+|S_Y|\bigr) - |S_Y|.
     \]
     In particular, if \(|S_X|=1\) and \(X\) has \(p\)-rank \(0\), then every geometric fibre \(\mathcal X_s\) has \(p\)-rank \(0\); and if \(X\) is **ordinary** (\(\gamma_X=g_X\)), then every geometric fibre \(\mathcal X_s\) is **ordinary** (\(\gamma(\mathcal X_s)=g(\mathcal X_s)\)).
   * The reduced preimages \(\mathcal S_{\mathcal X}\subset\mathcal X\) of \(S_X\times_k S'\) and \(\mathcal S_{\mathcal Y}\subset\mathcal Y\) of \(S_Y\times_k S'\) are disjoint unions of \(|S_X|\) (respectively \(|S_Y|\)) sections forming a matched clump \(\tilde f^{-1}(\mathcal S_{\mathcal X})=\tilde g^{-1}(\mathcal S_{\mathcal Y})\) on \(\mathcal Z\) (and every disjoint matched clump of \(Z\) pulls back to a disjoint matched clump of \(\mathcal Z\)).
   * When \(X=Y\), \(S_X=S_Y\), and \(v_P=u_P\) for every \(P\in S_X\), one may take \(\mathcal Y=\mathcal X\) identically, producing a smooth projective \(d\)-parameter bi-étale **self-span** \(\mathcal X\xleftarrow{\tilde f}\mathcal Z\xrightarrow{\tilde g}\mathcal X\).
2. **Corelessness on every geometric fibre and exact moduli dimension \(d\).**
   * Both moduli classifying morphisms \(\mu_X:S'\to\mathcal M_{g(\mathcal X_s)}\) and \(\mu_Y:S'\to\mathcal M_{g(\mathcal Y_s)}\) have **finite fibres** everywhere, so \(\dim\mu_X(S')=\dim\mu_Y(S')=d\).
   * If \(X\xleftarrow{f}Z\xrightarrow{g}Y\) is **coreless** over \(k\), then **every** geometric fibre \(\mathcal X_{\bar s}\xleftarrow{\tilde f_{\bar s}}\mathcal Z_{\bar s}\xrightarrow{\tilde g_{\bar s}}\mathcal Y_{\bar s}\) (both over every closed point \(s\in S'(k)\) and over the geometric generic point \(\overline{k(S')}\)) is **coreless**. Consequently, \(\operatorname{Aut}_{\overline{k(S')}}(M_{\mathcal X_{\bar\eta}})\) and every \(\operatorname{Aut}_k(M_{\mathcal X_s})\) (\(s\in S'(k)\)) are **noncompact** (by the [coreless dichotomy](../towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md); compare [wild clump branching](../towers/wild_branching_along_a_clump_preserves_noncompactness.md)).
   * **Preservation of pure pro-\(p\) monodromy and \(d\)-parameter ordinary pro-\(p\) families (all \(p\ge2\), \(d\ge1\)).** If both \(f\) and \(g\) have finite \(p\)-group monodromy (more generally, monodromy primes contained in a set \(S\) with \(p\in S\)), then on every geometric fibre \(\bar s\) both \(\tilde f_{\bar s}\) and \(\tilde g_{\bar s}\) also have finite \(p\)-group monodromy (respectively monodromy primes in \(S\)). Applying this to a clumped coreless pure pro-\(p\) self-span of the ordinary curve \(X_c\) from [noncompactness of pro-\(p\) towers](../towers/compactness_for_abelian_towers_and_noncompactness_of_pro_p_etale_towers.md) yields, for **every** prime \(p\ge2\) and **every** dimension \(d\ge1\), a smooth irreducible \(d\)-dimensional family \(\mathcal X\to S'\) of **ordinary** curves (exact moduli dimension \(d\)) whose pure pro-\(p\) étale symmetry group \(\operatorname{Aut}_K(M_{\mathcal X_{\bar s}}^{\{p\}})\) is **noncompact** on **every** geometric fibre—including over the function field \(K=\overline{k(S')}\) of transcendence degree \(d\).

[Proof](../../Proofs/partners/parametric_wild_clump_families_of_coreless_spans.md).
