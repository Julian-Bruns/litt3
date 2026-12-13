# Proof by the polar parts of the reciprocal sum

[Statement](../../Theorems/deformations/the_missing_lift_and_the_klein_quartic_via_two_frobenius_pullbacks.md). Translate the affine coordinates by the missing vertex. The sum of the seven nonzero vectors is zero, so \(\delta\) is the sum of the seven Frobenius lifting classes. By the [minimal lift formula](cartier_fixed_forms_with_double_zeros_as_minimal_frobenius_lifting_classes.md) the fourth powers of their parts give \(a^{-4}z^{-4}\) at the indicated point.

The additive polynomial of the eight forms is
\[
                 S^8+\ell^4 S^4+U S^2+H S .
\]
Choose a plane of forms avoiding the vanishing one and write \(M=u^2+uv+v^2,\ W=uv(u+v)\) in a basis of the plane. For \(Q\) the product of the four forms outside it,
\[
             Q=M^2+\ell^4,\quad H=WQ,\quad U=W^2+MQ.
\]
Indeed expand the [additive root polynomial](../cartier_and_spin/a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md). Thus \(d\sqrt Q=W,\ dU=H\). At the mark the product of the other three forms in that coset has value \(W(P)\), using parameter coefficients. Hence \(W(P)^2=a W(P)\), giving \(W(P)=a\). Also \(M(P)=\ell(P)^2\).

To the fourth-order parts add the rational section \(U/H^2\) of \(T^8\). Its summand \(1/Q^2\) cancels exactly the fourth-order part since \(Q\) starts with \(a^2 z^2\) and has zero coefficient derivative. Its other summand \(M/(W^2 Q)\) gives the stated double and simple coefficients by \(dM=W\). Uniqueness follows from \(\deg T^8(2D)=-2b\). Since \(7b>2b\), the double coefficients all vanish exactly for \(\ell=0\), which is the Klein criterion.

For \(\ell=0\) the extension after two pullbacks has a saturated subline projecting to \(\mathcal O(-D)\) by the simple parts with nonzero residues. Indeed the associated rational splitting has exactly these poles relative to regular splittings. Its degree \(-7b\) exceeds the slope \(-8b\). This maximal line cannot be pulled back from an earlier instability since its projected divisor is reduced. A destabilizing line at an earlier step would remain the unique destabilizing line after pullback.

At each point \(H\) has leading coefficient \(a^3\). Thus \(H\) determines the parts and the lift by Frobenius injectivity on \(H^1(T^m)\) for \(m\ge1\), from the exact-forms sequence and negativity of \(T^m\theta\). Conversely the reduced divisor is recovered from the destabilizing projection. The simple parts determine the leading coefficients, fixing the scalar of \(H\).

## The two spans

On each Klein quartic the differential \(H\) is \((dR)^7/R^6\), by \(R=U^7/H^6\) and \(dU=H\). In the genus-two construction the two copies of the Klein curve and the two copies of the genus-two curve on the same source induce one such differential. The missing lift descends to each genus-two endpoint. Indeed pull it to a Galois refinement over that endpoint. Every deck translate gives another Klein configuration with the same \(H\), hence the same lift. Invariant marked lifts descend since isomorphisms inducing the identity on the special fibre are unique by negativity of the tangent bundle. The free deck action therefore lifts and its quotient gives the endpoint lift. Equality on the original source follows by injectivity of étale pullback on tangent cohomology, since a splitting of a negative-line extension on a Galois refinement is unique and descends.

For the clumpless span, a hypothetical lift gives compatible nonzero Frobenius lifting classes. Nonvanishing follows because a global Frobenius lift would give a regular divided differential in \(T\) with coefficient derivative one. Their extensions cannot remain semistable under all Frobenius pullbacks. Indeed the [projective trivialization argument](first_frobenius_instability_bounds_deformations_of_coreless_spans.md#strong-semistability-gives-a-core) uses only the finite field closure and the negative degree of \(T^2\). It would give a core. At an unstable step the maximal lines project to the structure sheaf with matching zero divisors by étale functoriality. They are nonempty by Frobenius injectivity. This contradicts clumplessness. Neither argument uses a large-characteristic bound on the multiplicities.
