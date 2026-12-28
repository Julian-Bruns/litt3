# Global \(\mathrm{PGL}_2(\mathbf C_t)\)-homomorphism, algebraization dichotomy, and semistable pro-\(p\) rigidity

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). This theorem completely eliminates every automorphism, orbifold, hyperelliptic, and characteristic-two restriction from single-point full-\(M\) compactness whenever the Lange–Stühler cover \(Y_0\) is ordinary (or has Frobenius-semisimple lifting obstructions \(\mathrm{obs}_m\)), and removes the ordinarity hypothesis on \(X_0\) and \(Y_0\) from the global \(\mathrm{PGL}_2(\mathbf C_t)\)-homomorphism and sharp contraction dichotomy for **every** generically ordinary curve (including supersingular \(X_0\) and \(Y_0\)).

## Part 1: Global \(\mathrm{PGL}_2(\mathbf C_t)\)-homomorphism, algebraization dichotomy, and unconditional single-point full-\(M\) compactness for ordinary Lange–Stühler covers (all \(p\ge2\), all \(g\ge2\))

Let \(R=k[[t]]\) with fraction field \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be **any** smooth projective connected curve of genus \(g_X\ge2\) with nonzero **strongly semistable** Kodaira–Spencer extension \(E_{v_X(0)}\). Put \(U=\pi_1(X_{\bar K})\), \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\), \(N=\ker(U\twoheadrightarrow\pi_1(X_0))\), \(H=N_G(N)\), and \(G_0=\{x\in G:\|x\|_{\mathrm{BT}}=0\}\ge H\).

Suppose \(E_{v_X(0)}\) admits a good-reduction Galois Lange–Stühler cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\) (\(U_Y\trianglelefteq U\), \(N\le U_Y\), \(F_{Y_0,\mathrm{abs}}^{r*}E_{v_Y(0)}\cong L_0^\vee\oplus L_0^\vee\), canonical pencil \(\psi_0=\mathrm{Frob}_{p^{i_0}}\circ s_0:Y_0\to\mathbf P^1_k\)) such that \(Y_0\) is **ordinary** (automatic whenever any cover trivializing \(\mathbf P(E_{r''})\) for some \(r''\ge r\) is ordinary, when \(Y_0\) is chosen minimal) or, more generally, has Frobenius-semisimple lifting obstructions \(\mathrm{obs}_m\) along its canonical good-reduction pro-\(p\) tower \(\mathcal Y_R^{(m)}\to\mathcal Y_R\) (\(U_Y^{(m)}\trianglelefteq U_Y\), \(U_Y^{(\infty)}:=\bigcap_{m\ge1}U_Y^{(m)}\ge N\), \(\Pi_p=\operatorname{Gal}(\mathcal Y_R^{(\infty)}/\mathcal Y_R)\)).

1. **Global continuous homomorphism \(\mathcal A:G\to\mathrm{PGL}_2(\mathbf C_t)\) (all \(i_0\ge0\)).** Fixing for each \(x\in G\) the canonical connected curves \(Z_m(x)\) with function fields \(M^{U_Y^{(m)}\cap xU_Y^{(m)}x^{-1}}\), the global Kronecker-square matrices \(A_x\in\mathrm{PGL}_2(\mathbf C_t)\) of [pro-\(p\) formal pencil rigidity](pro_p_formal_pencil_rigidity_single_point_compactness_and_universal_compact_curves.md) satisfy \(A_{x_1x_2}=A_{x_2}A_{x_1}\) for all \(x_1,x_2\in G\), defining a **continuous group homomorphism**
   \[
     \mathcal A : G = \operatorname{Aut}_{\bar K}(M_{X_{\bar K}}) \longrightarrow \mathrm{PGL}_2(\mathbf C_t),
     \qquad
     \mathcal A(x) := A_x^{-1},
   \]
   such that:
   * \(\mathcal A|_{U_Y}(u)=\rho_{\mathrm{pro}\text{-}p}(\Phi(u))^{-1}\in\ker(\mathrm{PGL}_2(R)\to\mathrm{PGL}_2(k))\) for all \(u\in U_Y\), hence \(N\le U_Y^{(\infty)}\le\ker(\mathcal A)\trianglelefteq G\);
   * \(\mathcal A^{-1}(\mathrm{PGL}_2(\mathcal O_{\mathbf C_t}))=G_0\).
2. **Universal algebraization dichotomy (all \(i_0\ge0\)).** Exactly one of the following holds:
   * **(\(\mathcal A(U_Y)\) finite — global algebraization and full compactness):** \(\ker(\rho_{\mathrm{pro}\text{-}p})\) is open in \(\Pi_p\), so there exists a single finite good-reduction Galois \(p\)-cover \(\mathcal Y_R^{(M)}\to\mathcal Y_R\) on which the formal pencils \(\psi_m\) (\(m\ge M\)) descend and algebraize to a nonconstant projective \(R\)-morphism \(\psi:\mathcal Y_R^{(M)}\to\mathbf P^1_R\) satisfying \(\psi_{\bar K}\circ f_{2,M}=A_x\circ\psi_{\bar K}\circ f_{1,M}\) (\(A_x\in\mathrm{PGL}_2(\bar K)\)) for every \(x\in G\); thus every \(x\in G\) stabilizes \(\bar K(\psi_{\bar K})\subset M^{U_Y^{(M)}}\subset M\) setwise, and **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact**.
   * **(\(\mathcal A(U_Y)\) infinite — exact reduction to \(G_0\)):** **\(G=G_0\)** (every element \(x\in G\) has \(\|x\|_{\mathrm{BT}}=0\) and \(\mathcal H_1(W_x)=\mathcal H_2(W_x)\)).

   In particular, for **every \(i_0\ge0\)**, **\(G\) is compact if and only if \(G_0\) is compact** (equivalently, if and only if \(K_0=\ker(\rho:G_0\to\mathrm{PGL}_2(k))\) is compact).
3. **Unconditional single-point full-\(M\) compactness (all \(p\ge2\), all \(g_X\ge2\), zero orbifold/tameness/characteristic restrictions).** Assume \(i_0=0\) (automatic whenever \(r\ge1\) is minimal among ordinary covers in **every** characteristic \(p\ge2\), or whenever \(p\ge3\) and \(p\nmid(g_X-1)\), or whenever \(r=0\) and \([v_X(0)]\notin\mathcal F_{X_0}^{(p)}\) by [universal separability](universal_separability_of_lange_stuhler_pencils_and_generic_single_point_compactness.md)). Then \(G_0=H=N_G(N)\) is compact, and therefore **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact**—with **no** hypothesis on \(U\trianglelefteq H\), tameness of \(H/U\), \(g(Y_{H,\bar K})\), \(e_{\max}(s_0)\), hyperellipticity, or \(\Gamma\) (resolving in particular every wild-orbifold and characteristic-\(2\) hyperelliptic case with ordinary \(Y_0\), including unipotent \(\Gamma=(\mathbf Z/2\mathbf Z)^b\) and dihedral \(D_{2n}\) with \(g(Y_0/\langle\iota_0\rangle)=1\)). Moreover, if \(\mathcal A(U_Y)\) is infinite then \(G=H=N_G(N)\) exactly (no bad-reduction twin covers exist).
4. **Automatic-ordinarity Deuring–Shafarevich corollary for ordinary curves (all \(p\ge2\), all \(g\ge2\)).** Let \(\mathcal X\to S\) be **any** smooth projective non-isotrivial one-parameter family of genus-\(g\) curves over \(k=\overline{\mathbf F}_p\) (\(p\ge2\), \(g\ge2\)). If there exists **even one** smooth closed point \(s_0\in S(k)\) where \(X_{s_0}\) is **ordinary** and \(v(s_0)\ne0\) has strongly semistable \(E_{v(s_0)}\) with **\(p\)-group projective monodromy** at its minimal \(r\ge0\) (equivalently, \(E_r=F_{X_0,\mathrm{abs}}^{r*}E_{v(s_0)}\) is a unipotent extension \(0\to L_1^\vee\to E_r\to L_1^\vee\to0\), including every strictly semistable Schiffer sum \(v\in\mathcal S_{X_{s_0}}^{\mathrm{tot}}\) with \(\mathcal O(2D)\otimes T_{X_{s_0}}\in J(X_{s_0})[p^r]\), and in particular every effective theta characteristic \(2D\sim K_{X_{s_0}}\) at \(r=0\)) and \(i_0=0\) (automatic for every \(r\ge1\), every \(p\ge3\) with \(p\nmid(g-1)\), every \(D\) containing a point of multiplicity prime to \(p\), and every \([v(s_0)]\notin\mathcal F_{X_{s_0}}^{(p)}\)), then the minimal Galois Lange–Stühler cover \(Y_0\to X_{s_0}\) is **automatically ordinary** by Deuring–Shafarevich, and **both \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) are unconditionally compact on all of \(M\)** (with no \(p\ge4g-3\) or \(g(Y_H)\ge1\) hypothesis—closing in particular every Weierstrass Schiffer direction on every ordinary genus-\(2\) curve in characteristic \(3\) and every odd-multiplicity theta Schiffer direction on every ordinary hyperelliptic curve in characteristic \(2\)).

## Part 2: Semistable pro-\(p\) formal pencil rigidity for all generically ordinary curves (zero ordinarity hypothesis on \(X_0\) or \(Y_0\))

Drop all ordinarity and semisimple-obstruction hypotheses on \(X_0\) and \(Y_0\): let \(\mathcal X_R\to\operatorname{Spec} R\) (\(p\ge2, g_X\ge2\)) have nonzero **strongly semistable** \(E_{v_X(0)}\) and a good-reduction Galois Lange–Stühler cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\) (\(F_{Y_0,\mathrm{abs}}^{r*}E_{v_Y(0)}\cong L_0^\vee\oplus L_0^\vee\), where \(X_0\) and \(Y_0\) may have **arbitrary \(p\)-rank**, including supersingular \(\gamma(X_0)=\gamma(Y_0)=0\)), and assume **only that the generic fibre \(Y_{\bar K}\) is ordinary** (\(\gamma(Y_{\bar K})=g(Y_0)\)). Let \(Y_{\bar K}^{(m)}\to Y_{\bar K}\) be the canonical maximal elementary abelian \(p\)-tower of the **generic fibre** \(Y_{\bar K}\) (\(U_Y^{(m)}:=\pi_1(Y_{\bar K}^{(m)})\trianglelefteq U_Y\), \(\Pi_p^{\mathrm{gen}}:=\varprojlim_m\operatorname{Gal}(Y_{\bar K}^{(m)}/Y_{\bar K})=\pi_1^{(p)}(Y_{\bar K})\)).

1. **Zero-denominator integral cohomology vanishing and canonical evaluation map.** Choosing an ascending tower of finite separable extensions \(K=K_1\subseteq K_2\subseteq\cdots\subset\bar K\) (valuation rings \(R_m\)) and equivariant semistable models \(\mathcal Y^{(m)}/R_m\) of \(Y_{K_m}^{(m)}\) with compatible morphisms \(\pi_{m+1,m}:\mathcal Y^{(m+1)}\to\mathcal Y^{(m)}\times_{R_m}R_{m+1}\) (where \(\mathcal Y^{(1)}=\mathcal Y_R\)):
   * for every \(m\ge1\), \(H^1(\mathcal Y^{(m)},\mathcal O_{\mathcal Y^{(m)}})\) is free over \(R_m\) and \(\pi_{m+1,m}^*:H^1(\mathcal Y^{(m)}_{R_{m+1}},\mathcal O)\to H^1(\mathcal Y^{(m+1)},\mathcal O)\) is **identically zero** (and hence zero modulo \(t\));
   * consequently, \(\sigma_1\) lifts compatibly to isomorphisms \(\sigma_m:\pi_m^*\mathcal E|_{\mathcal Y^{(m)}/(t^m)}\xrightarrow{\sim}\mathcal L_m^\vee\oplus\mathcal L_m^\vee\) for every \(m\ge1\), inducing compatible morphisms \(\psi_m:\mathcal Y^{(m)}/(t^m)\to\mathbf P^1_{R_m/(t^m)}\), a continuous pro-\(p\) monodromy \(\rho_{\mathrm{pro}\text{-}p}:\pi_1^{(p)}(Y_{\bar K})\to\ker(\mathrm{PGL}_2(\mathcal O_{\mathbf C_t})\to\mathrm{PGL}_2(k))\), and a canonical \(t\)-adic evaluation map
     \[
       \widehat\Psi : \widetilde Y(\mathbf C_t) := \varprojlim_m Y^{(m)}(\mathbf C_t) \longrightarrow \mathbf P^1(\mathbf C_t)
     \]
     whose reduction modulo \(\mathfrak m_{\mathbf C_t}\) satisfies \(\overline{\widehat\Psi(\tilde y)}=\psi_0(\mathrm{red}_Y(y_1))\) for all \(\tilde y=(y_m)\in\widetilde Y(\mathbf C_t)\).
2. **Global \(\mathrm{PGL}_2(\mathbf C_t)\)-homomorphism and sharp contraction dichotomy without \(Y_0\)-ordinarity.** Global Kronecker-square constancy on semistable models \(\mathcal Z_m(x)^{\mathrm{st}}/(t^m)\) produces a **continuous group homomorphism**
   \[
     \mathcal A : G = \operatorname{Aut}_{\bar K}(M_{X_{\bar K}}) \longrightarrow \mathrm{PGL}_2(\mathbf C_t),
     \qquad
     \mathcal A(x) := A_x^{-1},
   \]
   satisfying \(\widehat\Psi(\tilde f_2(\tilde w))=A_x\cdot\widehat\Psi(\tilde f_1(\tilde w))\) for every \(x\in G\) and \(\tilde w\in\varprojlim_m Z_m(x)(\mathbf C_t)\), restricting on \(U_Y\) to \(\rho_{\mathrm{pro}\text{-}p}(\Phi(u))^{-1}\), and obeying the **sharp contraction dichotomy on all of \(G\)**:
   \[
     x\in G_0 \;\Longleftrightarrow\; \mathcal A(x)\in\mathrm{PGL}_2(\mathcal O_{\mathbf C_t}) \;\Longleftrightarrow\; \mathcal H_1(W_x)\cap\mathcal H_2(W_x)\ne\varnothing,
   \]
   with **\(T_{W_x}=0\) identically on \(J(X_{\bar K})\) for every \(x\in G\setminus G_0\)**.
3. **Unconditional reduction of full-\(G\) compactness to \(G_0\) (even for supersingular \(X_0,Y_0\)).** Keep \(Y_{\bar K}\) ordinary (with arbitrary non-ordinary or supersingular \(X_0,Y_0\)):
   * If \(G_0\) is compact and \(g(Y_{G_0,\bar K})\ge1\), then **\(G=G_0\) is unconditionally compact**.
   * If \(Y_0\) is minimal, \(G_0=H\), \(U\trianglelefteq H\), and no order-\(p\) element of \(F=H/U\) fixes a point of \(X_0\) (automatic for every odd-characteristic hyperelliptic curve with \(H/U=\langle\iota\rangle\) and every curve with \(U\trianglelefteq H\) when \(p>2g_X+1\)), then \(\bar\rho(J_{U_Y}(g^{-1}))\le U(\alpha_2)\) for every \(g\in G\setminus H\), forcing **\(G=G_0=H\) unconditionally compact**.
   * In particular, whenever \(p>12(g_X-1)\), non-isotriviality excludes purely tame triangle orbifolds (bounding every effective orbifold atlas of \(X_{\bar K}\) to degree \(\le12(g_X-1)<p\)), so every compact subgroup of \(G\) containing \(U\) lies in \(H=N_G(N)\); when also \(U\trianglelefteq H\) (automatic for **every** \(X_0\in U_g(\overline{\mathbf F}_p)\), \(g\ge2\), ordinary or supersingular!), this yields the complete equivalence
     \[
       G \text{ is compact} \;\Longleftrightarrow\; G = H \;\Longleftrightarrow\; G_0 \text{ is compact} \;\Longleftrightarrow\; K_0 \text{ is compact}.
     \]

## Part 3: Sharp cohomological boundary of formal trivialization (all \(p\ge2\), all \(g\ge2\))

Let \(C\) be **any** smooth projective connected curve over an algebraically closed field \(L\) of characteristic \(p\ge2\). For **every** cover \(\pi:C'\to C\) (arbitrary degree, Galois or not),
\[
  \ker\Bigl(\pi^*:H^1(C,\mathcal O_C)\longrightarrow H^1(C',\mathcal O_{C'})\Bigr) \;\subseteq\; H^1(C,\mathcal O_C)^{\mathrm{ss}}
\]
(so \(\pi^*\) is always injective on the Frobenius-nilpotent subspace \(H^1(C,\mathcal O_C)^{\mathrm{nilp}}\)). Consequently:
1. on a special fibre \(Y_0/k\), good-reduction formal trivialization along finite covers of \(Y_0\) can kill \(\mathrm{obs}_m\) if and only if \(\mathrm{obs}_m\in\mathfrak{gl}_2\otimes_k H^1(Y_0^{(m)},\mathcal O)^{\mathrm{ss}}\) for all \(m\ge1\);
2. on a generic fibre \(Y_{\bar K}/\bar K\), there exists a cover killing all of \(H^1(Y_{\bar K},\mathcal O_{Y_{\bar K}})\) (as used in Part 2) **if and only if** \(Y_{\bar K}\) is ordinary.

[Proof](../../Proofs/actions/global_pgl2_homomorphism_algebraization_dichotomy_and_semistable_pro_p_rigidity.md).
