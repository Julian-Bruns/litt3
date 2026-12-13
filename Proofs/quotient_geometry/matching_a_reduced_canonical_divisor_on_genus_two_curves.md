# From a matched pair to four equations on a sextic

[Statement](../../Theorems/quotient_geometry/matching_a_reduced_canonical_divisor_on_genus_two_curves.md). Equality of the pulled divisors is equivalent to equality of the pulled differentials after scaling, since the maps are étale. On a common source the preserving quotient for the pulled differential is the quotient of either endpoint by [étale invariance of the full relation](a_gap_for_correspondences_preserving_one_frobenius_primitive.md#finiteness-and-descent). Thus both maps to this quotient agree after identifying the quotients.

For \(m=2,\ s=2,\ q=p\), the gap leaves degree at most four, or degree twenty at \(p=5\). In the small case the quotient map is tame and the descended differential has no poles. A hyperbolic quotient forces degree one. Otherwise the quotient is elliptic and the two zeros are precisely the simple ramification points. All indices agree in a fibre, giving the stated degrees two and four. Conversely each indicated map contributes its whole normalized self-product, so the greatest available degree is the full one. On an elliptic quotient the differential line is automatic.

In the large case use the coordinate \(J\) of the gap theorem, with \(J=z^2+z^{-10}\) at both marks. The descended differential line is spanned by \(dJ\). The [wild quotient](local_actions/one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md) is unique. In particular every comparison on the list works by taking a connected component of the normalized fibre product. The completed extensions match, giving two finite étale maps.

## Normalization at the two points

The hyperelliptic involution negates the differential and hence acts on the full quotient by \(J\mapsto -J+b\). In fact \(b=0\). Negation preserves the local form, but translation by a nonzero constant cannot. To see this, write a Laurent series \(J=w+\ell^5\) with \(w\) of order two and \(\ell^5\) its polar and constant terms. The local form is equivalent to
\[
                         \ell-1/w\in (z)
\]
by the [formal reciprocal calculation](../cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md#the-boundary-calculation). Translation changes just the constant term of \(\ell\).

Take \(Y:y^2=f(x)\) with \(f\) monic of degree six. By oddness and its poles \(J=\lambda A(x)y\) with \(A\) monic of degree seven. At the positive infinity write
\[
 A y=x^{10}+\beta x^5+C+D_2 x^{-2}+D_3 x^{-3}+D_4 x^{-4}+\cdots ,
 \qquad d(A y)=\kappa\, dx/y,\quad\kappa\ne0 .
\]
This shape follows by differentiation. Translate \(x\) uniquely to remove \(\beta\). The reciprocal calculation now gives
\[
             \lambda^6=D_2^{-5},\qquad D_3=0,\qquad
             C=-(D_4/D_2)^5 .
\]
Indeed these are the comparisons of the quadratic, linear and constant terms of \(1/w\) in \(x\). The other infinity gives the same conditions by negation. Differentiating the expansion shows that \(D_3=0\) kills the coefficient of \(x^5\) in \(f\). Write
\[
                   f=x^6+a x^4+b x^3+c x^2+d x+e .
\]
Then \(D_2=-\kappa/2,\ D_4/D_2=a\) in characteristic five. This determines the polynomial
\[
                       A=\lfloor f^2/x^5\rfloor ,
\]
where the brackets take the polynomial part. Indeed \(x^{10}/y=x^{10} f^2/y^5\) and \(y^5=x^{15}(1+O(x^{-10}))\).

## The coefficient conditions

Write \(f^2=x^5 A+R\) with \(\deg R\le4\). Then \(Ay=y^5/x^5-yR/x^5\). The terms of degrees two and one must vanish, giving \(R_4=R_3=0\) with subscripts denoting coefficients. The coefficient of \(x^{-1}\) then gives \(R_1=0\). The constant term is \(a^5/2-R_2\). Hence exactly
\[
 c^2+2bd+2ae=0,\qquad cd+be=0,\qquad de=0,\qquad
 d^2+2ce=-a^5 .
\]
Conversely these equations remove all unwanted polar and constant terms. More explicitly \(A'f+Af'/2\) is constant because \(d(Ay)\) is regular also at infinity. Its value from the constant coefficient is
\[
              \kappa=bcd+ad^2+b^2e+2ace+2e^2 .
\]
If nonzero this polynomial identity itself ensures squarefreeness, and any \(\lambda\) above gives the required map.

For \(e\ne0\) scale to \(e=1\). Then \(d=b=0,\ a=2c^2\) and \(c=0\) or \(c^9=-1\). The scalar \(\kappa=4c^3+2\) never vanishes. For \(e=0\), squarefreeness requires \(d\ne0\), giving \(b=c=0,\ d^2=-a^5\). Scaling gives \(a=1,\ d=2\), with \(\kappa=4\).

The marked coordinate is determined up to scaling since the \(x^5\) coefficient of \(f\) is zero. Residual scaling in the first family identifies exactly equal values of \(c^3\). At \(c=0\) the branch set is a multiple of \(\mu_6\), projectively equivalent to \(\mathbf P^1(\mathbf F_5)\). At all other entries the Cartier matrix in the basis \(dx/y,x\,dx/y\) is diagonal with first entry zero and second entry nonzero. Indeed the four coefficients of \(f^2\) in degrees \(3,4,8,9\) vanish except in degree eight, where the value is \(a^2+2c\). Thus the marking is intrinsic and there are no further isomorphisms. In the last entry a scaling preserving the sextic has both square and fifth power one.

## The elliptic doubles

The involution of a double with this ramification must fix the two infinities individually. It acts by \(x\mapsto-x\) in the normalized coordinate and by \(y\mapsto-y\), so only the even sextics qualify. Their quotient is
\[
    U=x^{-2},\quad V=y/x^3,\quad
    V^2=1+aU+cU^2+U^3,\qquad P_\pm=(0,\pm1).
\]
In \(X=U+c/3\) the equation becomes \(V^2=X^3+1-(c/3)^3\), supersingular. The \(X\)-coordinate of the branch difference \(2P_+\) is \(c(c^3+1)\), by doubling. This vanishes for \(c=0\) or \(c^3=-1\), giving the two nonzero fixed points of the order-three rotation. Otherwise \(c^6-c^3+1=0\) and the ordinate of the difference is zero.

Conversely, an elliptic double with either indicated difference has the same marked elliptic target as one of these examples. Indeed all supersingular elliptic curves in characteristic five have \(j=0\), the order-six automorphisms act transitively on the nonzero two-torsion and negation interchanges the nonidentity fixed points of the rotation. Translate to align the first branch value. The normalized product matches both differential lines, so its preserving quotient is the same.
