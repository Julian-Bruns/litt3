# Unconditional \(W_2\)-lifting of sub-quotients and endomorphisms, and all-rank collapse of \(W_2\)-liftable \(A_1\)-monodromy families

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\).

## Statement

1. **Unconditional \(W_n(k)\)- and \(W(k)\)-lifting of endomorphisms and sub-quotients (exact specialization rigidity).** Let \((A,\lambda)\to X\) be any smooth proper, prime-to-\(p\)-polarized, Arakelov-tight abelian scheme of relative dimension \(r\ge1\) (not necessarily generically ordinary) that lifts to a polarized abelian scheme \((\widetilde A_n,\widetilde\lambda_n)\to\widetilde X_n\) over a smooth \(W_n(k)\)-lift \(\widetilde X_n\) of \(X\) (\(n\ge2\)), or to a smooth proper polarized abelian scheme \((\widetilde A,\widetilde\lambda)\to\widetilde X\) over \(W(k)\). Then:
   - **Automatic endomorphism lifting:** every endomorphism \(\varphi\in\operatorname{End}(A/X)\) and every \(p\)-divisible group endomorphism \(\varphi\in\operatorname{End}(A[p^\infty]/X)\) lifts **uniquely** to \(\widetilde A_n\to\widetilde X_n\) (resp. \(\widetilde A\to\widetilde X\) over \(W(k)\)). In particular, for any \(W(k)\)-model \((\widetilde A,\widetilde\lambda)\to\widetilde X\) with Arakelov-tight special fibre, reduction modulo \(p\) induces **exact isomorphisms**
     \[
      \operatorname{End}(\widetilde A/\widetilde X)\xrightarrow{\;\sim\;}\operatorname{End}(A/X),\qquad
      \operatorname{End}(\widetilde A[p^\infty]/\widetilde X)\xrightarrow{\;\sim\;}\operatorname{End}(A[p^\infty]/X),
     \]
     and the hypothesis in [\(W_2\)-rigidity](w2_rigidity_of_hasse_divisors_and_non_liftability_of_clumpless_spans.md), Part 5 that the \(\mathcal O_F\)-action lifts to \(W_2(k)\) is automatic whenever \(A_0\to X\) lifts to \(W_2(k)\).
   - **Automatic sub-quotient lifting:** for every short exact sequence \(0\to A_1\to A\to A_2\to0\) of smooth proper abelian schemes over \(X\) (without any prime-to-\(p\) polarization hypothesis on \(A_1\) or \(A_2\)), \(A_1\), \(A_2\), and the entire exact sequence lift **uniquely** to a short exact sequence \(0\to\widetilde A_{1,n}\to\widetilde A_n\to\widetilde A_{2,n}\to0\) over \(\widetilde X_n\) (and over \(W(k)\) when \((\widetilde A,\widetilde\lambda)\to\widetilde X\) is defined over \(W(k)\)).
2. **All-rank collapse, dormant oper descent, and zero mixed fibres for \(W_2\)-liftable (\(\mathbf Z\)-Trace-\(A_1\)) families.** Assume \(k=\overline{\mathbf F}_p\), and let \(\Sigma_X=\bigcup_{\eta\in J_X[2]}\bigcup_{h\in\mathcal Z_\eta(X)\setminus\{0\}}\operatorname{Supp}(\operatorname{div}(h))\subset X(k)\) be the finite rank-one Cartier–Hasse locus of [all-rank collapse](pure_superspecial_jump_arakelov_tight_collapse_and_finiteness.md). Let \(A\to X\) be any smooth proper, generically ordinary, prime-to-\(p\)-polarized, \(W_2(k)\)-liftable, Arakelov-tight abelian scheme of **arbitrary** relative dimension \(r\ge1\) satisfying **(\(\mathbf Z\)-Trace-\(A_1\))** ([Shimura reduction](subquotient_closure_and_shimura_reduction_of_arakelov_tight_families.md), Part 4). Then:
   - the nilpotent \(\mathrm{PGL}_2\)-oper \(\mathcal P_1=\mathbb P(\mathcal H^1_{\mathrm{dR}}(G_1/Y),\nabla_1)\) of any simple \(\mathcal O_D\)-QM factor on the monodromy Galois cover \(u:Y\to X\) descends canonically to a nilpotent \(\mathrm{PGL}_2\)-oper \(\mathcal P_X\) directly on \(X\) itself, and there exists a \(2\)-torsion line bundle \(\eta_X\in J_X[2]\) and a nonzero **simple-zero** rank-one Cartier–Hasse solution \(h_X\in\mathcal Z_{\eta_X}(X)\setminus\{0\}\) directly on \(X\) such that the entire non-ordinary locus of \(A\to X\) equals \(\operatorname{Supp}(\operatorname{div}(h_X))\subset\Sigma_X\);
   - every non-ordinary fibre \(A_x\) (\(x\in\operatorname{Supp}(\operatorname{div}(h_X))\)) has \(p\)-rank \(0\) (pure ordinary-versus-\(p\)-rank-\(0\) dichotomy: **zero mixed fibres** with \(0<\sigma(A_x)<r\));
   - consequently, **finite-point avoidance fails across all dimensions \(r\ge1\)**: on **every** smooth projective connected curve \(X/\overline{\mathbf F}_p\) of genus \(g\ge2\) (including the Bolza curve \(B/\overline{\mathbf F}_5\)),
     \[
      1\notin\mathcal H^{W_2\text{-lift},\;\mathbf Z\text{-Trace-}A_1}(X).
     \]
     In particular, every point-avoiding Arakelov-tight abelian scheme witnessing \(1\in\mathcal H^{\mathbf Z\text{-Trace-}A_1}(X)\) (on Bolza or on any curve in its class) necessarily has nonzero \(W_2\)-obstruction \(\overline{\alpha}(A)\ne0\).

## Scope

Part 1 holds over every algebraically closed field \(k\) of odd characteristic \(p>2\), for every smooth projective connected curve \(X/k\) of genus \(g\ge2\) and every relative dimension \(r\ge1\), without assuming generic ordinarity or semistability of \(E_A\). Part 2 holds over \(k=\overline{\mathbf F}_p\) for every odd prime \(p>2\), every genus \(g\ge2\), and arbitrary relative dimension \(r\ge1\).

[Proof](../../Proofs/deformations/w2_subquotient_lifting_and_all_rank_collapse_of_w2_liftable_a1_families.md)
