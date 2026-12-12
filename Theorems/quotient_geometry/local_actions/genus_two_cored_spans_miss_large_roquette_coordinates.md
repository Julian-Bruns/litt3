# Limitations from characteristic zero and from cores

## Characteristic zero

For every smooth projective connected hyperbolic curve \(X\) over an algebraically closed field of characteristic zero, the [composition-factor group](composition_factors_give_an_etale_commensurability_invariant.md) satisfies \(\Lambda(X)=0\).

In positive characteristic every finite étale self-span lifting over a mixed-characteristic discrete valuation ring with **one common lifted target** has zero vector. The same holds for any composition of such self-spans, even with different lifts for different steps, taking arbitrary components and source refinements.

In particular no nonzero [Roquette vector](alternating_reverse_monodromy_of_roquette_self_covers.md#independent-coordinates) on any common partner can be realized in this manner. The test allows clumps and imposes no bound on the degrees. It does not assert vanishing if the two endpoint lifts of a single self-span are allowed to differ.

[Proof](../../../Proofs/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#characteristic-zero)

## The degree fifty quotient

Over \(\overline{\mathbf F}_5\), let \(\mathcal U\to\mathcal V\) be a representable finite étale map of degree fifty between effective smooth proper orbicurves with coarse projective lines. Suppose the only marks on each are a tame point of order seven and a wild point, with the following lower-group orders.

| Orbicurve | \(I_0,I_1\) | Later groups |
|---|---|---|
| \(\mathcal U\) | \(20,5\) | \(I_2=1\) |
| \(\mathcal V\) | \(1000,125\) | \(I_2=\cdots=I_6\) of order five, \(I_7=1\) |

After placing the tame marks at zero and the wild marks at infinity and choosing scales, the coarse map is
\[
 t\longmapsto t(t^7+4t^2+2)^7 .
\]
Its geometric monodromy is \(\operatorname{PSU}_3(5)\) acting on the cosets of \(A_7\). In particular degree fifty alongside these signatures cannot give a natural alternating action.

[Proof](../../../Proofs/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#the-degree-fifty-quotient)

## Permutation group bound

Let \(P\) be a primitive permutation group of degree \(d\le42000\), where \(d\) is neither a prime nor a perfect power. If any subgroup of \(P\) has any \(A_j,\ j\ge49\), as a quotient, then \(P=A_h\) or \(S_h\) on the \(k\)-subsets of an \(h\)-set, with \(h\ge j\) and \(1\le k\le3\).

This applies to composition factors of either \(P\) or its point stabilizer. The numerical cutoff includes the [genus-two atlas bound](genus_two_orbifold_bound_characteristic_five.md) in characteristic five.

[Proof](../../../Proofs/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#permutation-group-bound)

## Genus two cores

Let \(X\leftarrow Z\to Y\) be an actual finite étale span of smooth projective connected curves over \(\overline{\mathbf F}_5\), with both endpoints of genus two. Assume that their embedded function fields have nonconstant intersection. For every \(q=5^a\ge25\), both coefficients
\[
 [A_{2q}]\quad\text{and}\quad [A_{2q-1}]
\]
vanish in its [signed composition vector](composition_factors_give_an_etale_commensurability_invariant.md), regardless of the degrees on the given source.

More generally, on coordinates \([A_j]\) with \(j\ge49\), this vector lies in the span of the projections of \([A_d]-[A_{d-1}]\) with \(d\ge56\) an integral ratio of two possible genus-two atlas degrees. The numerical set is given in the proof.

Consequently any chain of cored spans through genus-two endpoints, interspersed with [self-spans lifting with a common target](#characteristic-zero), still misses these two coordinates on every component. If \(X\) has a common finite étale cover with \(R_q\), transporting the [degree-\(2q\) return](alternating_reverse_monodromy_of_roquette_self_covers.md#independent-coordinates) to \(X\) necessarily gives a coreless self-span. This applies unconditionally to Bolza for \(q=25\). This conclusion concerns the transported return. It does not assert that a connecting span to \(R_q\) must itself be coreless.

[Proof](../../../Proofs/quotient_geometry/local_actions/genus_two_cored_spans_miss_large_roquette_coordinates.md#genus-two-cores)
