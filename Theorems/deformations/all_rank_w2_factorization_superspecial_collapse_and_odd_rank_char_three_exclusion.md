# All-rank flat-bundle factorization, superspecial collapse, and odd-rank characteristic-three exclusion for \(W_2\)-liftable Arakelov-tight families

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\). Let \(\pi:(A,\lambda)\to X\) be a smooth proper, prime-to-\(p\)-polarized, Arakelov-tight abelian scheme of **arbitrary** relative dimension \(r\ge1\) (or a principally quasi-polarized, Arakelov-tight \(p\)-divisible group \(G\to X\) of height \(2r\) and dimension \(r\)) that **lifts to \(W_2(k)\)** over a smooth lift \(\widetilde X_2/W_2(k)\) of \(X\).

Fix a theta characteristic \(\theta_0\) on \(X\) (\(\theta_0^{\otimes2}\cong\omega_X\)), and define the degree-zero orthogonal vector bundle
\[
 U\;:=\;E\otimes\theta_0^{-1},\qquad \sigma:U\xrightarrow{\;\sim\;}U^\vee,
\]
where \(E=\pi_*\Omega^1_{A/X}\) and \(\sigma\) is the nondegenerate symmetric isomorphism induced by the Kodaira–Spencer isomorphism \(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\).

## Statement

1. **Unconditional flat symplectic tensor factorization (no monodromy or endomorphism hypothesis).** There is a canonical rank-two flat symplectic vector bundle \((\mathcal V_2,\nabla_2,\omega_{\mathcal V_2})\) on \(X\) depending **solely on \((\widetilde X_2,\theta_0)\)** — sitting in a short exact sequence \(0\to F^*\theta_0^{(1)\,-1}\to\mathcal V_2\to F^*\theta_0^{(1)}\to0\) with extension class \([h_{\widetilde X_2}]\in H^1(X,F^*T_{X^{(1)}})\) and rank-one nilpotent \(p\)-curvature \(\psi(\nabla_2)=-F^*(\mathrm{id})\) — together with a canonical isomorphism of flat symplectic bundles on \(X\):
   \[
    \Psi:\bigl(\mathcal H^1_{\mathrm{dR}}(A/X),\,\nabla_{\mathrm{GM}},\,\langle\cdot,\cdot\rangle_\lambda\bigr)\;\xrightarrow{\;\sim\;}\;\bigl(\mathcal V_2,\,\nabla_2,\,\omega_{\mathcal V_2}\bigr)\otimes_{\mathcal O_X}\bigl(F^*U^{(1)},\,\nabla_{\mathrm{can}},\,F^*\sigma^{(1)}\bigr).
   \]
2. **Exact Hodge splitting, orthogonal Frobenius periodicity of \(U\), and finite étale trivialization.** Assume that \(A\to X\) is either generically ordinary (which automatically implies **(SS-Hodge)** by [automatic strong semistability](automatic_strong_semistability_and_rigidity_for_w2_liftable_arakelov_tight_families.md)) or satisfies **(SS-Hodge)**. Then:
   - \(\mathcal V_2\) is unstable with a unique maximal destabilizing line subbundle \(L_1\subset\mathcal V_2\) of degree \(g-1\), and \(\nabla_2\) induces an isomorphism \(\theta_{\mathcal V_2}:L_1\xrightarrow{\sim}L_1^{-1}\otimes\omega_X\); in particular, \((\mathcal V_2,\nabla_2,L_1)\) is a **nilpotent \(\mathrm{SL}_2\)-oper** on \(X\) with \(L_1\cong\theta_0\otimes\eta\) for a unique \(2\)-torsion line bundle \((\eta,\tau_\eta:\eta^{\otimes2}\xrightarrow{\sim}\mathcal O_X)\in J_X[2]\);
   - \(\Psi\) maps the Hodge subbundle \(E\subset\mathcal H^1_{\mathrm{dR}}(A/X)\) isomorphically onto \(L_1\otimes F^*U^{(1)}\), inducing an exact **orthogonal Frobenius-period-one isometry**
     \[
      \Phi_U:(U,\sigma)\;\xrightarrow{\;\sim\;}\;\bigl(\eta\otimes F^*U^{(1)},\,\tau_\eta\otimes F^*\sigma^{(1)}\bigr);
     \]
   - via the orthogonal Lang torsor, there exists a connected finite étale Galois cover \(u:Y\to X\) (with Galois group a subgroup of \(O_r(\mathbf F_p)\rtimes\{\pm1\}\), and of \(O_r(\mathbf F_p)\) when \(\eta=\mathcal O_X\)) such that \(u^*(U,\sigma)\cong(\mathcal O_Y^{\oplus r},q_{\mathrm{std}})\), \(u^*E\cong(u^*L_1)^{\oplus r}\), and \(u^*(\mathcal H^1_{\mathrm{dR}}(A/X),\nabla_{\mathrm{GM}},E)\cong(u^*(\mathcal V_2,\nabla_2,L_1))^{\oplus r}\).
3. **Automatic generic ordinarity, scalar Hasse–Witt factorization, pure superspecial collapse, and unconditional failure of finite-point avoidance.** Under the hypotheses of Part 2:
   - the Hasse–Witt / Verschiebung morphism \(V^*_A:E\to F^*E^{(1)}\) factors identically as
     \[
      V^*_A\;=\;h_X\otimes\Phi_U,
     \]
     where \(h_X:L_1\hookrightarrow\mathcal V_2\twoheadrightarrow F^*\theta_0^{(1)}\) is a **nonzero** section \(h_X\in H^0(X,\omega_X^{\otimes(p-1)/2}\otimes\eta)\) with **strictly simple zeros** satisfying the rank-one Cartier–Hasse equation \(C_{X/k}(h_X^{p-2})=h_X^{(1)}\), i.e. \(h_X\in\mathcal Z_\eta(X)\setminus\{0\}\);
   - in particular, \(A\to X\) is **automatically generically ordinary**, satisfies both **(OS-Fibers)** and **(Simple-Hasse)**, has non-ordinary locus equal to \(\operatorname{Supp}(\operatorname{div}(h_X))\subset\Sigma_X\), and **every non-ordinary fibre \(A_x\) is superspecial** (\(a(A_x)=r\), \(V^*_{A,x}=0\), \(p\)-rank \(0\): zero mixed fibres and zero non-superspecial supersingular fibres);
   - consequently, **finite-point avoidance fails unconditionally across all dimensions \(r\ge1\) and all monodromy groups**: on **every** smooth projective connected curve \(X/k\) of genus \(g\ge2\),
     \[
      1\;\notin\;\mathcal H^{W_2\text{-lift}}(X).
     \]
4. **Odd-rank determinant collapse and unconditional characteristic-three exclusion.** Under the hypotheses of Part 2, taking determinants of \(\Phi_U\) forces \(\eta^{\otimes r}\cong\mathcal O_X\). Whenever \(r\) is **odd**, \(\eta\cong\mathcal O_X\) automatically and \(h_X\in\mathcal Z_{\mathcal O_X}(X)\setminus\{0\}\) is untwisted. In particular, in **characteristic \(p=3\)**, **no** smooth projective connected curve \(X/k\) of genus \(g\ge2\) and \(3\)-rank \(0\) admits **any** prime-to-\(3\)-polarized, \(W_2(k)\)-liftable, Arakelov-tight abelian scheme (or principally quasi-polarized \(p\)-divisible group) of **any odd relative dimension \(r\ge1\)** that is generically ordinary or satisfies **(SS-Hodge)**.

## Scope

All four parts hold over every algebraically closed field \(k\) of odd characteristic \(p>2\) (not merely \(k=\overline{\mathbf F}_p\)), for every smooth projective connected curve \(X/k\) of genus \(g\ge2\), and for every relative dimension \(r\ge1\), with **no** assumption on the monodromy group \(G_A^\circ\) or endomorphism algebra \(\operatorname{End}^0(A/X)\). Part 1 requires neither generic ordinarity nor **(SS-Hodge)**. Parts 2–4 supersede the monodromy-restricted \(W_2\)-collapse of [\(W_2\)-subquotient lifting](w2_subquotient_lifting_and_all_rank_collapse_of_w2_liftable_a1_families.md), Part 2, and the Hilbert–Blumenthal / totally-real QM characteristic-three exclusion of [\(W_2\)-rigidity](w2_rigidity_of_hasse_divisors_and_non_liftability_of_clumpless_spans.md), Part 5.

[Proof](../../Proofs/deformations/all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md)
