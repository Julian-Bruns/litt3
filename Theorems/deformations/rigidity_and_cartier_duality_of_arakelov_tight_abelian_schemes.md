# Rigidity, bounded-dimension finiteness, and de Rham–Cartier duality of Arakelov-tight abelian schemes

Version 1. Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\). Let \(\pi:A\to X\) be a smooth proper abelian scheme of relative dimension \(r\ge1\) with a prime-to-\(p\) polarization \(\lambda:A\to A^\vee\) that is **Arakelov-tight**, meaning that its Kodaira–Spencer (Higgs) map \(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\) on \(E=\pi_*\Omega^1_{A/X}\) is an isomorphism everywhere on \(X\).

## 1. Infinitesimal rigidity and bounded-dimension finiteness under strong semistability

Assume that \(E\) is strongly semistable (**SS-Hodge**). Choose a theta characteristic \(S\) on \(X\) (\(S^{\otimes 2}\cong\omega_X\)) and put \(U=E\otimes S^{-1}\), with the induced nondegenerate symmetric form \(q\in H^0(X,\operatorname{Sym}^2 U^\vee)\).

1. **Normal bundle rigidity (including \(p\mid r\)).** The classifying morphism \(\phi_A:X\to\mathcal A_{r,\lambda}\) is unramified with normal bundle
   \[
    N_{\phi_A}\cong\omega_X^{-1}\otimes\bigl(\operatorname{Sym}^2 U^\vee/\mathcal O_X\cdot q\bigr),
   \]
   which is strongly semistable of slope \(-(2g-2)<0\). Consequently \(H^0(X,N_{\phi_A})=0\): the pair \((X,\phi_A)\) is infinitesimally rigid even when the base curve \(X\) is allowed to vary.
2. **Bounded-dimension finiteness.** For fixed \(p>2\), \(g\ge2\), and \(R\ge1\), only finitely many geometric isomorphism classes of smooth projective connected curves \(X/k\) of genus \(g\) admit a prime-to-\(p\)-polarized Arakelov-tight abelian scheme of relative dimension \(r\le R\) with strongly semistable Hodge bundle. Every such curve is defined over \(\overline{\mathbf F}_p\).
3. **Non-triviality of \(\mathcal H^{\mathrm{SS}}_\emptyset\) in positive characteristic.** Over any algebraically closed field \(k\) of characteristic \(p>2\) of positive transcendence degree over \(\mathbf F_p\), the geometric generic curve \(X_{\bar\eta}\) of genus \(g\ge2\) satisfies \(1\notin\mathcal H^{\mathrm{SS}}_\emptyset(X_{\bar\eta})\), separating its finite-étale commensurability class from the Bolza class (which attains \(1\)).
4. **Unbounded dimension of disjoint-Hasse sequences.** On any fixed curve \(X/k\), any sequence \(A_1,A_2,\dots\to X\) of generically ordinary prime-to-\(p\)-polarized Arakelov-tight abelian schemes with strongly semistable Hodge bundles and pairwise distinct non-ordinary supports satisfies \(\dim(A_n/X)\to\infty\).

## 2. Exact de Rham–Cartier duality and Hasse elementary-divisor bound

Without assuming **(SS-Hodge)** or generic ordinarity, let \(F:X\to X^{(1)}\) be relative Frobenius, let \(E^{(1)}\) be the Hodge bundle of \(A^{(1)}\to X^{(1)}\), and let \(V^*:E\to F^*E^{(1)}\) and \(F^*:F^*(E^{(1)})^\vee\to E^\vee\) be the Hasse–Witt and Frobenius maps on \(\mathcal H^1_{\mathrm{dR}}(A/X)\).

1. **Raynaud–Cartier duality.** The adjoint Frobenius morphism \((E^{(1)})^\vee\hookrightarrow F_*(E^\vee)\) is an everywhere-saturated vector subbundle embedding, and the twisted Cartier morphism
   \[
    C_V=(\operatorname{id}_{E^{(1)}}\otimes C)\circ F_*(V^*\otimes\operatorname{id}_{\omega_X}):F_*(E\otimes\omega_X)\longrightarrow E^{(1)}\otimes\omega_{X^{(1)}}
   \]
   is surjective everywhere on \(X^{(1)}\). There is a canonical isomorphism \(\mathcal K_A:=\ker(C_V)\cong F_*(E^\vee)/(E^{(1)})^\vee\), giving a rank-\((p-1)r\) vector bundle of slope \(g-1\) on \(X^{(1)}\) satisfying the self-duality \(\mathcal K_A^\vee\otimes\omega_{X^{(1)}}\cong\mathcal K_A\).
2. **Local Hasse bound.** At every closed point \(x\in X(k)\) with uniformizer \(t\), no nonzero covector \(\lambda\in(E^{(1)})^\vee_{F(x)}\) satisfies \(\lambda\circ V^*_x\equiv0\pmod{t^p}\); in particular, when \(A\to X\) is generically ordinary, every local Smith exponent of \(V^*_x\) is strictly less than \(p\).

## 3. Newton-divisor class and obstruction to height-two reduction on Bolza

1. **Newton-divisor linear equivalence.** If \(A\to X\) is generically ordinary, Arakelov-tight, and satisfies **(OS-Fibers)** and **(Simple-Hasse)**, then in \(\operatorname{Pic}(X)\),
   \[
    \sum_{x\in X(k)}\bigl(r-\sigma(A_x)\bigr)[x]\;\sim\;\frac{r(p-1)}{2}\,K_X.
   \]
2. **Genus-two Cartier–Hasse system in characteristic five.** On a smooth projective genus-two curve \(X:y^2=f(x)\) over \(\overline{\mathbf F}_5\), the Hasse invariant of any principally quasi-polarized, generically ordinary, everywhere-versal height-two, dimension-one Barsotti–Tate group \(G/X\) has the form \(H=h(x)(dx/y)^2\) with \(h(x)=h_0+h_1x+h_2x^2\) having simple zeros disjoint from the branch locus of \(f\), and (after scaling) satisfying
   \[
    [x^{5i+4}]\bigl(f(x)^2h(x)^3\bigr)=h_i^5\qquad(i=0,1,2).
   \]
   This system admits at most \(62\) nonzero projective solutions over \(\overline{\mathbf F}_5\). On the Bolza curve \(B:y^2=x^5-x\), the exact non-Weierstrass candidates are the ten \(\mathrm{PGL}_2(\mathbf F_5)\)-conjugate quadratic pairs \(\{u,u^5\}\subset\mathbf F_{25}\setminus\mathbf F_5\), covering \(40\) geometric points of \(B\). Consequently, \(B\) carries Arakelov-tight abelian schemes (satisfying all five refinements of the Hodge–Higgs spectrum, including \(A_1\)-monodromy) whose rational Dieudonné \(F\)-isocrystal contains no principally quasi-polarized, everywhere-versal height-two factor over \(B\) itself.

[Proof](../../Proofs/deformations/rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md).
