# Proof of all-rank collapse and finiteness of pure superspecial-jump Arakelov-tight families

[Statement](../../Theorems/deformations/pure_superspecial_jump_arakelov_tight_collapse_and_finiteness.md). Keep the notation \(M_\eta=\omega_X^{\otimes(p-1)/2}\otimes\eta\) for \(\eta\in J_X[2]\) with chosen trivialization \(\iota:\eta^{\otimes2}\xrightarrow{\sim}\mathcal O_X\).

## 1. Exact zero-dimensionality of \(\mathcal Z_\eta(X)\)

For \(p\ge5\), \(\deg(M_\eta)=(p-1)(g-1)>2g-2\), so \(H^1(X,M_\eta)=0\) and Riemann–Roch gives \(N(\eta)=(p-1)(g-1)-g+1=(p-2)(g-1)\). For \(p=3\), \(M_\eta=\omega_X\otimes\eta\), so \(N(\mathcal O_X)=h^0(X,\omega_X)=g\) and \(N(\eta)=g-1\) for \(\eta\ne\mathcal O_X\).

Check the canonical bundle identification for \(M_\eta^{\otimes(p-2)}\): since \(p\) is odd,
\[
 \frac{(p-2)(p-1)}{2}\;=\;1+p\cdot\frac{p-3}{2},
\]
and \(\iota:\eta^{\otimes2}\xrightarrow{\sim}\mathcal O_X\) identifies \(\eta^{\otimes(p-2)}\cong\eta^{\otimes p}\cong F^*\eta^{(1)}\). Hence
\[
 M_\eta^{\otimes(p-2)}\;\cong\;\omega_X\otimes F^*\bigl(\omega_{X^{(1)}}^{\otimes(p-3)/2}\otimes\eta^{(1)}\bigr).
\]
Pushing forward by \(F_*\) and applying the \(\mathcal O_{X^{(1)}}\)-linear Cartier operator \(C_{X/k}:F_*\omega_X\to\omega_{X^{(1)}}\) sends \(h^{p-2}\) to an element \(C_{X/k}(h^{p-2})\in H^0(X^{(1)},M_\eta^{(1)})\).

Choose a \(k\)-basis \(s_1,\dots,s_N\) of \(H^0(X,M_\eta)\) (where \(N=N(\eta)\)), with Frobenius-twisted basis \(s_1^{(1)},\dots,s_N^{(1)}\) of \(H^0(X^{(1)},M_\eta^{(1)})\). Writing \(h=\sum_{i=1}^N x_i s_i\), we have \(h^{(1)}=\sum_{i=1}^N x_i^p s_i^{(1)}\) and \(C_{X/k}(h^{p-2})=\sum_{i=1}^N P_i(x_1,\dots,x_N)s_i^{(1)}\), where each \(P_i\in k[x_1,\dots,x_N]\) is homogeneous of degree \(p-2<p\). Thus \(\mathcal Z_\eta(X)\) is cut out in \(\mathbf A^N_k\) by
\[
 f_i(x)\;:=\;x_i^p-P_i(x_1,\dots,x_N)\;=\;0\qquad(i=1,\dots,N).
\]
In any degree-compatible monomial order (such as degree-lexicographic), the leading term of \(f_i\) is \(x_i^p\) because \(\deg(P_i)=p-2<p\). Since the leading monomials \(x_1^p,\dots,x_N^p\) are pairwise coprime, Buchberger's first criterion implies that \(\{f_1,\dots,f_N\}\) is a reduced Gröbner basis of the ideal \(I=(f_1,\dots,f_N)\). The standard monomials are precisely \(\{x_1^{e_1}\cdots x_N^{e_N}:0\le e_i\le p-1\}\), so \(\dim_k k[x_1,\dots,x_N]/I=p^N\). In particular, \(\mathcal Z_\eta(X)\) is finite of length \(p^N\). Because \(h=0\) is a solution and \(h\mapsto-h\) preserves \(I\) (as \(p\) is odd) while acting freely on nonzero solutions, there are at most \(\frac{p^N-1}{2}\) nonzero solutions modulo \(\{\pm1\}\).

For any nonzero \(h\in H^0(X,M_\eta)\), note that \(h^2\in H^0(X,\omega_X^{\otimes(p-1)})\) via \(\iota\) and \(F^*(h^{(1)})\in H^0(X,F^*M_\eta^{(1)})\), so \(h^{-2}=h^{p-2}/F^*(h^{(1)})\) in \(H^0_{\mathrm{mer}}(X,\omega_X\otimes F^*\omega_{X^{(1)}}^{-1})\). By \(\mathcal O_{X^{(1)}}\)-linearity of \(C_{X/k}\), \(C_{X/k}(h^{-2})=C_{X/k}(h^{p-2})/h^{(1)}\), so \(C_{X/k}(h^{-2})=1\iff C_{X/k}(h^{p-2})=h^{(1)}\).

## 2. All-rank collapse of pure superspecial-jump families

Let \(A\to X\) be generically ordinary, prime-to-\(p\)-polarized, Arakelov-tight of relative dimension \(r\ge1\), with pure superspecial jumps along \(D=\sum_{A_x\text{ superspecial}}[x]\) (of degree \((p-1)(g-1)\)). By [automatic strong semistability for pure superspecial-jump families](hodge_bundle_semistability_and_crystalline_degeneration_for_arakelov_tight_families.md#2-automatic-strong-semistability-for-pure-superspecial-jump-families):
1. \(V^*:E\xrightarrow{\sim}F^*E^{(1)}(-D)\) is an isomorphism everywhere on \(X\).
2. Because \(\mu(E)=g-1\in\mathbf Z\), there exist a connected finite étale cover \(u:Y\to X\) and a line bundle \(M_0\) on \(Y\) of degree \(g(Y)-1\) such that \(u^*E\cong M_0^{\oplus r}\).

On \(Y\), \(\theta_{u^*A}:M_0^{\oplus r}\xrightarrow{\sim}(M_0^{-1}\otimes\omega_Y)^{\oplus r}\) is an isomorphism between direct sums of line bundles of the same degree \(g(Y)-1\), so \(M_0\cong M_0^{-1}\otimes\omega_Y\), i.e. \(M_0=L_Y\) is a theta characteristic on \(Y\). In the decomposition \(u^*E=L_Y^{\oplus r}\), \(\theta_{u^*A}\) is a constant symmetric invertible matrix in \(\mathrm{GL}_r(k)\); since \(k=\overline{k}\) and \(p>2\), after a constant change of basis we have \(\theta_{u^*A}=I_r\).

Similarly, \(u^*V^*:L_Y^{\oplus r}\xrightarrow{\sim}(F^*L_Y^{(1)}(-u^*D))^{\oplus r}\) is an isomorphism between direct sums of line bundles of degree \(g(Y)-1\), forcing \(F^*L_Y^{(1)}(-u^*D)\cong L_Y\), hence \(\mathcal O_Y(u^*D)\cong L_Y^{\otimes(p-1)}\). Pick a section \(h_Y\in H^0(Y,L_Y^{\otimes(p-1)})\) with \(\operatorname{div}(h_Y)=u^*D\). Then \(u^*V^*=h_Y\cdot B\) for a constant matrix \(B\in\mathrm{GL}_r(k)\).

Now apply [the universal matrix Cartier–Hasse identity](matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md) on \(Y\). Since \(u^*V^*=h_Y B\) and \(\theta_{u^*A}=I_r\), we have
\[
 K_{u^*A}\;=\;(u^*F^*)^{-1}\circ\theta_{u^*A}\circ(u^*V^*)^{-1}\;=\;B^{-T}B^{-1}\cdot h_Y^{-2},
\]
viewed inside \(M_r\bigl(H^0_{\mathrm{mer}}(Y,\omega_Y\otimes F^*\omega_{Y^{(1)}}^{-1})\bigr)\) via \(F^*(\theta_{u^*A}^{(1)})=I_r\). Because \(B^{-T}B^{-1}\in\mathrm{GL}_r(k)\) is constant and \(C_{Y/k}\) is \(k\)-linear,
\[
 I_r\;=\;C_{Y/k}\bigl(K_{u^*A}\bigr)\;=\;B^{-T}B^{-1}\cdot C_{Y/k}\bigl(h_Y^{-2}\bigr).
\]
This forces \(C_{Y/k}(h_Y^{-2})=c\in k^\times\) (a nonzero constant scalar) and \(B^{-T}B^{-1}=c^{-1}I_r\). Replacing \(h_Y\) by \(\lambda h_Y\) with \(\lambda^2=c\) (and \(B\) by \(\lambda^{-1}B\)) normalizes \(C_{Y/k}(h_Y^{-2})=1\) and \(B^TB=I_r\), so \(B\in\mathrm{O}_r(k)\) is orthogonal and
\[
 u^*\Phi_A\;=\;F^*\bigl((\theta_{u^*A}^{(1)})^{-1}\bigr)\circ K_{u^*A}\;=\;h_Y^{-2}\cdot\mathrm{id}_{u^*F^*E^{(1)}}.
\]

Now descend from \(Y\) to \(X\). On \(X\), since \(V^*:E\xrightarrow{\sim}F^*E^{(1)}(-D)\) is an isomorphism everywhere, \(\Phi_A=F^*((\theta_A^{(1)})^{-1})\circ K_A\) is a global regular isomorphism
\[
 \Phi_A:\;F^*E^{(1)}\xrightarrow{\;\sim\;}F^*E^{(1)}\otimes\mathcal L,\qquad\mathcal L:=\omega_X(2D)\otimes F^*\omega_{X^{(1)}}^{-1}.
\]
On \(Y\), \(s_Y:=h_Y^{-2}\in H^0(Y,u^*\mathcal L)\) is a nowhere-vanishing global section satisfying \(u^*\Phi_A=s_Y\cdot\mathrm{id}_{u^*F^*E^{(1)}}\). Pulling back to \(Y\times_X Y\) via the two projections \(p_1,p_2\), descent of \(u^*\Phi_A\) gives \(p_1^*(s_Y)\cdot\mathrm{id}=p_2^*(s_Y)\cdot\mathrm{id}\), hence \(p_1^*(s_Y)=p_2^*(s_Y)\). By étale descent, \(s_Y\) descends to a nowhere-vanishing global section \(s_X\in H^0(X,\mathcal L)\) satisfying \(\Phi_A=s_X\cdot\mathrm{id}_{F^*E^{(1)}}\).

In particular, \(\mathcal L\cong\mathcal O_X\), i.e. \(\mathcal O_X(2D)\cong\omega_X^{\otimes(p-1)}\). Thus \(\mathcal O_X(D)\cong M_\eta\) for a unique \(\eta\in J_X[2]\). (If \(r\) is odd, combining \(\mathcal O_X(2D)\cong\omega_X^{\otimes(p-1)}\) with the determinant relation \(\mathcal O_X(rD)\cong\det(F^*E^{(1)})\otimes(\det E)^{-1}\cong\omega_X^{\otimes r(p-1)/2}\) gives \(\eta^{\otimes r}\cong\mathcal O_X\), forcing \(\eta=\mathcal O_X\).) Choosing \(h_D\in H^0(X,M_\eta)\) with \(\operatorname{div}(h_D)=D\) and rescaling so that \(h_D^{-2}=s_X\) under \(\iota\), we have \(u^*(C_{X/k}(h_D^{-2}))=C_{Y/k}(h_Y^{-2})=1\), hence \(C_{X/k}(h_D^{-2})=1\), i.e. \(h_D\in\mathcal Z_\eta(X)\setminus\{0\}\).

## 3. All-rank finiteness and characteristic-three linear reduction

Part 3 follows immediately from parts 1 and 2: every reduced superspecial divisor \(D\) of a pure superspecial-jump Arakelov-tight polarized abelian scheme \(A\to X\) (of any relative dimension \(r\ge1\)) equals \(\operatorname{div}(h_D)\) for a nonzero projective element of \(\mathcal Z_\eta(X)\) for some \(\eta\in J_X[2]\). Summing the bound \(\frac{p^{N(\eta)}-1}{2}\) over all \(2^{2g}\) elements \(\eta\in J_X[2]\) gives the stated finite upper bound, and every such \(A\to X\) has non-ordinary fibers inside the finite set \(\Sigma_X=\bigcup_{\eta,h}\operatorname{Supp}(\operatorname{div}(h))\).

When \(p=3\), \(p-2=1\) and \(M_\eta=\omega_X\otimes\eta\), so the defining equation \(C_{X/k}(h^{p-2})=h^{(1)}\) of \(\mathcal Z_\eta(X)\) is literally the linear equation \(C_{X/k}(h)=h^{(1)}\) on \(H^0(X,\omega_X\otimes\eta)\). The solutions form an \(\mathbf F_3\)-vector space of dimension \(\sigma_\eta(X)\), hence \(|\mathcal Z_\eta(X)|=3^{\sigma_\eta(X)}\). If \(\sigma(X)=0\) and \(r\) is odd, part 2 forces \(\eta=\mathcal O_X\), for which \(\mathcal Z_{\mathcal O_X}(X)=\{0\}\), ruling out any pure superspecial-jump Arakelov-tight polarized abelian scheme of odd dimension \(r\ge1\).

## 4. All-rank collapse for Hilbert–Blumenthal and totally-real quaternionic families

Let \(F\) be a totally real number field of degree \(m\ge1\) unramified at \(p\), and put \(\Sigma=\operatorname{Hom}(\mathcal O_F/p,k)\), with Frobenius permutation \(\tau(\sigma)=\mathrm{Frob}_p\circ\sigma\). Because \(\mathcal O_F\otimes_{\mathbf Z}k\cong\prod_{\sigma\in\Sigma}k\), the Hodge bundle decomposes into \(\mathcal O_F\)-eigenspaces \(E=\bigoplus_{\sigma\in\Sigma}E_{(\sigma)}\), where \(\operatorname{rk}E_{(\sigma)}=e\) (\(e=1\) in the HB case, \(e=2\) in the QM case) by the local-freeness hypothesis on \(\operatorname{Lie}(A/X)=E^\vee\).

Because the Rosati involution \(\dagger\) fixes \(F\) pointwise, \(\theta_A(a x,y)=\theta_A(x,a y)\) for all \(a\in\mathcal O_F\), so \(\theta_A=\bigoplus_{\sigma\in\Sigma}\theta_{(\sigma)}\) is block-diagonal with each \(\theta_{(\sigma)}:E_{(\sigma)}\xrightarrow{\sim}E_{(\sigma)}^\vee\otimes\omega_X\) a symmetric isomorphism everywhere on \(X\).

In the HB case (\(e=1\)), \(L_\sigma:=E_{(\sigma)}\) immediately satisfies \(L_\sigma^{\otimes2}\cong\omega_X\). In the QM case (\(e=2\)), \(\mathcal O_D\otimes_{\mathbf Z}k\cong\prod_{\sigma\in\Sigma}M_2(k)\) acts on \(E_{(\sigma)}\) via the standard representation of \(M_2(k)\), and \(\theta_{(\sigma)}(a x,y)=\theta_{(\sigma)}(x,a^\dagger y)\) for all \(a\in M_2(k)\). Over \(k=\overline{k}\) (\(p>2\)), every \(k\)-linear anti-involution on \(M_2(k)\) is either orthogonal (\(a^\dagger=S^{-1}a^T S\) with \(S^T=S\)) or symplectic (\(a^\dagger=J^{-1}a^T J\) with \(J^T=-J\)). If \(\dagger\) were symplectic on the \(\sigma\)-factor, then \(a^T\Theta_{(\sigma)}=\Theta_{(\sigma)}J^{-1}a^T J\) for all \(a\in M_2(k)\) would force \(\Theta_{(\sigma)}J^{-1}\in k\cdot I_2\), making \(\Theta_{(\sigma)}\) skew-symmetric, contradicting \(\Theta_{(\sigma)}=\Theta_{(\sigma)}^T\ne0\). Thus \(\dagger\) is orthogonal on every factor; choosing \(P_\sigma\in\mathrm{GL}_2(k)\) conjugating \(S\) to \(I_2\) (so \(a^\dagger=a^T\)), the orthogonal idempotents \(e_{11},e_{22}\) and \(e_{12}\) satisfy \(e_{ii}^\dagger=e_{ii}\) and \(e_{12}^\dagger=e_{21}\), splitting \(E_{(\sigma)}=L_\sigma\oplus e_{12}L_\sigma\cong L_\sigma^{\oplus2}\) with \(\theta_{(\sigma)}=\theta_\sigma\cdot I_2\) for a symmetric isomorphism \(\theta_\sigma:L_\sigma\xrightarrow{\sim}L_\sigma^\vee\otimes\omega_X\), so again \(L_\sigma^{\otimes2}\cong\omega_X\).

In both cases, fixing any theta characteristic \(L\) on \(X\) gives \(U=E\otimes L^{-1}\cong\bigoplus_{\sigma\in\Sigma}(L_\sigma\otimes L^{-1})^{\oplus e}\), a direct sum of \(2\)-torsion line bundles, which satisfies \(F^*U^{(1)}\cong U\) (**(ET-Hodge)**, hence **(SS-Hodge)** and \(H^0(X,N_{\phi_A})=0\)).

Now examine \(V^*:E\to F^*E^{(1)}\). For \(a\in\mathcal O_F\), \(a\) acts on \(E_{(\sigma)}\) via \(\sigma(a)\) and on \(F^*(E_{(\tau^{-1}\sigma)}^{(1)})\) via \((\tau^{-1}\sigma)(a)^p=\sigma(a)\). Since \(V^*\) is \(\mathcal O_F\)-linear (and \(\mathcal O_D\)-linear in the QM case), \(V^*\) maps \(E_{(\sigma)}\) into \(F^*(E_{(\tau^{-1}\sigma)}^{(1)})\) as a generically invertible morphism \(V^*_{(\sigma)}:L_\sigma^{\oplus e}\to F^*(L_{\tau^{-1}\sigma}^{(1)})^{\oplus e}\). Put \(\eta_\sigma:=L_{\tau^{-1}\sigma}\otimes L_\sigma^{-1}\in J_X[2]\), so that \(F^*(L_{\tau^{-1}\sigma}^{(1)})\otimes L_\sigma^{-1}\cong M_{\eta_\sigma}\).
- For \(e=1\), \(V^*_{(\sigma)}=h_\sigma\in H^0(X,M_{\eta_\sigma})\setminus\{0\}\).
- For \(e=2\), in the basis of \(E_{(\sigma)}\) and \(E_{(\tau^{-1}\sigma)}\) giving the standard \(M_2(k)\)-action (before conjugating by the constant matrices \(P_\sigma\in\mathrm{GL}_2(k)\)), \(V^*_{(\sigma)}\) commutes with \(M_2(k)\) on the generic fiber, so by Schur's lemma it is a scalar multiple of \(I_2\); conjugating back by the constant matrices \(P_\sigma\) and \(P_{\tau^{-1}\sigma}^{(p)}\) gives \(V^*_{(\sigma)}=h_\sigma\cdot B_\sigma\) with \(h_\sigma\in H^0(X,M_{\eta_\sigma})\setminus\{0\}\) and a constant invertible matrix \(B_\sigma\in\mathrm{GL}_2(k)\).

Applying [the universal matrix Cartier–Hasse identity](matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md), \(K_A=(F^*)^{-1}\circ\theta_A\circ(V^*)^{-1}\) is block-diagonal in the \(\Sigma\)-decomposition, with \((\tau^{-1}\sigma)\)-th block equal to \(B_\sigma^{-T}B_\sigma^{-1}\cdot h_\sigma^{-2}\) (taking \(B_\sigma=1\) when \(e=1\)). Comparing the \((\tau^{-1}\sigma)\)-th block of \(C_{X/k}(K_A)=\theta_A^{(1)}\) yields
\[
 I_e\;=\;B_\sigma^{-T}B_\sigma^{-1}\cdot C_{X/k}\bigl(h_\sigma^{-2}\bigr).
\]
Hence \(C_{X/k}(h_\sigma^{-2})=c_\sigma\in k^\times\) is a nonzero constant, and rescaling \(h_\sigma\) by \(\sqrt{c_\sigma}\) places \(h_\sigma\in\mathcal Z_{\eta_\sigma}(X)\setminus\{0\}\).

Therefore \(\operatorname{div}(\det V^*_A)=\sum_{\sigma\in\Sigma}e\,\operatorname{div}(h_\sigma)\) has support contained in \(\Sigma_X=\bigcup_{\eta,h}\operatorname{Supp}(\operatorname{div}(h))\). Finally, in characteristic \(p=3\), if \(F\) has a prime \(\mathfrak p\mid3\) of residue degree \(1\), then its embedding \(\sigma\in\Sigma\) satisfies \(\tau(\sigma)=\sigma\), so \(\eta_\sigma=L_\sigma\otimes L_\sigma^{-1}=\mathcal O_X\); by part 4, \(\sigma(X)=0\) forces \(\mathcal Z_{\mathcal O_X}(X)=\{0\}\), contradicting \(h_\sigma\ne0\).

