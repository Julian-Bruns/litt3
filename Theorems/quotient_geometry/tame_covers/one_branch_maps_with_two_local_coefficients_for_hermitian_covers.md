# One-branch maps with two local coefficients for Hermitian covers

Let \(q=p^e>2\) over an algebraically closed field of characteristic \(p\). Let \(X\) be smooth projective connected of genus at least two. Suppose \(q=3\) or that some finite étale level over \(X\) has a [Tango structure](../../cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md). **This includes every \(X\) in characteristic two, for every \(q\ge4\).**

On a connected finite étale \(Y\to X\) there is a function \(J\) with
\[
           (J)_\infty=q(q-1)D,\qquad
           \operatorname{div}dJ=(q-2)D,\qquad D\text{ reduced}.
\]
It branches only over infinity with different exponent \(2q(q-1)+q-2\). At each pole, in some parameter \(z\),
\[
 J=z^{q-1}+\ell^q,\qquad
 \ell=\sum_{i=0}^{q-2} r^i z^{1-q+i}+b+c z+O(z^2).
\]
On all sheets above any proper subset of the marks on a preliminary level, \(r\) can be prescribed arbitrarily.

## Local and global tests

Put \(U=b-r^{q-1},\ V=c-r^q+r^{1/q}\). Over the tame field \(T^{q-1}=J,\ T\sim z^{-q}\), the completion is
\[
                   u^q-u=T^{q+1}+U^q T^2+V^q T.
\]
Over \(J\) its isomorphism class is determined exactly by \(U\) and \(V\bmod\mathbf F_q^\times\). It is Galois exactly when \(V=0\).

On some level, obtaining **\(U=V=0\) everywhere** is necessary and sufficient for \(X\) to share a finite étale cover with the Hermitian curve \(H_q:y^q-y=x^{q+1}\). The final step over \(Y\) has degree dividing \(q(q^2-1)\). Even when the coefficients vary, [comparison of these maps](../simultaneous_frobenius_matching_with_small_relative_different.md) matches the Frobenius algebras at level \(q\) with small relative different.

For \(p=2\) one can instead use the target
\[
 S:\quad y^2+y=x^{q+1},\qquad
 J=\sum_{i=0}^{e-1} x^{(q+1)2^i-q}
\]
and the final degree is at most \(q(q-1)\). For \(q=4\) this gives \(J=x^6+x\) on the supersingular genus-two curve. In an expansion
\[
 J=z^{-12}+a z^{-8}+a^2 z^{-4}+B+z^3+C z^4+E z^6+O(z^8)
\]
the same two coefficients are \(U=E+(B+a^3)^{1/4},\ V=C^{1/4}+a+a^{1/16}\).

## Preserving the differential

For any \(q>2\) the construction works with **any given** regular exact \(\omega\ne0\) with divisor \((q-2)D\) for reduced \(D\), retaining \(dJ=\omega\) under pullback, subject only to the following exception. For \(q=4\) the [secondary class](../../cartier_and_spin/a_secondary_class_of_exact_forms_and_the_cubic_coefficient_in_characteristic_two.md) of \(\omega\) must have zero nilpotent projection. This is necessary as well. This assertion concerns the displayed expansion, before imposing \(U=V=0\).

[Proof](../../../Proofs/quotient_geometry/tame_covers/one_branch_maps_with_two_local_coefficients_for_hermitian_covers.md)
