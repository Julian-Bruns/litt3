# Proof of automatic strong semistability, strong stability, and rigidity for \(W_2\)-liftable Arakelov-tight families

[Statement](../../Theorems/deformations/automatic_strong_semistability_and_rigidity_for_w2_liftable_arakelov_tight_families.md).

## 1. All-rank automatic strong semistability

We prove by induction on \(n\ge0\) that for every smooth proper, generically ordinary, prime-to-\(p\)-polarized, \(W_2(k)\)-liftable, Arakelov-tight abelian scheme \(A\to X\) of relative dimension \(r\ge1\) over a smooth projective connected curve \(X/k\) of genus \(g\ge2\), the bundle \(F^{n*}E^{(n)}\) is semistable of slope \(p^n(g-1)\) on \(X\).

The base case \(n=0\) is Part 2 of [W2 obstruction and automatic semistability](w2_obstruction_automatic_semistability_and_liftable_finiteness_for_arakelov_tight_families.md).

Now fix \(n\ge0\) and assume the induction hypothesis at level \(n\). Since \(k\) is algebraically closed, the Frobenius automorphism \(\sigma:W_2(k)\xrightarrow{\sim}W_2(k)\) is invertible, so base-changing the \(W_2(k)\)-lift \((\widetilde A,\widetilde\lambda)\to\widetilde X\) along \(\sigma^n\) exhibits the \(n\)-th Frobenius twist \(A^{(n)}\to X^{(n)}\) as a generically ordinary, prime-to-\(p\)-polarized, \(W_2(k)\)-liftable, Arakelov-tight abelian scheme over \(X^{(n)}\). By the crystal splitting construction of [W2 obstruction and automatic semistability](w2_obstruction_automatic_semistability_and_liftable_finiteness_for_arakelov_tight_families.md), Section 2, applied to \(A^{(n)}\to X^{(n)}\), there exists an affine open cover \(\{U_\alpha^{(n)}\}\) of \(X^{(n)}\) and local \(\mathcal O_{X^{(n)}}\)-linear isomorphisms
\[
 \psi_\alpha^{(n)}:F_{X^{(n)}}^*\bigl(E^{(n+1)}\oplus(E^{(n+1)})^\vee\bigr)\big|_{U_\alpha^{(n)}}\xrightarrow{\;\sim\;}\mathcal H^{(n)}\big|_{U_\alpha^{(n)}}
\]
such that:
- \(\psi_\alpha^{(n)}\) restricts on \(F_{X^{(n)}}^*(E^{(n+1)})^\vee\) to the canonical conjugate subbundle inclusion \(F_{X^{(n)}}^*(E^{(n+1)})^\vee\hookrightarrow\mathcal H^{(n)}\), and
- on every overlap \(U_\alpha^{(n)}\cap U_\beta^{(n)}\), the transition automorphism is given by
  \[
   (\psi_\alpha^{(n)})^{-1}\psi_\beta^{(n)}=\mathrm{id}+h_{\alpha\beta}^{(n)}\circ F_{X^{(n)}}^*(\theta_A^{(n+1)})
  \]
  for \(\mathcal O_{X^{(n)}}\)-linear morphisms \(h_{\alpha\beta}^{(n)}:F_{X^{(n)}}^*\omega_{X^{(n+1)}}\to\mathcal O_{X^{(n)}}\), where \(F_{X^{(n)}}^*(\theta_A^{(n+1)})\) maps \(F_{X^{(n)}}^*E^{(n+1)}\) isomorphically onto \(F_{X^{(n)}}^*(E^{(n+1)})^\vee\otimes F_{X^{(n)}}^*\omega_{X^{(n+1)}}\) and vanishes on \(F_{X^{(n)}}^*(E^{(n+1)})^\vee\).

Pull back along the finite flat \(n\)-fold relative Frobenius morphism \(F^n:X\to X^{(n)}\). Setting \(U_\alpha:=(F^n)^{-1}(U_\alpha^{(n)})\) and \(\Psi_\alpha:=F^{n*}\psi_\alpha^{(n)}\), we obtain an affine open cover \(\{U_\alpha\}\) of \(X\) and local \(\mathcal O_X\)-linear isomorphisms
\[
 \Psi_\alpha:F^{(n+1)*}\bigl(E^{(n+1)}\oplus(E^{(n+1)})^\vee\bigr)\big|_{U_\alpha}\xrightarrow{\;\sim\;}F^{n*}\mathcal H^{(n)}\big|_{U_\alpha}
\]
restricting on \(F^{(n+1)*}(E^{(n+1)})^\vee\) to the pulled-back conjugate inclusion \(F^{(n+1)*}(E^{(n+1)})^\vee\hookrightarrow F^{n*}\mathcal H^{(n)}\), with overlap transition maps
\[
 \Psi_\alpha^{-1}\Psi_\beta=\mathrm{id}+(F^{n*}h_{\alpha\beta}^{(n)})\circ F^{(n+1)*}(\theta_A^{(n+1)}).
\]

Let \(W_1\subset F^{(n+1)*}E^{(n+1)}\) be any nonzero vector subbundle on \(X\), of rank \(s\in\{1,\dots,r\}\) and slope \(\mu(W_1)=p^{n+1}(g-1)+\delta\). Define the vector subbundle
\[
 W_2:=F^{(n+1)*}(\theta_A^{(n+1)})(W_1)\otimes\bigl(F^{(n+1)*}\omega_{X^{(n+1)}}\bigr)^{-1}\;\subset\;F^{(n+1)*}(E^{(n+1)})^\vee.
\]
Because \(F^{(n+1)*}(\theta_A^{(n+1)})\) is an isomorphism everywhere on \(X\), \(W_2\) is a vector subbundle of rank \(s\) and slope
\[
 \mu(W_2)=\mu(W_1)-\deg\bigl(F^{(n+1)*}\omega_{X^{(n+1)}}\bigr)=p^{n+1}(g-1)+\delta-2p^{n+1}(g-1)=-p^{n+1}(g-1)+\delta.
\]
On every overlap \(U_\alpha\cap U_\beta\), the nilpotent term \((F^{n*}h_{\alpha\beta}^{(n)})\circ F^{(n+1)*}(\theta_A^{(n+1)})\) annihilates \(W_2\) and maps \(W_1\) into \(W_2\). Hence \(\Psi_\alpha^{-1}\Psi_\beta\) preserves \(W_1\oplus W_2\) and acts as the identity on both \(W_2\) and \((W_1\oplus W_2)/W_2\cong W_1\). Consequently, the local subbundles \(\mathcal M_\alpha:=\Psi_\alpha((W_1\oplus W_2)|_{U_\alpha})\) glue to a global vector subbundle \(\mathcal M\subset F^{n*}\mathcal H^{(n)}\) sitting in a global short exact sequence
\[
 0\longrightarrow W_2\longrightarrow\mathcal M\longrightarrow W_1\longrightarrow0.
\]
In particular, \(\operatorname{rk}(\mathcal M)=2s\) and \(\deg(\mathcal M)=\deg(W_1)+\deg(W_2)=2s\,\delta\).

Now consider the pulled-back Hodge exact sequence on \(X\) (exact by flatness of \(F^n\)):
\[
 0\longrightarrow F^{n*}E^{(n)}\longrightarrow F^{n*}\mathcal H^{(n)}\longrightarrow F^{n*}(E^{(n)})^\vee\longrightarrow0.
\]
Put \(\mathcal M_1:=\mathcal M\cap F^{n*}E^{(n)}\) (saturated in \(F^{n*}E^{(n)}\), hence a vector subbundle, of rank \(t_1\)) and \(\mathcal M_2:=\operatorname{im}(\mathcal M\to F^{n*}(E^{(n)})^\vee)\) (a torsion-free quotient of \(\mathcal M\), hence a vector subsheaf of \(F^{n*}(E^{(n)})^\vee\), of rank \(t_2\)), so \(t_1+t_2=2s\) and \(\deg(\mathcal M)=\deg(\mathcal M_1)+\deg(\mathcal M_2)\).

Because \(A^{(n)}\) is generically ordinary, the conjugate-to-Hodge map \(F_{X^{(n)}}^*(E^{(n+1)})^\vee\hookrightarrow\mathcal H^{(n)}\twoheadrightarrow(E^{(n)})^\vee\) is generically an isomorphism, hence an injective sheaf map on \(X^{(n)}\). By flatness of \(F^n:X\to X^{(n)}\), its pullback \(F^{(n+1)*}(E^{(n+1)})^\vee\to F^{n*}(E^{(n)})^\vee\) is also an injective sheaf map on \(X\). Since \(W_2\subset\mathcal M\) lies inside \(F^{(n+1)*}(E^{(n+1)})^\vee\), the composite \(W_2\hookrightarrow\mathcal M\to\mathcal M_2\hookrightarrow F^{n*}(E^{(n)})^\vee\) is injective as a sheaf map. Therefore
\[
 t_2=\operatorname{rk}(\mathcal M_2)\ge\operatorname{rk}(W_2)=s,\qquad\text{so}\qquad t_1=2s-t_2\le s\le t_2\quad\text{and}\quad t_1-t_2\le0.
\]
By the induction hypothesis, \(F^{n*}E^{(n)}\) is semistable of slope \(p^n(g-1)\), and hence \(F^{n*}(E^{(n)})^\vee\) is semistable of slope \(-p^n(g-1)\). Applying these slope bounds to \(\mathcal M_1\subset F^{n*}E^{(n)}\) and \(\mathcal M_2\subset F^{n*}(E^{(n)})^\vee\) yields
\[
 2s\,\delta=\deg(\mathcal M)=\deg(\mathcal M_1)+\deg(\mathcal M_2)\le t_1\,p^n(g-1)+t_2\bigl(-p^n(g-1)\bigr)=(t_1-t_2)\,p^n(g-1)\le0.
\]
Dividing by \(2s>0\) gives \(\delta\le0\), proving that \(F^{(n+1)*}E^{(n+1)}\) is semistable. By induction, \(F^{n*}E^{(n)}\) is semistable for every \(n\ge0\).

## 2. Automatic strong stability

Assume in addition that \(E\) is stable, and proceed by induction on \(n\ge0\) assuming \(F^{n*}E^{(n)}\) is stable of slope \(p^n(g-1)\). Let \(W_1\subset F^{(n+1)*}E^{(n+1)}\) be any proper nonzero subbundle, so \(1\le s\le r-1\), with slope \(p^{n+1}(g-1)+\delta\). By Part 1, \(\delta\le0\). Suppose for contradiction that \(\delta=0\). In the notation of Part 1, we have \(0=\deg(\mathcal M)=\deg(\mathcal M_1)+\deg(\mathcal M_2)\) and \(t_1\le s\le r-1\).
- If \(t_1=0\), then \(t_2=2s>0\), so \(0=\deg(\mathcal M)=\deg(\mathcal M_2)\le-2s\,p^n(g-1)<0\), impossible.
- Hence \(1\le t_1\le r-1\), so \(\mathcal M_1\) is a proper nonzero subbundle of the stable bundle \(F^{n*}E^{(n)}\). Stability gives the strict inequality \(\deg(\mathcal M_1)<t_1\,p^n(g-1)\).

Combining this with \(\deg(\mathcal M_2)\le-t_2\,p^n(g-1)\) and \(t_1-t_2\le0\) yields
\[
 0=\deg(\mathcal M)=\deg(\mathcal M_1)+\deg(\mathcal M_2)<(t_1-t_2)\,p^n(g-1)\le0,
\]
contradiction. Hence \(\delta<0\), so \(F^{(n+1)*}E^{(n+1)}\) is stable.

## 3. Unconditional rigidity, crystalline degeneration, and \(W_2\)-liftable finiteness

By Part 1, every generically ordinary, prime-to-\(p\)-polarized, \(W_2(k)\)-liftable, Arakelov-tight abelian scheme \(A\to X\) satisfies **(SS-Hodge)**. The three conclusions follow immediately from:
- [rigidity and Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md), Section 1.1 (normal bundle rigidity \(H^0(X,N_{\phi_A})=0\));
- [crystalline degeneration](hodge_bundle_semistability_and_crystalline_degeneration_for_arakelov_tight_families.md), Section 3 (\(E_1\)/\(E_2\) degeneration, \(h^{1,1}_{\mathrm{var}}=0\), and \(W(k)\)-torsion-freeness of \(H^1_{\mathrm{cris}}(X,\mathcal E_A)\));
- [rigidity and Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md), Sections 1.2–1.3 (bounded-dimension finiteness in \(\mathcal M_g(k)\), descent of every such curve to \(\overline{\mathbf F}_p\), and non-existence over the geometric generic curve \(X_{\bar\eta}\) in positive transcendence degree).
