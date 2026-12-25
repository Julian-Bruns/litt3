# Wild Artin–Schreier branching along a clump preserves noncompactness

Let \(X\) and \(Y\) be smooth projective connected curves of genus at least two over an algebraically closed field \(k\) of characteristic \(p>0\). Let \(X\xleftarrow{f}Z\xrightarrow{g}Y\) be a connected bi-étale span, and let
\[
  S_{Z,j} = f^{-1}(S_{X,j}) = g^{-1}(S_{Y,j})\qquad (j=1,\dots,t)
\]
be pairwise disjoint nonempty finite matched clumps on \(Z\). For each \(j\), fix local uniformizers \(u_P\) at \(P\in S_{X,j}\) and \(v_Q\) at \(Q\in S_{Y,j}\), and fix an integer \(m_j\ge1\). For each \(z\in S_{Z,j}\), write the truncated expansion of the étale local transition in \(k[[f^*u_{f(z)}]]\) as
\[
  g^*v_{g(z)} \equiv \sum_{i=1}^{m_j} c_{z,i}\,(f^*u_{f(z)})^i \pmod{(f^*u_{f(z)})^{m_j+1}}
\]
with \(c_{z,1}\in k^\times\). Suppose that for each \(j\) there is a finite subfield \(\mathbf F_{q_j}\subset k\) containing \(c_{z,1},\dots,c_{z,m_j}\) for every \(z\in S_{Z,j}\). **(When \(k=\overline{\mathbf F}_p\), this holds automatically for every choice of uniformizers, every \(m_j\ge1\), and all sufficiently large \(q_j\).)**

For each \(j\) and each \(P\in S_{X,j}\), let \(L_{q_j,m_j}(P)/\widehat{k(X)}_P\) be the finite elementary abelian Galois \(p\)-extension of degree \(q_j^{m_j-\lfloor m_j/p\rfloor}\) obtained by adjoining roots of
\[
  y^p - y = a\,u_P^{-r}\qquad \bigl(a\in\mathbf F_{q_j},\ 1\le r\le m_j,\ p\nmid r\bigr),
\]
and define \(L_{q_j,m_j}(Q)/\widehat{k(Y)}_Q\) identically for \(Q\in S_{Y,j}\) using \(v_Q\). Let \(\mathcal X_{\mathbf q,\mathbf m}\) (resp. \(\mathcal Y_{\mathbf q,\mathbf m}\)) be the smooth proper connected wild [effective orbifold](../../Definitions/orbifolds.md) on \(X\) (resp. \(Y\)) whose local Galois extension at each \(P\in S_{X,j}\) (resp. \(Q\in S_{Y,j}\)) is \(L_{q_j,m_j}(P)\) (resp. \(L_{q_j,m_j}(Q)\)), and unramified outside \(\bigcup_j S_{X,j}\) (resp. \(\bigcup_j S_{Y,j}\)).

1. **Existence of Galois atlases and common-cover equivalence.** Both \(\mathcal X_{\mathbf q,\mathbf m}\) and \(\mathcal Y_{\mathbf q,\mathbf m}\) admit canonical finite Galois abelian \(p\)-curve atlases, and they lie in the same common-cover class: every curve atlas of \(\mathcal X_{\mathbf q,\mathbf m}\) shares a connected finite étale cover with every curve atlas of \(\mathcal Y_{\mathbf q,\mathbf m}\). When \(t=1\), \(|S_{X,1}|=1\), and \(X\) has \(p\)-rank \(0\), the canonical Galois atlas \(X_{q_1,m_1}\to X\) is totally ramified at the clump point and also has \(p\)-rank \(0\).
2. **Preservation of noncompactness.** Assume in addition that the span \(X\xleftarrow{f}Z\xrightarrow{g}Y\) is **coreless** (i.e. \(f^*k(X)\cap g^*k(Y)=k\) inside \(k(Z)\)). Then the common-cover class of \(\mathcal X_{\mathbf q,\mathbf m}\) and \(\mathcal Y_{\mathbf q,\mathbf m}\) has **noncompact** étale symmetry group \(\operatorname{Aut}_k(M)\): every curve atlas admits a coreless bi-étale self-span (preserving the preimages of all clumps \(S_{X,j}\)), and therefore infinitely many coreless normalized self-images at a fixed finite set of monodromy primes. Moreover, if both legs \(f\) and \(g\) have finite \(p\)-group monodromy, then the canonical Galois atlas \(X_{q,m}\) (for any single clump, or iterated over \(j=1,\dots,t\)) admits a coreless bi-étale self-span whose legs also have finite \(p\)-group monodromy (preserving the clump preimages), so \(\operatorname{Aut}_k(M_{X_{q,m}}^{\{p\}})\) is **noncompact**.
3. **Iterated wild and tame clump branching over \(\overline{\mathbf F}_p\).** Over \(k=\overline{\mathbf F}_p\), starting from any coreless bi-étale span with a matched clump \(S_X\), any finite sequence of [tame clump branchings](tame_branching_along_a_clump_preserves_noncompactness.md) (arbitrary prime-to-\(p\) orders) and wild elementary abelian clump branchings as above (arbitrary jumps \(m\ge1\) and sufficiently large finite fields \(\mathbf F_q\)) preserves the existence of a coreless bi-étale self-span with matched clump and preserves noncompactness of \(\operatorname{Aut}_k(M)\).

[Proof](../../Proofs/towers/wild_branching_along_a_clump_preserves_noncompactness.md)
