# Proof that the mod-\(p\) conjugate extension class detects \(W_2\)-liftability

[Statement](../../Theorems/deformations/conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md).

## 1. Exact cocycle formula for the conjugate extension class

Choose a smooth \(W_2(k)\)-lift \(\widetilde X/W_2(k)\) of \(X\), and let \(\mathcal E_{\widetilde X}\) be the evaluation of the Dieudonné crystal \(\mathcal E=R^1\pi_{\mathrm{cris}*}\mathcal O_{A/W(k)}\) on the PD-thickening \(X\hookrightarrow\widetilde X\), with horizontal alternating pairing \(\langle\cdot,\cdot\rangle_{\widetilde X}\) induced by the prime-to-\(p\) polarization \(\lambda\). Cover \(\widetilde X\) by affine opens \(\{U_\alpha\}\) carrying both:
- smooth Frobenius lifts \(\tilde F_\alpha:U_\alpha\to U_\alpha^{(1)}\) over \(W_2(k)\), and
- local Lagrangian lifts \(\widetilde E_\alpha\subset\mathcal E_{\widetilde X}|_{U_\alpha}\) of the Hodge subbundle \(E\subset\mathcal H:=\mathcal H^1_{\mathrm{dR}}(A/X)\).

On each overlap \(U_\alpha\cap U_\beta\):
- the two Frobenius lifts satisfy \(\tilde F_\beta^*-\tilde F_\alpha^*=p\,h_{\alpha\beta}\) for a unique \(\mathcal O_X\)-linear morphism \(h_{\alpha\beta}:F^*\omega_{X^{(1)}}\to\mathcal O_X\) on \(X_\alpha\cap X_\beta\), and \(\{h_{\alpha\beta}\}\) is a Čech \(1\)-cocycle representing the Deligne–Illusie Frobenius-lifting class \([h_{\widetilde X}]\in H^1(X,F^*T_{X^{(1)}})\);
- the two local Lagrangian lifts \(\widetilde E_\alpha,\widetilde E_\beta\) differ by a symmetric morphism \(\alpha_{\alpha\beta}\in\operatorname{Sym}^2(E^\vee)|_{X_\alpha\cap X_\beta}\): for any local section \(\bar s\in E|_{X_\alpha\cap X_\beta}\) with lifts \(\tilde s_\alpha\in\widetilde E_\alpha\) and \(\tilde s_\beta\in\widetilde E_\beta\), one has \(\tilde s_\beta-\tilde s_\alpha\equiv p\,\tilde t_{\alpha\beta}\pmod{\widetilde E_\alpha\cap p\mathcal E_{\widetilde X}}\), where \(\tilde t_{\alpha\beta}\in\mathcal E_{\widetilde X}\) reduces modulo \(E\) to \(\alpha_{\alpha\beta}(\bar s)\in E^\vee\), and \(\{\alpha_{\alpha\beta}\}\) represents the Grothendieck–Messing obstruction \([\alpha_{\widetilde X}]\in H^1(X,\operatorname{Sym}^2 E^\vee)\).

Let \(\Phi_\alpha:\tilde F_\alpha^*\mathcal E_{\widetilde X^{(1)}}\to\mathcal E_{\widetilde X}\) and \(\mathcal V_\alpha:\mathcal E_{\widetilde X}\to\tilde F_\alpha^*\mathcal E_{\widetilde X^{(1)}}\) be the horizontal crystal Frobenius and Verschiebung maps on \(U_\alpha\), satisfying \(\Phi_\alpha\circ\mathcal V_\alpha=p\) and \(\mathcal V_\alpha\circ\Phi_\alpha=p\). Modulo \(p\), \(\Phi_\alpha\) induces the conjugate inclusion \(\psi_\alpha^0:F^*(E^{(1)})^\vee|_{X_\alpha}\xrightarrow{\sim}F^*(E^{(1)})^\vee\subset\mathcal H|_{X_\alpha}\) with kernel \(F^*E^{(1)}\). As in [W2 obstruction and automatic semistability](w2_obstruction_automatic_semistability_and_liftable_finiteness_for_arakelov_tight_families.md), Section 2, for any local section \(\bar s^{(1)}\in E^{(1)}|_{X_\alpha^{(1)}}\) with lift \(\tilde s_\alpha^{(1)}\in\widetilde E_\alpha^{(1)}\), we have \(\Phi_\alpha(\tilde F_\alpha^*\tilde s_\alpha^{(1)})\in p\,\mathcal E_{\widetilde X}\), defining an \(\mathcal O_{X_\alpha}\)-linear local splitting
\[
 \psi_\alpha^1:F^*E^{(1)}\big|_{X_\alpha}\longrightarrow\mathcal H\big|_{X_\alpha},\qquad
 F^*\bar s^{(1)}\longmapsto\frac{1}{p}\Phi_\alpha\bigl(\tilde F_\alpha^*\tilde s_\alpha^{(1)}\bigr)\bmod p
\]
of the conjugate exact sequence \(0\to F^*(E^{(1)})^\vee\to\mathcal H\to F^*E^{(1)}\to0\) (since \((\mathcal V_\alpha\bmod p)\circ\psi_\alpha^1=\mathrm{id}_{F^*E^{(1)}}\)).

On an overlap \(X_\alpha\cap X_\beta\), compute the difference \(\psi_\beta^1(F^*\bar s^{(1)})-\psi_\alpha^1(F^*\bar s^{(1)})\) by writing
\[
 \Phi_\beta\bigl(\tilde F_\beta^*\tilde s_\beta^{(1)}\bigr)-\Phi_\alpha\bigl(\tilde F_\alpha^*\tilde s_\alpha^{(1)}\bigr)
 =\Bigl[\Phi_\beta\bigl(\tilde F_\beta^*\tilde s_\beta^{(1)}\bigr)-\Phi_\alpha\bigl(\tilde F_\alpha^*\tilde s_\beta^{(1)}\bigr)\Bigr]
 +\Phi_\alpha\Bigl(\tilde F_\alpha^*\bigl(\tilde s_\beta^{(1)}-\tilde s_\alpha^{(1)}\bigr)\Bigr).
\]
- For the first bracket, because \(\Phi\) is a crystal morphism and \(p>2\) (so \(p^2/2=0\) in \(W_2(k)\)), Taylor's formula gives
  \[
   \Phi_\beta\bigl(\tilde F_\beta^*\tilde s_\beta^{(1)}\bigr)-\Phi_\alpha\bigl(\tilde F_\alpha^*\tilde s_\beta^{(1)}\bigr)
   =p\,h_{\alpha\beta}\bigl(\Phi_\alpha(\tilde F_\alpha^*\widetilde\nabla^{(1)}\tilde s_\beta^{(1)})\bigr)
   =p\,\psi_\alpha^0\!\Bigl(h_{\alpha\beta}\circ F^*(\theta_A^{(1)})(F^*\bar s^{(1)})\Bigr).
  \]
- For the second term, \(\tilde s_\beta^{(1)}-\tilde s_\alpha^{(1)}\equiv p\,\tilde t_{\alpha\beta}^{(1)}\pmod{\widetilde E_\alpha^{(1)}\cap p\mathcal E_{\widetilde X^{(1)}}}\) where \(\tilde t_{\alpha\beta}^{(1)}\) projects modulo \(E^{(1)}\) to \(\alpha_{\alpha\beta}^{(1)}(\bar s^{(1)})\in(E^{(1)})^\vee\). Because \(\Phi_\alpha\) kills \(p\,\widetilde E_\alpha^{(1)}\) in \(\mathcal E_{\widetilde X}\) (as \(\Phi_\alpha(\tilde F_\alpha^*\widetilde E_\alpha^{(1)})\subset p\,\mathcal E_{\widetilde X}\) and \(p^2=0\) in \(W_2(k)\)) and \(\Phi_\alpha\bmod p\) acts on \(\mathcal H^{(1)}\) via projection \(\mathcal H^{(1)}\twoheadrightarrow(E^{(1)})^\vee\) followed by \(\psi_\alpha^0\), we obtain
  \[
   \Phi_\alpha\Bigl(\tilde F_\alpha^*\bigl(\tilde s_\beta^{(1)}-\tilde s_\alpha^{(1)}\bigr)\Bigr)
   =p\,\Phi_\alpha\bigl(\tilde F_\alpha^*\tilde t_{\alpha\beta}^{(1)}\bigr)
   =p\,\psi_\alpha^0\!\Bigl(F^*(\alpha_{\alpha\beta}^{(1)})(F^*\bar s^{(1)})\Bigr).
  \]

Dividing by \(p\) and reducing modulo \(p\) yields the Čech \(1\)-cocycle of the local splittings \(\{\psi_\alpha^1\}\):
\[
 \psi_\beta^1-\psi_\alpha^1
 =\psi_\alpha^0\circ\Bigl(h_{\alpha\beta}\circ F^*(\theta_A^{(1)})+F^*(\alpha_{\alpha\beta}^{(1)})\Bigr)
 \;\in\;\operatorname{Hom}_{\mathcal O_X}\!\bigl(F^*E^{(1)},\,F^*(E^{(1)})^\vee\bigr)\big|_{X_\alpha\cap X_\beta}.
\]
Both terms are symmetric, so \([\mathcal H_{\mathrm{conj}}]\) lies in \(H^1(X,F^*\operatorname{Sym}^2(E^{(1)})^\vee)\) and equals \([h_{\widetilde X}]\circ F^*(\theta_A^{(1)})+F^*([\alpha_{\widetilde X}]^{(1)})\). Projecting along \(F^*\operatorname{Sym}^2(E^{(1)})^\vee\twoheadrightarrow F^*N_{\phi_A}^{(1)}\) annihilates \([h_{\widetilde X}]\circ F^*(\theta_A^{(1)})\) and yields \(\overline{[\mathcal H_{\mathrm{conj}}]}=F^*(\overline{\alpha}(A)^{(1)})\).

## 2. Injectivity of Frobenius pullback on \(H^1(X^{(1)},N_{\phi_A}^{(1)})\)

Set \(\mathcal F:=N_{\phi_A}^{(1)}\) on \(X^{(1)}\). Tensoring the canonical short exact sequence \(0\to\mathcal O_{X^{(1)}}\to F_*\mathcal O_X\to F_*\mathcal O_X/\mathcal O_{X^{(1)}}\to0\) with \(\mathcal F\) and taking cohomology (using \(H^1(X^{(1)},F_*F^*\mathcal F)\cong H^1(X,F^*\mathcal F)\) since \(F\) is finite) yields the exact sequence
\[
 H^0\bigl(X^{(1)},\,\mathcal F\otimes(F_*\mathcal O_X/\mathcal O_{X^{(1)}})\bigr)
 \longrightarrow H^1\bigl(X^{(1)},\,\mathcal F\bigr)
 \xrightarrow{\;F^*\;} H^1\bigl(X,\,F^*\mathcal F\bigr).
\]
By Grothendieck–Serre duality for \(F:X\to X^{(1)}\), \((F_*\mathcal O_X/\mathcal O_{X^{(1)}})^\vee\cong B_X\otimes\omega_{X^{(1)}}^{-1}\), where \(B_X=\ker(C_{X/k}:F_*\omega_X\to\omega_{X^{(1)}})\) is semistable (in fact stable) of slope \(g-1>0\) on \(X^{(1)}\) (Raynaud, *Revêtements des courbes en caractéristique \(p>0\)*, Astérisque 101, 1982, Thm. 4.1.1; Sun, Invent. Math. 173, 2008). Hence
\[
 H^0\bigl(X^{(1)},\,\mathcal F\otimes(F_*\mathcal O_X/\mathcal O_{X^{(1)}})\bigr)
 \;\cong\;\operatorname{Hom}_{X^{(1)}}\bigl(B_X\otimes\omega_{X^{(1)}}^{-1},\,\mathcal F\bigr)
 \;=\;\operatorname{Hom}_{X^{(1)}}\bigl(B_X,\,\mathcal F\otimes\omega_{X^{(1)}}\bigr).
\]
Under **(SS-Hodge)**, \(N_{\phi_A}\cong\omega_X^{-1}\otimes(\operatorname{Sym}^2 U^\vee/\mathcal O_X\cdot q)\) is strongly semistable of slope \(-(2g-2)\) ([rigidity and Cartier duality](rigidity_and_cartier_duality_of_arakelov_tight_abelian_schemes.md), Section 1.1), so \(\mathcal F\otimes\omega_{X^{(1)}}=N_{\phi_A}^{(1)}\otimes\omega_{X^{(1)}}\) is semistable of slope \(0\). Since \(\mu(B_X)=g-1>0=\mu(\mathcal F\otimes\omega_{X^{(1)}})\), we have \(\operatorname{Hom}_{X^{(1)}}(B_X,\mathcal F\otimes\omega_{X^{(1)}})=0\). Thus \(F^*:H^1(X^{(1)},N_{\phi_A}^{(1)})\to H^1(X,F^*N_{\phi_A}^{(1)})\) is injective.

## 3. Purely mod-\(p\) criterion for \(W_2(k)\)-liftability

Under **(SS-Hodge)**, combining Parts 1 and 2 gives \(\overline{[\mathcal H_{\mathrm{conj}}]}=0\iff F^*(\overline{\alpha}(A)^{(1)})=0\iff\overline{\alpha}(A)^{(1)}=0\iff\overline{\alpha}(A)=0\) (since \(k\) is algebraically closed, twisting by Frobenius is bijective on cohomology), which is equivalent to \(W_2(k)\)-liftability of \((A,\lambda)\to X\) by [W2 obstruction and automatic semistability](w2_obstruction_automatic_semistability_and_liftable_finiteness_for_arakelov_tight_families.md), Part 2. The exact sequence \(H^1(X,F^*T_{X^{(1)}})\xrightarrow{F^*\theta_A^{(1)}}H^1(X,F^*\operatorname{Sym}^2(E^{(1)})^\vee)\to H^1(X,F^*N_{\phi_A}^{(1)})\to0\) (using \(H^2(X,F^*T_{X^{(1)}})=0\)) identifies \(\overline{[\mathcal H_{\mathrm{conj}}]}=0\) with factorization of \([\mathcal H_{\mathrm{conj}}]\) through \(F^*(\theta_A^{(1)})\). The final statement for clumpless Shimura Weil restrictions (and for \(R_{25}\leftarrow V_{25}\to B\) and \(X_7\leftarrow Z_{13}\to B\)) follows immediately from [\(W_2\)-non-liftability of clumpless spans](w2_rigidity_of_hasse_divisors_and_non_liftability_of_clumpless_spans.md), Part 3.
