# Nodal morphism rigidity, Lange–Stühler pencils on zero-distance subgroups, and genus-two Frobenius-instability divisors

Work over an algebraically closed field \(k\) of prime characteristic \(p\ge2\). This theorem develops the next layer of [two-legged Frobenius–Berkovich bundle dynamics](two_legged_frobenius_berkovich_bundle_dynamics_and_wild_inertia_rigidity.md), establishing unconditional special-fibre rigidity on nodal models, Lange–Stühler pencil rigidity on the zero-distance subgroup \(G_0\) (and on all non-Galois potentially good twin covers), and the universal codimension-one Frobenius-instability theorem in \(\mathcal M_2\).

## Part 1: Unconditional special-fibre and automorphism rigidity on nodal models (all \(p\ge2\), all \(g\ge2\))

Let \(R'=k[[v]]\) be a complete discrete valuation ring over \(k\) with fraction field \(K'\), let \(\mathcal W_{R'}\to\operatorname{Spec} R'\) be a normal flat projective curve over \(R'\) with reduced connected nodal special fibre \(W_0\) (in particular any Deligne–Mumford semistable curve), and let \(\mathcal Y_{R'}\to\operatorname{Spec} R'\) be a **smooth** projective connected curve of genus \(g_Y\ge2\) with special fibre \(Y_0\). Let \(f_1,f_2:\mathcal W_{R'}\to\mathcal Y_{R'}\) be two \(R'\)-morphisms whose generic fibres \(f_{1,K'},f_{2,K'}:W_{K'}\to Y_{K'}\) are nonconstant.

1. **Identity rigidity (arbitrary nonconstant morphisms).** If the special-fibre morphisms coincide (\(f_{1,0}=f_{2,0}:W_0\to Y_0\) on all of \(W_0\)), then \(f_1=f_2\) identically on \(\mathcal W_{R'}\).
2. **Automorphism rigidity (covers).** Assume in addition that \(f_{1,K'},f_{2,K'}:W_{K'}\to Y_{K'}\) are covers of the same degree \(d\). If there exists an automorphism \(\alpha\in\operatorname{Aut}_k(Y_0)\) such that \(f_{2,0}=\alpha\circ f_{1,0}\) on all of \(W_0\), then \(\alpha\) lifts uniquely to an \(R'\)-automorphism \(\tilde\alpha\in\operatorname{Aut}_{R'}(\mathcal Y_{R'})\) and \(f_2=\tilde\alpha\circ f_1\) identically on \(\mathcal W_{R'}\).

## Part 2: Lange–Stühler pencil rigidity on the zero-distance subgroup \(G_0\) and potentially good twin covers (all \(p\ge2\), all \(g\ge2\))

Assume \(k=\overline{\mathbf F}_p\) (\(p\ge2\)), let \(R=k[[t]]\), \(K=k((t))\), and let \(\mathcal X_R\to\operatorname{Spec} R\) be a smooth projective connected curve of genus \(g_X\ge2\) with nonzero **strongly semistable** Kodaira–Spencer extension \(E_{v_X(0)}\). Put \(U=\pi_1(X_{\bar K})\), \(G=\operatorname{Aut}_{\bar K}(M_{X_{\bar K}})\), \(N=\ker(U\twoheadrightarrow\pi_1(X_0))\trianglelefteq U\), and let
\[
  G_0 := \bigl\{g\in G : \|g\|_{\mathrm{BT}}=0\bigr\} = \bigl\{g\in G : d_{\mathrm{BT}}(g;\cdot)\equiv0\bigr\} \;\ge\; N_G(N)
\]
be the open zero-distance subgroup of Part 2.3 of [two-legged Frobenius–Berkovich bundle dynamics](two_legged_frobenius_berkovich_bundle_dynamics_and_wild_inertia_rigidity.md).

By Lange–Stühler's theorem applied to \(E_{v_X(0)}\) on \(X_0/\overline{\mathbf F}_p\), there exist an integer \(r\ge0\) and a fixed good-reduction cover \(\pi_R:\mathcal Y_R\to\mathcal X_R\) over \(R\) (corresponding to an open normal subgroup \(U_Y\trianglelefteq U\) with \(N\le U_Y\)) together with a line bundle \(L_0\) of degree \(p^r(g_Y-1)\) on \(Y_0\) such that \(F_{Y_0}^{r*}E_{v_Y(0)}\cong L_0^\vee\oplus L_0^\vee\). The pulled-back quotient surjection \((s_1,s_2):L_0^\vee\oplus L_0^\vee\twoheadrightarrow\mathcal O_{Y_0}\) defines a canonical nonconstant pencil \(\psi_0=[s_1:s_2]:Y_0\to\mathbf P^1_k\) (unique up to \(\mathrm{PGL}_2(k)\)), factoring as \(\psi_0=F_{\mathbf P^1}^{i_0}\circ s_0\) for a finite separable morphism \(s_0:Y_0\to\mathbf P^1_k\) of degree \(d_0=\deg(\psi_0)/p^{i_0}\).

1. **Equal inseparability and Möbius matching on \(G_0\).** For **every** \(g\in G_0\) (with twin cover \(Y_{K'}\xleftarrow{f_1}W_{g,Y}\xrightarrow{f_2}Y_{K'}\) corresponding to \(U_Y\cap gU_Yg^{-1}\) and semistable model \(\mathcal W_{g,Y}^{\mathrm{st}}\)) and **every** horizontal component \(C\in\mathcal H_1(g)=\mathcal H_2(g)\) of \(W_{g,Y,0}\):
   * the special-fibre restrictions \(f_{1,0}|_{\widetilde C}=\bar f_{1,C}\circ F^{a_C}\) and \(f_{2,0}|_{\widetilde C}=\bar f_{2,C}\circ F^{a_C}\) have the **exact same inseparability degree** \(p^{a_C}\);
   * there exists a constant Möbius transformation \(A_C'\in\mathrm{PGL}_2(\overline{\mathbf F}_p)\) such that
     \[
       s_0\circ(f_{2,0}|_{\widetilde C}) \;=\; A_C'\circ s_0\circ(f_{1,0}|_{\widetilde C}) \qquad \text{on } \widetilde C
     \]
     (equivalently, \(s_0\circ\bar f_{2,C}=(A_C')^{(p^{-a_C})}\circ s_0\circ\bar f_{1,C}\) on \(\widetilde C^{(p^{a_C})}\)).
2. **Finite-support flat degeneration, finite-cone endomorphisms, and finite cocycle on \(\langle U_Y,h\rangle\).** Fix **any** single element \(h\in G_0\). There exist a finite subfield \(\mathbf F_{q_h}\subset\overline{\mathbf F}_p\) and a **finite** canonical set \(\Sigma_h\) of irreducible curves \(C\subset Y_0\times Y_0\) of bidegree at most \((d_0,d_0)\) (the irreducible components of \((s_0\times s_0)^{-1}(\Gamma_A)\) as \(A\) ranges over \(\mathrm{PGL}_2(\mathbf F_{q_h})\)) such that for **every** element \(x\in\langle U_Y,h\rangle\le G_0\):
   * the flat degeneration \(\overline{\Gamma}_{x,0}\subset Y_0\times Y_0\) of the normalized joint image \(\Gamma_x=(f_1,f_2)(W_{x,Y})\subset Y_K\times Y_K\) is a nonnegative integer linear combination
     \[
       \overline{\Gamma}_{x,0} \;=\; \sum_{C\in\Sigma_h} m_{x,C}\,C \qquad (m_{x,C}\in\mathbf Z_{\ge0})
     \]
     containing no vertical or horizontal fibres \(\{P\}\times Y_0\) or \(Y_0\times\{Q\}\);
   * the induced Jacobian correspondence \(T_{W_{x,Y}}\in\operatorname{End}(J(Y_{\bar K}))\hookrightarrow\operatorname{End}(J(Y_0))\) lies in the finitely generated cone \(\sum_{C\in\Sigma_h}\mathbf Z_{\ge0}\,T_C\);
   * on the profinite space \(\widehat{\mathcal H}_Y=\pi_Y^{-1}(\xi_0)\subset\widehat M_Y^{\mathrm{an}}\) of horizontal rays, the assignment \((x,\hat y)\mapsto\alpha(x,\hat y)\in\mathrm{PGL}_2(\mathbf F_{q_h})\) (defined by \(\bar x_{\hat y}(s_0)=\alpha(x,\hat y)\cdot s_0\)) is a locally constant cocycle, and the canonical curve map \((x,\hat y)\mapsto C_{x,\hat y}\in\Sigma_h\) is locally constant with trivial locus \(\{x\in\langle U_Y,h\rangle:C_{x,\hat y}=\Delta_{Y_0}\ \forall\,\hat y\in\widehat{\mathcal H}_Y\}\) **exact equal to \(U_Y\)**.
3. **Non-Galois potentially good twin covers.** Let \(X_{K'}\xleftarrow{f_1}W_{K'}\xrightarrow{f_2}X_{K'}\) be **any** twin cover over a finite separable extension \(K'/K\) (not assumed Galois, arbitrary wild \(p\mid e\)) whose stable model \(\mathcal W_{R'}\) is **smooth** over \(R'\). Then \(W_{K'}\) lies in \(G_0\), its special-fibre legs \(f_{1,0},f_{2,0}:W_0\to X_0\) have **equal inseparability degrees** \(a_1=a_2\), never satisfy \(f_{2,0}=\alpha\circ f_{1,0}\) for any \(\alpha\in\operatorname{Aut}_k(X_0)\) unless \(f_2=\tilde\alpha\circ f_1\) on \(\mathcal W_{R'}\), and after pulling back to \(Y_0\) satisfy \(s_0\circ f_{2,0}=A'\circ s_0\circ f_{1,0}\) for some \(A'\in\mathrm{PGL}_2(\overline{\mathbf F}_p)\) (so \(\bar f_1^*(k(Y_0))\cap\bar f_2^*(k(Y_0))\supseteq\bar f_1^*(k(s_0))\ne k\)).

## Part 3: Universal codimension-one Frobenius-instability divisors in \(\mathcal M_2\) and exact \(Z_1\) classification in characteristics \(2\) and \(3\) (all \(p\ge2\))

Work over an algebraically closed field \(k\) of prime characteristic \(p\ge2\), and let \(n\ge3\) with \(p\nmid n\). For any smooth projective connected curve \(X/k\) of genus two and any integer \(e\ge1\), let
\[
  \Sigma_e^{\mathbf P^3}(X) := \bigl\{[E]\in\mathcal M_X(2,T_X)\cong\mathbf P^3 : F^{e*}E\text{ is unstable}\bigr\},
  \qquad
  \Sigma_e^{\mathbf P^2}(X) := \Sigma_e^{\mathbf P^3}(X)\cap\mathbf PH^1(X,T_X).
\]

1. **Zero-dimensionality in \(\mathbf P^3\) and codimension-one projection in \(\mathcal M_2\) (all \(p\ge2\), all \(e\ge1\)).**
   * For every smooth genus-two curve \(X/k\) in every characteristic \(p\ge2\), the one-step locus \(\Sigma_1^{\mathbf P^3}(X)\) is **finite** (under the twist \(\mathcal M_X(2,T_X)\xrightarrow{\sim}\mathcal M_X(2,\mathcal O_X)\), \(E\mapsto E\otimes\theta\) for a theta characteristic \(\theta^{\otimes2}\cong\Omega^1_X\), every \([E]\in\Sigma_1^{\mathbf P^3}(X)\) corresponds to a dormant \(\mathrm{SL}_2\)-oper on \(F^*(E\otimes\theta)\)), and every fibre of relative Verschiebung \(V=F^*:\mathcal M_{X^{(p)}}(2,\mathcal O_{X^{(p)}})\setminus\Sigma_1\to\mathcal M_X(2,\mathcal O_X)\) over the stable locus \(\mathbf P^3\setminus\operatorname{Kum}_X\) is **finite**. Consequently, \(\Sigma_e^{\mathbf P^3}(X)\) is a **finite** (\(0\)-dimensional) subset of \(\mathbf P^3\) for **every** \(e\ge1\).
   * Globally over \(\mathcal M_2[n]_k\), no \(3\)-dimensional irreducible component of the universal locus \(\Sigma_e^{\mathbf P^3}\subset\mathcal M_{\mathcal X/\mathcal M_2[n]}(2,T_{\mathcal X/\mathcal M_2[n]})\) lies inside the Kodaira–Spencer hyperplane bundle \(\mathbf P(T_{\mathcal M_2[n]})\). Consequently, for **every** \(e\ge1\) and **every** prime \(p\ge2\), the projection
     \[
       Z_e := \pi\bigl(\Sigma_e^{\mathbf P^3}\cap\mathbf P(T_{\mathcal M_2[n]})\bigr) \;\subsetneq\; \mathcal M_2[n]_k
     \]
     is a **proper Zariski-closed subvariety of dimension at most \(2\)** in \(\mathcal M_2[n]_k\).
   * **Universal strong semistability in all tangent directions:** For every prime \(p\ge2\), at the geometric generic point of \(\mathcal M_2\)—and more generally for **every** smooth non-isotrivial curve \(S\to\mathcal M_2[n]_k\) not contained in any of the countably many proper closed subvarieties \(Z_e\) (\(e\ge1\))—**every** nonzero Kodaira–Spencer class \(v\in H^1(X_{\bar\eta},T_{X_{\bar\eta}})\setminus\{0\}\) (in all three tangent directions of \(\mathcal M_2\), not merely tangent to \(S\)) has **strongly semistable** extension \(E_v\) over \(K_0=\overline{k(S)}\).
2. **Exact \(Z_1\) in characteristic \(2\).** In characteristic \(p=2\), for every smooth genus-two curve \(X/k\), the one-step locus \(\Sigma_1^{\mathbf P^3}(X^{(2)})\) consists of the **single point** \([F_*(L^\vee)\otimes B_{1,X}^\vee]\) (where \(L^{(2)}\cong B_{1,X}\) is the canonical theta characteristic), and this point lies in \(\mathbf PH^1(X^{(2)},T_{X^{(2)}})\) if and only if \(h^0(X^{(2)},B_{1,X})=a(X)>0\), if and only if \(\gamma(X)\le1\). Consequently:
   \[
     Z_1 \;=\; \mathcal M_2[n]^{(\gamma\le1)}
   \]
   is **exactly** the two-dimensional non-ordinary locus in \(\mathcal M_2[n]_k\) (with \(|\Sigma_1^{\mathbf P^2}(X)|=1\) for \(\gamma(X)\le1\) and \(\Sigma_1^{\mathbf P^2}(X)=\varnothing\) for every ordinary genus-two curve). In particular, over \(k=\overline{\mathbf F}_2\), **no** deforming coreless common cover (\(W_1(Z)\ne0\)) of an ordinary genus-two curve can have \(e=1\) or a single-point matched clump \(|S_X|=1\); every such common cover satisfies \(e\ge2\) and \(|S_X|=2^e-1\ge3\).
3. **Exact \(Z_1\) in characteristic \(3\).** In characteristic \(p=3\), for every smooth genus-two curve \(X:y^2=f(x)=x^5+c_4x^4+c_3x^3+c_2x^2+c_1x+c_0\) over \(k\) with Weierstrass points \(W_1,\dots,W_6\) and complementary Prym elliptic curves \(E_{ij}:w^2=\prod_{r\notin\{i,j\}}(x-a_r)\), a nonzero Kodaira–Spencer class \([v]\in\mathbf PH^1(X,T_X)\) has \(F^*E_v\) unstable (destabilized by an effective degree-two divisor \(D\)) if and only if either:
   * \(D=P+\iota P\) is a smooth hyperelliptic fibre, which occurs if and only if \(X\) is **non-ordinary** (\(\det H=c_2c_4-c_1=0\)), uniquely at \(x=c_4\); **or**
   * \(D=W_i+W_j\) is a pair of distinct Weierstrass points, which occurs if and only if the complementary Prym elliptic curve \(E_{ij}\) is **supersingular** (\(j(E_{ij})=0\)).

   Consequently, \(Z_1\subset\mathcal M_2[n]_k\) is the **exact union of sixteen irreducible divisors**
   \[
     Z_1 \;=\; \mathcal M_2[n]^{(\gamma\le1)} \;\cup\; \bigcup_{1\le i<j\le6}\bigl\{X\in\mathcal M_2[n]_k : j(E_{ij}(X))=0\bigr\}.
   \]
   In particular, over \(k=\overline{\mathbf F}_3\), every ordinary genus-two curve whose \(15\) Prym elliptic curves \(E_{ij}\) are all ordinary has \(\Sigma_1^{\mathbf P^2}(X)=\varnothing\), so every deforming coreless common cover (\(W_1(Z)\ne0\)) satisfies \(e\ge2\) and matched clump size \(|S_X|=3^e-1\ge8\).

[Proof](../../Proofs/actions/nodal_morphism_rigidity_lange_stuhler_pencils_and_genus_two_instability_divisors.md).
