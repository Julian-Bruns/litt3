# Endomorphism bounds, canonical trace-averaged \(W_2\)-lifts, the \(p\mid r\) tangent obstruction, and weight-three Higgs cohomology for Arakelov-tight families

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\), and let \(\pi:(A,\lambda)\to X\) be a smooth proper, prime-to-\(p\)-polarized, Arakelov-tight abelian scheme of arbitrary relative dimension \(r\ge1\) (not assumed \(W_2(k)\)-liftable). Fix a theta characteristic \(\theta_0\) on \(X\) and put \(U:=E\otimes\theta_0^{-1}\) with the nondegenerate symmetric isomorphism \(\sigma:U\xrightarrow{\sim}U^\vee\) induced by \(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\).

## Statement

1. **Exact endomorphism bound and stability rigidity (without \(W_2\)-liftability).** Assume \(A\to X\) is generically ordinary. Every \(\varphi\in\operatorname{End}(A/X)\) (or \(\varphi\in\operatorname{End}(A[p^\infty]/X)\)) induces \(\varphi^*|_U\in H^0(X,\operatorname{End}(U))\) satisfying \(\sigma\circ(\varphi^*|_U)=((\varphi^\dagger)^*|_U)^\vee\circ\sigma\) for the Rosati involution \(\varphi^\dagger=\lambda^{-1}\varphi^\vee\lambda\). The induced mod-\(p\) reduction maps
   \[
    \operatorname{End}(A/X)\otimes_{\mathbf Z}\mathbf F_p\;\hookrightarrow\;\operatorname{End}\bigl(A[p^\infty]/X\bigr)\otimes_{\mathbf Z_p}\mathbf F_p\;\hookrightarrow\;H^0\bigl(X,\,\operatorname{End}(U)\bigr)
   \]
   are **injective**. Consequently,
   \[
    \operatorname{rk}_{\mathbf Z}\operatorname{End}(A/X)\;\le\;\operatorname{rk}_{\mathbf Z_p}\operatorname{End}\bigl(A[p^\infty]/X\bigr)\;\le\;\dim_k H^0\bigl(X,\,\operatorname{End}(U)\bigr).
   \]
   In particular, whenever the Hodge bundle \(E\) is **stable**, one has \(\operatorname{End}(A/X)=\mathbf Z\) and \(\operatorname{End}(A[p^\infty]/X)=\mathbf Z_p\).

2. **Canonical trace-averaged \(W_2\)-lift (\(p\nmid r\)) and intrinsic tangent obstruction \(\tau(A)\) (\(p\mid r\)).**
   - If \(p\nmid r\), the normal-bundle exact sequence \(0\to T_X\xrightarrow{\theta_A}\operatorname{Sym}^2 E^\vee\to N_{\phi_A}\to0\) splits canonically via \(\frac{1}{r}\operatorname{tr}(\theta_A^{-1}\circ-)\), and there exists a **unique** smooth \(W_2(k)\)-lift \(\widetilde X_A\) of \(X\) characterized by \(\operatorname{tr}(\theta_A^{-1}\circ[\alpha_{\widetilde X_A}])=0\in H^1(X,T_X)\). Its Deligne–Illusie class satisfies
     \[
      [h_{\widetilde X_A}]\;=\;\frac{1}{r}\operatorname{tr}\!\Bigl([\mathcal H_{\mathrm{conj}}]\circ F^*(\theta_A^{(1)})^{-1}\Bigr)\;\in\;H^1\bigl(X,\,F^*T_{X^{(1)}}\bigr).
     \]
     For a Shimura Weil restriction \(A=\operatorname{Res}_{Z/X}(g^*A_B)\) with \(p\nmid\deg(Z/X)\), \(\widetilde X_A\) equals the trace average \(\frac{1}{\deg(Z/X)}\operatorname{Tr}_{Z/X}(\widetilde Z_g)\) in \(\operatorname{Lift}_{W_2}(X)\).
   - If \(p\mid r\), the trace class
     \[
      \tau(A)\;:=\;\operatorname{tr}\!\bigl(\theta_A^{-1}\circ[\alpha_{\widetilde X_2}]\bigr)\;\in\;H^1(X,T_X)
     \]
     is **independent of the choice of \(W_2(k)\)-lift \(\widetilde X_2\)**, vanishes whenever \(A\to X\) lifts to \(W_2(k)\), and satisfies \(F^*(\tau(A)^{(1)})=\operatorname{tr}([\mathcal H_{\mathrm{conj}}]\circ F^*(\theta_A^{(1)})^{-1})\in H^1(X,F^*T_{X^{(1)}})\), where \(F^*:H^1(X^{(1)},T_{X^{(1)}})\hookrightarrow H^1(X,F^*T_{X^{(1)}})\) is unconditionally injective. When \(A\to X\) is generically ordinary and every local Smith exponent of \(V^*_A\) is at most \((p-1)/2\) (e.g. under **(Simple-Hasse)**), one has
     \[
      \tau(A)=0
      \;\Longleftrightarrow\;
      \exists\,\varphi\in H^0_{\mathrm{mer}}\bigl(X,\,F^*T_{X^{(1)}}\bigr)\text{ with poles of order }<p\text{ everywhere such that }d\varphi=T_A,
     \]
     where \(T_A=\operatorname{tr}(F^*(\theta_A^{(1)})^{-1}\circ K_A)\) is the Cartier-killed trace differential of [matrix Cartier–Hasse identity](matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md), Part 3.

3. **Explicit residue pairing for the full intrinsic \(W_2\)-obstruction \(\overline{\alpha}(A)\).** Assume \(A\to X\) is generically ordinary and satisfies **(SS-Hodge)**. Then the relative Cartier operator
   \[
    C_{X/k}:H^0\bigl(X,\,F^*(N_{\phi_A}^{(1)\,\vee})\otimes\omega_X\bigr)\;\twoheadrightarrow\;H^0\bigl(X^{(1)},\,N_{\phi_A}^{(1)\,\vee}\otimes\omega_{X^{(1)}}\bigr)
   \]
   is **surjective**, and for every \(\tilde\eta\in H^0(X,F^*(N_{\phi_A}^{(1)\,\vee})\otimes\omega_X)\) the Serre duality pairing with \(\overline{\alpha}(A)^{(1)}\in H^1(X^{(1)},N_{\phi_A}^{(1)})\) is computed by local residues on the non-ordinary divisor \(D_A=\operatorname{div}(\det V^*_A)\):
   \[
    \Bigl\langle\overline{\alpha}(A)^{(1)},\,C_{X/k}(\tilde\eta)\Bigr\rangle_{X^{(1)}}\;=\;\sum_{x\in\operatorname{Supp}(D_A)}\operatorname{Res}_x\!\Bigl(\operatorname{tr}\bigl(P_x\cdot\tilde\eta\bigr)\Bigr),
   \]
   where \(P_x=(s_{\mathrm{ord}}-\sigma_x)_x\) is the principal part at \(x\) of the ordinary splitting \(s_{\mathrm{ord}}=\iota_E\circ(V^*_A)^{-1}\) of the conjugate filtration relative to any local regular Mazur–Ogus splitting \(\sigma_x\).

4. **Exact weight-three Higgs (and \(W_2\)-liftable de Rham) cohomology of \(\operatorname{Sym}^2\mathcal H\), \(\bigwedge^2\mathcal H\), and \(\operatorname{End}(\mathcal H)\).** Assume **(SS-Hodge)**. On the Higgs bundles \(\operatorname{Sym}^2\mathcal H_{\mathrm{Higgs}}\), \(\bigwedge^2\mathcal H_{\mathrm{Higgs}}\), and \(\operatorname{End}(\mathcal H_{\mathrm{Higgs}})\cong\operatorname{Sym}^2\mathcal H_{\mathrm{Higgs}}\oplus\bigwedge^2\mathcal H_{\mathrm{Higgs}}\):
   - \(\mathbb H^0_{\mathrm{Higgs}}(X,\operatorname{Sym}^2\mathcal H)=H^0(X,\bigwedge^2 U)\), \(\mathbb H^0_{\mathrm{Higgs}}(X,\bigwedge^2\mathcal H)=H^0(X,\operatorname{Sym}^2 U)\), and \(\mathbb H^0_{\mathrm{Higgs}}(X,\operatorname{End}(\mathcal H))=H^0(X,\operatorname{End}(U))\);
   - the weight-three Hodge numbers of \(\mathbb H^1_{\mathrm{Higgs}}(X,\operatorname{Sym}^2\mathcal H)\) are
     \[
      h^{3,0}=h^{0,3}=\frac{3}{2}r(r+1)(g-1),\qquad
      h^{2,1}=h^{1,2}=\frac{1}{2}r(r-1)(g-1)+h^0\bigl(X,\,\textstyle\bigwedge^2 U\bigr),
     \]
     and those of \(\mathbb H^1_{\mathrm{Higgs}}(X,\bigwedge^2\mathcal H)\) are
     \[
      h^{3,0}=h^{0,3}=\frac{3}{2}r(r-1)(g-1),\qquad
      h^{2,1}=h^{1,2}=\frac{1}{2}r(r+1)(g-1)+h^0\bigl(X,\,\operatorname{Sym}^2 U\bigr);
     \]
   - when \(A\to X\) lifts to \(W_2(k)\) and \(p\ge5\), the Ogus–Vologodsky Cartier transform identifies the de Rham cohomology \(\mathbb H^i_{\mathrm{dR}}(X,\mathcal F)\) with \(\mathbb H^i_{\mathrm{Higgs}}(X^{(1)},\mathcal F_{\mathrm{Higgs}}^{(1)})\) for \(\mathcal F\in\{\operatorname{Sym}^2\mathcal H^1_{\mathrm{dR}},\bigwedge^2\mathcal H^1_{\mathrm{dR}},\operatorname{End}(\mathcal H^1_{\mathrm{dR}})\}\), so the Hodge-to-de Rham spectral sequence degenerates at \(E_1\) with the exact dimensions above.

## Scope

Parts 1, 2, 3, and the Higgs-cohomology statement of Part 4 hold over every algebraically closed field \(k\) of odd characteristic \(p>2\), for every genus \(g\ge2\) and relative dimension \(r\ge1\), without assuming \(W_2(k)\)-liftability. The de Rham degeneration in Part 4 requires \(W_2(k)\)-liftability and \(p\ge5\) (so that \(1+\mathrm{level}=3<p\)).

[Proof](../../Proofs/deformations/endomorphism_bounds_trace_w2_lifts_and_weight_three_higgs_cohomology_for_arakelov_tight_families.md)
