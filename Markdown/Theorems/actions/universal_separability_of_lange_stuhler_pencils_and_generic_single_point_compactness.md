# Universal separability of Lange–Stühler pencils, generic single-point compactness, and hyperelliptic contraction rigidity

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). This theorem removes the separability hypothesis \(i_0=0\) from [pro-\(p\) formal pencil rigidity](pro_p_formal_pencil_rigidity_single_point_compactness_and_universal_compact_curves.md) for every minimal Lange–Stühler cover with \(r\ge1\) (and classifies the exact Frobenius-pullback obstruction at \(r=0\)), establishes Wronskian uniform inseparability bounds across all \(r\ge0\), upgrades single-point full-tower compactness to **arbitrary** strongly semistable directions admitting an ordinary Lange–Stühler cover whenever \(g(Y_{H,\bar K})\ge1\) (in particular on all of \(U_g(\overline{\mathbf F}_p)\) for \(g\ge3\) and \(p>12(g-1)\)), and derives sharp genus-\(0\) kernel rigidity and full hyperelliptic symmetry barriers on \(G\setminus H\) when \(g(Y_{H,\bar K})=0\).

## Part 1: Universal separability of minimal Lange–Stühler pencils and Wronskian bounds (all \(p\ge2\), all \(g\ge2\))

Let \(X_0/k\) be **any** smooth projective connected curve of genus \(g_X\ge2\) (ordinary or non-ordinary) with a nonzero **strongly semistable** Kodaira–Spencer extension \(0\to T_{X_0}\to E_{v_X(0)}\to\mathcal O_{X_0}\to0\). Let \(\pi_0:Y_0\to X_0\) be a Galois cover, \(r\ge0\) an integer, and \(\theta:F_{Y_0,\mathrm{abs}}^{r*}E_{v_Y(0)}\xrightarrow{\sim}L_0^\vee\oplus L_0^\vee\) a trivialization with induced canonical nonconstant pencil \(\psi_0=[s_1:s_2]=\mathrm{Frob}_{p^{i_0}}\circ s_0:Y_0\to\mathbf P^1_k\) (\(s_0\) finite separable, \(i_0\ge0\)).

1. **Automatic separability (\(i_0=0\)) at minimal \(r\ge1\).** Assume \(r\ge1\) and \(i_0\ge1\).
   * If \(p\ge3\) or \(r\ge2\) (no ordinarity hypothesis on \(Y_0\)), then \(F_{Y_0,\mathrm{abs}}^{(r-1)*}E_{v_Y(0)}\cong M_0^\vee\oplus M_0^\vee\) already splits on \(Y_0\) for \(M_0:=(\mathrm{Frob}_{p^{i_0-1}}\circ s_0)^*\mathcal O_{\mathbf P^1}(1)\).
   * If \(p=2\) and \(r=1\), then either \(E_{v_Y(0)}\cong M_0^\vee\oplus M_0^\vee\) already on \(Y_0\), or \(E_{v_Y(0)}\) is a strictly semistable theta-characteristic extension \(0\to M_0^\vee\to E_{v_Y(0)}\to M_0^\vee\to0\) with \(M_0^{\otimes2}\cong\Omega^1_{Y_0}\) (which splits at \(r=0\) on the maximal elementary abelian \(2\)-cover of \(Y_0\) whenever \(Y_0\) is ordinary).

   Consequently, whenever \((Y_0,r)\) is chosen among ordinary Galois covers of \(X_0\) with **minimal \(r\ge0\)** (or among arbitrary Galois covers for \(p\ge3\)), **\(r\ge1\) unconditionally forces \(i_0=0\)**.
2. **Exact classification of \(r=0\) with \(i_0\ge1\).** Assume \(r=0\) and \(i_0\ge1\) on a Galois cover \(\pi_0:Y_0\to X_0\). Then there exist a line bundle \(N_2\) on \(X_0\) satisfying
   \[
     N_2^{\otimes p^{i_0}} \;\cong\; \Omega^1_{X_0}
   \]
   and an exact sequence \(0\to N_2^\vee\to V_0\to\mathcal O_{X_0}\to0\) on \(X_0\) whose \(i_0\)-th absolute Frobenius pullback is \(0\to T_{X_0}\to E_{v_X(0)}\to\mathcal O_{X_0}\to0\). In particular:
   * \(p^{i_0}\mid(2g_X-2)\); thus for **every odd prime \(p\ge3\) with \(p\nmid(g_X-1)\)** (including every genus-two curve in every odd characteristic \(p\ge3\), and every genus \(g_X\ge2\) when \(p\ge g_X\)), \(r=0\) with \(i_0\ge1\) **never occurs**, so **\(i_0=0\) holds automatically** for every minimal Lange–Stühler cover;
   * in **every** characteristic \(p\ge2\) and genus \(g_X\ge2\), the locus of classes \([v_X(0)]\in\mathbf PH^1(X_0,T_{X_0})\) admitting \(r=0,i_0\ge1\) is contained in the finite union of proper projective linear subspaces
     \[
       \mathcal F_{X_0}^{(p)} := \bigcup_{N_2^{\otimes p}\cong\Omega^1_{X_0}} \mathbf P\Bigl(F_{X_0,\mathrm{abs}}^*H^1(X_0,N_2^\vee)\Bigr) \;\subsetneq\; \mathbf PH^1(X_0,T_{X_0})
     \]
     (each of dimension at most \((g_X-1)(1+2/p)-1\), hence codimension at least \((2-2/p)(g_X-1)\ge g_X-1\ge1\)). Thus every minimal ordinary Lange–Stühler cover of any \([v_X(0)]\notin\mathcal F_{X_0}^{(p)}\) automatically has **\(i_0=0\)**.
3. **Wronskian uniform ramification bound (all \(r\ge0\)).** Whenever \(i_0=0\) on a Galois cover \(\pi_0:Y_0\to X_0\), the Wronskian \(w(s_1,s_2):=s_1\,ds_2-s_2\,ds_1\in H^0(Y_0,L_0^{\otimes2}\otimes\Omega^1_{Y_0})\) is nonzero with \(\operatorname{Gal}(Y_0/X_0)\)-invariant zero divisor, forcing uniformly at every point \(P\in Y_0(k)\) (independent of \(\deg(\pi_0)\)):
   \[
     \operatorname{ord}_P\bigl(w(s_1,s_2)\bigr) \;\le\; (2p^r+2)(g_X-1)
     \qquad\text{and}\qquad
     e_P(s_0) \;\le\; (2p^r+2)(g_X-1) + 1
   \]
   (with \(\operatorname{ord}_P(w(s_1,s_2))\not\equiv-1\pmod p\), improving the ramification bound by \(1\) whenever \((2p^r+2)(g_X-1)\equiv-1\pmod p\)).

## Part 2: Generic single-point full-\(M\) compactness and semisimple-obstruction extension (all \(p\ge2\), all \(g\ge2\))

Let \(R=k[[t]]\), \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be a smooth projective connected curve of genus \(g_X\ge2\) with nonzero **strongly semistable** \(E_{v_X(0)}\). Put \(U=\pi_1(X_{\bar K})\), \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\), \(N=\ker(U\twoheadrightarrow\pi_1(X_0))\), \(H=N_G(N)\), and \(G_0=\{g\in G:\|g\|_{\mathrm{BT}}=0\}\ge H\).

1. **Semisimple-obstruction extension to arbitrary (possibly non-ordinary) \(Y_0\).** Let \(\pi_R:\mathcal Y_R\to\mathcal X_R\) be **any** good-reduction Galois cover (not assumed ordinary) with \(F_{Y_0,\mathrm{abs}}^{r*}E_{v_Y(0)}\cong L_0^\vee\oplus L_0^\vee\) and canonical pro-\(p\) tower \(\mathcal Y_R^{(m)}\to\mathcal Y_R\) of maximal elementary abelian \(p\)-covers. If at every step \(m\ge1\) the lifting obstruction \(\mathrm{obs}_m\in\mathfrak{gl}_2\otimes_k H^1(Y_0^{(m)},\mathcal O_{Y_0^{(m)}})\) lies in the Frobenius-semisimple subspace \(\mathfrak{gl}_2\otimes_k H^1(Y_0^{(m)},\mathcal O_{Y_0^{(m)}})^{\mathrm{ss}}\) (automatic when \(Y_0\) is ordinary), then all conclusions of Parts 1 and 2.1 of [pro-\(p\) formal pencil rigidity](pro_p_formal_pencil_rigidity_single_point_compactness_and_universal_compact_curves.md) hold verbatim.
2. **Unconditional compactness of \(G_0\) and full-\(G\) compactness for arbitrary strongly semistable directions.** Assume \(E_{v_X(0)}\) admits a good-reduction Lange–Stühler cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\) with \(Y_0\) ordinary (choosing a minimal \(r\ge0\) among ordinary Galois covers), and assume **either** \(r\ge1\), **or** \(p\ge3\) and \(p\nmid(g_X-1)\), **or** \([v_X(0)]\notin\mathcal F_{X_0}^{(p)}\). Then:
   * \(i_0=0\), **\(G_0=H=N_G(N)\) is unconditionally compact**, and **every** \(x\in G\setminus H\) is completely contracted (\(\mathcal H_1(W_x)\cap\mathcal H_2(W_x)=\varnothing\), \(T_{W_x}=0\)) with uniformly bounded inseparability degree
     \[
       p^{a_1(C)} \;\le\; (2p^r+2)(g_X-1) + 1
       \qquad \forall\,C\in\mathcal H_1(W_{x,Y});
     \]
   * **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact (\(G=H=N_G(N)\))** whenever **either** \(g(Y_{H,\bar K})\ge1\) (in particular whenever \(g(Y_H)\ge1\)), **or** \(r=0\) and \(p\ge 4g_X-3\) (covering every étale-trivializable strongly semistable \(E_{v_X(0)}\) with arbitrary finite projective monodromy in \(\mathrm{PGL}_2(k)\), strictly stable or strictly semistable, with no hypothesis on \(Y_H\)).
3. **Full-\(M\) single-point exact rigidity across \(U_g(\overline{\mathbf F}_p)\) (\(g\ge3, p>12(g-1)\)).** Let \(g\ge3\) and \(p>12(g-1)\), and let \(\mathcal X\to S\) be **any** smooth projective non-isotrivial one-parameter family of genus-\(g\) curves over \(k=\overline{\mathbf F}_p\). Suppose there exists **even one** closed point \(s_0\in S(k)\) such that \(X_{s_0}\in U_g(\overline{\mathbf F}_p)\) and \(v(s_0)\ne0\) has **strongly semistable** \(E_{v(s_0)}\) (strictly stable or strictly semistable, arbitrary \(r\ge0\), no Schiffer or theta hypothesis) admitting an ordinary Lange–Stühler cover \(Y_0\to X_{s_0}\). Then over both \(K=\widehat{k(S)}_{s_0}\) and \(K_0=\overline{k(S)}\), exact rigidity holds on all of \(M\):
   \[
     \operatorname{Aut}_{\bar K}(M_{X_{\bar K}}) \;=\; \pi_1(X_{\bar K})
     \qquad\text{and}\qquad
     \operatorname{Aut}_{K_0}(M_{X_{\bar\eta}}) \;=\; \pi_1(X_{\bar\eta}).
   \]

## Part 3: Genus-\(0\) kernel rigidity and hyperelliptic full-symmetry barrier when \(g(Y_{H,\bar K})=0\) (all \(p\ge2\), all \(g\ge2\))

Keep the smooth curve \(\mathcal X_R/R\) and assume \(G_0=H=N_G(N)\) is compact and every \(x\in G\setminus H\) satisfies \(\mathcal H_1(W_x)\cap\mathcal H_2(W_x)=\varnothing\) (and hence \(T_{W_x}=0\); automatic under the hypotheses of Part 2.2).

1. **Universal genus-\(0\) kernel rigidity on \(G\setminus H\).** For **every** \(g\in G\setminus H\):
   * for **every** open normal subgroup \(U'\trianglelefteq H\) with \(N\le U'\le U\) (corresponding to a good-reduction cover \(X'_{\bar K}\to X_{\bar K}\)), setting \(J_{U'}(g):=(H\cap gU'g^{-1})U'/U'\le H/U'\), the quotient curve \(X'_{\bar K}/J_{U'}(g)\) has **genus \(0\)**;
   * the closed subgroup \(K_\infty(g):=(H\cap gNg^{-1})\cdot N\le H\) is **open** in \(H\) of index at most \([H:U]\deg(W_g)\), equals \((H\cap gU'_0g^{-1})U'_0\) for some open normal \(U'_0\trianglelefteq H\) containing \(N\), and its fixed-field curve \(Z_g\) (with function field \(M_{X_{\bar K}}^{K_\infty(g)}\)) has **genus \(0\)**.
2. **Hyperelliptic full-symmetry and odd-prime Tate-module barriers.** Assume in addition that \(X_{\bar K}\) is hyperelliptic (with hyperelliptic involution \(\iota\)) and \(U\trianglelefteq H\) with \(H/U=\langle\iota\rangle\) (automatic for **every** \(X_0\in U_2(\overline{\mathbf F}_p)\) when \(p\ge13\)). Then for **every** \(g\in G\setminus H\):
   * \(H\subseteq(gUg^{-1})\cdot U\), **\(2\mid\deg(W_g)\)** (excluding **every** odd-degree bad-reduction or coreless twin cover of \(X_{\bar K}\)), and the normalized twin cover \(W_g\) carries commuting fixed-point-free involutions \(\tau_g,\sigma_g\in\operatorname{Aut}_{\bar K}(W_g)\) satisfying \(f_1\circ\tau_g=\iota\circ f_1\), \(f_2\circ\tau_g=f_2\), \(f_1\circ\sigma_g=f_1\), and \(f_2\circ\sigma_g=\iota\circ f_2\) (so the normalized joint image \(\Gamma_g\subset X_{\bar K}\times X_{\bar K}\) is the full preimage \((\pi_\iota\times\pi_\iota)^{-1}(\overline{\Gamma}_g)\) of a curve \(\overline{\Gamma}_g\subset\mathbf P^1\times\mathbf P^1\));
   * for **every** odd prime \(\ell\ne p\) and every \(n\ge1\), letting \(U_{\ell^n}=\ker(U\twoheadrightarrow H_1(X_0,\mathbf Z/\ell^n\mathbf Z))\trianglelefteq H\) with cover \(X_{\ell^n}\to X_{\bar K}\), every subgroup \(J\le H/U_{\ell^n}\) of index \(\ell^k\) in \(H/U_{\ell^n}\) satisfies the exact genus formula
     \[
       g\bigl(X_{\ell^n}/J\bigr) \;=\; \frac{(\ell^k-1)(g_X-1)}{2}
     \]
     (valid in **every** characteristic \(p\ge2\), including \(p=2\)); consequently \((U\cap gU_{\ell^n}g^{-1})\cdot U_{\ell^n}=U\) for all \(n\ge1\) and \(f_{1,*}(\ker f_{2,*})=T_\ell J(X_{\bar K})\).

[Proof](../../Proofs/actions/universal_separability_of_lange_stuhler_pencils_and_generic_single_point_compactness.md).
