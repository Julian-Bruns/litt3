# Proof of the universal matrix Cartier–Hasse identity

[Statement](../../Theorems/deformations/matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md). Let \(\mathcal H=\mathcal H^1_{\mathrm{dR}}(A/X)\) with Gauss–Manin connection \(\nabla\), horizontal symplectic pairing \(\langle\cdot,\cdot\rangle\), Hodge filtration \(0\to E\to\mathcal H\to E^\vee\to0\), and horizontal conjugate filtration \(0\to F^*(E^{(1)})^\vee\to\mathcal H\to F^*E^{(1)}\to0\).

## 1. Derivation on the ordinary locus

Let \(U=X\setminus\operatorname{div}(\det V^*)\) be the dense open ordinary locus. On \(U\), both \(V^*:E|_U\xrightarrow{\sim}F^*E^{(1)}|_U\) and its dual \(F^*:F^*(E^{(1)})^\vee|_U\xrightarrow{\sim}E^\vee|_U\) are isomorphisms. Since \(E\) and \(F^*(E^{(1)})^\vee\) are complementary Lagrangian subbundles of \(\mathcal H|_U\), we have a Lagrangian splitting
\[
 \mathcal H|_U\;=\;E|_U\;\oplus\;F^*(E^{(1)})^\vee|_U.
\]
Shrink to an affine open \(V\subset U\) admitting a local coordinate \(t\) (with \(D=\frac{d}{dt}\)) and a local basis \(e=(e_1,\dots,e_r)^T\) of \(E|_V\), with dual basis \(e^\vee=(e_1^\vee,\dots,e_r^\vee)^T\) of \(E^\vee|_V\). Let \(e^{(1)}\) and \(e^{(1)\vee}\) be the Frobenius-twisted bases on \(V^{(1)}\), and put \(f=F^*(e^{(1)\vee})=(f_1,\dots,f_r)^T\) as a local horizontal basis of \(F^*(E^{(1)})^\vee|_V\), so \(\nabla_D(f)=0\).

Write \(V^*(e)=H\,F^*(e^{(1)})\) for an invertible matrix \(H\in\mathrm{GL}_r(\mathcal O_V)\), meaning \(V^*(e_i)=\sum_j H_{ij}F^*(e_j^{(1)})\). By duality, \(\langle e_i,F^*(f_j)\rangle=\langle V^*(e_i),f_j\rangle=H_{ij}\), so \(f\bmod E=H^T e^\vee\) and the unique lift of \(e^\vee\) to \(F^*(E^{(1)})^\vee\) is \(\tilde e^\vee=H^{-T}f\). Write the Kodaira–Spencer map as \(\theta_A(e)=\Theta\,e^\vee\otimes dt\), where \(\Theta=\Theta^T\in M_r(\mathcal O_V)\) is symmetric. In the basis \((e,\tilde e^\vee)\) we therefore have
\[
 \nabla_D(e)\;=\;A\,e\;+\;\Theta\,\tilde e^\vee,\qquad
 \nabla_D(\tilde e^\vee)\;=\;(H^{-T})'\,f\;=\;(H^{-T})'H^T\,\tilde e^\vee\;=\;-H^{-T}(H^T)'\,\tilde e^\vee,
\]
where primes denote \(D=\frac{d}{dt}\). Differentiating the constant pairing matrix \(\langle e_i,\tilde e_k^\vee\rangle=\delta_{ik}\) gives
\[
 0\;=\;A_{ik}+\bigl(-H^{-T}(H^T)'\bigr)_{ki}\;=\;A_{ik}-(H'H^{-1})_{ik},
\]
so \(A=H'H^{-1}\). Substituting \(\tilde e^\vee=H^{-T}f\) yields
\[
 \nabla_D(e)\;=\;(H'H^{-1})\,e\;+\;B\,f,\qquad B:=\Theta H^{-T},\qquad \nabla_D(f)\;=\;0.
\]

Define matrices \(M_k,N_k\in M_r(\mathcal O_V)\) for \(k\ge1\) by \(\nabla_D^k(e)=M_k e+N_k f\). Applying \(\nabla_D\) gives the recurrence
\[
 M_1=H'H^{-1},\quad N_1=B,\qquad M_{k+1}=M_k'+M_k H'H^{-1},\quad N_{k+1}=N_k'+M_k B.
\]
By induction on \(k\), \(M_k=H^{(k)}H^{-1}\): indeed,
\[
 (H^{(k)}H^{-1})'+H^{(k)}H^{-1}H'H^{-1}\;=\;H^{(k+1)}H^{-1}-H^{(k)}H^{-1}H'H^{-1}+H^{(k)}H^{-1}H'H^{-1}\;=\;H^{(k+1)}H^{-1}.
\]
Set \(K:=H^{-1}B=H^{-1}\Theta H^{-T}\), which is the matrix of \(K_A=(F^*)^{-1}\circ\theta_A\circ(V^*)^{-1}\) in the frame \(F^*(e^{(1)}),F^*(e^{(1)\vee}),dt\). Then \(B=HK\) and \(N_{k+1}=N_k'+H^{(k)}K\). We claim that for every \(k\ge1\),
\[
 N_k\;=\;\sum_{j=0}^{k-1}\binom{k}{j}\,H^{(j)}\,K^{(k-1-j)}.
\]
For \(k=1\) this reads \(N_1=HK=B\). Assuming the formula for \(k\),
\[
 N_{k+1}\;=\;\sum_{j=0}^{k-1}\binom{k}{j}\bigl(H^{(j+1)}K^{(k-1-j)}+H^{(j)}K^{(k-j)}\bigr)+H^{(k)}K
 \;=\;\sum_{j=0}^{k}\binom{k+1}{j}\,H^{(j)}\,K^{(k-j)}
\]
by Pascal's identity, completing the induction.

Evaluating at \(k=p\) in characteristic \(p\), we have \(H^{(p)}=0\) and \(\binom{p}{j}\equiv0\pmod p\) for \(1\le j\le p-1\), so \(M_p=0\) and
\[
 \psi(\nabla_D)(e)\;=\;\nabla_D^p(e)\;=\;H\,K^{(p-1)}\,f.
\]
On the other hand, by Katz's \(p\)-curvature formula for the Gauss–Manin connection ([Katz, *Algebraic solutions of differential equations*, Theorem 3.2](https://www.numdam.org/item/INVENT_1972__18__1_0/)), \(\psi(\nabla_D)\) equals \(-F^*(\theta_A^{(1)}(D^{(1)}))\circ\operatorname{proj}_{F^*E^{(1)}}\) on \(\mathcal H\). On \(e\in E\), the projection to \(F^*E^{(1)}\) is \(V^*(e)=H\,F^*(e^{(1)})\), and \(F^*(\theta_A^{(1)}(D^{(1)}))\) sends \(F^*(e^{(1)})\) to \(F^*(\Theta^{(1)})\,f\). Hence
\[
 H\,K^{(p-1)}\,f\;=\;-H\,F^*(\Theta^{(1)})\,f.
\]
Cancelling the invertible matrix \(H\) gives
\[
 -K^{(p-1)}\;=\;F^*\bigl(\Theta^{(1)}\bigr).
\]
For any \(g(t)=\sum_n a_n t^n\in\mathcal O_V\) (or \(\widehat{\mathcal O}_{X,x}\)), differentiating \(p-1\) times and using \((p-1)!\equiv-1\pmod p\) gives
\[
 -\frac{d^{p-1}g}{dt^{p-1}}\;=\;\sum_m a_{pm+p-1}\,t^{pm}\;=\;F^*\bigl(C_{X/k}(g\,dt)/dt^{(1)}\bigr).
\]
Applying this entrywise to \(K\) yields \(F^*(C_{X/k}(K_A))=F^*(\theta_A^{(1)})\). Because \(F^*\) is faithful on sections of locally free sheaves on \(X^{(1)}\), we obtain \(C_{X/k}(K_A)=\theta_A^{(1)}\) on \(U^{(1)}\), hence as meromorphic sections on \(X^{(1)}\).

For the iterates \(K_A^{(n)}\), factor \(V^{*(n+1)}=F^*(V^{*(n)(1)})\circ V^*\) and \(F^{*(n+1)}=F^*\circ F^*(F^{*(n)(1)})\). Then
\[
 K_A^{(n+1)}\;=\;F^*\bigl((F^{*(n)(1)})^{-1}\bigr)\circ K_A\circ F^*\bigl((V^{*(n)(1)})^{-1}\bigr).
\]
By \(\mathcal O_{X^{(1)}}\)-linearity of \(C_{X/k}\), Frobenius pullbacks commute with \(C_{X/k}\), giving
\[
 C_{X/k}\bigl(K_A^{(n+1)}\bigr)\;=\;(F^{*(n)(1)})^{-1}\circ C_{X/k}(K_A)\circ(V^{*(n)(1)})^{-1}
 \;=\;(F^{*(n)(1)})^{-1}\circ\theta_A^{(1)}\circ(V^{*(n)(1)})^{-1}\;=\;K_A^{(n)(1)}.
\]
Induction on \(n\) immediately gives \(C_{X/k}^n(K_A^{(n)})=\theta_A^{(n)}\).

## 2. Polynomial form and vanishing residues

By definition of the adjugate, \((V^*)^{-1}=(\det V^*)^{-1}\operatorname{adj}(V^*)\) and \((F^*)^{-1}=(\det V^*)^{-1}\operatorname{adj}(V^*)^\vee\). Therefore
\[
 K_A\;=\;\frac{(\det V^*)^{p-2}\,\operatorname{adj}(V^*)^\vee\circ\theta_A\circ\operatorname{adj}(V^*)}{(\det V^*)^p}.
\]
Note that \((\det V^*)^p=F^*((\det V^*)^{(1)})\) is a Frobenius pullback of a regular section of a line bundle on \(X^{(1)}\). Pulling \((\det V^*)^{-p}\) out of \(C_{X/k}\) in \(C_{X/k}(K_A)=\theta_A^{(1)}\) and multiplying both sides by \((\det V^*)^{(1)}\) yields
\[
 C_{X/k}\Bigl((\det V^*)^{p-2}\,\operatorname{adj}(V^*)^\vee\circ\theta_A\circ\operatorname{adj}(V^*)\Bigr)\;=\;(\det V^*)^{(1)}\,\theta_A^{(1)}.
\]

Now fix a closed point \(x\in X(k)\) with uniformizer \(t\), and suppose every local Smith exponent of \(V^*_x\) is at most \((p-1)/2\). Then \(t^{(p-1)/2}(V^*_x)^{-1}\) and \(t^{(p-1)/2}(F^*_x)^{-1}\) have integral entries over \(\widehat{\mathcal O}_{X,x}\), so \(t^{p-1}K_{A,x}\) is regular. Expand \(K_{A,x}=\sum_{m\ge-(p-1)}C_m t^m\,dt\) in a local frame pulled back from \(X^{(1)}\), with matrix coefficients \(C_m\). Since \(m\equiv-1\pmod p\) with \(m\ge-(p-1)\) has the unique negative solution \(m=-1\), applying \(C_{X/k}\) yields
\[
 C_{X/k}(K_{A,x})\;=\;C_{-1}\,(t^{(1)})^{-1}\,dt^{(1)}\;+\;(\text{regular at }x^{(1)}).
\]
Because \(C_{X/k}(K_A)=\theta_A^{(1)}\) is regular at \(x^{(1)}\), we must have \(\operatorname{Res}_x(K_A)=C_{-1}=0\).

## 3. Trace differential under pullback and Weil restriction

Assume \(g(X)\ge2\) and \(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\) is an isomorphism everywhere. Then \(F^*((\theta_A^{(1)})^{-1}):F^*(E^{(1)})^\vee\xrightarrow{\sim}F^*E^{(1)}\otimes F^*\omega_{X^{(1)}}^{-1}\) is a regular isomorphism everywhere on \(X\). Composing with \(K_A\) produces a meromorphic endomorphism of \(F^*E^{(1)}\) twisted by \(\omega_X\otimes F^*\omega_{X^{(1)}}^{-1}\), whose trace \(T_A\) is regular on \(U\) with vanishing residues wherever all Smith exponents of \(V^*_x\) are at most \((p-1)/2\).

Because \(F^*((\theta_A^{(1)})^{-1})\) is a Frobenius pullback and trace is \(\mathcal O_{X^{(1)}}\)-linear, \(C_{X/k}\) commutes with both:
\[
 C_{X/k}(T_A)\;=\;\operatorname{tr}\!\Bigl((\theta_A^{(1)})^{-1}\circ C_{X/k}(K_A)\Bigr)
 \;=\;\operatorname{tr}\!\Bigl((\theta_A^{(1)})^{-1}\circ\theta_A^{(1)}\Bigr)\;=\;\operatorname{tr}(\mathrm{id}_{E^{(1)}})\;=\;r\;\in\;k.
\]

For a connected finite étale cover \(u:Y\to X\), the relative Frobenius square is Cartesian and \(u^*\omega_X=\omega_Y\), so \(V^*_{u^*A}=u^*V^*_A\), \(\theta_{u^*A}=u^*\theta_A\), \(K_{u^*A}=u^*K_A\), and \(T_{u^*A}=u^*T_A\). Finally, for \(P=\operatorname{Res}_{Y/X}(A)\), passing to an étale neighborhood \(W\to X\) splitting \(u\) into \(d=\deg(u)\) sheets identifies \(P|_W\cong\prod_{i=1}^d A_i\) as polarized abelian schemes; hence \(V^*_P|_W\), \(\theta_P|_W\), and \(K_P|_W\) are block-diagonal with blocks \(V^*_{A_i}\), \(\theta_{A_i}\), \(K_{A_i}\), so \(T_P|_W=\sum_{i=1}^d T_{A_i}=\operatorname{Tr}_{Y/X}(T_A)|_W\). By étale descent, \(T_{\operatorname{Res}_{Y/X}(A)}=\operatorname{Tr}_{Y/X}(T_A)\).

## 4. Exact Hasse-determinant equation for split or inert rank-two Arakelov-tight surfaces

Assume \(g(X)\ge2\), \(r=2\), \(A\to X\) is Arakelov-tight, and \(E\) is semistable. By [rank-two automatic strong semistability](w2_obstruction_automatic_semistability_and_liftable_finiteness_for_arakelov_tight_families.md#3-automatic-strong-semistability-and-rigidity-in-rank-two), on the connected finite étale cover \(u:Y\to X\) of degree \(1\) or \(2\) trivializing \(\det U\in J_X[2]\), we have \(u^*E\cong(L_Y\otimes M)\oplus(L_Y\otimes M^{-1})\) for a degree-\(0\) line bundle \(M\) on \(Y\), with isotropic splitting frame \((e_1,e_2)\) in which \(\theta_{u^*A}=\bigl(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\bigr)\).

Notice that \(\det(\theta_{u^*A})=-1\) in the frame \((e_1,e_2)\). To match the canonical trivialization \(\det(\theta_A)^{\otimes(p-1)/2}:(\det E)^{\otimes(p-1)}\xrightarrow{\sim}\omega_X^{\otimes(p-1)}\), pick \(i\in k\) with \(i^2=-1\) and pass to the frame \((e_1',e_2')=(i\,e_1,e_2)\), in which \(\theta'=\bigl(\begin{smallmatrix}0&i\\i&0\end{smallmatrix}\bigr)\) has \(\det(\theta')=+1\). If \(u^*V^*=\bigl(\begin{smallmatrix}\alpha&0\\0&\delta\end{smallmatrix}\bigr)\) preserves the isotropic lines (\(\varepsilon=+1\)), then in the frame \((e_1',e_2')\) we have \(u^*V^*=\bigl(\begin{smallmatrix}i^{1-p}\alpha&0\\0&\delta\end{smallmatrix}\bigr)\), so the canonical determinant is \(u^*\Delta_A=i^{1-p}\alpha\delta=(-1)^{(p-1)/2}\alpha\delta\) and
\[
 K_{u^*A}\;=\;(u^*F^*)^{-1}\theta'(u^*V^*)^{-1}\;=\;\begin{pmatrix}0&i^{p}(\alpha\delta)^{-1}\\i^{p}(\alpha\delta)^{-1}&0\end{pmatrix}\;=\;\frac{1}{\alpha\delta}\,\theta'^{(1)}.
\]
Applying part 1 gives \(C_{Y/k}((\alpha\delta)^{-1})=1\). If instead \(u^*V^*=\bigl(\begin{smallmatrix}0&\beta\\\gamma&0\end{smallmatrix}\bigr)\) swaps the isotropic lines (\(\varepsilon=-1\)), then in the frame \((e_1',e_2')\) we have \(u^*V^*=\bigl(\begin{smallmatrix}0&i\beta\\i^{-p}\gamma&0\end{smallmatrix}\bigr)\), so \(u^*\Delta_A=-i^{1-p}\beta\gamma=-(-1)^{(p-1)/2}\beta\gamma\) while \(K_{u^*A}=(\beta\gamma)^{-1}\theta'^{(1)}\), giving \(C_{Y/k}((\beta\gamma)^{-1})=1\).

In both cases, setting \(\widetilde\Delta=(-1)^{(p-1)/2}\varepsilon\,\Delta_A\in H^0(X,\omega_X^{\otimes(p-1)})\setminus\{0\}\), we have \(u^*\widetilde\Delta=\alpha\delta\) (for \(\varepsilon=+1\)) or \(\beta\gamma\) (for \(\varepsilon=-1\)), so \(C_{Y/k}((u^*\widetilde\Delta)^{-1})=1\). Since \(u^*\) is injective and commutes with the relative Cartier operator, \(C_{X/k}(\widetilde\Delta^{-1})=1\) on \(X\). Writing \(\widetilde\Delta^{-1}=\widetilde\Delta^{p-1}/F^*(\widetilde\Delta^{(1)})\) via the identity \((p-1)^2=1+p(p-2)\) (which gives \((\omega_X^{\otimes(p-1)})^{\otimes(p-1)}\cong\omega_X\otimes F^*(\omega_{X^{(1)}}^{\otimes(p-2)})\)), we obtain \(C_{X/k}(\widetilde\Delta^{p-1})=\widetilde\Delta^{(1)}\). Substituting \(\widetilde\Delta=(-1)^{(p-1)/2}\varepsilon\,\Delta_A\) and using that \(p-1\) is even while \(p\) is odd yields
\[
 C_{X/k}\bigl(\Delta_A^{p-1}\bigr)\;=\;(-1)^{(p-1)/2}\,\varepsilon\,\Delta_A^{(1)}.
\]

Finally, since \(\deg(\omega_X^{\otimes(p-1)})=(p-1)(2g-2)>2g-2\), Riemann–Roch gives \(N_2:=\dim_k H^0(X,\omega_X^{\otimes(p-1)})=(2p-3)(g-1)\). In any basis of \(H^0(X,\omega_X^{\otimes(p-1)})\), the equation \(C_{X/k}(\Delta^{p-1})=\sigma\,\Delta^{(1)}\) (\(\sigma\in\{\pm1\}\)) reads \(x_j^p-\sigma Q_j(x_1,\dots,x_{N_2})=0\) (\(1\le j\le N_2\)) with each \(Q_j\) homogeneous of degree \(p-1<p\). In degree-lexicographic order, the leading terms \(x_1^p,\dots,x_{N_2}^p\) are pairwise coprime, so these polynomials form a reduced Gröbner basis of an ideal of exact colength \(p^{N_2}\). Subtracting \(\Delta=0\) leaves at most \(p^{(2p-3)(g-1)}-1\) nonzero solutions on \(X\).

