# Deforming Cartier eigenforms with prescribed zero orders

Work over an algebraically closed field of characteristic \(p>0\). Fix \(g=b+1\ge2\) and positive integers \(a_1,\ldots,a_n\), allowing an empty list. On a smooth connected projective curve \(X\) with distinct marked points \(P_i\) write
\[
           A=\sum a_iP_i,\qquad Z=\sum P_i.
\]
Use the relative Cartier map \(C:F_*\omega_X\to\omega_{X^{(p)}}\). Vary \(X,P_i\) and a nonzero regular differential \(h\) subject to
\[
                 \operatorname{div}h\ge A,\qquad
                 C h=\lambda h^{(p)} .
\]
Here \(h^{(p)}\) denotes the Frobenius twist and \(\lambda\) is a scalar.

The incidence stack is **smooth over the affine \(\lambda\)-line**, of relative dimension
\[
                  3b-\sum_i\big(a_i-1-\lfloor a_i/p\rfloor\big).
\]
In particular a regular exact differential deforms to a logarithmic one with the same zero orders after rescaling, allowing the marked curve to vary. For fixed nonzero \(\lambda\) the projection to the unmarked curve has finite geometric fibres, so the sum in the formula is the codimension of the image whenever nonempty.

## Tangents on an étale level

At a point put \(D=\operatorname{div}h\), \(E=\min(D,A+Z)\). For fixed \(\lambda\) the annihilator of the image of the tangent map to unmarked curves, inside \(H^0(X,\omega_X^2)\), is
\[
               h\,\{\psi\in H^0(X,\omega_X(E)): C\psi=0\}.
\]
Thus when \(X\to B\) is any finite étale map, the first-order deformations of \(B\) carrying this incidence upstairs annihilate exactly the **trace** of this space to \(B\). Equivalently, a tangent direction on \(B\) supports the deformation if and only if it pairs to zero with every displayed trace. The marked points upstairs may move. No assumption on monodromy is needed. This is a tangent-space test, even when projection to the base moduli is inseparable.

## Characteristic three

For \(0\le s\le\lfloor2b/3\rfloor\) the locus in \(\mathcal M_g\) carrying a nonzero regular Cartier-fixed form with at least \(s\) distinct multiple zeros has **codimension \(s\)**. In each component of the incidence the general form has \(s\) triple zeros and otherwise simple zeros. The cost on the [hyperelliptic locus](../cartier_and_spin/the_cost_of_multiple_zeros_on_a_hyperelliptic_curve_in_characteristic_three.md) is instead \(\lceil s/2\rceil\).

[Proof](../../Proofs/deformations/deforming_cartier_eigenforms_with_prescribed_zero_orders.md)
