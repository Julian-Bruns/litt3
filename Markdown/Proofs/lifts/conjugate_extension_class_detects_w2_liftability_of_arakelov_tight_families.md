# A local splitting of the conjugate filtration

[Statement](../../Theorems/lifts/conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md). Evaluate the Dieudonné crystal on \(\widetilde X\). By Grothendieck–Messing theory, lifting the polarized family means lifting \(E\) to a Lagrangian summand. For abelian schemes use Serre–Tate theory as well. Choose such summands locally and write \(p\alpha_{ij}\) for the displacement of the \(j\)-th from the \(i\)-th modulo the first summand. Isotropy makes \(\alpha_{ij}\) symmetric. Its class vanishes exactly when the local choices can be adjusted to glue.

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

If \(H^0(N)=0\), then \(H^0(S)=0\) since \(T_X\) has negative degree. The deformation sequence now gives uniqueness of both lifts. The test's vanishing implies \(H^0(N)=0\) by pulling a section back and multiplying by a nonzero differential.

For \(M=N\) under this vanishing, or \(M=T_X\) unconditionally, \(H^0(F^*M\otimes\omega_X)=0\). A splitting of a Frobenius-pulled-back extension of \(\mathcal O\) by \(M\) therefore has zero derivative in the canonical connection. It descends by Cartier descent, proving injectivity on \(H^1(M)\). Apply this to \(\bar\alpha\). Finally \(\operatorname{tr}\theta(v)=rv\), so tracing the change of base and the formula for \(c\) proves both trace assertions.

For strongly semistable \(E\) of slope \(g-1\), the tensor theorem for strongly semistable bundles gives \(S\) and its equal-slope quotient \(N\) strongly semistable of slope \(2-2g\) when nonzero. This gives the vanishing. If \(p\nmid r\), normalized trace splits off \(T_X\), so a section in the test gives a homomorphism
\[
                  F^*E\longrightarrow (F^*E)^\vee\otimes\omega_X.
\]
It is zero by the stated minimum slope bound. The same argument applies after every finite étale pullback, since Harder–Narasimhan filtrations pull back by Galois descent.

## Étale descent

The class \(\bar\alpha\) pulls back under finite étale maps, by lifting the map over a chosen base lift and pulling back the local summands. For \(\mu_{\max}(N)<0\) no pullback of \(N\) to a connected finite étale cover has a section, since the maximal slope piece on a Galois closure descends. A splitting of the extension representing \(\bar\alpha\) on such a closure is unique, hence invariant and descends. This proves the assertion even when the lift upstairs was allowed to choose its own base. The same proof works whenever \(N\) has no sections on any such cover.
