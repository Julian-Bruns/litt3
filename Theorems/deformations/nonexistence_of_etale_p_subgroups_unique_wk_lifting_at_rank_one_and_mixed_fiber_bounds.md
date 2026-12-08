# Non-existence of finite étale \(p\)-subgroups, unique \(W(k)\)-lifting at rank one, and mixed-fibre bounds for Arakelov-tight families

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\).

## Statement

1. **Unconditional non-existence of finite étale \(p\)-subgroups and rigidity of \(p\)-isogenies.** Let \(U/k\) be any smooth connected curve (possibly affine), and let \(A\to U\) be any smooth proper canonically Arakelov-tight abelian scheme (or \(p\)-divisible group) of arbitrary relative dimension \(r\ge1\) (not assumed polarized, generically ordinary, or \(W_2\)-liftable). Then:
   - \(A[p^\infty]\to U\) contains **no nonzero finite étale subgroup scheme** \(K\subset A[p^N]\) over \(U\); equivalently, every finite étale \(p\)-isogeny \(q:A\to B\) over \(U\) is an **isomorphism**. In particular, \(A[p^\infty](V)=0\) for every connected finite étale cover \(V\to U\).
   - If \(X/k\) is smooth projective connected of genus \(g\ge2\) and \(E_A\) is semistable, then \(A[p^\infty]\to X\) also contains **no nonzero multiplicative subgroup scheme** \(M\subset A[p^N]\) over \(X\).
   - For any two generically ordinary, principally quasi-polarized, Arakelov-tight height-two, dimension-one \(p\)-divisible groups \(G_1,G_2\to X\) over a smooth projective connected curve \(X/k\) of genus \(g\ge2\), every nonzero homomorphism \(\psi:G_1\to G_2\) has the form \(\psi=p^m\cdot\psi_0\) for some \(m\ge0\) and an **isomorphism** \(\psi_0:G_1\xrightarrow{\sim}G_2\); in particular, \(G_1\) and \(G_2\) are isogenous over \(X\) if and only if they are isomorphic over \(X\).

2. **Unconditional unique \(W(k)\)-lifting of every rank-one Arakelov-tight \(p\)-divisible group.** Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\), and let \(G\to X\) be **any** principally quasi-polarized, Arakelov-tight height-two, dimension-one \(p\)-divisible group over \(X\) (not assumed generically ordinary or Mochizuki-ordinary). Then:
   - \(G\to X\) is automatically generically ordinary;
   - there exists a **unique** smooth projective curve \(\widetilde X_G/W(k)\) lifting \(X\) and a **unique** principally quasi-polarized \(p\)-divisible group \(\widetilde G\to\widetilde X_G\) over \(W(k)\) lifting \(G\to X\);
   - consequently, any automorphism \(\gamma\in\operatorname{Aut}_k(X)\) such that \(\gamma^*G\) is isogenous to \(G\) over \(X\) lifts uniquely to an automorphism of \(\widetilde X_G\) over \(W(k)\).

3. **Double-pole point-evaluation formula for \(\overline{\alpha}(A)\) and mixed-fibre lower bounds.** Let \(X/k\) be smooth projective connected of genus \(g\ge2\), and let \(\pi:(A,\lambda)\to X\) be a smooth proper, generically ordinary, prime-to-\(p\)-polarized, Arakelov-tight abelian scheme (or \(p\)-divisible group) of relative dimension \(r\ge1\) satisfying **(SS-Hodge)** and **(Simple-Hasse)**. Put \(M(A):=\{x\in X(k):0<a(A_x)<r\}\) for its strictly mixed-fibre locus.
   - At every non-ordinary point \(x\in\operatorname{Supp}(D_A)\), the meromorphic endomorphism \(\Phi_A=F^*((\theta_A^{(1)})^{-1})\circ K_A\) has a double pole with leading symmetric matrix \(R_2(x)\in\operatorname{End}^{\mathrm{sym}}(F^*U^{(1)}_x)\otimes T_{X,x}\otimes F^*T_{X^{(1)},x}\) of exact rank \(a(A_x)\) and zero residue; for every \(\tilde\eta\in H^0(X,F^*(N_{\phi_A}^{(1)\,\vee})\otimes\omega_X)\), the Serre duality pairing of [endomorphism bounds and residue pairing](endomorphism_bounds_trace_w2_lifts_and_weight_three_higgs_cohomology_for_arakelov_tight_families.md), Part 3 simplifies to the finite point-evaluation sum
     \[
      \Bigl\langle\overline{\alpha}(A)^{(1)},\,C_{X/k}(\tilde\eta)\Bigr\rangle_{X^{(1)}}\;=\;-\sum_{x\in\operatorname{Supp}(D_A)}\operatorname{tr}\Bigl(R_2(x)\cdot\tilde\eta(x)\Bigr).
     \]
   - Whenever \((A,\lambda)\to X\) fails to lift to \(W_2(k)\) (\(\overline{\alpha}(A)\ne0\)), one has \(\sum_{x\in M(A)}a(A_x)\equiv0\pmod r\) and \(\sum_{x\in M(A)}a(A_x)\ge r\), forcing \(|M(A)|\ge2\).
   - If \(A=\operatorname{Res}_{Z/X}(g^*A_B)\) is a non-\(W_2(k)\)-liftable Shimura Weil restriction along a connected finite étale span \(X\xleftarrow{f}Z\xrightarrow{g}B\) (\(B\to\mathcal S_D\), \(p\nmid\operatorname{disc}(D)\)) with Galois closure \(W\to X\), then any two conjugate maps \(g_1,g_2:W\to B\) with distinct Hasse divisors \(D_i=\operatorname{div}(g_i^*h_B)\) satisfy \(|D_1\setminus D_2|\ge\frac{1}{2}\operatorname{gon}(W)\) (and \(|D_1\setminus D_2|\ge\operatorname{gon}(W)\) when \(h_B\in\mathcal Z_{\mathcal O_B}(B)\), e.g. for Bolza \(B/\overline{\mathbf F}_5\)). In particular, for every non-\(W_2\)-liftable degree-two span \(X\xleftarrow{\deg2}Z\xrightarrow{g}B\), \(|M(A)|\ge\frac{1}{2}\operatorname{gon}(Z)\) (resp. \(\ge\operatorname{gon}(Z)\)).

## Scope

Part 1(a) holds in every characteristic \(p>0\) over any smooth connected curve \(U/k\) (recovering Katz–Mazur's vanishing \(\theta_E=0\) on the \(\mathbf Z/p\mathbf Z\)-component of \(X_1(p)\)). Parts 1(b)–(c), 2, and 3 hold over every algebraically closed field \(k\) of odd characteristic \(p>2\) and every smooth projective connected curve \(X/k\) of genus \(g\ge2\).

[Proof](../../Proofs/deformations/nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md)
