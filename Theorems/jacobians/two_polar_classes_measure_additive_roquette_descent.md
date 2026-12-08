# Two polar classes measure additive Roquette descent

Use the [marked residue criterion](../quotient_geometry/finite_phase_residue_criterion_for_roquette_covers.md) on a smooth connected curve \(Y\) in odd characteristic, with \(q=p^a\ge5\). For a successful choice, include the common scale and the individual roots of unity in the local simple poles \(U_P\), so the ordinate has jet \(y=U_P^q-U_P^{2-q}/2\bmod t^q\). In \(H^1(Y,\mathcal O_Y)\) let \(e_1,e_2\) be the principal-part classes of the tuples \((U_P)_P,(U_P^2)_P\). Write \(F\) for semilinear absolute Frobenius. Then
\[
 F^ae_1=0,\qquad F^{a-1}e_1\ne0,\qquad F^ae_2=e_2.
\]
The degree of a connected component of the étale abscissa torsor \(x^q-x=y^2\) over \(Y\) is **exactly**
\[
 p^{\dim_k\langle e_2,F e_2,\ldots,F^{a-1} e_2\rangle}.
\]
In particular \(e_2=0\) precisely when the original level already carries the abscissa. The nilpotent height of \(e_1\) persists under every finite étale pullback, including those that kill \(e_2\).

For one subcanonical point the two projective classes, allowing the second to be zero, are determined by the marked curve before solving for the ordinate. Thus a 125-atlas of this marked translation type needs a tangent class of Frobenius height exactly three and a second polar class whose line is preserved by \(F^3\) if nonzero. These are necessary tests in the genus-dimensional coherent cohomology space. The full residue equation still tests global interpolation.

For a candidate Bolza leg \(f:Y\to B\), the trace of the second polar class is zero. In particular a one-point candidate must lie over a Bolza Weierstrass point and its double-pole jet must agree, up to scale and regular terms, with the hyperelliptic coordinate having its pole there. This uses no degree restriction on \(f\) and allows the abscissa to exist only after refinement.

Consequently, on any specified degree-61 Bolza cover the one-pole translation-atlas question has an exact test at just **366 points**. For each of the six Bolza Weierstrass points take a hyperelliptic coordinate \(x_B\) with its only pole there and use \(t=x_B^{-1/2}\) above it. At each of the 61 lifts \(P\) test whether the jets \(t^{-125}\) and \(t^{123}\) have nonzero proportional connecting images in \(H^1(Y,\mathcal O(-125P))\). Success at one point suffices for an actual common source of degree dividing 125 over Roquette. This test needs neither a differential as input nor a prior subcanonical-point search. It concerns a translation atlas on the indicated level.

In any degree at 125 the two Bolza differential residues and the projective interpolation equations admit a common linear screen over the fixed field \(\mathbf F_{5^{20}}\), regardless of the field of definition of the marked cover. A zero kernel in this screen excludes the marked divisor. A nonzero kernel can be tested for the remaining 123rd-root conditions. [Explicit screen](../../Proofs/jacobians/two_polar_classes_measure_additive_roquette_descent.md#projection-to-the-bolza-leg)

[Proof](../../Proofs/jacobians/two_polar_classes_measure_additive_roquette_descent.md)
