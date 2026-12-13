# A zero trace of degree four forces a small étale quotient or many collisions

Over an algebraically closed field of characteristic \(p\ge5\), let
\[
           X\xleftarrow{f} W\xrightarrow{g}Y
\]
be finite étale maps of smooth projective connected curves. Suppose \(b=g_X-1>0,\ g_Y=2,\ \deg f=4\), so \(\deg g=4b\). Assume \(W\) is the normalization of its joint image \(R\subset X\times Y\), and
\[
        \operatorname{Tr}_f g^*:H^0(Y,K_Y)\longrightarrow H^0(X,K_X)
                       \quad\text{is zero}.
\]
This is a condition on regular differentials alone. No common quotient is assumed.

Write \(\delta=p_a(R)-g_W\), counting pairs of coincident local branches with their intersection multiplicities. Then
\[
             p\mid20b-\delta,\qquad
             \delta=0\quad\text{or}\quad\delta\ge2b .
\]
**Smooth case.** If \(\delta=0\) then \(p=5\). There is a finite étale map \(X\to D_0\) of genus \(1+4/k_0\) on the target, with \(k_0=1,2\) or \(4\). The image \(R\) is pulled back from a smooth connected curve in \(D_0\times Y\) finite étale of degrees \(4,16/k_0\) there. In characteristic three a smooth joint image with this zero trace is impossible as well.

For \(X=R_{125}:y^2=x^{125}-x\) there is [no proper hyperbolic étale quotient](../cartier_and_spin/cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md). Thus for **any genus-two target**, including Bolza, a degree-four span as above must have \(\delta\ge125\).

## The first two derivatives

Differentiate the defining section of \(R\) along \(X\) in the Frobenius frames supplied by trace zero. Let \(l\) count the zeros of its projective derivative with multiplicities. There is a second gap
\[
                 \delta-2l=0\quad\text{or}\quad\delta-2l\ge2b .
\]
The first case is exactly when the section and its first two derivatives are generically dependent. In this case every cluster in a fibre has the same size, with distinct tangents. Apart from the smooth case the following list is exhaustive as necessary conditions.

* The fibre divisors span a fixed pencil. The maps come from its [Galois quotient](../curve_arithmetic/zero_mixed_norm_reconstructs_etale_spans_over_pencils.md) and \(f\) factors into two étale doubles.
* The [quartic pencils](complete_curves_of_quartic_pencils_on_a_genus_two_curve.md) vary with three theta nodes. Then \(p=5,\ Y\simeq\{y^2=x^5-x\}\) and \(b=7d\) with \(X\) nonhyperelliptic admitting a separable map of degree \(d\) to a genus-two curve. Here \(\delta=60d\). [All such spans](../quotient_geometry/doubling_three_weights_on_the_bolza_line_in_characteristic_five.md#classification-of-the-three-node-case) are pullbacks of one Klein four cover and \(d\) is even.
* They vary with four nodes. Then \(p=5\), the two maps have a common quotient and \(f\) factors into two étale doubles. The target is an elliptic double of the [wild genus-two list](../quotient_geometry/matching_a_reduced_canonical_divisor_on_genus_two_curves.md). Let \(r\) be the order of the difference of the two elliptic branch values. The [paired elliptic maps](../quotient_geometry/two_elliptic_maps_with_two_double_fibres_and_the_same_differential.md) give the following possibilities, where \(n\) is the degree of a separable map from \(X\) to a supersingular elliptic curve.

| \(r\) | Necessary condition | \(n\) | \(\delta\) |
|---|---|---|---|
| 3 | \(3\mid b\) | \(2b/3\) or \(4b/3\) | \(20b-10n\) |
| 2 | \(4\mid b\) | \(b\) | \(10b\) |

In particular for **any genus-two target** a primitive quartic span with singular joint image satisfies \(\delta\ge2b+2l\). Over \(R_{125}\) the same holds with arbitrary monodromy unless the span comes from a fixed pencil, in which case \(\delta=1220\). Nonzero trace and other joint degrees remain open under this test.

[Proof](../../Proofs/jacobians/a_zero_trace_of_degree_four_forces_a_small_etale_quotient_or_many_collisions.md)
