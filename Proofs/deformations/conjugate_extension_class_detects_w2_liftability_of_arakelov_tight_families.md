# A local splitting of the conjugate filtration

[Statement](../../Theorems/deformations/conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md). Evaluate the Dieudonné crystal on \(\widetilde X\). By Grothendieck–Messing theory, lifting the polarized family means lifting \(E\) to a Lagrangian summand. For abelian schemes use Serre–Tate theory as well. Choose such summands locally and write \(p\alpha_{ij}\) for the displacement of the \(j\)-th from the \(i\)-th modulo the first summand. Isotropy makes \(\alpha_{ij}\) symmetric. Its class vanishes exactly when the local choices can be adjusted to glue.

Changing the base lift by a cocycle of vector fields changes this class by contraction with \(\theta\), up to the convention for the base action. Indeed crystalline transport differentiates the Hodge subbundle by its second fundamental form. Base lifts form a torsor under \(H^1(T_X)\), so the exact sequence for \(N\) proves the assertion about \(\bar\alpha\).

## The splitting formula

On each lifted chart choose a lift \(\widetilde F_i\) of relative Frobenius. Write
\[
 \zeta_i=d\widetilde F_i/p\bmod p,\qquad
 h_{ij}=(\widetilde F_j^*-\widetilde F_i^*)/p\bmod p .
\]
The latter derivations represent \(\delta\). Crystalline Frobenius \(\Phi_i\) modulo \(p\) kills \(F^*E\) and identifies \(F^*E^\vee\) with the conjugate subbundle. On the pullback of the chosen Hodge lift take
\[
                   s_i=\Phi_i/p\bmod p .
\]
This is well defined since changing a lifted section within that summand adds \(p\) times a section killed modulo \(p\). Verschiebung composed with Frobenius is \(p\), so \(s_i\) splits the conjugate projection.

The splitting is isotropic. Check locally by lifting the smooth chart, Frobenius map and Lagrangian summand one step further to \(W_3(k)\). Only these choices in the crystal are needed. Smoothness of the chart and Lagrangian Grassmannian gives them after shrinking. Frobenius multiplies the alternating pairing by \(p\). The pairing of its two images is thus zero modulo \(p^3\), and dividing both images by \(p\) gives zero pairing modulo \(p\).

In the conjugate subbundle and quotient use their canonical connections. In the splitting above the off-diagonal connection form and transition are
\[
             \nabla s_i=\zeta_i F^*\theta,\qquad
             s_j-s_i=h_{ij}F^*\theta+F^*\alpha_{ij}.
\]
For the first identity differentiate \(\Phi_i\) of a lifted Hodge section by horizontality and divide by \(p\). Only the quotient component of its derivative survives. For the second, changing Frobenius contributes the linear Taylor term \(p h_{ij}\) applied to that same derivative before division. Higher divided powers vanish modulo \(p^2\) since \(p>2\). Changing the Hodge lift contributes \(p\alpha_{ij}\) before applying Frobenius and dividing. This gives both the formula for \(c\) and its symmetry.

## Detecting vanishing

For strongly semistable \(E\) its slope is \(g-1\) by \(\theta\). Tensor products of strongly semistable bundles on a curve are strongly semistable. Hence \(S\) and its equal-slope quotient \(N\) are strongly semistable of slope \(2-2g\) when nonzero. Thus \(H^0(S)=H^0(N)=0\), giving uniqueness by the deformation sequence.

For \(M=N\) in this case, or \(M=T_X\) unconditionally, \(H^0(F^*M\otimes\omega_X)=0\). A splitting of a Frobenius-pulled-back extension of \(\mathcal O\) by \(M\) therefore has zero derivative in the canonical connection. It descends by Cartier descent, proving injectivity on \(H^1(M)\). Apply this to \(\bar\alpha\). Finally \(\operatorname{tr}\theta(v)=rv\), so tracing the change of base and the formula for \(c\) proves both trace assertions.
