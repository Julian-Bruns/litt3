# Proof by testing a pluricanonical form at one point

[Statement](../../Theorems/quotient_geometry/two_tame_rotations_force_dense_orbits_of_all_jets.md). Suppose there is a finite point orbit. Its reduced divisor \(D\) on \(X\) is nonempty and pulled back equally on both legs of every path from \(X\) to itself, using the component of the iterated fibre product realizing the path. This holds because every step is étale and membership in the orbit is preserved in both directions.

Take the smallest \(m>0\) for which some nonzero \(m\)-canonical form \(\sigma\) has divisor \(nD\) for an integer \(n>0\). Such a multiple exists by torsion of degree-zero lines over a finite field closure. All returns preserve the germ of \(\sigma\) up to constant since two sections with the same divisor on a connected projective curve are proportional.

If \(p\mid m\), take the logarithmic derivative of the coefficient of \(\sigma\) in local canonical frames. It is an intrinsic rational differential, since the transition factors are \(p\)-th powers. It is nonzero by minimality. Indeed otherwise in a rational frame one could extract a \(p\)-th root of the form, also forcing \(p\mid n\). The differential is preserved by every return. Hence in all cases there is a nonzero meromorphic form of weight \(k\) prime to \(p\) preserved up to constant.

Write \(N\) for its order at \(P\). In either parameter the rotation forces its coefficient to be a constant times the \(N\)-th power of the parameter times a unit equal to one through order two. Thus
\[
                 (y/x)^N(dy/dx)^k=1+O(x^3).
\]
Order one gives \(N=-2k\) in the field since \(A\ne0\). In order two the binomial coefficients depend only on exponents modulo \(p\) because \(p\) is odd. The condition becomes \(k(B-A^2)=0\), impossible. This proves the assertion about point orbits, also for collections.

## Density for the collection

Use the [orbit closure argument for groups of parameter changes](jet_density_for_clumpless_etale_correspondences.md). Its reduction to a subgroup and its higher-order commutator argument work for every odd prime. They show that at a first failure of density, a minimal closed invariant family has in every fibre a single coset of a subgroup of the order-\(n\) parameter group. In order one that subgroup is finite, which the rational tensor argument there excludes. At higher orders it projects bijectively on points to the preceding group, impossible for \(n\ge4\).

In order two, after a common right translation, this subgroup is the scalings. In order three it is the fractional linear jets. Indeed the calculation there with \(v(a)=a_3/a_1-(a_2/a_1)^2\) uses only \(p\ne2\) to show \(v=0\) on the translated subgroup. We do not need to recover a projective connection by multiplying by three.

At the specified point an invariant coset in order two would give a coordinate up to scaling, and in order three a coordinate modulo fractional linear substitutions. Each rotation has just one invariant class in either case, its linearizing coordinate. In normalized coordinates \(z+a z^2+b z^3\) these classes are measured by \(a\) and \(b-a^2\), respectively, on which scaling has weights one and two. The two rotations disagree in each case. This excludes the remaining orders.
