# Universal matrix Cartier–Hasse identity for polarized abelian schemes

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), let \(X/k\) be a smooth projective connected curve, and let \(\pi:A\to X\) be a smooth proper generically ordinary abelian scheme of relative dimension \(r\ge1\) equipped with a prime-to-\(p\) polarization \(\lambda\). Denote by \(E=e^*\Omega^1_{A/X}\) the Hodge bundle, by \(V^*:E\to F^*E^{(1)}\) the generically invertible Hasse–Witt morphism induced by relative Verschiebung, by \(F^*=(V^*)^\vee:F^*(E^{(1)})^\vee\to E^\vee\) its dual, and by \(\theta_A:E\to E^\vee\otimes\omega_X\) the symmetric Kodaira–Spencer morphism.

Write \(C_{X/k}:F_*\omega_X\to\omega_{X^{(1)}}\) for the \(k\)-linear relative Cartier operator, and use the same symbol for \(\mathrm{id}\otimes C_{X/k}\) on meromorphic \(1\)-forms valued in any Frobenius-pulled-back vector bundle \(F^*\mathcal F\).

## Statement

1. **Universal matrix Cartier–Hasse identity.** Define the meromorphic symmetric morphism
   \[
    K_A\;:=\;(F^*)^{-1}\circ\theta_A\circ(V^*)^{-1}\;\in\;H^0_{\mathrm{mer}}\!\Bigl(X,\;F^*\bigl(\operatorname{Sym}^2(E^{(1)})^\vee\bigr)\otimes\omega_X\Bigr),
   \]
   regular on the ordinary locus \(U=X\setminus\operatorname{div}(\det V^*)\). Then, with exact plus sign,
   \[
    C_{X/k}\bigl(K_A\bigr)\;=\;\theta_A^{(1)}.
   \]
   More generally, for every \(n\ge1\), writing \(V^{*(n)}:E\to F^{n*}E^{(n)}\) and \(F^{*(n)}=(V^{*(n)})^\vee\) for the \(n\)-fold iterates, the meromorphic symmetric form \(K_A^{(n)}:=(F^{*(n)})^{-1}\circ\theta_A\circ(V^{*(n)})^{-1}\) satisfies
   \[
    C_{X/k}\bigl(K_A^{(n+1)}\bigr)\;=\;K_A^{(n)(1)}\qquad\text{and}\qquad C_{X/k}^n\bigl(K_A^{(n)}\bigr)\;=\;\theta_A^{(n)}.
   \]
2. **Global polynomial form and zero-residue theorem.** Clearing denominators by \((\det V^*)^p\) yields the global identity of regular bundle morphisms on \(X^{(1)}\):
   \[
    C_{X/k}\Bigl((\det V^*)^{p-2}\,\operatorname{adj}(V^*)^\vee\circ\theta_A\circ\operatorname{adj}(V^*)\Bigr)\;=\;(\det V^*)^{(1)}\,\theta_A^{(1)},
   \]
   where \(\operatorname{adj}(V^*):F^*E^{(1)}\to E\otimes\det(F^*E^{(1)})\otimes(\det E)^{-1}\) is the adjugate morphism satisfying \(\operatorname{adj}(V^*)\circ V^*=(\det V^*)\,\mathrm{id}_E\). Moreover, at every closed point \(x\in X(k)\) where every local Smith exponent of \(V^*_x\) is at most \((p-1)/2\) (in particular, at every point satisfying **(Simple-Hasse)** for \(p\ge3\)), the polar order of \(K_A\) at \(x\) is at most \(p-1\) and its residue vanishes:
   \[
    \operatorname{Res}_x(K_A)\;=\;0.
   \]
3. **Weil-restriction-compatible trace differential (Arakelov-tight case).** Suppose in addition that \(g(X)\ge2\) and \(A\to X\) is Arakelov-tight (\(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\) is an isomorphism everywhere). Then the scalar meromorphic section
   \[
    T_A\;:=\;\operatorname{tr}\!\Bigl(F^*\bigl((\theta_A^{(1)})^{-1}\bigr)\circ K_A\Bigr)\;\in\;H^0_{\mathrm{mer}}\bigl(X,\;\omega_X\otimes F^*\omega_{X^{(1)}}^{-1}\bigr)
   \]
   satisfies \(C_{X/k}(T_A)=r\in k\) (in particular, \(T_A\) is Cartier-killed whenever \(p\mid r\)), is regular on \(U\) with vanishing residues at every point whose local Smith exponents are at most \((p-1)/2\), pulls back functorially under every connected finite étale morphism \(u:Y\to X\) (\(T_{u^*A}=u^*T_A\)), and pushes forward by trace under Weil restriction:
   \[
    T_{\operatorname{Res}_{Y/X}(A)}\;=\;\operatorname{Tr}_{Y/X}(T_A).
   \]
4. **Exact zero-dimensional Hasse-determinant equation for split or inert rank-two Arakelov-tight surfaces.** Suppose \(g(X)\ge2\), \(r=2\), \(A\to X\) is Arakelov-tight, and \(E\) is semistable (automatic at \(g=2\) or whenever \(A\to X\) is \(W_2\)-liftable by [automatic semistability](w2_obstruction_automatic_semistability_and_liftable_finiteness_for_arakelov_tight_families.md)). Let \(u:Y\to X\) be the connected finite étale cover of degree \(1\) or \(2\) trivializing \(\det U\), so \(u^*E\cong(L_Y\otimes M)\oplus(L_Y\otimes M^{-1})\) with \(\theta_{u^*A}=\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)\) in the isotropic splitting. Assume \(u^*V^*\) either preserves (\(\varepsilon=+1\), e.g. split real or quaternionic multiplication at \(p\)) or swaps (\(\varepsilon=-1\), e.g. inert real multiplication at \(p\)) the two isotropic line subbundles \(L_Y\otimes M\) and \(L_Y\otimes M^{-1}\). Using the canonical trivialization \(\det(\theta_A)^{\otimes(p-1)/2}:(\det E)^{\otimes(p-1)}\xrightarrow{\sim}\omega_X^{\otimes(p-1)}\) to view \(\Delta_A:=\det(V^*)\in H^0(X,\omega_X^{\otimes(p-1)})\setminus\{0\}\), one has
   \[
    C_{X/k}\bigl(\Delta_A^{p-1}\bigr)\;=\;(-1)^{(p-1)/2}\,\varepsilon\,\Delta_A^{(1)},
   \]
   via the canonical isomorphism \((\omega_X^{\otimes(p-1)})^{\otimes(p-1)}\cong\omega_X\otimes F^*(\omega_{X^{(1)}}^{\otimes(p-2)})\). For each sign \(\sigma\in\{\pm1\}\), the affine solution locus \(\{\Delta\in H^0(X,\omega_X^{\otimes(p-1)}):C_{X/k}(\Delta^{p-1})=\sigma\,\Delta^{(1)}\}\) is cut out by a reduced degree-lexicographic Gröbner basis with leading terms \(x_i^p\), hence is finite of exact scheme length \(p^{(2p-3)(g-1)}\) with at most \(p^{(2p-3)(g-1)}-1\) nonzero solutions on \(X\) (independent of \(M\) and of \(\det U\in J_X[2]\)).

## Scope

Parts 1 and 2 hold for every smooth proper generically ordinary prime-to-\(p\)-polarized abelian scheme \(A\to X\) of arbitrary relative dimension \(r\ge1\) over any smooth projective connected curve \(X/k\) in any odd characteristic \(p>2\), without assuming Arakelov-tightness, triviality of \(E\), or semistability. At \(r=1\) on a genus-two curve in characteristic five, part 2 recovers the scalar Cartier–Hasse polynomial system \([x^{5i+4}](f^2h^3)=h_i^5\) of [rigidity and Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md).

[Proof](../../Proofs/deformations/matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md)
