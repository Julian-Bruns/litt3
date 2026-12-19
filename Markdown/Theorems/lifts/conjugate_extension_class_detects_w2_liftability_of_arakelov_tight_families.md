# The obstruction to lifting a family together with its base

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of odd characteristic \(p\). Consider a prime-to-\(p\) polarized abelian scheme, or a principally quasi-polarized \(p\)-divisible group of height \(2r\) and dimension \(r\). Write \(E\) for its Hodge bundle and \(H\) for its contravariant de Rham bundle. Assume the Kodaira–Spencer map \(\theta:E\to E^\vee\otimes\omega_X\) is invertible. This condition is also called **Arakelov tightness**.

Write \(F^*M\) for absolute Frobenius pullback, equivalently relative pullback of \(M^{(1)}\). Set
\[
  S=\operatorname{Sym}^2 E^\vee,\qquad
  N=S/\theta(T_X),\qquad
  c=\left[0\to F^*E^\vee\to H\to F^*E\to0\right]\in H^1(F^*S).
\]

**The test.** Suppose \(H^0(F^*N\otimes\omega_X)=0\). Then a polarized lift over some smooth \(W_2(k)\)-lift of \(X\) exists exactly when the conjugate extension class \(c\) maps to zero in \(H^1(F^*N)\). In that case the marked base and family lifts are unique.

The vanishing holds if **the first pullback \(F^*E\) is semistable**, or if \(p\nmid r\) and \(\mu_{\min}(F^*E)>g-1\).

If \(E\) is semistable, liftability with varying base is unchanged by passing to **any** connected finite étale cover of \(X\), and a lift, if it exists, is unique. This conclusion also holds if \(p\nmid r\) and \(\mu_{\min}(E)>0\), or if \(N=0\) or \(\mu_{\max}(N)<0\).

**The formula without semistability.** For a fixed lift \(\widetilde X\) let \(\alpha\in H^1(S)\) be the obstruction to lifting the family and \(\delta\in H^1(F^*T_X)\) the Deligne–Illusie class. Then
\[
                    c=(F^*\theta)\delta+F^*\alpha .
\]
The image \(\bar\alpha\in H^1(N)\) is independent of the base lift and vanishes exactly when the family lifts with some base. Its Frobenius pullback is the image of \(c\).

**Taking traces.** Use \(\theta^{-1}\) to take the endomorphism trace with values in \(T_X\). If \(p\nmid r\), there is a unique marked base lift with \(\operatorname{tr}\alpha=0\). Its class is \(\delta=\operatorname{tr}c/r\). If \(p\mid r\), the class \(\operatorname{tr}\alpha\) is independent of the lift and is determined by \(F^*\operatorname{tr}\alpha=\operatorname{tr}c\). It must vanish for a lift to exist.

[Proof](../../Proofs/lifts/conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md)
