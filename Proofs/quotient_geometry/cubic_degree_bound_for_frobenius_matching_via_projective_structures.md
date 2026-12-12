# Proof by a four-dimensional incidence variety

[Statement](../../Theorems/quotient_geometry/cubic_degree_bound_for_frobenius_matching_via_projective_structures.md). Identify twists as abstract schemes over the perfect field, keeping track of the Frobenius maps. Use a level-\(e\) structure on each curve, in odd characteristic supplied by [the starting orbit argument](tame_covers/triple_ramification_by_elementary_modifications_in_characteristic_two.md#starting-orbit). It gives rank-two bundles \(E_X,E_Y\) on the \(e\)-th twists. In characteristic two use the even-degree hypothesis. Normalize to trivial determinant using even degree and divisibility of the degree-zero Picard group. The local frames \(b,bt\) give after pullback a line quotient by evaluation, with everywhere nonzero first derivative of the corresponding projective coordinate \(t\). Consequently
\[
 0\to\theta_X\to (F_X^e)^*E_X\to\theta_X^{-1}\to0,\qquad
 \theta_X^2=\omega_X .
\]
The derivative identifies the kernel with the quotient tensored by \(\omega_X\). The analogous sequence holds on \(Y\). Both bundles on the twists are stable. Any line of nonnegative degree pulled back into the middle term would have to lie in the kernel, hence equal it for a subbundle. But the kernel is not horizontal, by the derivative test.

## Incidence and boundary

On \(S=X^{(e)}\times Y^{(e)}\) take the bundle \(P\) of lines in \(E_X\boxtimes E_Y\), with hyperplane class \(H\). Write \(T\) additively for the sum of the two theta classes transported to their respective twists. Evaluating the \(q\)-th power of the universal tensor by the two line quotients gives a hypersurface
\[
 Z\ \sim\ qH-T.
\]
Concretely in frames with projective parameters \(x,y\) the equation is
\[
 A^q+B^q x^q+C^q y^q+D^q x^q y^q=0 ,
\]
where \(x^q,y^q\) are parameters **on the twists** and \(A,B,C,D\) are the fibre coordinates. Equivalently use absolute Frobenius to power the tensor and identify the resulting bundles with the transported pullback sequences. On \(AD-BC\ne0\) the two base derivatives are nonzero. This open part of \(Z\) is smooth over either endpoint of relative dimension three, with vertical tangent the entire tangent to the projective fibre of \(P\). The hypersurface has a single reduced generic component since over every geometric base point the reduced fibre is a hyperplane and the invertible locus there is dense.

Put \(L=m(qH+T)\), where \(m=p\) in odd characteristic and \(m=8\) in characteristic two. It is globally generated on \(P\). Further Frobenius pullback of power \(m\) splits each displayed extension since \(H^1(\omega^m)=0\). Thus after raising the four tensor coordinates to the power \(mq\), the linear functionals on the resulting split bundle twisted by \(mT\) have four line summands, the external products of a choice from \(\mathcal O,\omega_X^m\) with a choice from \(\mathcal O,\omega_Y^m\). All are generated. Evaluation gives the asserted sections.

On the determinant-zero part of \(Z\), the tensor is decomposable and one of the two \(q\)-powered lines lies in the kernel of evaluation. Suppose it is the first. In the preceding split coordinates only the kernel summand for the first line can contribute, and the twist on that side cancels. Hence the projective values of these generating sections depend only on the second base point and the second projective line, a space of dimension two. The same holds on interchanging the factors. Three general sections from this system have no common zero there. Avoidance is open by properness, so three general sections from the full system also avoid the boundary.

## Separability and degree

The full system separates first jets in the projective fibres away from the boundary. In odd characteristic multiply linear forms twisted by \(pT\) by the determinant to power \((pq-1)/2\). The determinant is a section of \(2H\). The required linear forms are generated in every fibre since \(E_X^\vee\otimes\theta_X^p\) and its counterpart on \(Y\) are globally generated. At a point \(P_0\) the obstruction is dual to sections of \(E_X\otimes\theta_X^{2-p}(P_0)\), stable of slope at most zero.

In characteristic two take products of two linear forms each twisted by \(4T\), then multiply by the determinant to power \((8q-2)/2\). The same slope argument gives arbitrary quadratic forms on each projective fibre before this determinant factor. These separate first jets also in characteristic two.

Thus the three sections cut a pure curve in \(Z\), generically transverse to the projections on every component. Indeed global generation gives the expected dimension bound, and at any fixed point of the invertible locus vanishing costs three conditions while dependent vertical derivatives cost one more. The exceptional points on a general intersection are at most finite. Nonemptiness and total degrees follow from the cycle
\[
 [Z]L^3=m^3(qH-T)(qH+T)^3 .
\]
Over a fixed first base point \(H^3\) pushes forward to one and \(H^4\) to zero by trivial determinant. The resulting degree is \(2m^3 q^3 b\), and similarly \(2m^3 q^3 a\) for the other projection.

Normalize any component and untwist by \(e\). The parameters downstairs now pull back to \(x,y\), with the displayed incidence relation in the statement. At every point the nonzero determinant makes the denominators of the projectivity and its inverse units in finite local coordinates. Thus either parameter generates the same algebra over local \(q\)-th powers as the other, by local inversion or completion. The rational orbit assertion follows from the same matrix.
