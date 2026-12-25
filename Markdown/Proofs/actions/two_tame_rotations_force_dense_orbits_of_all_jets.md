# Proof by testing a pluricanonical form at one point

[Statement](../../Theorems/actions/two_tame_rotations_force_dense_orbits_of_all_jets.md). For a germ \(f(x)=\lambda(x+a x^2+b x^3+\cdots)\) write \(u(f)=(a,b-a^2)\). Direct composition gives
\[
 u(f\circ g)=u(g)+\operatorname{diag}(g'(0),g'(0)^2)u(f).
\]
Thus on tangent returns this is additive. Conjugation by a return of nonidentity derivative scales the entries by distinct factors. In particular a vector with both entries nonzero then generates two independent ones. For the two rotations work in \(x\). The first has zero vector. The second, conjugated from a scaling of multiplier \(\mu\) via the change \(x\mapsto y\), has vector \(((1-\mu)A,(1-\mu^2)(B-A^2))\). Commuting with the first multiplies each entry by a nonzero factor, giving the required tangent return.

Suppose there is a finite orbit of the return common covers on \(X\). Its reduced divisor \(D\) is nonempty and pulled back equally on both legs of every path from \(X\) to itself, using the component of the iterated fibre product realizing the path. This holds because every step is étale and membership in the orbit is preserved in both directions.

To contradict its existence we may work over \(\overline{\mathbf F}_p\). Indeed keep only the finitely many spans used by the two return words. Spread them out with the marked finite orbit sets, their equal pullbacks, and the points of the words. After shrinking, all maps remain finite étale, the orbit sets remain reduced of the same sizes and the third-jet determinant remains nonzero. A closed fibre gives the same data over a finite field extension.

Take the smallest \(m>0\) for which some nonzero \(m\)-canonical form \(\sigma\) has divisor \(nD\) for an integer \(n>0\). Such a multiple exists by torsion of degree-zero lines over a finite field closure. All returns preserve the germ of \(\sigma\) up to constant since two sections with the same divisor on a connected projective curve are proportional.

If \(p\mid m\), take the logarithmic derivative of the coefficient of \(\sigma\) in local canonical frames. It is an intrinsic rational differential, since the transition factors are \(p\)-th powers. It is nonzero by minimality. Indeed otherwise in a rational frame one could extract a \(p\)-th root of the form, also forcing \(p\mid n\). The differential is preserved by every return. Hence in all cases there is a nonzero meromorphic form of weight \(k\) prime to \(p\) preserved up to constant.

At the test point write the form as \(x^N(1+c x+\cdots)(dx)^k\) up to scalar. A tangent return preserves it exactly by its leading coefficient. In order one this gives \((N+2k)a=0\) for both returns, so \(N=-2k\) in the field. Comparing order two now gives
\[
                         c a+k(b-a^2)=0 .
\]
Indeed the factor from the monomial and derivative is \((x^2 f'/f^2)^k\) through order two since \(p\) is odd. Independence contradicts \(k\ne0\) in the field.

## Density for the collection

Apply the [third-jet criterion](jet_density_for_clumpless_etale_correspondences.md#the-first-three-coefficients) at the specified vertex to all return common covers there. The preceding argument excludes finite orbits there, so the tangent-orbit hypothesis holds. Failure of density would give a compatible reduction at order two to scalings or at order three to fractional linear jets.

The first reduction would give \(a=0\) on all tangent returns, the second \(b-a^2=0\), in any parameter by the composition rule. Both contradict independence. This proves density at the specified vertex, and a path to any other vertex carries density there by the two finite étale projections.
