# Tame branching along a clump preserves noncompactness

Let \(X\) and \(Y\) be smooth projective connected curves of genus at least two over an algebraically closed field \(k\) of characteristic \(p\ge0\). Let \(X\xleftarrow{f}Z\xrightarrow{g}Y\) be a connected bi-étale span, and let
\[
  S_{Z,j} = f^{-1}(S_{X,j}) = g^{-1}(S_{Y,j})\qquad (j=1,\dots,t)
\]
be pairwise disjoint nonempty finite matched clumps on \(Z\). For integers \(m_1,\dots,m_t\ge1\) not divisible by \(p\), consider the tame [effective orbifolds](../../Definitions/orbifolds.md)
\[
  \mathcal X = \Bigl(X,\ \sum_{j=1}^t m_j S_{X,j}\Bigr),\qquad
  \mathcal Y = \Bigl(Y,\ \sum_{j=1}^t m_j S_{Y,j}\Bigr),
\]
with cyclic tame inertia of order \(m_j\) at each point of \(S_{X,j}\) (resp. \(S_{Y,j}\)) and trivial inertia elsewhere.

1. **Common-cover equivalence.** Both \(\mathcal X\) and \(\mathcal Y\) admit finite étale curve atlases, and \(\mathcal X\) and \(\mathcal Y\) lie in the same common-cover class: every curve atlas of \(\mathcal X\) shares a connected finite étale cover with every curve atlas of \(\mathcal Y\).
2. **Preservation of noncompactness.** Assume in addition that the span \(X\xleftarrow{f}Z\xrightarrow{g}Y\) is **coreless** (i.e. \(f^*k(X)\cap g^*k(Y)=k\) inside \(k(Z)\)). Then the common-cover class of \(\mathcal X\) and \(\mathcal Y\) has **noncompact** étale symmetry group \(\operatorname{Aut}_k(M)\): every curve atlas of \(\mathcal X\) (or \(\mathcal Y\)) admits a coreless bi-étale self-span, and therefore infinitely many coreless normalized self-images at fixed finite prime support.

In particular, there are no monodromy hypotheses on \(f\) or \(g\), and no restriction on the tame branching orders \(m_j\) beyond \(p\nmid m_j\). When \(k=\overline{\mathbf F}_p\) and \(Z\) is coreless, a nonempty finite clump is automatically unique (\(t\le1\)), whereas over general algebraically closed fields or for cored spans any finite collection of disjoint clumps may be branched with independent prime-to-\(p\) orders.

[Proof](../../Proofs/towers/tame_branching_along_a_clump_preserves_noncompactness.md).
