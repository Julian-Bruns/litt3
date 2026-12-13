# Proof by the first two breaks and conjugation of vector fields

[Statement](../../Theorems/quotient_geometry/two_initial_breaks_force_dense_jet_orbits_in_characteristic_two.md). Suppose some point has finite orbit. On the curve carrying the two germs the intersection with that orbit is a nonempty finite set. A positive canonical power has a form with divisor a multiple of this set by torsion of degree-zero line bundles. Take the smallest such power. Every return preserves this form up to scalar because its pullbacks along the path have equal divisors. If the power is even, the logarithmic derivative of the coefficient gives a nonzero invariant meromorphic differential, since a zero derivative would permit taking a square root. Thus we have a preserved meromorphic form of odd weight \(k\).

At the specified point let its order be \(N\), possibly negative or zero. Each germ has linear coefficient one, so the scalar is one. Comparing the first relative coefficient under the first germ gives \(Na=0\). Comparing the second under the second germ gives \((N+k)b=0\). This is impossible.

## Jet groups

Use the [smooth reductions and scalar normalization](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md). Each higher projection of the orbit groups is an isomorphism or has the full additive kernel. The two tangent returns force full kernels in degrees two and three by their breaks.

For the general even-genus assertion the first positive derivative exponent is two by the canonical degree bound. Hence some group element has nonzero cubic term. Moving the centre by a square-zero element forces a free quadratic term. If the degree-three projection has trivial kernel, scalar conjugation on multiplier-one jets gives a graph \(c=\lambda b^2\) for the quadratic and cubic coefficients \(b,c\), with \(\lambda\ne0\). Translate the centre by \(e\), \(e^4=0\), as allowed by the same reduction theorem. The new coefficients in degrees one through three are \(1+c e^2,b+c e,c\). Hence \(c(1+c e^2)=\lambda(b+c e)^2\), forcing \(\lambda=1\). This is exactly the fractional linear subgroup.

Now let \(n\ge4\) be the first failure after order three. The Lie algebra of the normalized group in order \(n\) must contain each vector field \(z^i\partial_z\) for \(1\le i<n\), with zero top coefficient, by the isomorphic projection and distinct scalar weights. It cannot contain a vector with nonzero top coefficient. Conjugate by a lift of the substitution \(g\) below. On vector fields use the action \(z^i\mapsto g^i/g'\). The unknown top term of \(g\) cannot affect degree \(n\) for the chosen \(i\).

| Order | \(i\) | \(g\) below order \(n\) |
|---|---|---|
| \(n\) even | \(n-1\) | \(z+z^2\) |
| \(n\equiv1\bmod4\) | \(n-2\) | \(z+z^2\) |
| \(n\equiv3\bmod4\) | \(n-4\) | \(z+z^3\) |

In the first two rows the top coefficient is \(i\) or \(\binom i2\), respectively, hence one. In the last row \(g^i/g'=z^i(1+z^2)^{i-1}\), with top coefficient \(\binom{i-1}2=1\) in the field. This contradiction proves the density assertion.

## Uniformity

The break-two germ has infinite order. Squaring a series beginning with \(z+b z^m\) for odd \(m>1\) gives first correction \(b^2 z^{2m-1}\), again of odd degree. Use the [connected iterates and uniform decay](uniformly_small_fibre_intersections_from_one_infinite_return.md) for this return.

For clarity, the transfer from two pointed generators in the [bounded relations argument](pointed_etale_words_of_unbounded_generic_jet_evaluation_rank.md) and [uniform avoidance proof](uniform_avoidance_of_jet_equations_on_every_fibre_in_odd_characteristic.md) needs two inputs about those generators. First their return germs must force density even after any finite étale change, taking the components through prescribed lifts of that point. This holds by the first part since the germs are unchanged. Thus the rational Grassmannian of a hypothetical generic relation on all pointed words is constant, impossible by the identity word. Second an infinite tangent return must supply the connected powers, with a subsequence tending to the identity on every jet. The return just used has this property by taking powers of two.

The remaining steps in those proofs are characteristic independent. Over a fixed finite field the pole bound on minors leaves finitely many possible generic rank relations. Avoid their product with a pointed word and prepend large powers tending to the identity, retaining generic rank and stabilizing the number of components. Semilinear transitivity applied to products of tests bounds the bad fraction on general fibres. Uniform decay outside the finite exceptional set followed by the small-fibre-intersection construction handles every fibre. Pulling norms of the tests through finite étale bridges then gives the stated ordered-pair assertion.
