# Proof of slope bounds, automatic strong semistability, and crystalline degeneration

[Statement](../../Theorems/deformations/hodge_bundle_semistability_and_crystalline_degeneration_for_arakelov_tight_families.md). Keep the notation of [rigidity and de Rham–Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md): \(\mathcal H=\mathcal H^1_{\mathrm{dR}}(A/X)\) with Gauss–Manin connection \(\nabla\), horizontal symplectic pairing \(\langle\cdot,\cdot\rangle\), Hodge filtration \(0\to E\to\mathcal H\to E^\vee\to0\), and horizontal conjugate filtration \(0\to F^*(E^{(1)})^\vee\to\mathcal H\to F^*E^{(1)}\to0\).

## 1. Isotropic Hasse–Witt slope bound

Assume \(A\to X\) is generically ordinary and Arakelov-tight with \(r\ge2\), and let \(W\subseteq W^\perp\subset E\) be an isotropic subbundle of rank \(s\ge1\) satisfying \(V^*(W)\subseteq F^*W^{(1)}\). Put \(Q=E/W\) (rank \(r-s\)). In local frames adapted to \(0\to W\to E\to Q\to0\), the generically invertible Hasse–Witt map \(V^*:E\to F^*E^{(1)}\) has block upper-triangular form
\[
 V^*=\begin{pmatrix}V_{11}&V_{12}\\0&V_{22}\end{pmatrix},
 \qquad V_{11}:W\to F^*W^{(1)},\quad V_{22}:Q\to F^*Q^{(1)},
\]
with both \(V_{11}\) and \(V_{22}\) generically invertible. Dualizing gives \(F^*(F^*(Q^{(1)})^\vee)\subseteq Q^\vee=\operatorname{Ann}(W)\subset E^\vee\), where \(F^*:F^*(Q^{(1)})^\vee\to Q^\vee\) is generically invertible with determinant divisor \(\operatorname{div}(\det V_{22})\).

Inside the horizontal subbundle \(F^*(E^{(1)})^\vee\subset\mathcal H\), the Gauss–Manin connection restricts to the canonical Frobenius connection \(\nabla_{\mathrm{can}}\), so \(F^*(Q^{(1)})^\vee\subset F^*(E^{(1)})^\vee\) is \(\nabla\)-horizontal. For any local sections \(w\in W\subset E\) and \(t\in F^*(Q^{(1)})^\vee\subset\mathcal H\), because \(E\) is Lagrangian for \(\langle\cdot,\cdot\rangle\) the pairing \(\langle w,t\rangle\) equals the Hodge pairing of \(w\) with \(t\bmod E=F^*(t)\in Q^\vee=\operatorname{Ann}(W)\), which vanishes identically. Since \(\nabla t\in F^*(Q^{(1)})^\vee\otimes\omega_X\), we also have \(\langle w,\nabla t\rangle=0\), so differentiating \(\langle w,t\rangle=0\) gives \(\langle\nabla w,t\rangle=0\).

Let \(U\subset X\) be the dense open complement of \(\operatorname{div}(\det V_{22})\). Over \(U\), \(F^*:F^*(Q^{(1)})^\vee\xrightarrow{\sim}Q^\vee\) is an isomorphism. Because \(W\subseteq W^\perp\) is isotropic for \(\theta_A\), we have \(\nabla w\bmod E=\theta_A(w)\in(E/W^\perp)^\vee\otimes\omega_X\subseteq Q^\vee\otimes\omega_X\). Over \(U\) we may therefore decompose \(\nabla w=u_E+u_H\) with \(u_E\in E\otimes\omega_X\) and \(u_H\in F^*(Q^{(1)})^\vee\otimes\omega_X\). Because \(F^*(E^{(1)})^\vee\) is Lagrangian, \(\langle u_H,t\rangle=0\), so \(\langle u_E,t\rangle=\langle\nabla w,t\rangle=0\) for all \(t\in F^*(Q^{(1)})^\vee\). Surjectivity of \(F^*(Q^{(1)})^\vee\twoheadrightarrow Q^\vee=\operatorname{Ann}(W)\) over \(U\) forces \(u_E\in W\otimes\omega_X\) over \(U\).

Let \(\mathcal M_W=\operatorname{sat}\bigl(W+F^*(Q^{(1)})^\vee\bigr)\subset\mathcal H\). Over the dense open set where \(V_{11}\) is invertible, \(W\cap F^*(E^{(1)})^\vee=0\), so \(\mathcal M_W\) has rank \(s+(r-s)=r\) and \(\mathcal M_W\cap F^*(E^{(1)})^\vee=F^*(Q^{(1)})^\vee\) everywhere (as both are saturated of rank \(r-s\) and agree generically). Because \(W\) and \(F^*(Q^{(1)})^\vee\) are isotropic and mutually orthogonal, \(\mathcal M_W\) is Lagrangian. Since \(\nabla(\mathcal M_W)\subseteq\mathcal M_W\otimes\omega_X\) over the dense open set \(U\) and \(\mathcal H/\mathcal M_W\) is torsion-free, \(\mathcal M_W\) is \(\nabla\)-horizontal everywhere on \(X\).

Consider the rank-\(s\) quotient bundle \(\widetilde W=\mathcal M_W/F^*(Q^{(1)})^\vee\), which contains \(W\) with effective saturation divisor \(D_{\mathrm{sat}}=\operatorname{div}(\det(W\hookrightarrow\widetilde W))\). Because \(\mathcal M_W\) is \(\nabla\)-horizontal, the \(p\)-curvature \(\psi(\nabla)\) maps \(\mathcal M_W\) into \((\mathcal M_W\cap F^*(E^{(1)})^\vee)\otimes F^*\omega_{X^{(1)}}=F^*(Q^{(1)})^\vee\otimes F^*\omega_{X^{(1)}}\). Therefore:
1. The induced flat connection on \(\widetilde W=\mathcal M_W/F^*(Q^{(1)})^\vee\) has zero \(p\)-curvature, so \(\widetilde W\cong F^*N\) for a rank-\(s\) bundle \(N\) on \(X^{(1)}\) by Cartier's theorem.
2. Since \(\psi(\nabla)\) is horizontal for \(\nabla\) ([Katz, *Nilpotent connections*, Proposition 5.2.3](https://www.numdam.org/item/PMIHES_1970__39__175_0/)), the induced map \(\psi_W:F^*N\to F^*(Q^{(1)})^\vee\otimes F^*\omega_{X^{(1)}}\) is a Frobenius pullback \(F^*(\psi_0)\) of a bundle morphism on \(X^{(1)}\).
3. On \(W\subset\widetilde W\), by Katz's \(p\)-curvature formula \(\psi(\nabla)=\pm F^*(\theta_A^{(1)})\circ\operatorname{proj}_{F^*E^{(1)}}\), the restriction \(\psi_W|_W\) equals (up to sign) the composite
   \[
    W\xrightarrow{\;V_{11}\;}F^*W^{(1)}\xrightarrow[\;\sim\;]{\;F^*(\theta_A^{(1)})\;}F^*((E/W^\perp)^{(1)})^\vee\otimes F^*\omega_{X^{(1)}}\hookrightarrow F^*(Q^{(1)})^\vee\otimes F^*\omega_{X^{(1)}}.
   \]
   Since \(\operatorname{im}(\psi_W)\) lies generically in the saturated rank-\(s\) subbundle \(F^*((E/W^\perp)^{(1)})^\vee\otimes F^*\omega_{X^{(1)}}\), it lands there everywhere, giving a generically invertible morphism \(\psi_W:F^*N\to F^*W^{(1)}\) (under the isomorphism \(F^*(\theta_A^{(1)})^{-1}\)) satisfying \(\psi_W\circ\iota=\pm V_{11}\), where \(\iota:W\hookrightarrow\widetilde W\).

Fix any \(x\in X(k)\) with uniformizer \(t\). By the local Hasse bound of [rigidity and de Rham–Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md#2-de-rhamcartier-duality-and-the-local-hasse-bound), every Smith exponent of \(V^*_x\) is at most \(p-1\), so \(t^{p-1}(V^*_x)^{-1}\) has entries in \(\widehat{\mathcal O}_{X,x}\). Taking the top-left \(s\times s\) block of the block upper-triangular inverse \((V^*_x)^{-1}\) shows that \(t^{p-1}V_{11,x}^{-1}\) is integral over \(\widehat{\mathcal O}_{X,x}\). Since \(\psi_{W,x}^{-1}=\pm\iota_x V_{11,x}^{-1}\) and \(\iota_x\) is integral, \(t^{p-1}\psi_{W,x}^{-1}\) is also integral, so every Smith exponent of \(\psi_{W,x}\) is at most \(p-1\). On the other hand, \(\psi_W=F^*(\psi_0)\) implies that every Smith exponent of \(\psi_{W,x}\) is divisible by \(p\). Hence every Smith exponent of \(\psi_{W,x}\) is \(0\), so \(\psi_W:\widetilde W\xrightarrow{\sim}F^*W^{(1)}\) is an isomorphism everywhere on \(X\).

In particular, \(\operatorname{div}(\det V_{11})=D_{\mathrm{sat}}\). At each \(x\in X(k)\), projecting \(\mathcal M_{W,x}\subset\mathcal H_x\) onto \(E_x^\vee\) induces an injection
\[
 \widetilde W_x/W_x\;\cong\;\mathcal M_{W,x}/\bigl(W_x+F^*(Q^{(1)})^\vee_x\bigr)\;\hookrightarrow\;Q_x^\vee/F^*\bigl(F^*(Q^{(1)})^\vee_x\bigr):
\]
indeed, if \(m\in\mathcal M_{W,x}\) projects into \(F^*(F^*(Q^{(1)})^\vee_x)\), subtracting an element of \(F^*(Q^{(1)})^\vee_x\) yields \(m'\in\mathcal M_{W,x}\cap E_x=W_x\) (since \(W_x\) and \(\mathcal M_{W,x}\cap E_x\) are both saturated of rank \(s\) and agree generically). Comparing lengths gives \(\operatorname{ord}_x(D_{\mathrm{sat}})\le\operatorname{ord}_x(\det V_{22})\) for every \(x\in X(k)\), so \(\operatorname{div}(\det V_{11})\le\operatorname{div}(\det V_{22})\). Taking degrees yields
\[
 (p-1)\deg(W)\le(p-1)\deg(Q)=(p-1)\bigl(r(g-1)-\deg(W)\bigr),
\]
hence \(\deg(W)\le\frac{r}{2}(g-1)\). When \(W=W^\perp\) has rank \(r/2\), this reads \(\mu(W)\le g-1=\mu(E)\).

For \(r=2\), suppose \(E\) is unstable with Harder–Narasimhan exact sequence \(0\to L_1\to E\to L_2\to0\), where \(d_1=\deg L_1>g-1>d_2=\deg L_2\). Because \(L_1\) is isotropic for \(\theta_A\), \(L_1\cong L_2^\vee\otimes\omega_X\) and \(d_1+d_2=2(g-1)\). If \(d_1>pd_2\), then \(\operatorname{Hom}(L_1,F^*L_2^{(1)})=0\), forcing \(V^*(L_1)\subseteq F^*L_1^{(1)}\). Since \(L_1=L_1^\perp\) has half rank \(1\), part 2 gives \(d_1\le g-1\), a contradiction. Thus \(d_1\le pd_2\), which with \(d_1+d_2=2(g-1)\) gives \(d_2\ge\frac{2(g-1)}{p+1}\) and \(d_1\le\frac{2p(g-1)}{p+1}\). At \(g=2\), \(d_2\ge\frac{2}{p+1}>0\) forces \(d_2\ge1=g-1\), contradicting \(d_2<g-1\); hence \(E\) is semistable.

## 2. Automatic strong semistability for pure superspecial-jump families

Assume every non-ordinary fibre \(A_x\) has \(a(A_x)=r\) and \(\operatorname{ord}_x(\det V^*_A)=r\), and let \(D=\sum_{A_x\text{ superspecial}}[x]\). Because \(a(A_x)=r\) means \(V^*_x\equiv0\pmod{\mathfrak m_x}\) for every \(x\in\operatorname{Supp}(D)\), the morphism \(V^*:E\to F^*E^{(1)}\) vanishes along \(D\) and hence factors through an injection \(\widetilde V^*:E\to F^*E^{(1)}(-D)\). From \(\operatorname{ord}_x(\det V^*_A)=r\) at each \(x\in\operatorname{Supp}(D)\), we have \(r\deg(D)=\deg(\det V^*_A)=(p-1)\deg(E)\), so \(\deg(D)=(p-1)\mu(E)\) and
\[
 \deg\bigl(F^*E^{(1)}(-D)\bigr)=p\deg(E)-r\deg(D)=\deg(E).
\]
As \(\widetilde V^*\) is a generically invertible morphism between vector bundles of the same rank and degree, \(\widetilde V^*:E\xrightarrow{\sim}F^*E^{(1)}(-D)\) is an isomorphism everywhere on \(X\).

For the maximal Harder–Narasimhan slope we always have \(\mu_{\max}(F^*E^{(1)})\ge p\,\mu_{\max}(E)\) (pulling back the maximal destabilizing subbundle of \(E^{(1)}\)). On the other hand, the isomorphism \(E\cong F^*E^{(1)}(-D)\) gives
\[
 \mu_{\max}(E)=\mu_{\max}\bigl(F^*E^{(1)}(-D)\bigr)=\mu_{\max}(F^*E^{(1)})-\deg(D)\ge p\,\mu_{\max}(E)-(p-1)\mu(E).
\]
Thus \((p-1)\mu_{\max}(E)\le(p-1)\mu(E)\), proving \(\mu_{\max}(E)=\mu(E)\), i.e. \(E\) is semistable. Substituting \(\mu_{\max}(E)=\mu(E)\) back into the equality yields \(\mu_{\max}(F^*E^{(1)})=\mu(E)+(p-1)\mu(E)=p\mu(E)=\mu(F^*E^{(1)})\), so \(F^*E^{(1)}\) is semistable. By induction, applying \(F^{n*}\) to \(E^{(n)}\cong F^*E^{(n+1)}(-D^{(n)})\) shows that semistability of \(F^{n*}E^{(n)}\) implies semistability of \(F^{(n+1)*}E^{(n+1)}\) for all \(n\ge0\). Hence \(E\) is strongly semistable.

If \(\mu(E)\in\mathbf Z\), pick a line bundle \(S\) on \(X\) of degree \(\mu(E)\) and put \(U=E\otimes S^{-1}\) (degree \(0\)). Then \(U\cong F^*U^{(1)}\otimes M\) for the degree-\(0\) line bundle \(M=F^*S^{(1)}\otimes S^{-1}(-D)\). Over the algebraically closed field \(k\), the Lang isogeny \(L_0\mapsto F^*L_0^{(1)}\otimes L_0^{-1}\) on \(\operatorname{Pic}^0(X)\) is surjective; choosing \(L_0\in\operatorname{Pic}^0(X)\) with \(F^*L_0^{(1)}\otimes L_0^{-1}\cong M^{-1}\) makes \(U_0=U\otimes L_0\) satisfy \(F^*U_0^{(1)}\cong U_0\). By [Lange–Stuhler, *Vektorbündel auf Kurven und Darstellungen der algebraischen Fundamentalgruppe*, Satz 1.4](https://doi.org/10.1007/BF01425552), there is a connected finite étale cover \(u:Y\to X\) trivializing \(U_0\), so \(u^*E\cong(u^*(S\otimes L_0^{-1}))^{\oplus r}\). Combining part 2 with [rigidity and bounded-dimension finiteness](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md#1-normal-bundle-rigidity-and-bounded-dimension-finiteness) immediately yields part 4.

## 3. Crystalline degeneration and torsion-freeness

Assume \(A\to X\) is Arakelov-tight and satisfies **(SS-Hodge)**. Then \(E\) is strongly semistable of slope \(g-1>0\), so \(H^0(X,E^\vee)=0\) and by Serre duality \(H^1(X,E\otimes\omega_X)=0\). Riemann–Roch gives
\[
 h^1(X,E^\vee)=-\chi(X,E^\vee)=r(g-1)+r(g-1)=2r(g-1)=h^0(X,E\otimes\omega_X).
\]
The same dimensions hold for \(E^{(1)}\) on \(X^{(1)}\).

Consider the de Rham complex \(\mathrm{DR}(\mathcal H,\nabla)=[\mathcal H\xrightarrow{\nabla}\mathcal H\otimes\omega_X]\). For the Hodge filtration \(0\to E\to\mathcal H\to E^\vee\to0\), the associated graded complex is the direct sum of \([E\xrightarrow{\theta_A}E^\vee\otimes\omega_X]\), \([E^\vee\to0]\) (in degree \(0\)), and \([0\to E\otimes\omega_X]\) (in degree \(1\)). Because \(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\) is an isomorphism everywhere, the first summand is acyclic, so \(h^{1,1}_{\mathrm{var}}(A/X)=\mathbb H^1(X,[E\xrightarrow{\theta_A}E^\vee\otimes\omega_X])=0\). The remaining \(E_1\)-terms are \(H^1(X,E^\vee)\) (in degree \(1\)) and \(H^0(X,E\otimes\omega_X)\) (in degree \(1\)), with all degree-\(0\) and degree-\(2\) terms zero. Hence the Hodge spectral sequence degenerates at \(E_1\), giving \(\mathbb H^0_{\mathrm{dR}}(X,\mathcal H)=\mathbb H^2_{\mathrm{dR}}(X,\mathcal H)=0\) and an exact sequence
\[
 0\longrightarrow H^0(X,E\otimes\omega_X)\longrightarrow\mathbb H^1_{\mathrm{dR}}(X,\mathcal H)\longrightarrow H^1(X,E^\vee)\longrightarrow0,
\]
so \(\dim_k\mathbb H^1_{\mathrm{dR}}(X,\mathcal H)=4r(g-1)\).

By the universal coefficient exact sequence for crystalline cohomology of the crystal \(\mathcal E=R^1\pi_{\mathrm{cris}*}\mathcal O_{A/W(k)}\),
\[
 0\longrightarrow H^i_{\mathrm{cris}}(X,\mathcal E)\otimes_{W(k)}k\longrightarrow\mathbb H^i_{\mathrm{dR}}(X,\mathcal H)\longrightarrow H^{i+1}_{\mathrm{cris}}(X,\mathcal E)[p]\longrightarrow0.
\]
At \(i=0\), \(\mathbb H^0_{\mathrm{dR}}=0\) gives \(H^0_{\mathrm{cris}}(X,\mathcal E)=0\) (by Nakayama's lemma) and \(H^1_{\mathrm{cris}}(X,\mathcal E)[p]=0\) (torsion-freeness!). At \(i=2\), \(\mathbb H^2_{\mathrm{dR}}=0\) gives \(H^2_{\mathrm{cris}}(X,\mathcal E)=0\). At \(i=1\), it follows that \(H^1_{\mathrm{cris}}(X,\mathcal E)\otimes_{W(k)}k\cong\mathbb H^1_{\mathrm{dR}}(X,\mathcal H)\), so \(H^1_{\mathrm{cris}}(X,\mathcal E)\) is a free \(W(k)\)-module of rank \(4r(g-1)\), whose Hodge polygon matches the Hodge-to-de-Rham dimensions \((0^{2r(g-1)},2^{2r(g-1)})\).

Finally, in the conjugate spectral sequence \(E_2^{a,b}=H^a(X^{(1)},\mathcal H^b_{\mathrm{dR}}(\mathcal H))\Rightarrow\mathbb H^{a+b}_{\mathrm{dR}}(X,\mathcal H)\), [de Rham–Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md#2-de-rhamcartier-duality-and-the-local-hasse-bound) identifies \(\mathcal H^0_{\mathrm{dR}}(\mathcal H)=(E^{(1)})^\vee\) and \(\mathcal H^1_{\mathrm{dR}}(\mathcal H)=E^{(1)}\otimes\omega_{X^{(1)}}\). Because \(H^0(X^{(1)},(E^{(1)})^\vee)=H^1(X^{(1)},E^{(1)}\otimes\omega_{X^{(1)}})=0\), the conjugate spectral sequence degenerates at \(E_2\) into
\[
 0\longrightarrow H^1\bigl(X^{(1)},(E^{(1)})^\vee\bigr)\longrightarrow\mathbb H^1_{\mathrm{dR}}(X,\mathcal H)\longrightarrow H^0\bigl(X^{(1)},E^{(1)}\otimes\omega_{X^{(1)}}\bigr)\longrightarrow0.
\]
The inclusion \(H^0(X,E\otimes\omega_X)\hookrightarrow\mathbb H^1_{\mathrm{dR}}(X,\mathcal H)\) sends a section of \(E\otimes\omega_X\) to its de Rham class in \(F_*(\mathcal H\otimes\omega_X)\), and the edge surjection \(\mathbb H^1_{\mathrm{dR}}(X,\mathcal H)\twoheadrightarrow H^0(X^{(1)},E^{(1)}\otimes\omega_{X^{(1)}})\) is induced by \(\pi_{\mathrm{dR}}:F_*(\mathcal H\otimes\omega_X)\twoheadrightarrow E^{(1)}\otimes\omega_{X^{(1)}}\). Their composite is therefore \(H^0(\pi_{\mathrm{dR}}|_{F_*(E\otimes\omega_X)})=H^0(C_V)\), whose kernel is \(H^0(X^{(1)},\mathcal K_A)\).
