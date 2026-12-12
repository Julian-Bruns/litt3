# Proof by interchanging the two quotient lines of a rank-two bundle

[Statement](../../Theorems/cartier_and_spin/one_cubic_differential_and_two_principal_parts_recognize_bolza_covers.md). In a change \(d\tilde z=u\,dz\) the coefficient \(r\) changes to \(u^{-3}r\). The solution \(h\) changes to \(u^4h\) modulo the squared ideal. Indeed the extra derivative terms in the left side have coefficient \(4+6=0\) in the field. This proves invariance of both parts. Scaling \(w\) by \(a\) scales \(h\) by \(a^{-1}\), hence the classes by \(a^{-3},a^{-1}\). The first class cannot vanish since \(K^{-10}(2D)\simeq K^{-4}\) has no nonzero section. Pullback respects the local formulas. Pullback of \(H^1(K^{-10})\) is injective under finite étale covers by uniqueness of splittings and descent, since the negative line has no sections even upstairs.

## Eliminating the free jets

Apply the [projective-line test](prescribed_projective_line_fibres_by_two_reciprocal_principal_parts.md) with \(q=5,\ L=K,\ J=w^2,\ m=2\). The local expressions for the two classes agree exactly. The numerical equality follows from \(\deg D=3\deg K\), and \(\mathcal O(D)\simeq K^3\) supplies the root, so a positive test gives the asserted étale maps with last degree dividing 120.

Conversely the canonical pencil of \(B\) is its hyperelliptic pencil. Pulling it back by an étale map gives line \(K\), marked divisor \(2D\) and Wronskian \(w\) with divisor \(D\). The converse in the projective-line test supplies some unit jets \(h\). Rescale all by one constant so that
\[
                  r^2 h'-2rr'h\equiv r\bmod r^4 .
\]
After division by \(r\) the two lowest coefficients uniquely determine \(h\bmod z^2\), precisely as in the statement. Thus the prescribed classes pass the test.
