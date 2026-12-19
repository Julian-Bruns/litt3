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

## The scalar line in an endomorphism bundle

For any semistable bundle \(A\) and line \(J\) of degree at most \(-2(g-1)\),
\[
                 H^0\big((\operatorname{End} A/\mathcal O)\otimes J\big)=0 .
\]
Indeed \(H^0(\operatorname{End} A\otimes J)=0\) by slopes. A nonzero class of \(H^1(J)\) gives a nonsplit extension \(0\to J\to W\to\mathcal O\to0\). Every subline of \(W\) has negative degree, since one of nonnegative degree would split the extension. If \(W\) is unstable, both factors of its slope filtration are negative lines. If semistable of slope at most \(-(g-1)\), the [rank-two flag bound](../../Theorems/sections/line_flags_with_bounded_degrees_on_finite_etale_covers.md) gives a flag by negative lines on an étale level. Thus in this range \(\operatorname{Hom}(A,A\otimes W)=0\), by semistability after étale pullback. The extension cannot split on tensoring by \(A\), proving injectivity on \(H^1\) and the displayed vanishing.

Via \(\theta\), \(N\) embeds in \((\operatorname{End} E/\mathcal O)\otimes T_X\). Apply the vanishing to \((A,J)=(E,T_X)\) and to \((F^*E,\omega_X^{1-p})\) when the respective bundles are semistable. This requires no division by the rank. When \(p\nmid r\), normalized trace splits off \(T_X\) and the alternative bounds follow by comparing the slopes in \(\operatorname{Hom}(E,E^\vee)\) or \(\operatorname{Hom}(F^*E,(F^*E)^\vee\otimes\omega_X)\).

## Étale descent

The class \(\bar\alpha\) pulls back under finite étale maps, by lifting the map over a chosen base lift and pulling back the local summands. For \(\mu_{\max}(N)<0\) no pullback of \(N\) to a connected finite étale cover has a section, since the maximal slope piece on a Galois closure descends. A splitting of the extension representing \(\bar\alpha\) on such a closure is unique, hence invariant and descends. This proves the assertion even when the lift upstairs was allowed to choose its own base. The same proof works whenever \(N\) has no sections on any such cover, in particular in both slope cases just proved.
