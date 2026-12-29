# Adjoint-ordinarity single-point compactness, supersingular full-tower rigidity, and Frobenius-factorization bounds

Work over \(k=\overline{\mathbf F}_p\) for a prime \(p\ge2\). This theorem replaces the \(Y_0\)-ordinarity hypothesis of [global \(\mathrm{PGL}_2(\mathbf C_t)\)-homomorphism](global_pgl2_homomorphism_algebraization_dichotomy_and_semistable_pro_p_rigidity.md) by a strictly weaker level-\(1\) **adjoint-ordinarity** criterion that requires neither \(X_0\), \(Y_0\), nor the generic fibre \(Y_{\bar K}\) to be ordinary; establishes the first unconditional single-point full-\(M\) compactness theorems at **\(100\%\) supersingular** curves (including Bolza in characteristic \(5\), every supersingular genus-\(2\) curve's Prym structure and \(y^2=x^5+1\) in characteristic \(3\), and an explicit supersingular family across every prime \(p\equiv3,5\pmod8\) with \(p\ge5\)); and resolves the Frobenius-foliated case \(j_0=i_0\) while establishing sharp uniform Temkin-different bounds for the remaining \(r=0,i_0\ge1\) locus.

## Part 1: Adjoint-ordinarity single-point full-\(M\) compactness (all \(p\ge2\), all \(g\ge2\), no ordinarity hypothesis on \(X_0\), \(Y_0\), or \(Y_{\bar K}\))

Let \(R=k[[t]]\) with fraction field \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be **any** smooth projective connected curve of genus \(g_X\ge2\) with nonzero **strongly semistable** Kodaira–Spencer extension \(E_{v_X(0)}\). Let \(r\ge0\) be the minimal exponent such that \(\mathbf P(E_r)=\mathbf P(F_{X_0,\mathrm{abs}}^{r*}E_{v_X(0)})\) is trivialized by a cover of \(X_0\), let \(\pi_0:Y_0\to X_0\) be the unique minimal Galois cover trivializing \(\mathbf P(E_r)\) with Galois group \(\Gamma=\operatorname{Gal}(Y_0/X_0)\le\mathrm{PGL}_2(k)\) and unique good-reduction lift \(\pi_R:\mathcal Y_R\to\mathcal X_R\) (\(U_Y\trianglelefteq U=\pi_1(X_{\bar K})\), canonical pencil \(\psi_0=\mathrm{Frob}_{p^{i_0}}\circ s_0:Y_0\to\mathbf P^1_k\)), and let \(\mathcal Y_R^{(m)}\to\mathcal Y_R\) (\(m\ge1\)) be its canonical good-reduction pro-\(p\) tower of maximal elementary abelian \(p\)-covers with finite \(p\)-groups \(P_m=\operatorname{Gal}(\mathcal Y_R^{(m)}/\mathcal Y_R)\). Put \(A_R:=\operatorname{Aut}_R(\mathcal X_R)=\operatorname{Aut}_{\bar K}(X_{\bar K})\), and let \(\widetilde\Gamma_A\le\operatorname{Aut}_R(\mathcal Y_R)\) (resp. \(\widetilde G_m\le\operatorname{Aut}_R(\mathcal Y_R^{(m)})\)) be the full group of \(R\)-automorphisms lifting \(A_R\) (so \(\Gamma\trianglelefteq\widetilde\Gamma_A\) and \(\widetilde G_m/P_m=\widetilde\Gamma_A\)).

1. **Hochschild–Serre invariance of nilpotent lifting obstructions across the entire pro-\(p\) tower.** Let \(\mathcal P_R:=\mathbf P(F_{\mathcal X_R,\mathrm{abs}}^{r*}\mathcal E_{\mathcal X})\) on \(\mathcal X_R\), and let \(C_1:\widetilde\Gamma_A\to\mathrm{PGL}_2(k)\) be the projective monodromy of the base trivialization \(\bar\sigma_1:\pi_0^*\mathcal P_R|_{Y_0}\xrightarrow{\sim}Y_0\times\mathrm{PGL}_2\). For every \(m\ge1\):
   * the Hochschild–Serre sequence for the \(P_m\)-torsor \(Y_0^{(m)}\to Y_0\) acting on \(\mathbf G_a\),
     \[
       0 \longrightarrow H^1(P_m,k) \longrightarrow H^1(Y_0,\mathcal O_{Y_0})
       \xrightarrow{\ \pi_m^*\ } H^1\bigl(Y_0^{(m)},\mathcal O_{Y_0^{(m)}}\bigr)^{P_m}
       \longrightarrow H^2(P_m,k) \longrightarrow 0,
     \]
     is \(F^*\)- and \(\widetilde\Gamma_A\)-equivariant with \(H^1(P_m,k)^{\mathrm{nilp}}=H^2(P_m,k)^{\mathrm{nilp}}=0\), yielding a canonical \(\widetilde\Gamma_A\)-equivariant isomorphism
     \[
       \pi_m^* : H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}}
       \xrightarrow{\ \sim\ }
       \Bigl(H^1\bigl(Y_0^{(m)},\mathcal O_{Y_0^{(m)}}\bigr)^{\mathrm{nilp}}\Bigr)^{P_m};
     \]
   * inductively, given a compatible \(\mathrm{PGL}_2\)-trivialization \(\bar\sigma_m\) of \(\pi_m^*\mathcal P_R|_{\mathcal Y_m^{(m)}}\), its lifting obstruction \(\mathrm{obs}_m(\bar\sigma_m)\in\mathfrak{pgl}_2\otimes_k H^1(Y_0^{(m)},\mathcal O_{Y_0^{(m)}})\) to \(\mathcal Y_{m+1}^{(m)}\) is invariant under the left \(\widetilde G_m\)-action \(\gamma\cdot(X\otimes\xi):=\operatorname{Ad}(C_1(\bar\gamma))(X)\otimes(\gamma^{-1})^*(\xi)\) (which is trivial on \(P_m\) in the first factor), so its Frobenius-nilpotent component lies in
     \[
       \Bigl(\mathfrak{pgl}_2\otimes_k H^1\bigl(Y_0^{(m)},\mathcal O_{Y_0^{(m)}}\bigr)^{\mathrm{nilp}}\Bigr)^{\widetilde G_m}
       \;\cong\;
       \Bigl(\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}}\Bigr)^{\widetilde\Gamma_A}
       \;\subseteq\;
       \Bigl(\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}}\Bigr)^{\Gamma}.
     \]
2. **Adjoint-ordinarity full-\(M\) compactness criterion.** Suppose the single level-\(1\) adjoint nilpotent space vanishes:
   \[
     \Bigl(\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}}\Bigr)^{\widetilde\Gamma_A} \;=\; 0
   \]
   (automatic whenever \(\bigl(\mathfrak{pgl}_2\otimes_k H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}}\bigr)^{\Gamma}=0\), strictly weaker than ordinarity of \(Y_0\), and requiring **neither** \(X_0\), \(Y_0\), **nor** \(Y_{\bar K}\) to be ordinary). Then for **every** \(m\ge1\), \(\mathrm{obs}_m(\bar\sigma_m)\) is Frobenius-semisimple, \(\bar\sigma_m\) lifts compatibly along \(\mathcal Y_R^{(m)}\) to vector-bundle trivializations \(\sigma_m:\pi_m^*\mathcal E|_{\mathcal Y_m^{(m)}}\xrightarrow{\sim}\mathcal L_m^\vee\oplus\mathcal L_m^\vee\), and **all conclusions of Part 1 of [global \(\mathrm{PGL}_2(\mathbf C_t)\)-homomorphism](global_pgl2_homomorphism_algebraization_dichotomy_and_semistable_pro_p_rigidity.md) hold verbatim**. In particular, whenever \(i_0=0\) (automatic for every minimal \(r\ge1\) when \(p\ge3\) or \(r\ge2\), every \(p\ge3\) with \(p\nmid(g_X-1)\), and every \([v_X(0)]\notin\mathcal F_{X_0}^{(p)}\)), **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact**—with no ordinarity hypothesis on \(X_0\), \(Y_0\), or \(Y_{\bar K}\), and no orbifold, tameness, \(U\trianglelefteq H\), \(g(Y_{H,\bar K})\), hyperelliptic, or characteristic-\(2\) hypothesis.
3. **Explicit Dickson classification of adjoint-ordinarity.** Putting \(N:=H^1(Y_0,\mathcal O_{Y_0})^{\mathrm{nilp}}\):
   * **Cyclic \(\Gamma=C_m\) (\(p\nmid m\), \(m\ge2\), all \(p\ge2\)):** corresponding to a character \(\eta\in J(X_0)[m]\),
     \[
       (\mathfrak{pgl}_2\otimes_k N)^{C_m} \;\cong\; H^1(X_0,\mathcal O)^{\mathrm{nilp}}\oplus H^1(X_0,\eta)^{\mathrm{nilp}}\oplus H^1(X_0,\eta^\vee)^{\mathrm{nilp}},
     \]
     vanishing iff \(X_0\) is ordinary and the single Frobenius orbit of \(\eta^{\pm1}\) avoids \(\Theta_{X_0}^{\mathrm{Ray}}\) (regardless of non-ordinarity of all other eigenspaces \(\eta^j\) of \(Y_0\)).
   * **Klein four-group \(\Gamma=V_4=D_4\) (odd \(p\ge3\)):** corresponding to three nontrivial \(2\)-torsion characters \(\eta_1,\eta_2,\eta_3=\eta_1\eta_2\in J(X_0)[2]\setminus\{0\}\),
     \[
       (\mathfrak{pgl}_2\otimes_k N)^{V_4} \;\cong\; H^1(X_0,\eta_1)^{\mathrm{nilp}}\oplus H^1(X_0,\eta_2)^{\mathrm{nilp}}\oplus H^1(X_0,\eta_3)^{\mathrm{nilp}},
     \]
     with **zero \(H^1(X_0,\mathcal O)^{\mathrm{nilp}}\) summand** (decoupling completely from the \(p\)-rank of \(X_0\)).
   * **Dihedral \(\Gamma=D_{2m}\) (\(m\ge3\), \(p\nmid m\)):** with degree-\(2\) subcover \(X_1=Y_0/C_m\to X_0\) (character \(\eta_1\) when \(p\ge3\)) and cyclic \(C_m\)-character \(\delta\in J(X_1)[m]\),
     \[
       (\mathfrak{pgl}_2\otimes_k N)^{D_{2m}} \;\cong\;
       \begin{cases}
         H^1(X_0,\eta_1)^{\mathrm{nilp}}\oplus H^1(X_1,\delta)^{\mathrm{nilp}} & \text{if }p\ge3\text{ (zero }H^1(X_0,\mathcal O)^{\mathrm{nilp}}\text{ term),}\\
         H^1(X_0,\mathcal O)^{\mathrm{nilp}}\oplus H^1(X_1,\delta)^{\mathrm{nilp}} & \text{if }p=2\text{ (just }H^1(X_1,\delta)^{\mathrm{nilp}}\text{ when }X_0\text{ is ordinary).}
       \end{cases}
     \]
   * **Irreducible \(\Gamma\in\{A_4,S_4,A_5\}\) (\(p\nmid|\Gamma|\)):** \((\mathfrak{pgl}_2\otimes_k N)^\Gamma=H^1(X_0,\operatorname{Ad}(\mathbf P(E_r)))^{\mathrm{nilp}}\) has **zero \(H^1(X_0,\mathcal O)^{\mathrm{nilp}}\) summand** and tests only a single \(3(g_X-1)\)-dimensional adjoint cohomology group (instead of the \((1+|\Gamma|(g_X-1))\)-dimensional \(H^1(Y_0,\mathcal O)\)).

## Part 2: Unconditional single-point full-\(M\) compactness at \(100\%\) supersingular curves (all odd \(p\ge3\))

1. **Exact bi-elliptic Göpel identity (all odd \(p\ge3\)).** Let \(X_0:y^2=\prod_{i=1}^6(x-r_i)\) be any smooth genus-\(2\) curve over \(k=\overline{\mathbf F}_p\) (\(p\ge3\)). For any Weierstrass pair \(\{r_1,r_2\}\) (mapped by \(\mathrm{PGL}_2(k)\) to \(\{0,\infty\}\) with \(r_3\mapsto1\) and remaining roots \(r_4\mapsto a,r_5\mapsto b,r_6\mapsto c\in k\setminus\{0,1\}\)), the two canonical strictly stable, strongly semistable Weierstrass Prym directions \([v_{r_1,r_2}^\pm]\in\mathbf PH^1(X_0,T_{X_0})\setminus C_{\mathrm{Sch}}(X_0)\) of [two-legged Frobenius–Berkovich bundle dynamics](two_legged_frobenius_berkovich_bundle_dynamics_and_wild_inertia_rigidity.md) pull back along the degree-\(2\) cover \(\pi_{r_1,r_2}:X_{r_1,r_2}\to X_0\) to split bundles with ratio \(D_\pm=q^*(A_\pm)\) pulled back via \(q:X_{r_1,r_2}\to E_{r_1,r_2}\) from two explicit points \(A_1,A_2\in E_{r_1,r_2}\) on the Prym elliptic curve \(E_{r_1,r_2}\). Moreover,
   \[
     \operatorname{ord}_{E_{r_1,r_2}}(A_1)=2 \text{ or } \operatorname{ord}_{E_{r_1,r_2}}(A_2)=2
     \;\Longleftrightarrow\;
     a=bc
     \;\Longleftrightarrow\;
     \exists\,\tau\in\mathrm{PGL}_2(k)\text{ of order }2\text{ swapping }r_1\leftrightarrow r_2,\ r_3\leftrightarrow r_4,\ r_5\leftrightarrow r_6
   \]
   (equivalently, \(X_0\in\mathcal H_4\) is bi-elliptic, in which case the corresponding direction is a Göpel \(V_4\)-bundle at \(r=0,i_0=0\) with minimal Galois cover \(Y_0\to X_0\) of group \(V_4\) attached to the three pairs swapped by \(\tau\)). Whenever the three Prym elliptic curves \(E_1,E_2,E_3\) of this \(V_4\)-partition are ordinary (with **no** ordinarity hypothesis on \(X_0\) or the generic fibre!), **every** smooth one-parameter family \(\mathcal X\to S\) passing through \(X_0\) tangent to this Göpel \(V_4\)-direction has unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\).
2. **Explicit \(100\%\) supersingular full-\(M\) compactness in characteristic \(5\) (Bolza) and characteristic \(3\).**
   * **Bolza (\(p=5\)):** On the \(100\%\) supersingular Bolza curve \(B:y^2=x^5-x\) over \(\overline{\mathbf F}_5\) (noncompact over \(\overline{\mathbf F}_5\) with wild automorphism group of order \(240\)), all \(15\) Prym elliptic curves are ordinary (\(j=1728\equiv3\pmod5\)), and all \(10\) canonical strictly stable directions \([v_{ij}^\pm]\in\mathbf PH^1(B,T_B)\) are \(V_4\)-directions at \(r=0,i_0=0\) with non-ordinary \(Y_0\) (\(g(Y_0)=5,\gamma(Y_0)=3\)) and zero adjoint nilpotent cohomology. Consequently, **every** smooth one-parameter deformation of Bolza tangent to any of these \(10\) directions has unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\).
   * **Characteristic \(3\):** Every smooth supersingular genus-\(2\) curve over \(\overline{\mathbf F}_3\) has normal form \(X_a:y^2=x^5+ax^3+1\) (\(a\in\overline{\mathbf F}_3\), \(a\)-number \(1\)), and **all \(15\) Prym elliptic curves of every smooth supersingular genus-\(2\) curve in characteristic \(3\) are unconditionally ordinary**. At \(a=0\) (\(X_0:y^2=x^5+1\)), all \(10\) canonical directions \([v_{\infty,r}^\pm]\) (for the \(5\) roots \(r^5=-1\)) satisfy \(\operatorname{ord}_{E_{\infty,r}}(A_\pm)=6=3\cdot2\), giving minimal projective monodromy \(\Gamma=V_4\) at **\(r=1,i_0=0\)**, non-ordinary \(Y_0\) (\(g(Y_0)=5,\gamma(Y_0)=3\)), and zero adjoint nilpotent cohomology. Consequently, **every** smooth one-parameter deformation of \(y^2=x^5+1\) tangent to any of these \(10\) directions has unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\).
3. **Fourth- and eighth-power law for supersingular Legendre parameters and infinite family of \(100\%\) supersingular compact-deformation curves across all \(p\equiv3,5\pmod8\).** For every odd prime \(p\ge5\) and every supersingular Legendre parameter \(\lambda\in S_{\mathrm{ss}}\) (root of Deuring's polynomial \(H_p(t)=\sum_{k=0}^{(p-1)/2}\binom{(p-1)/2}{k}^2t^k\)),
   \[
     \lambda^{(p^2-1)/4} \;=\; +1
     \qquad\text{and}\qquad
     \lambda^{(p^2-1)/8} \;=\; \left(\frac{2}{p}\right)
     \qquad\text{in }\mathbf F_{p^2}^\times.
   \]
   Consequently, for **every** prime \(p\equiv3,5\pmod8\) with \(p\ge5\) and **every** \(\lambda\in S_{\mathrm{ss}}\setminus\{-1\}\) (always nonempty since \(|S_{\mathrm{ss}}|=(p-1)/2\ge2\)), the smooth **\(100\%\) supersingular** bi-elliptic genus-\(2\) curve
   \[
     X_\lambda \;:\; y^2 \;=\; (x^2-1)(x^2+\lambda)(x^2+\lambda^{-1})
   \]
   (with \(J(X_\lambda)\sim E_\lambda\times E_{\lambda^{-1}}\) supersingular) has all three Prym elliptic curves \(E_1,E_2,E_3\) unconditionally ordinary (\(-\lambda,-\lambda^{-1},\lambda^{-2}\notin S_{\mathrm{ss}}\)), so **every** smooth one-parameter deformation of \(X_\lambda\) tangent to its canonical Göpel \(V_4\)-direction has unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) and \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) on all of \(M\).

## Part 3: Frobenius-factorization closure and sharp uniform Temkin-different bounds for \(r=0,i_0\ge1\) (all \(p\ge2\), all \(g\ge2\))

Keep the hypotheses of Part 1.2 (so all \(\mathrm{obs}_m\) are Frobenius-semisimple, e.g. \(Y_0\) ordinary or adjoint-ordinary), and assume \(r=0\) and \(i_0\ge1\) (so \(p^{i_0}\mid(2g_X-2)\) and \([v_X(0)]\in\mathcal F_{X_0}^{(p)}\)). Let \(j_0\in\{0,1,\dots,i_0\}\) be the largest integer such that the compatible formal pencils \(\psi_m:\mathcal Y_m^{(m)}\to\mathbf P^1_{R/(t^m)}\) factor through the \(j_0\)-th relative Frobenius \(F_{\mathcal Y_m^{(m)}/(R/(t^m))}^{j_0}\) for all \(m\ge1\).

1. **Complete closure of the Frobenius-foliated case (\(j_0=i_0\)).** If \(j_0=i_0\), then on every residue disk \(\mathcal D_Y(P)(\mathbf C_t)\) with \(P\notin\operatorname{Ram}(s_0)\), the formal pencil \(\widehat\psi_P(z)=\widehat\phi_P(z^{p^{i_0}})\) has Weierstrass degree \(1\) in \(u=z^{p^{i_0}}\) and is therefore **injective** on \(\mathcal D_Y(P)(\mathbf C_t)\). Consequently, \(a_1(C)=0\) on every horizontal component of every \(x\in G_0\), **\(G_0=H=N_G(N)\) is compact**, and **all of \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact**.
2. **Sharp uniform inseparability and Temkin-different bounds (\(j_0<i_0\)).** If \(j_0<i_0\), let \(m_0\ge1\) be minimal such that the factored morphism \(\phi_{m_0+1}:(\mathcal Y_{m_0+1}^{(m_0+1)})^{(p^{j_0})}\to\mathbf P^1_{R/(t^{m_0+1})}\) does not factor through relative Frobenius \(F_{\mathrm{rel}}\). Then for **every** \(x\in G_0\) and **every** horizontal component \(C\in\mathcal H(W_{x,Y})\),
   \[
     a_1(C) = a_2(C) \;\le\; i_0 - j_0
     \qquad\text{and}\qquad
     \Delta_{f_1}(C) = \Delta_{f_2}(C) \;\le\; \frac{m_0\bigl(p^{a_1(C)}-1\bigr)}{p(p-1)\,p^{j_0}} \;\le\; \frac{m_0\bigl(p^{i_0-j_0}-1\bigr)}{p(p-1)\,p^{j_0}}
   \]
   (in particular \(\Delta_{f_1}(C)\le m_0/p\) whenever \(i_0=1,j_0=0\)).

[Proof](../../Proofs/actions/adjoint_ordinarity_single_point_compactness_supersingular_rigidity_and_frobenius_factorization_bounds.md).
