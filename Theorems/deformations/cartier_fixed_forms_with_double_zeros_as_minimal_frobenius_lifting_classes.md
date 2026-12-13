# Cartier-fixed forms with double zeros as minimal Frobenius lifting classes

Let \(X\) be smooth projective connected of genus \(b+1\ge2\) over an algebraically closed field of characteristic two. Write \(K\) for its canonical line, \(T=K^{-1}\). Use [marked lifts](../../Definitions/marked_curve_deformations.md) to \(W_2\) and their local Frobenius lifting classes \(\delta\in H^1(T^2)\).

If \(\delta\) is represented by simple principal parts at \(n\) points, then \(n\ge b\). **Lifts attaining equality correspond bijectively to nonzero regular Cartier-fixed forms having only double zeros.** For \(\operatorname{div}h=2A\), write \(L(h)\) for the lift. Its principal parts at \(A\) are
\[
                   \frac{1}{a_P z}\,(\partial_z)^2,\qquad
              h=(a_P z^2+O(z^4))\,dz .
\]
The correspondence commutes with finite étale pullback. Thus two such endpoint lifts admit a lift of a given étale span exactly when the two zero sets have equal inverse images.

## Four-term relations

For four distinct such forms, the sum of their lifts in the affine space over the prime field is zero exactly in one of the following disjoint cases.

1. The four rational vector fields \(1/h_i\) sum to zero.
2. The four zero sets are pairwise disjoint, \(\sum h_i=0\), and the following cubic differentials are proportional:
   \[
       d\sqrt{h_1 h_2 h_3 h_4},\qquad
               (h_1+h_2)(h_1+h_3)(h_2+h_3).
   \]
   Here \(d\) differentiates a quadratic differential in a parameter frame. The proportionality scalar is nonzero.

For the second alternative the proportionality test is equivalent to constancy of \(a_{i,P}/\prod_{j\ne i}(h_j/dz)(P)\) across the four zero sets, evaluated at zeros of \(h_i\). The four-term criterion holds unchanged in the union over étale levels.

[Proof](../../Proofs/deformations/cartier_fixed_forms_with_double_zeros_as_minimal_frobenius_lifting_classes.md)
