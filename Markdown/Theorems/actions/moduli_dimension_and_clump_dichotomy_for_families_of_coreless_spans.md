# Moduli dimension bound and clump dichotomy for families of coreless spans

Let \(k=\overline{\mathbf F}_p\) for **any** prime \(p\ge2\). Let \(S/k\) be an irreducible variety of finite type carrying a smooth projective connected bi-étale span
\[
  \mathcal X\xleftarrow{\ f\ }\mathcal Z\xrightarrow{\ g\ }\mathcal Y
\]
of hyperbolic curves of genera \(g_X,g_Y,g_Z\ge2\) whose geometric generic fibre \(Z_{\bar\eta}\) over \(K_0=\overline{k(S)}\) is **coreless**. Let \(d=\dim\mu(S)\ge0\) be the dimension of the image of the moduli classifying map \(\mu:S\to\mathcal M_{g_X}\).

## Universal moduli dimension bound

1. **Sharp upper bound on \(d\).** One has
   \[
     d \ \le\
     \begin{cases}
       \max\bigl(1,\ \min(g_X,g_Y)-2\bigr) & (p\ge3),\\
       \max\bigl(1,\ \min(g_X,g_Y)-1\bigr) & (p=2).
     \end{cases}
   \]
   In particular, \(d\le1\) whenever \(\min(g_X,g_Y)=2\) in **every** characteristic \(p\ge2\), and also whenever \(\min(g_X,g_Y)=3\) in every odd characteristic \(p\ge3\).
2. **Bounded-degree coreless loci in \(\mathcal M_g\).** For every genus \(g\ge2\) and every degree bound \(D\ge1\), the locus of curves \(X\in\mathcal M_g(k)\) admitting a coreless bi-étale span \(X\leftarrow Z\to Y\) (to any hyperbolic curve \(Y/k\)) with \(\deg(Z/X)\le D\) and \(\deg(Z/Y)\le D\) is a constructible subset of \(\mathcal M_g\) of dimension at most \(\max(1,g-2)\) (for \(p\ge3\)) or \(\max(1,g-1)\) (for \(p=2\)).
3. **Compactness of \(\operatorname{Aut}(M)\) over large-dimensional function fields.** Let \(S/k\) be an irreducible variety carrying a smooth projective curve \(\mathcal X\to S\) of genus \(g\ge2\) whose classifying map \(\mu:S\to\mathcal M_g\) has image of dimension \(d>\max(1,g-2)\) (for \(p\ge3\)) or \(d>\max(1,g-1)\) (for \(p=2\)). Then over \(K_0=\overline{k(S)}\), the geometric generic fibre \(X_{\bar\eta}\) admits **no** coreless bi-étale span to any smooth projective connected hyperbolic curve over \(K_0\); equivalently, every common finite étale cover with any curve over \(K_0\) has a core, and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is **compact**. This applies in particular to:
   * the geometric generic curve of \(\mathcal M_g\) for every \(g\ge2\) and every \(p\ge2\) (\(3g-3>\max(1,g-1)\)),
   * the geometric generic hyperelliptic curve of \(\mathcal H_g\) for every \(g\ge2\) and every \(p\ge2\) (\(2g-1>\max(1,g-1)\)), and
   * the geometric generic curve of every surface in \(\mathcal M_2\) (every \(p\ge2\)) or in \(\mathcal M_3\) (every odd \(p\ge3\)).

## Clump dichotomy for non-isotrivial coreless families

4. **Higher-dimensional families (\(d\ge2\)) force a generic moving clump.** If \(d\ge2\), then the geometric generic span \(Z_{\bar\eta}\) necessarily admits nonempty finite matched clumps \(S_{X,\bar\eta}\subset X_{\bar\eta}(K_0)\) and \(S_{Y,\bar\eta}\subset Y_{\bar\eta}(K_0)\) (\(f_{\bar\eta}^{-1}(S_{X,\bar\eta})=g_{\bar\eta}^{-1}(S_{Y,\bar\eta})\)) of sizes
   \[
     1\le |S_{X,\bar\eta}|\le
     \begin{cases}
       \lfloor(g_X-2)/d\rfloor & (p\ge3),\\
       \lfloor(g_X-1)/d\rfloor & (p=2),
     \end{cases}
     \qquad
     1\le |S_{Y,\bar\eta}|\le
     \begin{cases}
       \lfloor(g_Y-2)/d\rfloor & (p\ge3),\\
       \lfloor(g_Y-1)/d\rfloor & (p=2).
     \end{cases}
   \]
   Equivalently, every generically **clumpless** coreless family over \(k\) satisfies \(d\le1\) in every characteristic \(p\ge2\).
5. **Global clump invariance of \(\operatorname{Aut}(M)\) for \(d\ge2\) in odd characteristic.** Assume \(p\ge3\) and let \(S/k\) carry \(\mathcal X\to S\) of genus \(g\ge4\) with \(d=\dim\mu(S)\ge2\). If \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is noncompact over \(K_0=\overline{k(S)}\), then there is a **unique** nonempty finite subset \(S_{X,\bar\eta}\subset X_{\bar\eta}(K_0)\) (of size \(1\le|S_{X,\bar\eta}|\le\lfloor(g-2)/d\rfloor\)) whose valuation preimage in \(M_{X_{\bar\eta}}\) is preserved by the **entire** group \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\). Equivalently, \(S_{X,\bar\eta}\) is a matched clump of **every** bi-étale self-span of \(X_{\bar\eta}\) over \(K_0\), cored or coreless.
6. **One-parameter clumpless families (\(d=1\)) force cofinite Frobenius instability and unbounded clumps.** Suppose \(d=1\) and \(Z_{\bar\eta}\) is **clumpless** over \(K_0\) (which automatically implies corelessness). Replacing \(S\) by the smooth locus of its reduced image curve \(T\subseteq\mathcal H\) in the rigidified moduli scheme of bi-étale spans (which agrees with \(S\) generically whenever \(\mu\) is separable), the Kodaira–Spencer extension \(0\to T_{X_{\bar\eta}}\to E_{\bar\eta}\to\mathcal O_{X_{\bar\eta}}\to0\) along \(T\) is **strongly semistable** over \(K_0\), whereas for all but finitely many closed points \(t\in T(k)\):
   * \(Z_t\) is coreless, \(\dim W_1(Z_t)=1\), and the specialized extension \(E_t\) is **not** strongly semistable, with least unstable Frobenius pullback \(e(t)\to\infty\) cofinitely;
   * \(Z_t\) acquires a unique nonempty finite matched clump \(S_{X,t}\subset X_t(k)\) (and \(S_{Y,t}\subset Y_t(k)\)) of exact sizes
     \[
       |S_{X,t}| = \bigl(p^{e(t)}-1\bigr)(g_X-1)\longrightarrow\infty,\qquad
       |S_{Y,t}| = \bigl(p^{e(t)}-1\bigr)(g_Y-1)\longrightarrow\infty;
     \]
   * for every integer \(m\ge2\) not divisible by \(p\), the tame orbifolds \((X_t,mS_{X,t})\) and \((Y_t,mS_{Y,t})\) share a common-cover class with **noncompact** étale symmetry group \(\operatorname{Aut}_k(M)\).

[Proof](../../Proofs/actions/moduli_dimension_and_clump_dichotomy_for_families_of_coreless_spans.md).
