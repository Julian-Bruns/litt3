# Proof by a first-order operator with two independent solutions

[Statement](../../Theorems/quotient_geometry/two_divisors_recover_a_separable_pencil_and_force_a_core_for_marked_roquette_covers.md). Write \(L=x^*\mathcal O(1)\), take the homogeneous sections \(a,b\) of the pencil, and put
\[
             J=ab^q-ba^q,\qquad W=a\,db-b\,da .
\]
They have the indicated divisors in \(L^{q+1}\) and \(K_X L^2\), respectively. The Wronskian assertion follows in either affine chart from the local derivative, including at wild points.

For another such pencil the two lines therefore differ by torsion of order dividing \(\gcd(q+1,2)\). Trivialize this difference on a connected finite étale cover, of degree at most two and trivial in characteristic two. Proving equality up to a constant projectivity here suffices by surjectivity. Now the corresponding \(J\)'s, and likewise the \(W\)'s, are proportional. Their divisors and the bound on the different pull back unchanged in local parameters.

In a rational line frame put
\[
                       D(c)=\frac{J\,dc-c\,dJ}{W}.
\]
The expression transforms as a \(q\)-th power because \(q+1=1\) in the field. Direct substitution gives \(D(a)=a^q,\ D(b)=b^q\). Both sections \(c\) of the other basis have \(D(c)\) a constant times \(c^q\).

On rational sections \(D\) is linear over the field of \(p\)-th powers. Its kernel consists of the multiples of the coefficient of \(J\) by that field. Thus the sections with \(D(c)\) a \(p\)-th power in the chosen frame have dimension at most two over that field. The sections \(a,b\) already span this space since their ratio is separating. Write \(c=u^p a+v^p b\). Then
\[
                 u^p=\frac{W(c,b)}{W},\qquad
                 v^p=\frac{W(a,c)}{W}.
\]
These ratios of regular sections have possible poles of orders strictly less than \(p\), so are constant. The pencils agree up to a projectivity. Surjectivity and the marked divisor force that projectivity to permute \(\mathbf P^1(\mathbf F_q)\), hence it is defined over \(\mathbf F_q\).

## Lifting and descending

On \(H\) the abscissa has index \(m\) at exactly the marked points. Composing with each étale map therefore gives identical divisors for the preceding argument. Let the second abscissa be \((a x+b)/(c x+d)\) in terms of the first. Denote the ordinates by \(y_1,y_2\). Then
\[
                     (y_2/y_1)^m=(ad-bc)/(c x+d)^{q+1}.
\]
When \(m\mid q+1\) this gives the claimed lift directly, the factor differing only by a constant. For the cover by all the roots, the Kummer classes of \(x-i\) are independent over \(\mathbf Z/m\) by their valuations at finite marked points. Every projectivity over \(\mathbf F_q\) preserves their span, the classes represented by functions with divisors supported on the marking. Thus it lifts, and the lifts may be adjusted by independent root scalars to match the two maps. All indices on this cover over the marked points are again \(m\) by tame cyclicity in the completions.

In either case take a connected Galois closure over \(Y\) of the original source. It remains finite étale over both endpoints. Every deck transformation over \(Y\) carries its map to the marked target to another with the same marking, and hence induces a unique automorphism of that target. This gives a homomorphism with image \(G\), finite since the lifts of any projectivity form a finite set. Quotienting the source by the kernel gives the stated étale span, by multiplicativity of ramification indices. The composite to the quotient by \(G\) is invariant over \(Y\).

For the cyclic curve without divisibility use the invariant function field of \(\operatorname{PGL}_2(\mathbf F_q)\) on the abscissa line instead. On the Galois closure over \(Y\) all the abscissas differ by this group, so this field is common to the original endpoints.
