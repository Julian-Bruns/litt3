# Hodge-bundle slope bounds, automatic strong semistability, and crystalline degeneration for Arakelov-tight families

Version 1. Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), and let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\). Let \(\pi:A\to X\) be a smooth proper, generically ordinary abelian scheme of relative dimension \(r\ge1\) with a prime-to-\(p\) polarization \(\lambda:A\to A^\vee\), Hodge bundle \(E=\pi_*\Omega^1_{A/X}\), Hasse–Witt map \(V^*:E\to F^*E^{(1)}\), and Kodaira–Spencer map \(\theta_A:E\to E^\vee\otimes\omega_X\).

## 1. Isotropic Hasse–Witt slope bound for Arakelov-tight families

Assume \(A\to X\) is Arakelov-tight (\(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\) everywhere) and \(r\ge2\). Let \(W\subseteq W^\perp\subset E\) be any nonzero subbundle that is isotropic for \(\theta_A\) and Hasse–Witt invariant (\(V^*(W)\subseteq F^*W^{(1)}\)).

1. The saturation \(\mathcal M_W=\operatorname{sat}\bigl(W+F^*((E/W)^{(1)})^\vee\bigr)\subset\mathcal H^1_{\mathrm{dR}}(A/X)\) is a rank-\(r\) Lagrangian subbundle stable under the Gauss–Manin connection \(\nabla\), whose \(p\)-curvature induces an everywhere isomorphism \(\mathcal M_W/F^*((E/W)^{(1)})^\vee\xrightarrow{\sim}F^*W^{(1)}\).
2. Its degree satisfies \(\deg(W)\le\deg(E/W)\), equivalently \(\deg(W)\le\frac{r}{2}(g-1)\). In particular, every half-rank isotropic \(V^*\)-invariant subbundle (\(W=W^\perp\), \(\operatorname{rk}W=r/2\)) satisfies \(\mu(W)\le g-1=\mu(E)\).
3. **Abelian surfaces (\(r=2\)).** Every generically ordinary, prime-to-\(p\)-polarized, Arakelov-tight abelian surface \(A\to X\) satisfies
   \[
    \frac{2(g-1)}{p+1}\le\mu_{\min}(E)\le g-1\le\mu_{\max}(E)\le\frac{2p(g-1)}{p+1}.
   \]
   In particular, for \(g=2\) and every odd prime \(p\ge3\), the Hodge bundle \(E\) is automatically semistable.

## 2. Automatic strong semistability for pure superspecial-jump families

Without assuming Arakelov-tightness, suppose every non-ordinary fibre \(A_x\) is superspecial (\(a(A_x)=r\), so \(a(A_x)\in\{0,r\}\) for all \(x\in X(k)\)) and satisfies **(Simple-Hasse)** (\(\operatorname{ord}_x(\det V^*_A)=r\) at every non-ordinary point \(x\)). Let \(D=\sum_{A_x\text{ superspecial}}[x]\) be the reduced non-ordinary divisor.

1. The Hasse–Witt map induces an everywhere isomorphism \(E\xrightarrow{\sim}F^*E^{(1)}(-D)\).
2. Consequently \(E\) is **automatically strongly semistable**, with slope \(\mu(E)=\deg(D)/(p-1)\).
3. Whenever \(\mu(E)\in\mathbf Z\) (in particular whenever \(A\to X\) is Arakelov-tight), there exists a connected finite étale cover \(u:Y\to X\) and a line bundle \(L\) on \(Y\) of degree \(\deg(u)\mu(E)\) such that \(u^*E\cong L^{\oplus r}\).
4. In particular, for Arakelov-tight families satisfying \(a(A_x)\in\{0,r\}\) and **(Simple-Hasse)**, **(SS-Hodge)**, infinitesimal rigidity \(H^0(X,N_{\phi_A})=0\), and bounded-dimension finiteness hold automatically without assuming semistability of \(E\).

## 3. Crystalline degeneration and torsion-freeness under SS-Hodge

Assume \(A\to X\) is Arakelov-tight and satisfies **(SS-Hodge)**, and let \(\mathcal E=R^1\pi_{\mathrm{cris}*}\mathcal O_{A/W(k)}\) be its weight-one crystalline \(F\)-crystal on \(X/W(k)\).

1. Both the Hodge and conjugate spectral sequences for \(\mathbb H^*(X,\mathrm{DR}(\mathcal H^1_{\mathrm{dR}}(A/X),\nabla))\) degenerate with \(\mathbb H^0=\mathbb H^2=0\) and
   \[
    h^{1,1}_{\mathrm{var}}(A/X)=\mathbb H^1\bigl(X,[E\xrightarrow{\;\theta_A\;}E^\vee\otimes\omega_X]\bigr)=0,
    \qquad
    \dim_k\mathbb H^1_{\mathrm{dR}}(X,\mathcal H^1_{\mathrm{dR}}(A/X))=4r(g-1).
   \]
2. In crystalline cohomology, \(H^0_{\mathrm{cris}}(X,\mathcal E)=H^2_{\mathrm{cris}}(X,\mathcal E)=0\), and \(H^1_{\mathrm{cris}}(X,\mathcal E)\) is a **free** \(W(k)\)-module of rank \(4r(g-1)\) whose Hodge polygon has slopes \(0\) and \(2\) each with multiplicity \(2r(g-1)\).
3. The composite \(H^0(X,E\otimes\omega_X)\hookrightarrow\mathbb H^1_{\mathrm{dR}}(X,\mathcal H^1_{\mathrm{dR}}(A/X))\twoheadrightarrow H^0(X^{(1)},E^{(1)}\otimes\omega_{X^{(1)}})\) equals the global twisted Cartier map \(H^0(C_V)\), whose kernel is \(H^0(X^{(1)},\mathcal K_A)\).

[Proof](../../Proofs/deformations/hodge_bundle_semistability_and_crystalline_degeneration_for_arakelov_tight_families.md).
