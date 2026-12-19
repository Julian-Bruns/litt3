# The wild mark and its residues

## The unique quotient stack

Place the marked point at \(t=\infty\). The wild subgroup is \(C_5\), and tame inertia of order two acts by inversion by the break-three character. Over its quadratic tame subfield, with \(z^2=t^{-1}\), the local Artin–Schreier class of the degree-five extension is represented by \(c z^{-3}+b z^{-1}\), \(c\ne0\). In reduced form the even term vanishes since \(z\mapsto-z\) acts by negation on the class. Scaling \(t\) sets the cubic coefficient and translating \(t\) eliminates the linear term in \(z^{-1}\) because the binomial coefficient \(3/2\) is nonzero. Regular terms do not affect the local class. The [completed-local characterization](../../Theorems/towers/completed_local_orbifold_rigidity.md) gives uniqueness of the effective orbicurve.

On \(Y:v^3=u^5-u\), the function
\[
 t=v^2+v^{-10}=(u^{25}-u)/v^{13}
\]
is invariant under \(A_5=\operatorname{PSL}_2(\mathbf F_5)\) acting by
\[
(u,v)\longmapsto
\left(\frac{au+b}{cu+d},\,\frac{v}{(cu+d)^2}\right),
\qquad ad-bc=1.
\]
The six poles each have order ten, giving the quotient by degree. Elsewhere a stabilizer fixes \((u,1)\) up to the sign \(cu+d=\pm1\). A nonscalar matrix with this eigenvalue has its eigenline over \(\mathbf F_5\), which would give a pole. The translations on \(u\) at infinity have lower break three by \(u^5-u=v^3\), which also gives genus four. This realizes the normalized local signature.

## A necessary residue and the exclusion at exponent two

Let \(X\to\mathcal D\) be a connected scheme atlas, and \(f\) the pulled-back \(t\). At every pole one has \(f=T+T^{-5}\) with \(T\) of order two. Indeed take \(T=v^2\) in the completion at any point with \(v=0\) on \(Y\). The Galois completions over the mark are identical. Thus \(df=dT\) has simple zeros precisely at the poles of \(f\), and is everywhere regular. There are \(2g_X-2\) poles. The [reciprocal residue test](../../Theorems/primitives/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md#a-residue-obstruction-on-the-given-level) with \(q=5,\ m=2\) gives the Cartier obstruction.

For \(R_{25}\) the genus is twelve and the [Cartier ranks](../../Theorems/partners/cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md) are \(12,6,0\). All blocks have length two. This excludes the atlas, giving the asserted consequence of the [coprime genus-defect theorem](../../Theorems/monodromy/coprime_roquette_defects_bound_cored_span_degrees.md).

## Connectivity of the \(A_5\) pullback

The regular differentials of \(Y\) have basis \(dv,u\,dv,u^2\,dv,v\,dv\), by the pole orders three and five at infinity and \(\operatorname{div}(dv)=6[\infty]\). The relation \(u=u^5-v^3\) and the Cartier coefficient rule show all four are killed by Cartier. Thus \(JY\) is superspecial.

For a connected component of the \(A_5\)-torsor pulled back to \(X\) under the two connectivity hypotheses, let \(H\subseteq A_5\) be its monodromy group. The atlas then factors through \([Y/H]\), and \([A_5:H]\) divides \(20(g_X-1)\), the atlas degree by pole counting. This degree is prime to three, so a proper \(H\) is conjugate to \(C_3\), \(S_3\), or \(A_4\), the proper subgroups of \(A_5\) of order divisible by three. Each element of order three acts freely, while each involution fixes two points, by the six order-ten stabilizers and conjugacy of involutions. Thus the quotient by \(C_3\) has genus two and the other two have genus one by Hurwitz. All three groups have order prime to five, so these quotients have superspecial Jacobians.

The degree from \(X\) to the coarse quotient is prime to five since the index of each proper \(H\) uses the single factor of five in \(20(g_X-1)\). Pullback followed by norm is multiplication by this degree. Thus a positive-dimensional superspecial \(5\)-torsion group would split off \(JX[5]\), a contradiction. Hence \(H=A_5\).

For \(X=R_{5^j}\) with \(j\) even, \((5^j-3)/2\) is prime to fifteen and the [even-exponent Dieudonné periods](../../Theorems/monodromy/roquette_p_torsion_periods_separate_tame_common_quotients.md) exclude the summand. In the resulting Cartesian square the two finite étale degrees are preserved by base change.

[Statement](../../Theorems/monodromy/one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md)
