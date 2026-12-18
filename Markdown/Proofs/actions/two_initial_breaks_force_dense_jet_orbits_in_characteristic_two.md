# Proof by the first two breaks and conjugation of vector fields

[Statement](../../Theorems/actions/two_initial_breaks_force_dense_jet_orbits_in_characteristic_two.md). Suppose there is a nonempty finite set on the curve carrying the two germs, invariant under all return spans on this curve. A finite orbit anywhere in the collection would give such a set by connectedness. A positive canonical power has a form with divisor a multiple of this set by torsion of degree-zero line bundles. Take the smallest such power. Every return preserves this form up to scalar because its pullbacks along the path have equal divisors. If the power is even, the logarithmic derivative of the coefficient gives a nonzero invariant meromorphic differential, since a zero derivative would permit taking a square root. Thus we have a preserved meromorphic form of odd weight \(k\).

At the specified point let its order be \(N\), possibly negative or zero. Each germ has linear coefficient one, so the scalar is one. Comparing the first relative coefficient under the first germ gives \(Na=0\). Comparing the second under the second germ gives \((N+k)b=0\). This is impossible.

## Jet groups

Use the [free-degree rules and characteristic-two exception](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#free-degrees). A cubic break gives an element of the kernel at degree three by expressing the return in a frame of \(Z_3\) at the point. In particular three is free and then so is two since \(\binom32\) is odd. For a collection one can apply the theorem at the chosen vertex to all return spans there. The finite-orbit argument above excludes any finite orbit of these returns, and transport along a path to any other vertex carries density there by the two finite étale projections.

In general a free cubic term forces \(D=2\), i.e. \(h=1\). Conversely when \(D=2\), degree two is free and either three is free or \(H_3\) is exactly the fractional linear subgroup. By the [canonical quotient](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#canonical-quotient) and [passage from a reduction to charts](the_first_free_jet_determines_all_orbit_closures_without_an_affine_connection.md#from-a-reduction-to-charts), the latter alternative is equivalent to a unique compatible projective structure over fourth powers. At an even-genus vertex the degree bound \(2\mid D\mid 2g-2\) gives \(D=2\).

Suppose degree three is free and let \(n\ge4\) be the first failure of density. Every positive multiple of \(D=2\) is free, so \(n\) is odd. The Lie algebra of the normalized group in order \(n\) must contain each vector field \(z^i\partial_z\) for \(1\le i<n\), with zero top coefficient, by the isomorphic projection and distinct scalar weights. It cannot contain a vector with nonzero top coefficient. Conjugate by a lift of the substitution \(g\) below. On vector fields use the action \(z^i\mapsto g^i/g'\). The unknown top term of \(g\) cannot affect degree \(n\) for the chosen \(i\).

| Order | \(i\) | \(g\) below order \(n\) |
|---|---|---|
| \(n\equiv1\bmod4\) | \(n-2\) | \(z+z^2\) |
| \(n\equiv3\bmod4\) | \(n-4\) | \(z+z^3\) |

In the first row the top coefficient is \(\binom i2=1\) in the field. In the second row \(g^i/g'=z^i(1+z^2)^{i-1}\), with top coefficient \(\binom{i-1}2=1\) in the field. This contradiction proves the density assertion.

## Uniformity

The break-two germ has infinite order. Squaring a series beginning with \(z+b z^m\) for odd \(m>1\) gives first correction \(b^2 z^{2m-1}\), again of odd degree. Use the [connected iterates and uniform decay](uniformly_small_fibre_intersections_from_one_infinite_return.md) for this return.

For clarity, the transfer from two pointed generators in the [bounded relations argument](pointed_etale_words_of_unbounded_generic_jet_evaluation_rank.md) and [uniform avoidance proof](uniform_avoidance_of_jet_equations_on_every_fibre_in_odd_characteristic.md) needs two inputs about those generators. First their return germs must force density even after any finite étale change, taking the components through prescribed lifts of that point. This holds by the first part since the germs are unchanged. Thus the rational Grassmannian of a hypothetical generic relation on all pointed words is constant, impossible by the identity word. Second an infinite tangent return must supply the connected powers, with a subsequence tending to the identity on every jet. The return just used has this property by taking powers of two.

The remaining steps in those proofs are characteristic independent. Over a fixed finite field the pole bound on minors leaves finitely many possible generic rank relations. Avoid their product with a pointed word and prepend large powers tending to the identity, retaining generic rank and stabilizing the number of components. Semilinear transitivity applied to products of tests bounds the bad fraction on general fibres. Uniform decay outside the finite exceptional set followed by the small-fibre-intersection construction handles every fibre. Pulling norms of the tests through finite étale bridges then gives the stated ordered-pair assertion.
