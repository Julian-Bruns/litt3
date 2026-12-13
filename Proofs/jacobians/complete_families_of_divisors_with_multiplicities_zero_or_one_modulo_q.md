# Proof by removing the entire collision

[Statement](../../Theorems/jacobians/complete_families_of_divisors_with_multiplicities_zero_or_one_modulo_q.md)

For \(0<m<q\) the divisors must be reduced. After ordering their points, a fibre over one coordinate is complete in a product of affine punctured curves, hence finite. Thus \(w_m\le1\), and \(w_0=0\). For \(m\ge q\), adding a moving \(qP\) gives \(w_m\ge w_{m-q}+1\) by finiteness of addition.

Suppose \(w=w_m>w_{m-q}+1\). Take an irreducible family of dimension \(w\). It is generically reduced as a family of divisors. Otherwise subtract a moving \(qP\) at a collision. There are finitely many choices per divisor and the residual family is complete and satisfies the same condition, contradicting the dimension. In particular \(2\le w<m\).

On \(C^m\) take an irreducible lift of the family and sum all its translates by permutations of the factors, as a cycle \(T\). Intersect with the diagonal \(\Delta_{12}\). Every component has dimension \(w-1\) and lies in the coincidence locus of some \(q\) coordinates including \(1,2\). For any such choice \(J\), the component projects on the remaining coordinates to a complete family of dimension at most \(w_{m-q}\le w-2\). Hence if the intersection is nonempty then \(w_{m-q}=w-2\), and **each component is a product** of the whole small diagonal of those \(q\) coordinates with a cycle of dimension \(w-2\) in the other factors. In particular the cluster is generically of size exactly \(q\). With all intersection multiplicities,
\[
                     T\cdot\Delta_{12}
                      =\sum_{J\supset\{1,2\},\ |J|=q}\Delta_J\times B_J .
\]

Let \(x_i\) be the class of a point on factor \(i\), and denote degrees of zero-cycles by integrals. Put
\[
 a=\int T x_1\cdots x_w,\qquad
 c=\int T\Delta_{12} x_3\cdots x_{w+1},\qquad
 e=\int T\Delta_{12}\Delta_{13} x_4\cdots x_{w+1}.
\]
By symmetry and ampleness of \(\sum x_i\) we have \(a>0\). Since \(x_1x_2=x_1\Delta_{12}\) numerically, the diagonal intersection is nonempty. In particular \(m-w\ge q-2\). By symmetry each \(B_J\) has the same degree \(u\) against any \(w-2\) distinct point factors among its coordinates.

Write \(M=m-w\). For \(a\), none of the further \(q-2\) cluster labels can be among \(3,\ldots,w\). For \(c\), precisely one must be among \(3,\ldots,w+1\) to supply the point on the small diagonal. Thus
\[
        a=\binom M{q-2}u,\qquad
        c=(w-1)\binom{M-1}{q-3}u .
\]
For \(e\), if label \(3\) belongs to the cluster, \(\Delta_{13}\) restricts to the tangent bundle of \(C\) there. No further cluster label may be fixed. Otherwise \(\Delta_{13}\) identifies the cluster point with the third coordinate and at most one label among \(4,\ldots,w+1\) may belong to the cluster. Consequently
\[
 e=\left[(2-2g)\binom{M-1}{q-3}
        +\binom{M-1}{q-2}
        +(w-2)\binom{M-1}{q-3}\right]u .
\]

On the other hand \(e=3c-3a\). Indeed on \(C^3\) one has the **numerical** identity
\[
 \Delta_{12}\Delta_{13}=
 \Delta_{12}x_3+\Delta_{13}x_2+\Delta_{23}x_1
             -x_1x_2-x_1x_3-x_2x_3 .
\]
It holds in rational \(\ell\)-adic cohomology for \(\ell\) invertible in the field. Pair with pure Künneth classes of total degree two. For a point on one factor both sides give one. For two degree-one classes on different factors only the diagonal joining those factors contributes on the right, giving their cup product on the curve as on the left.

Dividing by \(a\) now gives
\[
        1+(w-1-2g)\frac{q-2}M
                 =3(w-1)\frac{q-2}M-3 .
\]
This is the asserted formula for a jump by two. The upper bound follows by induction, since adding \(q\) to \(m\) increases the first bound by one and the second by two.
