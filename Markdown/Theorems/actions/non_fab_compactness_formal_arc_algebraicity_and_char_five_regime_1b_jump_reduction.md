# Non-FAb compactness, formal-arc algebraicity, and characteristic-five Regime 1B-jump reduction

This theorem proves four structural results advancing the **Wall A** (**Regime 1B-jump**) compactness problem across all characteristics \(p\ge2\) and genera \(g\ge2\). First, it establishes a **non-FAb compact-kernel criterion**: whenever a closed subgroup \(K\le\operatorname{Aut}_L(M_X)\) containing \(U=\pi_1(X)\) admits a continuous homomorphism \(\mathcal A:K\to\mathcal P\) such that some open subgroup \(P_0\le\mathcal A(U)\) has \(\operatorname{Hom}_{\mathrm{cts}}(P_0,\mathbf Z_\ell)\ne0\) for some prime \(\ell\) (including \(\ell=p\); equivalently \(\mathcal A(U)\) is not FAb when \(\mathcal P\) is pro-\(p\)-torsion-filtered), \(\ker(\mathcal A)\) is unconditionally compact (and hence all of \(K\) is compact). Second, it proves **formal-arc algebraicity and transcendental compactness**: any non-isotrivial formal curve \(\mathcal X_R/R\) (\(R=\overline{\mathbf F}_p[[t]]\)) of genus \(g\ge2\) with noncompact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) must factor through an algebraic subvariety \(S'\subset\mathcal M_g[n]_{\overline{\mathbf F}_p}\) of dimension at most \(d_{\max}(g,p)\) whose generic fibre is already noncompact—forcing unconditional compactness over \(\bar K=\overline{\overline{\mathbf F}_p((t))}\) for every transcendental formal arc in \(\mathcal M_2[n]\), equivalence of \(\bar K\)-compactness and \(K_0\)-compactness along every algebraic curve in \(\mathcal M_g[n]\) with \(d_{\max}(g,p)=1\), and unconditional \(\overline{\overline{\mathbf F}_5((t))}\)-compactness of all \(20\) non-constant-elliptic Regime 1B-jump Benchmark 1B-1 families over \(\mathbf F_{25}[t]\). Third, combining exact \(2p^2\)-divisibility of compact overgroup indices with the characteristic-\(5\) genus-\(2\) orbifold census and Hermitian orbifold rigidity **closes the characteristic-\(5\) Wall-A reduction gap**, establishing the full equivalence \(G\text{ compact}\iff K_0=U_Q\iff\ker(\mathcal A|_{K_0})\le U_Q\) for **every prime \(p\ge5\)**; together with the exact level-\(2\) obstruction analysis on \(\mathcal Q^{(1),\mathrm{st}}\) and the irreducible characteristic-\(5\) Kummer quintic \(Y^5+(a_j\tilde v^2-1)Y=b_j\tilde v\), this upgrades the sharp diagonal window \(N_+(0)^{(a)}\le\frac{2}{p}N_0\), scalar Prym bound \(|\lambda_x|\le\frac{d_x^{[1]}}{2p^3-1}\), Hecke degree floor \(d_x^{[1]}\ge2p^3-1\) (\(d_x^{[1]}\ge249\) at \(p=5\)), and exact coincidence localization on \(K_0(2^+)\) to **all primes \(p\ge5\)**. Fourth, it proves **bounded Verschiebung divisibility** on every Type-(b) component \(C_+\in\mathcal H_+(0)^{(b)}\) (ruling out \(f_2^*(\chi_{1,p^n})=f_1^*(\chi_{1,p^n})\) for all \(n\ge a_{C_+}+2\)), the exact characteristic-\(p\) power-valuation barrier (\(v_t(\mathcal A(u_1^p)-I_2)=p+2+\frac{2}{p-1}\)), and the exact five-step congruence filtration of \(\mathcal A(U_Q)\) through valuation \(3\) across all \(p\ge5\).

## Part 1: Non-FAb compact-kernel criterion and formal-arc algebraicity (all \(p\ge2\), all \(g\ge2\))

1. **Non-FAb compact-kernel criterion (arbitrary algebraically closed field \(L\) of characteristic \(p\ge2\)).** Let \(X/L\) be any smooth projective connected curve of genus \(g\ge2\) with maximal étale field \(M=M_X\), \(U:=\pi_1(X)\), and \(G:=\operatorname{Aut}_L(M)\). Let \(K\le G\) be any closed subgroup containing \(U\), and let \(\mathcal A:K\to\mathcal P\) be any continuous homomorphism into a topological group \(\mathcal P\).
   * If there exist an open subgroup \(P_0\le\mathcal A(U)\) and a prime \(\ell\) (including \(\ell=p\)) with \(\operatorname{Hom}_{\mathrm{cts}}(P_0,\mathbf Z_\ell)\ne0\), then **\(\ker(\mathcal A)\) is unconditionally compact**.
   * In particular, if \(\mathcal P\) is pro-\(p\)-torsion-filtered in the sense of Part 1 of [compact-kernel compactness criterion](compact_kernel_compactness_criterion_hecke_degree_floors_and_coincidence_localization_in_regime_1b_jump.md) (so \(\mathcal A(U)\) is a topologically finitely generated pro-\(p\) group, where \(P_0^{\mathrm{ab}}\) is infinite if and only if \(\operatorname{Hom}_{\mathrm{cts}}(P_0,\mathbf Z_p)\ne0\)) and \(\mathcal A(U)\) is **not FAb**, then **both \(\ker(\mathcal A)\) and all of \(K\) are unconditionally compact**.

2. **Formal-arc algebraicity and transcendental compactness (all \(p\ge2\), all \(g\ge2\)).** Let \(k=\overline{\mathbf F}_p\), \(R=k[[t]]\), \(K=k((t))\), and let \(\mathcal X_R/R\) be any smooth projective connected **non-isotrivial** curve of genus \(g\ge2\). Fix any integer \(n\ge3\) with \(p\nmid n\), lift \(\mathcal X_R\) (uniquely up to choice of rigidification, by Hensel's lemma on \(\mathcal J_{\mathcal X_R}[n]\)) to a moduli classifying morphism \(\mu_R:\operatorname{Spec} R\to\mathcal M_g[n]_k\), and set
   \[
     d_{\max}(g,p) \;:=\;
     \begin{cases}
       \max\!\left(1,\,1+\left\lfloor\dfrac{g-3}{p}\right\rfloor\right) & (p\ge3),\\[2ex]
       \max\!\left(1,\,\left\lfloor\dfrac{g-2}{2}\right\rfloor\right) & (p=2).
     \end{cases}
   \]
   * **Algebraic-subvariety factorization:** If \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is **noncompact**, then \(\mu_R:\operatorname{Spec} R\to\mathcal M_g[n]_k\) factors through an irreducible closed algebraic subvariety \(S'\subset\mathcal M_g[n]_k\) of dimension \(1\le\dim S'\le d_{\max}(g,p)\) whose geometric generic curve \(X_{\bar\eta'}\) over \(K_0'=\overline{k(S')}\) already admits a coreless twin cover (making \(\operatorname{Aut}_{K_0'}(M_{X_{\bar\eta'}})\) noncompact).
   * **Unconditional transcendental compactness:** Consequently, for every non-isotrivial formal curve \(\mathcal X_R/R\) whose Zariski closure in \(\mathcal M_g[n]_k\) has dimension strictly greater than \(d_{\max}(g,p)\) (in particular, every transcendental formal arc in \(\mathcal M_2[n]_k\), or in \(\mathcal M_g[n]_k\) for \(2\le g\le p+2\) when \(p\ge3\) or \(2\le g\le5\) when \(p=2\)), **\(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) is unconditionally compact on all of \(M\)** (with zero special-fibre or stability hypotheses).
   * **Equivalence along algebraic curves with \(d_{\max}(g,p)=1\):** Whenever \(d_{\max}(g,p)=1\) (every \(g=2\) in every \(p\ge2\), every \(2\le g\le p+2\) for \(p\ge3\), and every \(2\le g\le5\) for \(p=2\)), for every irreducible algebraic curve \(S\subset\mathcal M_g[n]_k\) and every smooth closed point \(s_0\in S(k)\) with \(R=\widehat{\mathcal O}_{S,s_0}\) and \(K_0=\overline{k(S)}\):
     \[
       \operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\text{ is compact}
       \;\Longleftrightarrow\;
       \operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\text{ is compact}.
     \]
   * **Explicit Benchmark 1B-1 closure over \(\overline{\overline{\mathbf F}_5((t))}\):** Over \(\mathbf F_{25}=\mathbf F_5[w]/(w^2-2)\) with \(A_3=1\), \(A_2=3+2w\) (\(A_2^2-A_2+1=0\)), and every one of the \(20\) parameters \(A_1\in\mathbf F_{25}^\times\setminus\{1,A_2\}\) having ordinary \(E_{2,0},E_{3,0}\), the Regime 1B-jump algebraic family \(X_t:y^2=(x^2-A_1)(x^2+2tx-A_2)(x^2+4tx-1)\) (\(m=v_t(h_1(t))=2\)) has an \(\mathbf F_{25}\)-rational dormant-oper derangement (for instance, at \(A_1=2=w^2\) and \(t=1+w\), substituting \(x=w+1/u\) yields the irreducible degree-\(5\) dormant-oper quintic \(P_f(s)=s^5+(1+4w)s^4+(3+2w)s^3+4s^2+(3+2w)s+(1+2w)\) over \(\mathbf F_{25}\)), hence has **unconditionally compact \(\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\) over \(\bar K=\overline{\overline{\mathbf F}_5((t))}\) at \(t=0\)** as well as over \(K_0=\overline{\mathbf F_5(t)}\).

## Part 2: Complete characteristic-\(5\) Regime 1B-jump reduction, Kummer quintic, and uniform \(2p^3-1\) Hecke floor (all \(p\ge5\))

Work over \(k=\overline{\mathbf F}_p\) (\(p\ge5\)) in the Göpel \(V_4\) **Regime 1B-jump** setting with \(m=v_t(h_1(t))=2\) and \(d_1,d_2,d_3\ne0\). Keep the notation \(Q_{\bar K}^{(1)}\xrightarrow{\pi_1}Q_{\bar K}^{(E_2,E_3)}\), \(U_Q^{[1]}=U_Q\cap K_0(2)\), and \(W_x^{[1]}\rightrightarrows Q_{\bar K}^{(1)}\) of degree \(d_x^{[1]}=d^{(1)}(x)/r_x\) and scalar Prym action \(\lambda_x=(N_+(0)-N_0)/r_x\) from [compact-kernel compactness criterion](compact_kernel_compactness_criterion_hecke_degree_floors_and_coincidence_localization_in_regime_1b_jump.md).

1. **Exact \(2p^2\)-divisibility of compact overgroup indices (all \(p\ge5\)).** For every compact subgroup \(K_1\le K_0(2)\) properly containing \(U_Q^{[1]}\), its index \(d:=[K_1:U_Q^{[1]}]\) satisfies both \(d\ge2p^3\) and
   \[
     2p^2 \;\big|\; d.
   \]
2. **Complete reduction of Wall A to \(\ker(\mathcal A|_{K_0})\) across every prime \(p\ge5\) (closing \(p=5\)).** For **every prime \(p\ge5\)** (including \(p=5\), \(m=2\), \(d_1,d_2,d_3\ne0\)), no proper compact overgroup \(K_1\le K_0(2)\) of \(U_Q^{[1]}\) can extend to a compact \(G_0\): at \(p=5\), \(d\ge250\) and \(50\mid d\mid2[G_0:U]\) force \(n:=[G_0:U]\ge125\) and \(25\mid n\), leaving only the two Hermitian orbifold signatures \((e,m;n)=(1000,7;14000)\) and \((3000,21;42000)\) of [char-\(5\) genus-\(2\) orbifold bound](../towers/genus_two_orbifold_bound_characteristic_five.md), both of which force \(X_{\bar K}\) to share a common cover with the constant Bolza curve \(B/\overline{\mathbf F}_5\) and hence to be isotrivial, contradicting \(v_X(0)\ne0\). Consequently, for **every prime \(p\ge5\)**:
   \[
     G\text{ is compact}
     \;\Longleftrightarrow\;
     G=G_0\text{ is compact}
     \;\Longleftrightarrow\;
     K_0\text{ is compact}
     \;\Longleftrightarrow\;
     K_0=U_Q
     \;\Longleftrightarrow\;
     \ker\bigl(\mathcal A|_{K_0}\bigr)\text{ is compact}
     \;\Longleftrightarrow\;
     \ker\bigl(\mathcal A|_{K_0}\bigr)\le U_Q.
   \]
3. **Level-\(2\) obstruction decomposition, characteristic-\(5\) Kummer quintic, and uniform \(2p^3-1\) Hecke floor (all \(p\ge5\)).**
   * On the semistable model \(\mathcal Q^{(1),\mathrm{st}}/R_1\), the level-\(2\) transition cocycle \(\eta_2\) on \(\{\mathcal V,\mathcal V'\}\) vanishes identically on every Roquette tail \(V_{j,\sigma}\subset\mathcal V\); its \(H_2\)- and \(H_3\)-components in \([Y,A]\) have vanishing Hochschild–Serre transgression in \(H^2(\mathbf F_p^2,k)\) and are \(\bar\tau\)-even on \(C_0=(Q_0^{(E_2,E_3)})^{(-1)}\), hence are coboundaries in \(H^1(C_0,\mathcal O_{C_0})\). Consequently, the level-\(2\) trivialization terms \(Y_2^{(2)},Y_3^{(2)}\) on \(\pi_{3,2}^{-1}(\mathcal V)\) decompose as regular functions on \(\mathcal Q^{(1),\mathrm{st}}\cap\mathcal V\) plus \(h_1(t)^{\frac{1}{p-1}}\)-multiples of integral functions, while \(Y_1^{(2)}\) enters \(\psi_3\) multiplied by \(q_{H_1}(s_0)\) (which vanishes at \(R_j\)); thus \(t^2(Y^{(2)}(f_2)-Y^{(2)}(f_1))=O(t^{2+\frac{1}{2p}-\varepsilon})\) uniformly on \(\mathcal U_{+,0}^{(1/2-\varepsilon)}(\bar R_{j,\sigma})\).
   * At \(p=5\), for every \(x\in K_0(2)\setminus U_Q\) (writing \(A_x=\mathcal A(x)^{-1}\equiv I_2+t^2M_2\pmod{t^{2^+}}\)), on each branch-point affinoid \(\mathcal U_{+,0}^{(1/2-\varepsilon)}(\bar R_{j,\sigma})\) the normalized coordinate \(Y=h_1(t)^{-1/4}\widetilde G\) obeys the exact quintic
     \[
       Y^5 + \bigl(a_j\tilde v^2 - 1\bigr)Y \;=\; b_j\tilde v + E,
       \qquad
       \|E\|_{\mathcal U_{+,0}^{(1/2-\varepsilon)}} \;<\; 1,
     \]
     with a single constant \(b_j\in k\) proportional to \(q_{M_2}(s_0(R_j))\) (\(b_j=0\) whenever \(x\in K_0(2^+)\)). Because \(T^5+(a_j\tilde v^2-1)T-b_j\tilde v\in k[\tilde v][T]\) is **irreducible** for every \(b_j\ne0\) (forcing \(N_+(0)^{(a)}=\frac{N_0}{5}\), \(N_+(0)=N_0\), and \(\lambda_x=0\) whenever \(q_{M_2}(s_0(R_j))\ne0\)) and factors as \(T(T^4+a_j\tilde v^2-1)\) when \(b_j=0\), **every \(x\in K_0(2)\setminus U_Q\) at \(p=5\)** obeys \(m_{j,\sigma,a}=\frac{N_0}{5}\) (\(\forall\,a\in\mathbf F_5^\times\)) and \(m_{j,\sigma,0}=N_+(0)^{(a)}\).
   * Consequently, for **every prime \(p\ge5\)** (including \(p=5\)) and every \(x\in K_0(2)\setminus U_Q^{[1]}\):
     \[
       N_+(0)^{(a)} \;\le\; \frac{2}{p}N_0,
       \qquad
       |\lambda_x| \;\le\; \frac{d_x^{[1]}}{2p^3-1},
       \qquad
       d_x^{[1]} \;\ge\; 2p^3 - 1
       \quad\bigl(d_x^{[1]}\ge249\text{ at }p=5\bigr),
     \]
     and the exact coincidence localization of Part 3.1–3.3 of [compact-kernel compactness criterion](compact_kernel_compactness_criterion_hecke_degree_floors_and_coincidence_localization_in_regime_1b_jump.md) extends to \(p=5\) for every \(x\in K_0(2^+)\setminus U_Q\) (in particular, for every \(x\in\ker(\mathcal A|_{K_0})\setminus U_Q\)).

## Part 3: Bounded Verschiebung divisibility on Type-(b) components, power-valuation barrier, and level-\(3\) congruence filtration (all \(p\ge5\))

Keep the Regime 1B-jump hypotheses (\(p\ge5\), \(m=2\), \(d_1,d_2,d_3\ne0\)).

1. **Bounded Verschiebung divisibility on Type-(b) components.** For every \(x\in K_0(2)\setminus U_Q\), the difference morphism \(P_{\mathrm{diff}}:=\pi_{E_1}\circ f_2^{(1)}-_{E_1}\pi_{E_1}\circ f_1^{(1)}:W_{x,Q}^{(1)}\to E_{1,\bar K}\) has exact degree \(\deg(P_{\mathrm{diff}})=8p^4N_0\) and factors through the first Verschiebung \(V_1:E_{1,\bar K}^{(p)}\to E_{1,\bar K}\) as \(P_{\mathrm{diff}}=V_1\circ\widetilde P_{\mathrm{diff}}\), where \(\widetilde P_{\mathrm{diff}}:\mathcal W_{x,Q}^{(1),\mathrm{st}}\to\mathcal E_{1,R_1}^{(p)}\) has degree \(8p^3N_0\) and contracts \(\mathcal H_+\) and all vertical components to \(0_{E_{1,0}^{(p)}}\). On every Type-(b) horizontal component \(C_+\in\mathcal H_+(0)^{(b)}\) (which exists since \(N_+(0)^{(b)}=\frac{p-1}{p}N_0\ge p-1\)):
   * \(P_{\mathrm{diff}}(\eta_{C_+})\) lies in the formal group \(\widehat{\mathcal E}_{1,R}(\mathfrak m_{\mathcal O_{C_+}})\) with exact valuation \(v_{C_+}(u(P_{\mathrm{diff}}))=\frac{p}{p-1}\) and leading term \(\frac{1}{c}t^{\frac{p}{p-1}}\beta^p\) (\(\beta^{p-1}=-f_{1,0}^*(A)\));
   * along the iterated Verschiebung isogenies \(V_k:E_{1,\bar K}^{(p^k)}\to E_{1,\bar K}^{(p^{k-1})}\) (formal group law \(V_k(S_k)=h_1(t)^{p^{k-1}}S_k+c_2^{p^{k-1}}S_k^p+O(S_k^{p+1})\) with \(v_t(h_1(t)^{p^{k-1}})=2p^{k-1}\) and \(c_2\in R^\times\)), every preimage \(S_n\in(V^n)^{-1}(P_{\mathrm{diff}}(\eta_{C_+}))\) lies in \(\widehat{\mathcal E}_1^{(p^n)}(\mathfrak m_{\mathcal O_{C_+}^{\mathrm{alg}}})\) with exact valuation \(\frac{1}{p^{n-1}(p-1)}\) and leading term obeying \(\bar S_n^{p^{n-1}(p-1)}\propto -f_{1,0}^*(A)\) in \(k(\widetilde C_+)^{\mathrm{alg}}\);
   * consequently \(P_{\mathrm{diff}}(\eta_{C_+})\notin V^n(E_{1,\bar K}^{(p^n)}(\mathcal K_{C_+}))\) for every \(n\ge a_{C_+}+2\) (and remains non-divisible over any good-reduction cover of \(W_{x,Q}^{(1)}\)), forcing
     \[
       \bigl(f_2^{(1)}\bigr)^*(\chi_{1,p^n}) \;\ne\; \bigl(f_1^{(1)}\bigr)^*(\chi_{1,p^n})
       \qquad\text{in }H^1_{\mathrm{\acute{e}t}}\bigl(W_{x,Q}^{(1)},\mathbf Z/p^n\mathbf Z\bigr)
       \qquad\forall\,n\ge a_{C_+}+2.
     \]

2. **Characteristic-\(p\) power-valuation barrier and exact five-step congruence filtration through valuation \(3\).** On the topological generators \(u_1,u_2,u_3\) of \(\pi_1^{(p)}(Q_{\bar K})\cong\widehat F_3^{(p)}\):
   * characteristic-\(p\) matrix powering gives the exact valuations
     \[
       v_t\bigl(\mathcal A(u_2^p)-I_2\bigr)=p,
       \qquad
       v_t\bigl(\mathcal A(u_3^p)-I_2\bigr)=p,
       \qquad
       v_t\bigl(\mathcal A(u_1^p)-I_2\bigr)=p\Bigl(1+\frac{2}{p-1}\Bigr)=p+2+\frac{2}{p-1},
     \]
     forcing all three \(p\)-th-power obstructions (\(E_1^{(p^2)},E_2^{(p^2)},E_3^{(p^2)}\)) to vanish in \(\sigma_{k+1}\) for every \(2\le k\le p-1\);
   * the congruence filtration of \(U_Q\) through valuation \(3\) consists of exactly five nontrivial elementary abelian \(p\)-quotients:
     \[
       U_Q/U_Q(1^+)\cong\mathbf F_p^2\;\text{(\(\chi_2,\chi_3\), good)},\qquad
       U_Q(1^+)/U_Q(2)\cong\mathbf F_p\;\text{(\(\chi_1\), val \(1+\tfrac{2}{p-1}\))},
     \]
     \[
       U_Q(2)/U_Q(2^+)\cong\mathbf F_p\;\text{(\(\chi_{23}\), good Heisenberg, val \(2\))},\qquad
       U_Q(2^+)/U_Q(3)\cong\mathbf F_p^2\;\text{(\(\chi_{12},\chi_{13}\), val \(2+\tfrac{2}{p-1}\))},
     \]
     \[
       U_Q(3)/U_Q(3^+)\cong\mathbf F_p^2\;\text{(\(\chi_{223},\chi_{323}\), \(\bar\tau\)-odd good class-\(3\), val \(3\))}.
     \]

[Proof](../../Proofs/actions/non_fab_compactness_formal_arc_algebraicity_and_char_five_regime_1b_jump_reduction.md).
