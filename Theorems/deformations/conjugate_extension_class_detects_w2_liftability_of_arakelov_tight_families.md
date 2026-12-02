# The mod-\(p\) conjugate extension class detects \(W_2\)-liftability of Arakelov-tight families

Let \(k\) be an algebraically closed field of odd characteristic \(p>2\), let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\), and let \(\pi:A\to X\) be a smooth proper, prime-to-\(p\)-polarized, Arakelov-tight abelian scheme of relative dimension \(r\ge1\) with Hodge bundle \(E=\pi_*\Omega^1_{A/X}\), Kodaira–Spencer isomorphism \(\theta_A:E\xrightarrow{\sim}E^\vee\otimes\omega_X\), normal bundle \(N_{\phi_A}=\operatorname{Sym}^2(E^\vee)/(T_X\cdot\theta_A)\), and intrinsic \(W_2(k)\)-lifting obstruction \(\overline{\alpha}(A)\in H^1(X,N_{\phi_A})\) ([W2 obstruction and automatic semistability](w2_obstruction_automatic_semistability_and_liftable_finiteness_for_arakelov_tight_families.md)).

Denote by
\[
 [\mathcal H_{\mathrm{conj}}]\;\in\;\operatorname{Ext}^1_{\mathcal O_X}\!\bigl(F^*E^{(1)},\,F^*(E^{(1)})^\vee\bigr)\;=\;H^1\!\bigl(X,\,F^*\operatorname{End}(E^{(1)})^\vee\bigr)
\]
the extension class of the purely mod-\(p\) conjugate filtration short exact sequence \(0\to F^*(E^{(1)})^\vee\to\mathcal H^1_{\mathrm{dR}}(A/X)\to F^*E^{(1)}\to0\).

## Statement

1. **Exact relation between the conjugate extension class and the \(W_2\)-obstruction (unconditional).** For any smooth \(W_2(k)\)-lift \(\widetilde X/W_2(k)\) of \(X\), with Deligne–Illusie Frobenius-lifting class \([h_{\widetilde X}]\in H^1(X,F^*T_{X^{(1)}})\) and Grothendieck–Messing obstruction \([\alpha_{\widetilde X}]\in H^1(X,\operatorname{Sym}^2 E^\vee)\), the conjugate extension class \([\mathcal H_{\mathrm{conj}}]\) is symmetric (lies in \(H^1(X,F^*\operatorname{Sym}^2(E^{(1)})^\vee)\)) and satisfies
   \[
    [\mathcal H_{\mathrm{conj}}]\;=\;[h_{\widetilde X}]\circ F^*(\theta_A^{(1)})\;+\;F^*\!\bigl([\alpha_{\widetilde X}]^{(1)}\bigr)
    \;\in\;H^1\!\bigl(X,\,F^*\operatorname{Sym}^2(E^{(1)})^\vee\bigr).
   \]
   Consequently, its projection \(\overline{[\mathcal H_{\mathrm{conj}}]}\in H^1(X,F^*N_{\phi_A}^{(1)})\) modulo \(F^*(T_{X^{(1)}}\cdot\theta_A^{(1)})\) is independent of \(\widetilde X\) and satisfies
   \[
    \overline{[\mathcal H_{\mathrm{conj}}]}\;=\;F^*\!\bigl(\overline{\alpha}(A)^{(1)}\bigr)\;\in\;H^1\!\bigl(X,\,F^*N_{\phi_A}^{(1)}\bigr).
   \]
2. **Injectivity of Frobenius pullback on \(H^1(X^{(1)},N_{\phi_A}^{(1)})\) under (SS-Hodge).** Assume that \(E\) is strongly semistable (**SS-Hodge**). Then the Frobenius pullback map
   \[
    F^*:H^1\bigl(X^{(1)},\,N_{\phi_A}^{(1)}\bigr)\;\hookrightarrow\;H^1\bigl(X,\,F^*N_{\phi_A}^{(1)}\bigr)
   \]
   is **injective**.
3. **Purely mod-\(p\) criterion for \(W_2(k)\)-liftability.** Under **(SS-Hodge)** (which holds for every Weil restriction of a Shimura-curve family, every semistable rank-two surface, and every generically ordinary \(W_2\)-liftable Arakelov-tight family by [automatic strong semistability](automatic_strong_semistability_and_rigidity_for_w2_liftable_arakelov_tight_families.md)):
   \[
    (A,\lambda)\to X\text{ lifts to }W_2(k)
    \;\Longleftrightarrow\;
    \overline{\alpha}(A)=0
    \;\Longleftrightarrow\;
    \overline{[\mathcal H_{\mathrm{conj}}]}=0\text{ in }H^1\bigl(X,\,F^*N_{\phi_A}^{(1)}\bigr),
   \]
   equivalently \([\mathcal H_{\mathrm{conj}}]\) lies in the image of \(F^*(\theta_A^{(1)}):H^1(X,F^*T_{X^{(1)}})\to H^1(X,F^*\operatorname{Sym}^2(E^{(1)})^\vee)\). In particular, for every clumpless Shimura Weil restriction \(A=\operatorname{Res}_{Z/X}(g^*A_B)\) (and for the explicit spans \(R_{25}\leftarrow V_{25}\to B\) and \(X_7\leftarrow Z_{13}\to B\) over \(\overline{\mathbf F}_5\)), the purely mod-\(p\) conjugate extension class \([\mathcal H_{\mathrm{conj}}]\) fails to factor through \(F^*(\theta_A^{(1)})\).

## Scope

Part 1 holds unconditionally for every prime-to-\(p\)-polarized Arakelov-tight abelian scheme over any smooth projective connected curve \(X/k\) of genus \(g\ge2\) in odd characteristic \(p>2\), without assuming generic ordinarity or semistability of \(E\). Parts 2 and 3 hold under **(SS-Hodge)** (in fact whenever \(\mu_{\max}(N_{\phi_A}^{(1)}\otimes\omega_{X^{(1)}})<g-1\)).

[Proof](../../Proofs/deformations/conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md)
