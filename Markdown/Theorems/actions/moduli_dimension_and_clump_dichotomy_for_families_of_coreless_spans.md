# Moduli dimension bound, flat connection, and clump dichotomy for families of coreless spans

Let \(k=\overline{\mathbf F}_p\) for **any** prime \(p\ge2\). Let \(S/k\) be an irreducible variety of finite type carrying a smooth projective connected bi-étale span
\[
  \mathcal X\xleftarrow{\ f\ }\mathcal Z\xrightarrow{\ g\ }\mathcal Y
\]
of hyperbolic curves of genera \(g_X,g_Y,g_Z\ge2\) whose geometric generic fibre \(Z_{\bar\eta}\) over \(K_0=\overline{k(S)}\) is **coreless**. Let \(d=\dim\mu(S)\ge0\) be the dimension of the image of the moduli classifying map \(\mu:S\to\mathcal M_{g_X}\).

## Universal moduli dimension bound and compactness over function fields

1. **Factor-of-\(p\) upper bound on \(d\).** One has
   \[
     d \ \le\
     \begin{cases}
       \max\!\left(1,\ 1+\left\lfloor\dfrac{\min(g_X,g_Y)-3}{p}\right\rfloor\right) & (p\ge3),\\[2ex]
       \max\!\left(1,\ \left\lfloor\dfrac{\min(g_X,g_Y)-2}{2}\right\rfloor\right) & (p=2).
     \end{cases}
   \]
   In particular, \(d\le1\) whenever \(\min(g_X,g_Y)\le p+2\) in odd characteristic \(p\ge3\), and whenever \(\min(g_X,g_Y)\le5\) in characteristic \(p=2\).
2. **Bounded-degree coreless loci in \(\mathcal M_g\).** For every genus \(g\ge2\) and every degree bound \(D\ge1\), the locus of curves \(X\in\mathcal M_g(k)\) admitting a coreless bi-étale span \(X\leftarrow Z\to Y\) (to any hyperbolic curve \(Y/k\)) with \(\deg(Z/X)\le D\) and \(\deg(Z/Y)\le D\) is a constructible subset of \(\mathcal M_g\) of dimension at most \(\max(1,1+\lfloor(g-3)/p\rfloor)\) (for \(p\ge3\)) or \(\max(1,\lfloor(g-2)/2\rfloor)\) (for \(p=2\)).
3. **Compactness of \(\operatorname{Aut}(M)\) over large-dimensional function fields.** Let \(S/k\) be an irreducible variety carrying a smooth projective curve \(\mathcal X\to S\) of genus \(g\ge2\) whose classifying map \(\mu:S\to\mathcal M_g\) has image of dimension \(d>\max(1,1+\lfloor(g-3)/p\rfloor)\) (for \(p\ge3\)) or \(d>\max(1,\lfloor(g-2)/2\rfloor)\) (for \(p=2\)). Then over \(K_0=\overline{k(S)}\), the geometric generic fibre \(X_{\bar\eta}\) admits **no** coreless bi-étale span to any smooth projective connected hyperbolic curve over \(K_0\); equivalently, every common finite étale cover with any curve over \(K_0\) has a core, and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is **compact**. This applies in particular to:
   * the geometric generic curve of \(\mathcal M_g\) and of \(\mathcal H_g\) for every \(g\ge2\) and every \(p\ge2\),
   * the geometric generic curve of every surface in \(\mathcal M_g\) with \(2\le g\le p+2\) in every odd characteristic \(p\ge3\), and every surface in \(\mathcal M_g\) with \(2\le g\le5\) in characteristic \(p=2\).

## Canonical flat meromorphic connection and clump dichotomy

4. **Higher-dimensional families (\(d\ge2\)) force a generic moving clump and a full flat meromorphic connection.** Assume \(d\ge2\).
   * The geometric generic span \(Z_{\bar\eta}\) necessarily admits nonempty finite matched clumps \(S_{X,\bar\eta}\subset X_{\bar\eta}(K_0)\) and \(S_{Y,\bar\eta}\subset Y_{\bar\eta}(K_0)\) (\(f_{\bar\eta}^{-1}(S_{X,\bar\eta})=g_{\bar\eta}^{-1}(S_{Y,\bar\eta})\)) of sizes
     \[
       1\le |S_{X,\bar\eta}|\le
       \begin{cases}
         \left\lfloor\dfrac{g_X-2}{1+(d-1)p}\right\rfloor & (p\ge3),\\[2ex]
         \left\lfloor\dfrac{g_X-2}{\min(2d,\,2^d-1)}\right\rfloor & (p=2),
       \end{cases}
       \qquad
       1\le |S_{Y,\bar\eta}|\le
       \begin{cases}
         \left\lfloor\dfrac{g_Y-2}{1+(d-1)p}\right\rfloor & (p\ge3),\\[2ex]
         \left\lfloor\dfrac{g_Y-2}{\min(2d,\,2^d-1)}\right\rfloor & (p=2).
       \end{cases}
     \]
     Equivalently, every generically **clumpless** coreless family over \(k\) satisfies \(d\le1\) in every characteristic \(p\ge2\).
   * After passing to a nonempty smooth affine open \(U'\) of a finite étale cover of the reduced image \(T\subseteq\mathcal H\) in the rigidified moduli scheme of bi-étale spans (so \(\dim U'\ge d\) and the clump spreads out to a disjoint union of sections \(\mathcal S_X\subset\mathcal X_{U'}\)), **every** tangent vector at every point of \(U'\) lands in \(W_1^0\) (even in characteristic \(2\), where the \(e=1\) instability case is ruled out by the [Frobenius-instability slope barrier](frobenius_instability_slope_barrier_for_kodaira_spencer_extensions.md)). Consequently, the relative tangent exact sequence \(0\to T_{\mathcal X_{U'}/U'}(m\mathcal S_X)\to\mathcal E^{(m)}\to\pi^*T_{U'}\to0\) with \(m=\lfloor(g_X-2)/|S_{X,\bar\eta}|\rfloor\) admits a **unique canonical flat meromorphic connection** on the **entire** tangent bundle \(T_{U'}\):
     \[
       \sigma:T_{U'}\xrightarrow{\ \sim\ }\pi_*\mathcal E^{(m)}\subset\pi_*\bigl(T_{\mathcal X_{U'}}(m\mathcal S_X)\bigr),
     \]
     satisfying \(\sigma([v,w])=[\sigma(v),\sigma(w)]\) identically on \(\mathcal X_{U'}\). Its \(d'=\dim U'\ge d\) strictly increasing pole-order jumps \(1\le r_1<r_2<\dots<r_{d'}\le m\) along \(\mathcal S_X\) are **all congruent modulo \(p\)**, and obey the **\(p\)-curvature jump law**: every jump \(r_k\equiv-1\pmod p\) with \((p(r_k+1)-1)|S_{X,\bar\eta}|<2(g_X-1)\) satisfies \(p(r_k+1)-1\in\{r_1,\dots,r_{d'}\}\). In characteristic \(p=2\), this forces:
     - when \(|S_{X,\bar\eta}|=1\) (or \(g_X\in\{6,7\}\)), **all jumps \(r_1,\dots,r_{d'}\) are even**;
     - when all jumps are odd, one has \(|S_{X,\bar\eta}|\ge2\), \(r_{k+1}=2r_k+1\) for every \(1\le k\le d'-1\), and hence \(|S_{X,\bar\eta}|(2^{d'}-1)\le g_X-2\) (in particular \(2^d\le g_X/2\) and \(g_X\ge8\)).
5. **Global clump invariance of \(\operatorname{Aut}(M)\) for \(d\ge2\) in every characteristic, and realization in every dimension.** Let \(p\ge2\) be **any** prime and let \(S/k\) carry \(\mathcal X\to S\) of genus \(g\ge2\) with \(d=\dim\mu(S)\ge2\) (so automatically \(g\ge p+3\) for \(p\ge3\) and \(g\ge6\) for \(p=2\) whenever \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is noncompact). If \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is noncompact over \(K_0=\overline{k(S)}\), then there is a **unique** nonempty finite subset \(S_{X,\bar\eta}\subset X_{\bar\eta}(K_0)\) (of size \(1\le|S_{X,\bar\eta}|\le\lfloor(g-2)/(1+(d-1)p)\rfloor\) for \(p\ge3\), or \(\lfloor(g-2)/\min(2d,2^d-1)\rfloor\) for \(p=2\)) whose valuation preimage in \(M_{X_{\bar\eta}}\) is preserved by the **entire** group \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\). Equivalently, \(S_{X,\bar\eta}\) is a matched clump of **every** bi-étale self-span of \(X_{\bar\eta}\) over \(K_0\), cored or coreless. Conversely, in **every** characteristic \(p\ge2\) and for **every** dimension \(d\ge2\), both the [additive-polynomial families](../partners/higher_dimensional_families_of_coreless_spans_from_additive_polynomials.md) (for odd \(p\ge3\), with \(|S_{X,\bar\eta}|=1\)) and the [parametric wild Artin–Schreier clump families](../partners/parametric_wild_clump_families_of_coreless_spans.md) applied to any clumped closed specialization of the [one-parameter four-point families](../partners/one_parameter_families_with_coreless_etale_self_correspondences.md) from Part 6 (for every \(p\ge2\), including \(p=2\)) realize this regime, giving curves over function fields of arbitrary transcendence degree \(d\ge2\) whose \(\operatorname{Aut}_{K_0}(M)\) is **noncompact** yet admits **no clumpless self-span**.
6. **Sharp one-parameter coreless dichotomy and generic smoothness of \(\mathcal H[n]_k\) (\(d=1\), all \(p\ge2\)).** Assume \(d=1\), and let \(T\subseteq\mathcal H=\mathcal H_{g_X,g_Y,g_Z,d_1,d_2}[n]\) (\(n\ge3,p\nmid n\)) be the reduced Zariski closure of the image of \(S\) (after a finite étale level-\(n\) cover). Because \(\mathcal H\to\mathcal M_{g_X}[n]\) is unramified everywhere, \(T\) is automatically an irreducible **curve** (\(\dim T=1\)). Let \(E_{\bar\eta}\) be the rank-two Kodaira–Spencer extension \(0\to T_{X_{\bar\eta}}\to E_{\bar\eta}\to\mathcal O_{X_{\bar\eta}}\to0\) along \(T^{\mathrm{sm}}\), and define the generic instability index \(e_{\mathrm{gen}}(T):=\inf\{e\ge0:F^{e*}E_{\bar\eta}\text{ is unstable over }K_0\}\in\mathbf Z_{\ge0}\cup\{\infty\}\).
   * **Elimination of finite positive instability (\(e_{\mathrm{gen}}(T)\in\{0,\infty\}\) always):** By the [Frobenius-instability slope barrier](frobenius_instability_slope_barrier_for_kodaira_spencer_extensions.md), the intermediate regime \(1\le e_{\mathrm{gen}}(T)<\infty\) **never occurs**. Every one-parameter coreless curve falls into one of two sharp regimes:
     - **Case A (Generically clumpless \(\iff E_{\bar\eta}\) semistable \(\iff E_{\bar\eta}\) strongly semistable \(\iff e_{\mathrm{gen}}(T)=\infty\)):** For all but finitely many closed points \(t\in T(k)\), \(Z_t\) is coreless, \(E_t\) is Frobenius-unstable with least unstable pullback \(e(t)\to\infty\) cofinitely, \(W_1^0(Z_t)=0\), \(\dim W_1(Z_t)=1\), and \(Z_t\) acquires a unique nonempty finite matched clump \(S_{X,t}\subset X_t(k)\) (and \(S_{Y,t}\subset Y_t(k)\)) of exact sizes
       \[
         |S_{X,t}| = \bigl(p^{e(t)}-1\bigr)(g_X-1)\longrightarrow\infty,\qquad
         |S_{Y,t}| = \bigl(p^{e(t)}-1\bigr)(g_Y-1)\longrightarrow\infty.
       \]
     - **Case B (Generically clumped \(\iff E_{\bar\eta}\) unstable at \(e=0\iff e_{\mathrm{gen}}(T)=0\)):** \(e(t)=0\) cofinitely, and \(Z_{\bar\eta}\) admits a constant generic clump of size \(1\le s=|S_{X,t}|\le g_X-2\) with constant pole order \(m\ge1\) (\(ms\le g_X-2\), and symmetrically on \(Y\)), forcing \(\min(g_X,g_Y)\ge3\) in odd characteristic and \(\min(g_X,g_Y)\ge4\) in characteristic \(2\). Moreover, whenever \(m\equiv-1\pmod p\) we have \((p(m+1)-1)s\ge2(g_X-1)\) by the \(e=0\) foliation \(p\)-curvature barrier (so in characteristic \(2\), \(s=1\) forces \(m\) even, and \(m\) odd forces \(s\ge2\) and \(g_X\ge4\)).
   * **Generic smoothness (reducedness) of \(\mathcal H[n]_k\), small-genus clumplessness, and non-\(W_2\)-liftability:** At all but finitely many closed points \(t\in T(k)\) of any Case-A curve, we have \(\dim W_1(Z_t)=1\), so \(\mathcal O_{\mathcal H,t}\) is a one-dimensional regular local ring (discrete valuation ring): **\(\mathcal H\) is smooth of dimension \(1\) at \(t\)** (reduced, with no nilpotents, and \(T\) is the unique irreducible component of \(\mathcal H\) through \(t\), never contained in a higher-dimensional component), and \(Z_t\) admits **no** lift to \(W_2(k)\) (which also holds cofinitely in Case B for every odd \(p\ge3\)). In particular, **every** positive-dimensional coreless component of \(\mathcal H[n]_k\) with \(\min(g_X,g_Y)=2\) (in **every** characteristic \(p\ge2\)) or with \(\min(g_X,g_Y)=3\) in **characteristic \(2\)** lies in Case A (generically clumpless, strongly semistable \(E_{\bar\eta}\), generically smooth of dimension \(1\), cofinite \(e(t)\to\infty\), non-\(W_2\)-liftable); equivalently, **no** genus-two curve over any function field \(K_0=\overline{k(S)}\) (\(\operatorname{tr.deg} K_0\ge1\), any \(p\ge2\)), and **no** genus-three curve over any function field of characteristic \(2\), ever admits a clumped coreless bi-étale span.
   * **Clump branching and higher-dimensional spawning:** At all but finitely many closed points \(t\in T(k)\) (in both Case A and Case B), \(Z_t\) carries a nonempty finite matched clump \(S_{X,t}\subset X_t(k)\) and \(S_{Y,t}\subset Y_t(k)\); hence any finite iteration of [tame clump branchings](../towers/tame_branching_along_a_clump_preserves_noncompactness.md) (arbitrary prime-to-\(p\) orders) and [wild elementary abelian clump branchings](../towers/wild_branching_along_a_clump_preserves_noncompactness.md) along \(S_{X,t}\) and \(S_{Y,t}\) preserves common-cover equivalence and noncompactness of \(\operatorname{Aut}_k(M)\), and [parametric wild clump families](../partners/parametric_wild_clump_families_of_coreless_spans.md) produce smooth \(d'\)-parameter coreless families of **every** dimension \(d'\ge1\) lying over \(Z_t\).

[Proof](../../Proofs/actions/moduli_dimension_and_clump_dichotomy_for_families_of_coreless_spans.md).
