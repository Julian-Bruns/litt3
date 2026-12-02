# Proof of the exact equivalence of \(W_2\)-liftability and pure superspecial jumps for Arakelov-tight families

[Statement](../../Theorems/deformations/exact_equivalence_of_w2_liftability_and_pure_superspecial_jumps.md).

## 1. Proof of the four-way equivalence

- **(i) \(\Rightarrow\) (iv) \(\Rightarrow\) (iii) and (i) \(\Rightarrow\) (ii):** These are immediate from [all-rank \(W_2\)-factorization](all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md), Parts 1–3, which show that \(W_2(k)\)-liftability forces **(SS-Hodge)**, the flat symplectic tensor factorization (iv), \(V^*_A=h_X\otimes\Phi_U\) with simple-zero \(h_X\in\mathcal Z_\eta(X)\setminus\{0\}\), \(K_A=h_X^{-2}\cdot F^*(\theta_A^{(1)})\), and pure superspecial jumps \(a(A_x)=\operatorname{ord}_x(\det V^*_A)=r\) at every non-ordinary point \(x\in\operatorname{Supp}(\operatorname{div}(h_X))\).

- **(ii) \(\Rightarrow\) (iii):** Assume \(A\to X\) has pure superspecial jumps. By [all-rank collapse of pure superspecial-jump families](pure_superspecial_jump_arakelov_tight_collapse_and_finiteness.md), Part 2 (whose argument uses only \((E,\theta_A,V^*_A)\) and the matrix Cartier–Hasse identity, hence applies identically to principally quasi-polarized \(p\)-divisible groups), we obtain:
  1. \(K_A=h_D^{-2}\cdot F^*(\theta_A^{(1)})\) for a simple-zero \(h_D\in\mathcal Z_\eta(X)\setminus\{0\}\) with \(\operatorname{div}(h_D)=D\);
  2. a connected finite étale cover \(u:Y\to X\) and a theta characteristic \(L_Y\) on \(Y\) such that \(u^*E\cong L_Y^{\oplus r}\).

  Because \(F^{n*}(u^*E^{(n)})\cong(F^{n*}L_Y^{(n)})^{\oplus r}\) is a direct sum of copies of a single line bundle, it is semistable for every \(n\ge0\). Since finite étale pullback commutes with relative Frobenius and reflects semistability, \(F^{n*}E^{(n)}\) is semistable for every \(n\ge0\), proving **(SS-Hodge)**.

- **(iii) \(\Rightarrow\) (i):** Assume \(E\) satisfies **(SS-Hodge)** and \(K_A=h^{-2}\cdot F^*(\theta_A^{(1)})\) for a simple-zero \(h\in\mathcal Z_\eta(X)\setminus\{0\}\), with reduced zero divisor \(D=\operatorname{div}(h)\). Note first that \(\operatorname{Res}_x(h^{-2})=0\) at every \(x\in D\): in a local coordinate \(t\) centered at \(x\), \(h(t)=c_0 t+c_1 t^2+\cdots\) (\(c_0\ne0\)), so \(h(t)^{-2}dt=(c_0^{-2}t^{-2}+r_x t^{-1}+\text{reg})\,dt\); applying \(C_{X/k}\) gives \(C_{X/k}(h^{-2}dt)=r_x t_1^{-1}dt_1+\text{reg}\) (as \(C_{X/k}(t^{-2}dt)=0\) and \(C_{X/k}(t^{-1}dt)=t_1^{-1}dt_1\)), while \(C_{X/k}(h^{-2})=1\) is regular at \(x^{(1)}\), forcing \(r_x=\operatorname{Res}_x(h^{-2})=0\).

  Now fix any smooth \(W_2(k)\)-lift \(\widetilde X_2\) of \(X\). Near each point \(x\in\operatorname{Supp}(D_A)\) (where \(D_A=\operatorname{div}(\det V^*_A)\)), choose a formal neighborhood \(U_x=\operatorname{Spec} k[[t]]\) with local Frobenius lift \(\widetilde F_x\) (giving \(\zeta_x=\frac{1}{p}d\widetilde F_x\)) and local \(W_2(k)\)-lift \(\widetilde A_{2,x}\) of \((A,\lambda)|_{U_x}\) (giving regular Mazur–Ogus splitting \(\sigma_x\) of the conjugate filtration on \(U_x\)). On the punctured formal disk \(U_x\setminus\{x\}\), the ordinary splitting \(s_{\mathrm{ord}}=\iota_E\circ(V^*_A)^{-1}\) satisfies
  \[
   d(s_{\mathrm{ord}}-\sigma_x)\;=\;K_A-(\mathrm{id}\otimes\zeta_x)\circ F^*(\theta_A^{(1)})\;=\;\bigl(h^{-2}-\zeta_x\bigr)\circ F^*(\theta_A^{(1)}).
  \]
  Because \(C_{X/k}(h^{-2}-\zeta_x)=1-1=0\), and \(h^{-2}-\zeta_x\) has at most a double pole with zero residue at \(x\) (and is regular if \(x\notin D\)), term-by-term formal integration yields a scalar meromorphic section \(g_x\in k((t))\otimes(F^*T_{X^{(1)}})_x\) with **at most a simple pole** (order \(\le1<p\)) at \(x\) satisfying \(dg_x=h^{-2}-\zeta_x\). Then
  \[
   d\Bigl((s_{\mathrm{ord}}-\sigma_x)-g_x\cdot F^*(\theta_A^{(1)})\Bigr)\;=\;0,
  \]
  so \((s_{\mathrm{ord}}-\sigma_x)-g_x\cdot F^*(\theta_A^{(1)})\) lies in \(k((t^p))\otimes\operatorname{Sym}^2(E^{(1)})^\vee_x\). On the other hand, by the unconditional local Hasse bound of [rigidity and Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md), Part 2.2, every local Smith exponent of \(V^*_A\) at \(x\) is strictly less than \(p\), so \(s_{\mathrm{ord}}=\iota_E\circ(V^*_A)^{-1}\) has pole order at most \(p-1\) at \(x\); since \(\sigma_x\) is regular and \(g_x\) has pole order at most \(1<p\), the difference \((s_{\mathrm{ord}}-\sigma_x)-g_x\cdot F^*(\theta_A^{(1)})\) has pole order strictly less than \(p\) while lying in \(k((t^p))\), hence is **regular** at \(x\). Thus the principal part \(P_x=(s_{\mathrm{ord}}-\sigma_x)_x\) satisfies
  \[
   P_x\;\equiv\;g_x\cdot F^*(\theta_A^{(1)})\pmod{\text{regular at }x}.
  \]
  Now apply the explicit residue pairing of [endomorphism bounds and residue pairing](endomorphism_bounds_trace_w2_lifts_and_weight_three_higgs_cohomology_for_arakelov_tight_families.md), Part 3: for every \(\tilde\eta\in H^0(X,F^*(N_{\phi_A}^{(1)\,\vee})\otimes\omega_X)\), since \(\tilde\eta\) is regular everywhere and trace-orthogonal to \(F^*(\theta_A^{(1)})\),
  \[
   \Bigl\langle\overline{\alpha}(A)^{(1)},\,C_{X/k}(\tilde\eta)\Bigr\rangle_{X^{(1)}}
   \;=\;\sum_{x\in\operatorname{Supp}(D_A)}\operatorname{Res}_x\Bigl(g_x\cdot\underbrace{\operatorname{tr}\bigl(F^*(\theta_A^{(1)})\cdot\tilde\eta\bigr)}_{=\;0}\Bigr)
   \;=\;0.
  \]
  Because \(C_{X/k}:H^0(X,F^*(N_{\phi_A}^{(1)\,\vee})\otimes\omega_X)\twoheadrightarrow H^0(X^{(1)},N_{\phi_A}^{(1)\,\vee}\otimes\omega_{X^{(1)}})\) is surjective under **(SS-Hodge)**, this forces \(\overline{\alpha}(A)=0\in H^1(X,N_{\phi_A})\), i.e. \((A,\lambda)\to X\) lifts to \(W_2(k)\).

## 2. Exact \(W_2\)-lift reconstruction from rank-one Hasse divisors

At \(r=1\), \(N_{\phi_{G_i}}=0\) so every generically ordinary, principally quasi-polarized, Arakelov-tight height-two, dimension-one \(p\)-divisible group \(G_i\to X\) lifts to \(W_2(k)\) over a unique smooth lift \(\widetilde X_{G_i,2}\in\operatorname{Lift}_{W_2}(X)\) (as \(H^1(X,T_X)\xrightarrow{\sim}H^1(X,\operatorname{Sym}^2 E_i^\vee)\)). Form the product \(G:=G_1\times G_2\to X\), a rank-two Arakelov-tight principally quasi-polarized \(p\)-divisible group on \(X\).
- \(G=G_1\times G_2\) lifts to \(W_2(k)\) over some \(\widetilde X_2\) if and only if both \(G_1\) and \(G_2\) lift over the same \(\widetilde X_2\), i.e. \(\widetilde X_{G_1,2}\cong\widetilde X_{G_2,2}\) (using [\(W_2\)-subquotient lifting](w2_subquotient_lifting_and_all_rank_collapse_of_w2_liftable_a1_families.md), Part 1 for the forward direction).
- Because each \(h_{G_i}\) has simple zeros, \(G=G_1\times G_2\) has pure superspecial jumps if and only if \(\operatorname{div}(h_{G_1})=\operatorname{div}(h_{G_2})\).

Applying Part 1 to \(G=G_1\times G_2\) immediately yields \(\operatorname{div}(h_{G_1})=\operatorname{div}(h_{G_2})\iff\widetilde X_{G_1,2}\cong\widetilde X_{G_2,2}\). The equivalence with isomorphism of flat de Rham bundles up to a \(2\)-torsion twist follows from [\(W_2\)-rigidity](w2_rigidity_of_hasse_divisors_and_non_liftability_of_clumpless_spans.md), Part 1 (forward) and Part 1 above (converse, since isomorphic flat bundles up to \(\eta\in J_X[2]\) have the same Hasse divisor). Moreover, for any \(G_1\) with \(D=\operatorname{div}(h_{G_1})\), the equation \(C_{X/k}(h_{G_1}^{p-2})=h_{G_1}^{(1)}\) fixes \(h_{G_1}\) up to \(\{\pm1\}\), hence fixes \(h_{G_1}^{-2}\) uniquely; in the proof of (iii) \(\Rightarrow\) (i) with \(\widetilde X_2=\widetilde X_{G_1,2}\), the Čech cocycle representing \([h_{\widetilde X_{G_1,2}}]\in H^1(X,F^*T_{X^{(1)}})\) on \(U_0\cap U_x\) is literally \(g_x\) (the simple-pole antiderivative of \(h_{G_1}^{-2}-\zeta_x\)), and since \(\operatorname{Lift}_{W_2}(X)\to H^1(X,F^*T_{X^{(1)}})\) has injective differential \(F^*:H^1(X^{(1)},T_{X^{(1)}})\hookrightarrow H^1(X,F^*T_{X^{(1)}})\) ([endomorphism bounds and trace \(W_2\)-lifts](endomorphism_bounds_trace_w2_lifts_and_weight_three_higgs_cohomology_for_arakelov_tight_families.md), Part 2), \([h_{\widetilde X_{G_1,2}}]\) uniquely recovers \(\widetilde X_{G_1,2}\).

## 3. Sharpness of non-\(W_2\)-liftability and exact HB/QM criterion

Under **(Simple-Hasse)**, \(\operatorname{ord}_x(\det V^*_A)=a(A_x)\) at every closed point \(x\in X(k)\), so pure superspecial jumps (\(a(A_x)=\operatorname{ord}_x(\det V^*_A)=r\) at every non-ordinary \(x\)) hold if and only if \(A\to X\) has no strictly mixed fibre (\(0<a(A_x)<r\)). By Part 1, \(\overline{\alpha}(A)\ne0\) if and only if a strictly mixed fibre exists.

Finally, for any unramified-at-\(p\) (\(\mathcal O_F\)-HB) or (\(\mathcal O_D\)-QM over \(F\)) Arakelov-tight abelian scheme \(A\to X\), [all-rank collapse](pure_superspecial_jump_arakelov_tight_collapse_and_finiteness.md), Part 5 shows that \(V^*_A\) is block-permuted with scalar blocks \(h_\sigma\cdot B_\sigma\) (\(h_\sigma\in\mathcal Z_{\eta_\sigma}(X)\setminus\{0\}\), \(B_\sigma\in\mathrm{GL}_e(k)\)). Hence \(A\to X\) has pure superspecial jumps if and only if all divisors \(\operatorname{div}(h_\sigma)\) coincide and are reduced (simple zeros). By Part 1 and automatic endomorphism lifting ([W2-subquotient lifting](w2_subquotient_lifting_and_all_rank_collapse_of_w2_liftable_a1_families.md), Part 1), this is equivalent to \(W_2(k)\)-liftability of \((A,\lambda)\to X\) together with its \(\mathcal O_F\)- or \(\mathcal O_D\)-action.
