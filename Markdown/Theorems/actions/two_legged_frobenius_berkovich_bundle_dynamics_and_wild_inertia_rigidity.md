# Two-legged Frobenius–Berkovich bundle dynamics, Bruhat–Tits slope barriers, and wild-inertia rigidity

Work over an algebraically closed field \(k\) of prime characteristic \(p\ge2\). This theorem develops the coupled local–global framework of **two-legged Frobenius–Berkovich bundle dynamics** for common covers of smooth and semistable families of curves of genus \(g\ge2\).

## Part 1: Unconditional exclusion of potentially good bad reduction for Galois covers and exact forms on horizontal components (all \(p\ge2\), all \(g\ge2\))

Let \(R=k[[t]]\) with fraction field \(K=k((t))\), let \(R\hookrightarrow R'\) be any finite local extension of complete discrete valuation rings over \(k\) (separable or inseparable, arbitrary wild ramification index \(e=e(R'/R)\ge1\)) with fraction field \(K'\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be a smooth projective connected curve of genus \(g_X\ge2\) (with **no** hypothesis on \(v_X(0)\) or semistability of \(E_{v_X(0)}\)). Put \(\mathcal X_{R'}=\mathcal X_R\times_R R'\).

1. **No potentially good bad reduction for Galois covers.** Let \(h_{K'}:Z_{K'}\to X_{K'}\) be **any** connected Galois \(G\)-torsor over \(X_{K'}\) (for an arbitrary finite group \(G=\operatorname{Gal}(Z_{K'}/X_{K'})\), solvable or non-solvable, defined over \(K'\) together with its \(G\)-action). If \(Z_{K'}\) has **good reduction** over \(R'\) (i.e. its Deligne–Mumford stable model \(\mathcal Z_{R'}\) is smooth over \(R'\)), then \(h_{K'}\) automatically has **good reduction** over \(R'\): the unique extension \(h:\mathcal Z_{R'}\to\mathcal X_{R'}\) is finite étale. This unconditionally strengthens Part 4 of [wild bad reduction destabilization](wild_bad_reduction_destabilization_solvable_inertia_barriers_and_genus_two_toric_compactness.md), eliminating potentially good bad reduction for Galois covers even under arbitrary wild inertia \(p\mid e\).
2. **Nodal Galois purity and globally exact \(1\)-forms on horizontal components.** Let \(h:\mathcal Z^{\mathrm{st}}_{R'}\to\mathcal X_{R'}\) be the Deligne–Mumford semistable model of any connected Galois \(G\)-torsor \(h_{K'}:Z_{K'}\to X_{K'}\) with bad reduction over \(R'\). For every horizontal component \(C\) of \(Z_0\) dominating \(X_0\), with normalization \(\widetilde C\), node set \(S_C\subset\widetilde C(k)\), smooth open locus \(C^\circ=\widetilde C\setminus S_C\), open smooth model \(\mathcal U_C=\mathcal Z^{\mathrm{st}}_{R'}\setminus\bigl(\operatorname{Sing}(Z_0)\cup\bigcup_{C'\ne C}C'\bigr)\), decomposition group \(D_C=\operatorname{Stab}_G(C)\), and inertia subgroup \(I_C=\ker(D_C\to\operatorname{Aut}_k(\widetilde C))\trianglelefteq D_C\) of order \(q=p^a\ge p\):
   * the quotient \(\mathcal U_C/I_C\) is smooth over \(R'\) with special fibre \((C^\circ)^{(q)}\), and the induced morphism \(\bar h:\mathcal U_C/I_C\to\mathcal X_{R'}\) is **étale everywhere**; in particular, every ramification point of the separable quotient \(\bar h_0:\widetilde C^{(q)}\to X_0\) is a node in \(S_C\);
   * every element \(\sigma\in I_C\) of order \(p\) induces a leading derivation \(\xi_\sigma\in H^0(C^\circ,T_{C^\circ})\) that is **nowhere vanishing on \(C^\circ\)** and satisfies \(\xi_\sigma^p=0\) identically on \(k(\widetilde C)\); consequently, its dual \(1\)-form \(\omega_\sigma=\xi_\sigma^{-1}=d\tau\in\Omega^1_{k(\widetilde C)/k}\) is **globally exact** (in particular \(C(\omega_\sigma)=0\)), regular and nowhere vanishing on all of \(C^\circ\), and satisfies \(\operatorname{ord}_Q(\omega_\sigma)\not\equiv-1\pmod p\) at every node \(Q\in S_C\) with \(\sum_{Q\in S_C}\operatorname{ord}_Q(\omega_\sigma)=2g(\widetilde C)-2\).

## Part 2: Exact Berkovich–Poisson equations, global product formula, and the universal \(2:1\) Bruhat–Tits slope barrier (all \(p\ge2\), all \(g\ge2\))

Let \(\mathcal X_R,\mathcal Y_R\to\operatorname{Spec} R\) be smooth projective connected curves over \(R=k[[t]]\) of genera \(g_X,g_Y\ge2\) with nonzero Kodaira–Spencer classes \(v_X(0)\in H^1(X_0,T_{X_0})\) and \(v_Y(0)\in H^1(Y_0,T_{Y_0})\) and rank-two Kodaira–Spencer bundles \(\mathcal E_X=T_{\mathcal X_R/k}\), \(\mathcal E_Y=T_{\mathcal Y_R/k}\). Let \(R\hookrightarrow R'=k[[v]]\) be any finite **separable** extension of ramification index \(e=e(R'/R)\ge1\) with fraction field \(K'\), and let
\[
  X_{K'}\xleftarrow{\ f_{1,K'}\ } W_{K'}\xrightarrow{\ f_{2,K'}\ } Y_{K'}
\]
be **any** common cover over \(K'\) (wild or tame, Galois or non-Galois), with Deligne–Mumford semistable model \(f_1:\mathcal W^{\mathrm{st}}_{R'}\to\mathcal X_{R'}\), \(f_2:\mathcal W^{\mathrm{st}}_{R'}\to\mathcal Y_{R'}\) and Berkovich skeleton \(\Gamma(W^{\mathrm{an}})\) whose edges \(Q=(C,C')\) have base-change-invariant lengths \(\ell(Q)=b_Q/e\in\mathbf Q_{>0}\) (where \(b_Q\) is the node thickness of \(Q\)). For each irreducible component \(C\) of \(W_0\) and \(i\in\{1,2\}\), let
\[
  \Delta_{f_i}(C) := \frac{\operatorname{ord}_C(df_i)}{e}\in\mathbf Q_{\ge0},
  \qquad
  c_{\mathrm{diff}}(C) := \Delta_{f_2}(C) - \Delta_{f_1}(C)\in\mathbf Q
\]
be the base-change-invariant Temkin different functions and two-legged different cocycle, and let \(\mathcal H_i,\mathcal S_i,\mathcal I_i,\mathcal V_i\) denote the sets of horizontal, separable horizontal, inseparable horizontal, and vertical (contracted) components of \(W_0\) for \(f_i\). Write \(F_i:\mathcal W^{\mathrm{st}}_{R'}\to\mathcal X_R\) (resp. \(\mathcal Y_R\)) for the composite with the base-change morphism, and let
\[
  \Phi := dF_2\circ(dF_1)^{-1} : f_1^*\mathcal E_X \dashrightarrow f_2^*\mathcal E_Y
\]
be the intrinsic base-change-invariant rational isomorphism of rank-two vector bundles on \(\mathcal W^{\mathrm{st}}_{R'}\) (which is a regular isomorphism of extensions over \(K'\) restricting to \(a=df_2/df_1\) on subbundles and \(\mathrm{id}\) on quotients). For each component \(C\) of \(W_0\), set
\[
  \mu_+(C) := \frac{-\operatorname{ord}_C(\Phi)}{e}\in\mathbf Q_{\ge0},
  \qquad
  \mu_-(C) := \frac{-\operatorname{ord}_C(\Phi^{-1})}{e}\in\mathbf Q_{\ge0},
  \qquad
  d_{\mathrm{BT}}(C) := \mu_+(C) + \mu_-(C)\in\mathbf Q_{\ge0},
\]
so that \(c_{\mathrm{diff}}(C)=\mu_-(C)-\mu_+(C)\) and \(d_{\mathrm{BT}}(C)\) is the Bruhat–Tits distance in \(\mathcal B(\mathrm{PGL}_2(\mathbf C_t))\) between the pullback lattices \(f_1^*\mathcal E_X\) and \(f_2^*\mathcal E_Y\) at the Berkovich vertex \(y_C\).

1. **Single-leg exact Poisson law and Dirichlet energy.** For each \(i\in\{1,2\}\) (writing \(g_1=g_X,g_2=g_Y\)) and every component \(C\) of \(W_0\),
   \[
     -\Delta_\Gamma(\Delta_{f_i})(C)
     := \sum_{Q=(C,C')\in S_C}\frac{\Delta_{f_i}(C')-\Delta_{f_i}(C)}{\ell(Q)}
     = \bigl(2g(\widetilde C)-2+|S_C|\bigr) - \deg(f_i|_C)(2g_i-2),
   \]
   yielding the exact energy identity
   \[
     \sum_{e=(C,C')}\frac{\bigl(\Delta_{f_i}(C')-\Delta_{f_i}(C)\bigr)^2}{\ell(e)}
     + \sum_{C\in\mathcal V_i}\Delta_{f_i}(C)\bigl(2g(\widetilde C)-2+|S_C|\bigr)
     = \sum_{C\in\mathcal I_i}\Delta_{f_i}(C)\Bigl(\deg(f_i|_C)(2g_i-2)-\bigl(2g(\widetilde C)-2+|S_C|\bigr)\Bigr).
   \]
   In particular, \(\Delta_{f_i}\) has **no local maximum** on any vertical component \(C\in\mathcal V_i\) (where \(-\Delta_\Gamma(\Delta_{f_i})(C)\ge1\)), nor on any separable horizontal component \(C\in\mathcal S_i\) unless \(f_i\) has good reduction; every connected component of \(W_0\setminus\mathcal I_i\) ascends strictly in \(\Delta_{f_i}\) to \(\mathcal I_i\), and whenever \(f_i\) has bad reduction, \(\max\Delta_{f_i}\) is attained on an inseparable horizontal component \(C\in\mathcal I_i\) (with inseparability degree \(q_C=p^{a_C}\ge p\) and separable quotient \(\bar f_{i,C}\)) satisfying \((q_C-1)\deg(\bar f_{i,C})(2g_i-2)>\deg(R_{\bar f_{i,C}})+|S_C|\).
2. **Two-legged harmonicity, Dirichlet energy, and global product formula.** At every component \(C\) of \(W_0\),
   \[
     -\Delta_\Gamma(c_{\mathrm{diff}})(C)
     = \deg(f_1|_C)(2g_X-2) - \deg(f_2|_C)(2g_Y-2).
   \]
   In particular, **\(c_{\mathrm{diff}}\) is exact harmonic on every doubly vertical component \(C\in\mathcal V_1\cap\mathcal V_2\)** (and on every component with \(\deg(f_1|_C)(2g_X-2)=\deg(f_2|_C)(2g_Y-2)\)), and obeys the exact energy identity
   \[
     \sum_{e=(C,C')}\frac{\bigl(c_{\mathrm{diff}}(C')-c_{\mathrm{diff}}(C)\bigr)^2}{\ell(e)}
     = \sum_{C\in\mathcal H_1\cup\mathcal H_2} c_{\mathrm{diff}}(C)\Bigl(\deg(f_2|_C)(2g_Y-2)-\deg(f_1|_C)(2g_X-2)\Bigr) \;\ge\; 0,
   \]
   with equality if and only if \(c_{\mathrm{diff}}\) is constant on \(\Gamma(W^{\mathrm{an}})\), if and only if \(\deg(f_1|_C)(2g_X-2)=\deg(f_2|_C)(2g_Y-2)\) for every \(C\subset W_0\).

   **Global surface extension and product formula:** Let \(\pi:\overline{\mathcal X}\to\overline S\) be a semistable family of genus-\(g\) curves over a smooth projective connected curve \(\overline S/k\) (smooth over \(S=\overline S\setminus D\)), with logarithmic Kodaira–Spencer bundle \(\mathcal E_{\log}=T_{\overline{\mathcal X}/k}(\log\pi^{-1}(D))\) fitting into \(0\to\omega_{\overline{\mathcal X}/\overline S}^\vee\to\mathcal E_{\log}\to\pi^*T_{\overline S}(-\log D)\to0\). Let \(X_{\bar\eta}\xleftarrow{f_1}W_{\bar\eta}\xrightarrow{f_2}X_{\bar\eta}\) be any degree-\(d\) twin cover over \(K_0=\overline{k(\overline S)}\), descended to a Deligne–Mumford semistable model \(\overline{\mathcal W}^{\mathrm{st}}_{\overline T}\to\overline T\) over a finite separable base change \(\tau:\overline T\to\overline S\) with ramification indices \(e_s=e(\tau,s)\) and smooth good-reduction locus \(T^\circ=\tau^{-1}(S)\setminus B_{\overline T}\). Then:
   * both relative differentials \(df_i:f_i^*\omega_{\overline{\mathcal X}_{\overline T}/\overline T}\to\omega_{\overline{\mathcal W}^{\mathrm{st}}_{\overline T}/\overline T}\) are **globally regular everywhere on \(\overline{\mathcal W}^{\mathrm{st}}_{\overline T}\)** (including over boundary fibres \(D_{\overline T}=\tau^{-1}(D)\)) with purely vertical effective Cartier divisors \(\mathcal R_i=\operatorname{div}(df_i)\);
   * the global rational map \(\Phi:F_1^*\mathcal E_{\log}\dashrightarrow F_2^*\mathcal E_{\log}\) is a **regular isomorphism over all of \(T^\circ\)** (including at ramification points of \(\tau|_{T^\circ}\));
   * intersecting \(\mathcal R_2-\mathcal R_1\sim F_1^*\omega_{\overline{\mathcal X}/\overline S}-F_2^*\omega_{\overline{\mathcal X}/\overline S}\) with \(F_1^*\omega_{\overline{\mathcal X}/\overline S}+F_2^*\omega_{\overline{\mathcal X}/\overline S}\) yields the **global product formula**
     \[
       \sum_{s\in\overline T} e_s \sum_{C\subset W_s} c_{\mathrm{diff}}(C)\Bigl(\deg\bigl((f_1|_C)^*\omega_{X_s}\bigr)+\deg\bigl((f_2|_C)^*\omega_{X_s}\bigr)\Bigr) \;=\; 0.
     \]
3. **Unconditional Bruhat–Tits pole-order rigidity and the universal \(2:1\) slope barrier.**
   * **Pole-order rigidity (no stability hypothesis):** Unconditionally on \(\Gamma(W^{\mathrm{an}})\),
     \[
       \max_{C\subset W_0}\mu_+(C) = \max_{C\subset W_0}\max\bigl(0,\,-c_{\mathrm{diff}}(C)\bigr),
       \qquad
       \max_{C\subset W_0}\mu_-(C) = \max_{C\subset W_0}\max\bigl(0,\,c_{\mathrm{diff}}(C)\bigr).
     \]
   * **Universal \(2:1\) slope barrier (at strongly semistable \(E_{v_X(0)},E_{v_Y(0)}\)):** Assume \(E_{v_X(0)}\) and \(E_{v_Y(0)}\) are **strongly semistable**. Put \(c_{\min}=\min_C c_{\mathrm{diff}}(C)\) and \(c_{\max}=\max_C c_{\mathrm{diff}}(C)\). Then **exactly one** of the following holds:
     1. *(Balanced / zero-distance case)* \(c_{\mathrm{diff}}\equiv0\) and \(d_{\mathrm{BT}}\equiv0\) identically on \(\Gamma(W^{\mathrm{an}})\), \(\Delta_{f_1}\equiv\Delta_{f_2}\), \(\deg(f_1|_C)(2g_X-2)=\deg(f_2|_C)(2g_Y-2)\) on every component \(C\subset W_0\), and \(\Phi\) extends to a **global regular isomorphism of extensions** \(\Phi_0:f_{1,0}^*E_{v_X(0)}\xrightarrow{\sim}f_{2,0}^*E_{v_Y(0)}\) on all of \(W_0\). This case holds **automatically** whenever \(W_0\) is smooth (**potentially good reduction** of any non-Galois common cover) or whenever \(\deg(f_1|_C)(2g_X-2)=\deg(f_2|_C)(2g_Y-2)\) on every component \(C\).
     2. *(Imbalanced / positive-distance case)* \(c_{\min}<0<c_{\max}\) (so \(c_{\mathrm{diff}}\) is **never** a nonzero constant), \(\max_C\mu_+(C)=-c_{\min}>0\), \(\max_C\mu_-(C)=c_{\max}>0\), and:
        * the minimizing set \(S_-=\{C\subset W_0:c_{\mathrm{diff}}(C)=c_{\min}\}\) contains at least one component \(C\in S_-\cap\mathcal H_1\), every such \(C\) is **inseparable for \(f_1\)** (\(C\in\mathcal I_1\)), and every such \(C\) obeys
          \[
            \frac{1}{2}\deg(f_1|_C)(2g_X-2)
            \;\le\; \sum_{Q=(C,C')\in S_C}\frac{\mu_-(C')}{\ell(Q)}
            \;\le\; \deg(f_1|_C)(2g_X-2) - \deg(f_2|_C)(2g_Y-2),
          \]
          forcing the **\(2:1\) degree barrier**
          \[
            \deg(f_2|_C)(2g_Y-2) \;\le\; \frac{1}{2}\deg(f_1|_C)(2g_X-2)
          \]
          (strict unless \((f_{1,0}|_{\widetilde C})^*E_{v_X(0)}\) is strictly semistable) and forcing \(C\) to meet at least one adjacent component \(C'\) with \(\mu_-(C')>0\);
        * symmetrically, the maximizing set \(S_+=\{C\subset W_0:c_{\mathrm{diff}}(C)=c_{\max}\}\) contains at least one component \(C\in S_+\cap\mathcal H_2\subseteq\mathcal I_2\), and every such \(C\) obeys \(\frac{1}{2}\deg(f_2|_C)(2g_Y-2)\le\sum_{Q=(C,C')\in S_C}\mu_+(C')/\ell(Q)\le\deg(f_2|_C)(2g_Y-2)-\deg(f_1|_C)(2g_X-2)\), forcing \(\deg(f_1|_C)(2g_X-2)\le\frac{1}{2}\deg(f_2|_C)(2g_Y-2)\).

     **Sharpness:** Without strong semistability of \(E_{v_X(0)}\), on the four-point twin cover \(Z_{q,r,\lambda}\rightrightarrows K_{q+1}(\lambda)\) at \(\lambda=r\) (\(q=p^a\ge3\), \(g_X=q\), \(e=1\), \((q-1)^2\) nodes of thickness \(1\) joining \(C_1\) of bidegree \((q,1)\) to \(C_2\) of bidegree \((1,q)\)), the exact Poisson law gives \(\Delta_{f_1}(C_1)=\Delta_{f_2}(C_2)=1\), and the Bruhat–Tits kernel line bundle \(\mathcal K_{C_1}\subset F^{a*}E_{v(r)}\) attains the sharp bound \(\deg(\mathcal K_{C_1})\ge-\sum_Q\mu_-(C_2)/\ell(Q)=-(q-1)^2>-q(q-1)=\mu(F^{a*}E_{v(r)})\), recovering the exact destabilizing line bundle \(\mathcal O(-\pi^{-1}(\mathbf P^1(\mathbf F_q)))\).
   * **Bruhat–Tits pseudonorm on \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\):** When \(X_0=Y_0\) with strongly semistable \(E_{v_X(0)}\), the base-change-invariant quantities \(M_+(g)=-\min_{\hat y}c_{\mathrm{diff}}(g;\hat y)\), \(M_-(g)=M_+(g^{-1})=\max_{\hat y}c_{\mathrm{diff}}(g;\hat y)\), and
     \[
       \|g\|_{\mathrm{BT}} := M_+(g) + M_-(g) = \operatorname{osc}\bigl(c_{\mathrm{diff}}(g;\cdot)\bigr)
     \]
     define a symmetric, subadditive (\(\|g_1g_2\|_{\mathrm{BT}}\le\|g_1\|_{\mathrm{BT}}+\|g_2\|_{\mathrm{BT}}\)) pseudonorm on \(G\) with \(\frac{1}{2}\|g\|_{\mathrm{BT}}\le\max_{\hat y}d_{\mathrm{BT}}(g;\hat y)\le\|g\|_{\mathrm{BT}}\), whose zero locus
     \[
       G_0 := \{g\in G:\|g\|_{\mathrm{BT}}=0\} = \{g\in G:d_{\mathrm{BT}}(g;\cdot)\equiv0\}
     \]
     is an open subgroup of \(G\) containing \(N_G(N)\) (on which \(\|\cdot\|_{\mathrm{BT}}\) is bi-invariant) that preserves the profinite locus \(\widehat{\mathcal H}_X=\pi_X^{-1}(\xi_0)\subset\widehat M_X^{\mathrm{an}}\) of horizontal rays.

## Part 3: Contracted-degeneration exclusion and guaranteed doubly horizontal coreless twin covers (all \(p\ge2\), all \(g\ge2\))

Keep the smooth curve \(\mathcal X_R/R\) of genus \(g_X\ge2\), with \(U=\pi_1(X_{\bar K})\), \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\), and bad-reduction kernel \(N=\ker(\pi_1(X_{\bar K})\twoheadrightarrow\pi_1(X_0))\trianglelefteq U\).

1. **Contracted degenerations (\(\mathcal H_1\cap\mathcal H_2=\varnothing\)).** Let \(X_{K'}\xleftarrow{f_1}W_{K'}\xrightarrow{f_2}X_{K'}\) be a degree-\(d\) twin cover (corresponding to \(g\in G\)) whose semistable special fibre \(W_0\) has **no doubly horizontal component** (\(\mathcal H_1\cap\mathcal H_2=\varnothing\)). Put \(d_i^{\mathrm{sep}}=\sum_{C\in\mathcal S_i}\deg(f_i|_C)\). Then:
   * \(d_1^{\mathrm{sep}} + d_2^{\mathrm{sep}} + \sum_{C\in\mathcal I_1}\deg(\bar f_1|_C) + \sum_{C\in\mathcal I_2}\deg(\bar f_2|_C) < d\); in particular \(d_1^{\mathrm{sep}}+d_2^{\mathrm{sep}}\le d-3\) and \(d\ge3\);
   * the induced Jacobian correspondence vanishes identically:
     \[
       T_W := f_{2,*}\circ f_1^* \;=\; 0 \;\in\; \operatorname{End}\bigl(J(X_{\bar K})\bigr);
     \]
   * on Berkovich analytifications, letting \(F_i=f_i(W_0\setminus\mathcal H_i)\subset X_0(k)\) be the finite set of contracted-image points, \(f_2^{\mathrm{an}}\) maps the affinoid \(f_1^{-1}\bigl(X^{\mathrm{an}}\setminus\bigcup_{Q\in F_1}D(Q)\bigr)\) into a union of strictly smaller closed subdiscs \(\bigcup_{P\in F_2}D(P,r)\) (\(r<1\)), and the bad-reduction kernel satisfies \([U:(U\cap gNg^{-1})\cdot N]\le d\).
2. **Guaranteed doubly horizontal bad-reduction (and coreless) twin covers.** Assume \(k=\overline{\mathbf F}_p\) and \(E_{v_X(0)}\) is **strongly semistable**, so \(H=N_G(N)\) is a compact open subgroup of \(G\) with terminal good-reduction orbifold \(Y_H=X_0/\mathrm{sp}_*(H)\). Suppose \(G\supsetneq H\) (in particular whenever \(G\) is **noncompact**) and **either**:
   * \(g(Y_H)\ge1\) (automatic for every \(X_0\in U_g(\overline{\mathbf F}_p)\) with \(g\ge3\) and \(p>12(g-1)\)); **or**
   * \(U\trianglelefteq H\) (automatic for every \(X_0\in U_g(\overline{\mathbf F}_p)\) with \(g\ge2\) and \(p>12(g-1)\), including genus two with \(H/U=\langle\iota\rangle\)) and there exists \(g\in G\setminus H\) such that \(g(X_{\bar K}/J_0(g))\ge1\) for the subgroup \(J_0(g):=(H\cap gUg^{-1})U/U\le H/U\) (automatic whenever \(\gcd(\deg(W_g),[H:U])=1\), in particular for any odd-degree twin cover on \(X_0\in U_2(\overline{\mathbf F}_p)\) with \(p\ge13\)).

   Then \(G\setminus H\) contains a **bad-reduction** element \(h\in G\setminus H\) with \(T_{W_h}\ne0\) and hence with **at least one doubly horizontal component** (\(\mathcal H_1(h)\cap\mathcal H_2(h)\ne\varnothing\)). Moreover, whenever \(p>12(g_X-1)\) (or more generally whenever every cored twin cover of \(X_{\bar K}\) has good reduction over \(R\)), every element of \(G\setminus H\) is **coreless**, so \(W_h\) is a **coreless** doubly horizontal twin cover.

## Part 4: Tame-inertia wild-conjugation and lower-jump barriers for arbitrary Galois \(G\)-torsors (all \(p\ge2\), all \(g\ge2\))

Let \(h_K:Z_K\to X_K\) be a connected Galois \(G\)-torsor over \(X_K\) (arbitrary finite group \(G\)) with bad reduction over \(R\) and **tame** semistable reduction over \(R'\) (\(p\nmid e\), \(t=v^e\)). Retain the notation of Part 3 of [wild bad reduction destabilization](wild_bad_reduction_destabilization_solvable_inertia_barriers_and_genus_two_toric_compactness.md): horizontal component \(C_1\) with inertia \(I_1\) of order \(q=p^a\ge p\), cyclic tame automorphism \(\tilde\gamma_1\in G\times\operatorname{Gal}(K'/K)\) of order \(e\) fixing \(C_1\) pointwise, and an \((\mathcal I,\mathcal V)\)-node \(Q\in S_{C_1}\) joining \(C_1\) to a root vertical component \(E_Q\subset\mathcal V\) with stabilizer \(J_Q=\operatorname{Stab}_G(Q)\) (Sylow-\(p\) subgroup \(P_Q\ge I_1\)), component stabilizer \(H_E=\operatorname{Stab}_G(E_Q)\), inertia kernel \(K_E=\ker(H_E\to\operatorname{Aut}(E_Q))\), faithful wild image \(\bar P_Q=P_Q/(P_Q\cap K_E)\le\operatorname{Aut}(E_Q,Q)\) of order \(\bar p_Q=p^b\), and tame action \(\bar\gamma_1\in\operatorname{Aut}(E_Q,Q)\) of exact order \(d_Q=e/\gcd(e,b_Q)\).

1. **Universal lower-jump and conjugation bound.** Assume \(\bar P_Q\ne\{1\}\) (i.e. \(P_Q\not\le K_E\)), with distinct lower ramification jumps \(1\le m_1<m_2<\dots<m_k\) at \(Q\) on \(E_Q\) and jump quotients \(V_\nu=\bar P_{Q,m_\nu}/\bar P_{Q,m_\nu+1}\) of sizes \(p^{b_\nu}\) (\(\sum_{\nu=1}^k b_\nu=b\)). Then the centralizer \(C=\langle\bar\gamma_1\rangle\cap C_{\operatorname{Aut}(E_Q,Q)}(\bar P_Q)\) has exact order
   \[
     i(Q) = \gcd(d_Q,m_1,\dots,m_k),
   \]
   and the quotient \(r_Q:=d_Q/i(Q)=\operatorname{lcm}_\nu\bigl(d_Q/\gcd(d_Q,m_\nu)\bigr)\) divides the order of an element of \(N_G(P_Q)/C_G(P_Q)\) acting on \(\bar P_Q\) and satisfies
   \[
     r_Q \;\le\; \prod_{\nu=1}^k(p^{b_\nu}-1) \;\le\; \bar p_Q-1 \;<\; |P_Q| \;\le\; |J_Q|,
     \qquad
     d_Q = i(Q)\,r_Q \;\le\; i(Q)(\bar p_Q-1),
     \qquad
     d_Q \;\mid\; m_\nu(p^{b_\nu}-1)\quad(\forall\,\nu).
   \]
2. **Consequences for \(j_Q=0\).** The pole order \(j_Q\) of the \(v^e\)-splitting section \(h_{\alpha,e}\) at \(Q\) vanishes (\(j_Q=0\)) unconditionally whenever any of the following holds:
   * \(\bar P_Q\ne\{1\}\) and \(i(Q)=1\) (in particular whenever \(\gcd(m_1,\dots,m_k)=1\) or \(m_1=1\));
   * \(E_Q\cong\mathbf P^1\) and \(\bar P_Q\ne\{1\}\) (closing **all affine separable** \(\mathbf P^1\)-root components as well as non-affine ones, since \(m_1=1\) on \(\operatorname{Aut}(\mathbf P^1,Q)\));
   * \(g(E_Q)=1\) and \(p\ge7\) (even if \(\bar P_Q=\{1\}\)), or \(g(E_Q)=1\), \(p=5\), and \(\bar P_Q\ne\{1\}\).

   Thus if every \((\mathcal I,\mathcal V)\)-node \(Q\) on \(C_1\) satisfies one of these criteria (or has \(E_Q\cong\mathbf P^1\) with non-affine \(\bar H_E\)), then tame semistable bad reduction is unconditionally impossible.
3. **Sharpness in every characteristic \(p\ge2\).** For every \(q=p^a\ge3\) and \(r\in\mathbf F_q\setminus\{0,1\}\), the \(\mathrm{PSL}_2(\mathbf F_q)\)-Galois closure of \(Z_{q,r,\lambda}\to K_{q+1}(\lambda)\) at \(\lambda=r\) acquires **tame** semistable reduction with \(p\nmid e_{\mathrm{st}}\) (\(e_{\mathrm{st}}=q+1\) for even \(q\) and \(q\equiv3\pmod4\), \(e_{\mathrm{st}}\mid 2(q+1)\) for \(q\equiv1\pmod4\)) and root vertical components isomorphic to the Drinfeld/Hermitian quotient curve \(w^{n_q}=s^q-s\) (\(n_q=(q+1)/\gcd(q+1,2)\)), on which \(\bar P_Q=(\mathbf F_q,+)\) has unique lower jump \(m_1=n_q\), \(i(Q)=n_q\ge2\), and \(d_Q>q=|J_Q|\) (at \(q=3\), realizing the supersingular elliptic curve \(w^2=s^3-s\) with \(m_1=2,i(Q)=2,r_Q=2,d_Q=4>3\); in characteristic \(2\), the supersingular elliptic curve \(y^2+y=x^3\) similarly realizes \(m_1=3,i(Q)=3,d_Q=3>2\)).

## Part 5: Global Frobenius dynamics, thirty canonical stable strongly semistable directions in genus two, and genus-two boundary-thickness compactness

1. **Exact one-dimensional Frobenius-collapse rigidity.** Let \(P,B\in\mathbf F_q(t)\) (\(q=p^a\)) be nonconstant rational functions. Then cofinitely many \(t_0\in\overline{\mathbf F}_p\) admit an integer \(k(t_0)\ge0\) with \(P(t_0)^{p^{k(t_0)}}=B(t_0)\) **if and only if** \(P=B^{p^m}\) or \(B=P^{p^m}\) for some integer \(m\ge0\). Otherwise, for every \(\ell\ge1\), the number of \(t_0\in\mathbf F_{q^\ell}\) admitting any \(k\ge0\) with \(P(t_0)^{p^k}=B(t_0)\) is at most \(\frac{2p}{p-1}(\deg P+\deg B)\,q^{\ell/2}\) (density zero in \(\mathbf F_{q^\ell}\)).
2. **Thirty canonical stable strongly semistable Kodaira–Spencer directions in genus two (odd \(p\ge3\)).** Let \(X/k\) be **any** smooth projective connected curve of genus two in odd characteristic \(p\ge3\), with Weierstrass points \(W_1,\dots,W_6\). For each of the \(15\) unordered pairs \(\{i,j\}\subset\{1,\dots,6\}\), let \(\pi_{ij}:X_{ij}\to X\) be the degree 2 cover classified by \(\eta_{ij}=\mathcal O_X(W_i-W_j)\in J(X)[2]\setminus\{0\}\), with \(\pi_{ij}^{-1}(W_i)=\{P_1,P_2\}\) and \(\pi_{ij}^{-1}(W_j)=\{Q_1,Q_2\}\). Then:
   * the two rank-two vector bundles
     \[
       E_{ij}^+ := \pi_{ij,*}\mathcal O_{X_{ij}}(P_1+Q_1)\otimes T_X,
       \qquad
       E_{ij}^- := \pi_{ij,*}\mathcal O_{X_{ij}}(P_1+Q_2)\otimes T_X
     \]
     are non-isomorphic, **strictly stable**, and **strongly semistable** (lying on the two Verschiebung-invariant Prym lines \(\Lambda_{ij}^\pm\subset\mathcal M_X(2,\omega_X)\cong\mathbf P^3\)) with \(\det(E_{ij}^\pm)\cong T_X\) and \(h^0(E_{ij}^\pm\otimes\omega_X)=1\);
   * their unique nonzero sections \(\mathcal O_X\hookrightarrow E_{ij}^\pm\otimes\omega_X\) are nowhere vanishing and realize \(E_{ij}^\pm\cong E_{v_{ij}^\pm}\) as Kodaira–Spencer extensions for two distinct projective directions
     \[
       [v_{ij}^+],\,[v_{ij}^-]\in\mathbf PH^1(X,T_X)\setminus C_{\mathrm{Sch}}(X)
     \]
     (the unique intersections of \(\Lambda_{ij}^\pm\) with the Kodaira–Spencer plane \(\mathbf PH^1(X,T_X)\subset\mathcal M_X(2,\omega_X)\));
   * across all \(15\) pairs \(\{i,j\}\), these produce **at least \(10\) distinct** (and generically **\(30\) distinct**) stable strongly semistable directions in \(\mathbf PH^1(X,T_X)\setminus C_{\mathrm{Sch}}(X)\) on every smooth genus-two curve \(X/k\), every one of which misses \(\bigcup_{e\ge0}\Sigma_e(X)\) and misses \(\operatorname{pr}_X(W_1(Z))\) for every coreless common cover \(X\leftarrow Z\to Y\) of any degree.
3. **Genus-two boundary-thickness compactness (all \(p\ge2\), including \(p=2\)).** Let \(k=\overline{\mathbf F}_p\) (\(p\ge2\)) and let \(\overline{\mathcal X}\to\overline S\) be a non-isotrivial semistable family of genus-two curves over a smooth projective connected curve \(\overline S/k\), with singular-fibre partition \(D=D^{(0)}\sqcup D^{(1)}\sqcup D^{(2)}\) by toric rank, smooth Schiffer locus \(S_{\mathrm{Sch}}\), and local boundary thicknesses \(\delta_0(s)\) (sum of thicknesses of non-separating nodes in \(X_s\)) and \(\delta_1(s)\) (sum of thicknesses of separating nodes in \(X_s\)). Whenever \(X_{\bar\eta}\) admits a coreless common cover over \(K_0=\overline{k(\overline S)}\)—in particular whenever \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is noncompact—one has
   \[
     2\sum_{s\in D^{(0)}}\delta_1(s)
     + \sum_{s\in D^{(1)}}\bigl(\delta_0(s)+2\delta_1(s)-5\bigr)
     + \sum_{s\in D^{(2)}}\bigl(\delta_0(s)+2\delta_1(s)-10\bigr)
     + 5\sum_{s\in S_{\mathrm{Sch}}}\operatorname{ord}_s\bigl(\det\theta_{\overline{\mathcal X}}\bigr)
     \;\le\; 20g(\overline S) - 20.
   \]
   Consequently, \(\operatorname{Aut}_{K_0}(M_{X_{\bar\eta}})\) is **unconditionally compact** whenever this inequality fails; in particular, over \(\overline S=\mathbf P^1\) (where the right-hand side is \(-20\)), every noncompact family requires total thin-boundary deficit \(\sum_{s\in D^{(1)}}\max(0,5-\delta_0(s)-2\delta_1(s))+\sum_{s\in D^{(2)}}\max(0,10-\delta_0(s)-2\delta_1(s))\ge20\), and any family over \(\mathbf P^1\) whose every \(D^{(1)}\)-fibre has \(\delta_0(s)+2\delta_1(s)\ge5\) and whose every \(D^{(2)}\)-fibre has \(\delta_0(s)+2\delta_1(s)\ge10\) is unconditionally compact (similarly over an elliptic curve \(E\) whenever \(D^{(0)}\cup S_{\mathrm{Sch}}\ne\varnothing\) or at least one fibre strictly exceeds these thresholds). The inequality is **sharp** with exact equality \(-20=-20\) on the characteristic-\(5\) coreless families \(C_{5,r,\lambda}/H\) (\(r\in\{2,3,4\}\)) over \(\mathbf P^1_\lambda\), which have \(|D^{(2)}|=4\), \(\delta_0(s)=5\), \(\delta_1(s)=0\), and \(S_{\mathrm{Sch}}=\varnothing\).

[Proof](../../Proofs/actions/two_legged_frobenius_berkovich_bundle_dynamics_and_wild_inertia_rigidity.md).
