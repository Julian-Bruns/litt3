# Proof by testing a pluricanonical form at one point

[Statement](../../Theorems/actions/two_tame_rotations_force_dense_orbits_of_all_jets.md). Suppose there is a finite orbit of the return spans on \(X\). Its reduced divisor \(D\) is nonempty and pulled back equally on both legs of every path from \(X\) to itself, using the component of the iterated fibre product realizing the path. This holds because every step is étale and membership in the orbit is preserved in both directions.

Take the smallest \(m>0\) for which some nonzero \(m\)-canonical form \(\sigma\) has divisor \(nD\) for an integer \(n>0\). Such a multiple exists by torsion of degree-zero lines over a finite field closure. All returns preserve the germ of \(\sigma\) up to constant since two sections with the same divisor on a connected projective curve are proportional.

If \(p\mid m\), take the logarithmic derivative of the coefficient of \(\sigma\) in local canonical frames. It is an intrinsic rational differential, since the transition factors are \(p\)-th powers. It is nonzero by minimality. Indeed otherwise in a rational frame one could extract a \(p\)-th root of the form, also forcing \(p\mid n\). The differential is preserved by every return. Hence in all cases there is a nonzero meromorphic form of weight \(k\) prime to \(p\) preserved up to constant.

Write \(N\) for its order at \(P\). In either parameter the rotation forces its coefficient to be a constant times the \(N\)-th power of the parameter times a unit equal to one through order two. Thus
\[
                 (y/x)^N(dy/dx)^k=1+O(x^3).
\]
Order one gives \(N=-2k\) in the field since \(A\ne0\). In order two the binomial coefficients depend only on exponents modulo \(p\) because \(p\) is odd. The condition becomes \(k(B-A^2)=0\), impossible. This proves the assertion about point orbits, also for collections.

## Density for the collection

Apply the [third-jet criterion](jet_density_for_clumpless_etale_correspondences.md#the-first-three-coefficients) at the specified vertex to all return spans there. The preceding argument excludes finite orbits there, so the tangent-orbit hypothesis holds. Failure of density would give a compatible reduction at order two to scalings or at order three to fractional linear jets.

In a linearizing coordinate each rotation fixes exactly one class of either kind. Indeed for coordinates normalized as \(z+a z^2+b z^3\), the classes are measured by \(a\) and \(b-a^2\), respectively. A rotation acts with weights one and two, and its order exceeds two. Our two rotations disagree in each class by the two tests. This proves density at the specified vertex, and a path to any other vertex carries density there by the two finite étale projections.
