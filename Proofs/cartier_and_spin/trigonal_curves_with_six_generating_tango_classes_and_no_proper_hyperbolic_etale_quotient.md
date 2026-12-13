# Proof by recovering the second coordinate from a trigonal pencil

[Statement](../../Theorems/cartier_and_spin/trigonal_curves_with_six_generating_tango_classes_and_no_proper_hyperbolic_etale_quotient.md). Use \(E^3=G\), with \(G=zv^3-vz^3+(v^2-z^2)/2\). The [quadric test](all_generating_relations_of_length_six_by_curves_on_two_quadrics.md#images-missing-all-ten-points) gives the genus, parity and immersion of \(Y\to Q\), and the equation \(Az+C=BE\) on the lift.

## The branch divisor

On the finite chart \(dv=(z-v^3)h,\ dz=(v-z^3)h\) with \(h\) a unit. At \(z=v^3\) the other factor \(v-z^3\) is nonzero. Thus \(dv\) has a simple zero. There are no further ramification points, including at infinity by the chart formulas and avoidance of the corner. At such a zero of \(dv\), \(B\) cannot vanish. Otherwise differentiating \(Az+C=BE\) gives \(A\,dz=0\), impossible since \(A,B,C\) have no common zero by integrality.

The homogeneous branch equation of degree \(3n+9\) is therefore
\[
                  H=(Av^3+C)^3-B^3G(v^3,v) .
\]
Indeed it has no root at infinity by corner avoidance. At its roots \(H'=B^3(v^9-v)\ne0\). Differentiating this section is intrinsic since its degree is divisible by three. Thus
\[
           \operatorname{div}(dH)=3\operatorname{div}_0(B)
                                      +\mathbf P^1(\mathbf F_9)
\]
where the finite set denotes the reduced divisor. This recovers both summands by reduction modulo three.

## Uniqueness of \(z\) with \(v\) fixed

Put \(y=1/(z-v^3)\). Then
\[
                  y'=1+(v^9-v)y^3,\qquad y\,dv=h .
\]
Here prime denotes differentiation with respect to \(v\). The trace of \(y\) is zero since the trace of a regular differential on the line is regular. The only poles of \(y\) are simple at the ramification points. Over each branch value \(c\), take \(s^2=v-c\). The leading term \(a/s\) there satisfies \(a^2=1/(c^9-c)\) by the differential equation. Hence \(\operatorname{Tr}(y^2)\) has a simple pole of coefficient \(2/(c^9-c)\). It vanishes at infinity since \(z\) stays finite there.

For another such coordinate \(z_1\) the trace of \(y_1^2\) is consequently identical. The trace-zero space of the separable cubic has basis \(1,y\). Writing \(y_1=r y+s_0\) over \(k(v)\), the nonzero trace of \(y^2\) gives \(r^2=1\). The difference \(s_0\) has at most simple poles on ramified sheets and none elsewhere, hence no pole as a function of \(v\). It vanishes at infinity. The constant term in the differential equation now forces \(r=1\).

## Étale quotients

The [prime pencil theorem](../quotient_geometry/hyperbolic_etale_quotients_of_curves_with_a_prime_pencil_without_total_fibres.md) makes every proper hyperbolic étale quotient cyclic cubic with its group acting faithfully on \(v\). Let a generator induce \(g\). It preserves the branch divisor, hence the two recovered divisors. Preservation of the rational set puts \(g\) in \(\mathrm{PGL}_2(\mathbf F_9)\) by the images of three points.

The generator acts on \(z\) by \(g^{(3)}\), with cubed coefficients. Indeed the simultaneous change \((z,v)\mapsto(g^{(3)}z,gv)\) preserves the differential relations and the ten points. For a matrix of determinant one with bottom row \(c,d\) it multiplies \(h\) by \((c^3z+d^3)(cv+d)\), by substitution. An order-three projectivity admits such a matrix over \(\mathbf F_9\) by unipotence. Undo this change after acting by the generator and use uniqueness of \(z\).

At a fixed point \(v_0\) of \(g\) in the zero divisor of \(B\), the linear equation on the lift would give a unique \(z\), fixed by \(g^{(3)}\). It must be \(v_0^3\), giving one of the forbidden ten points. Thus all orbits in this divisor have length three. This proves \(3\mid n-1\). For a genus-four quotient Riemann–Hurwitz would require \(n=5\), excluded.

## Construction

Write \(n=2l+1\) with \(l\ge1\). Choose a monic polynomial \(N(v)\) with \(l\) distinct roots outside \(\mathbf F_9\), its root set preserved by no nontrivial order-three projectivity over \(\mathbf F_9\). This is possible by taking points from distinct orbits of the finite projective group. Choose a polynomial \(D\) of degree \(l+1\) nonzero at these roots. Use
\[
             B=N^2,\qquad A=ND,\qquad C=-N'D+NJ
\]
with \(\deg J\le l+1\).

At each root \(c\) of \(N\) all sheets meet \(z=\infty\). Put \(U=1/z,\ W=UE\) in this frame, so
\[
      A+CU=BW,\qquad W^3=\mathcal G(U,v)
                  =-v+U+v^3U^2+v^2U^3/2 .
\]
Take \(w=v-c,\ W_0^3=-c\). Then \(U_0=(BW_0-A)/C=w+O(w^2)\). Choose \(J(c)\) to make the quadratic coefficient \(-c^3\), possible since it depends affinely with nonzero slope on \(J(c)\). Thus \(\mathcal G(U_0,v)-W_0^3\) vanishes to order at least three. Substitute
\[
                 W=W_0+wT,\qquad U=U_0+(B/C)wT .
\]
After division by \(w^3\) the equation modulo \(w\) is \(T^3=a+bT\) with \(b\ne0\), since \(B/C\) has order two and \(\mathcal G_U(0,c)=1\). Hensel lifting gives three unramified branches with parameter \(v-c\).

Interpolate the prescribed values of \(J\), then add \(N\) times a general linear polynomial. This avoids all nine finite forbidden points by varying \(C\) there. The corner is avoided by the leading coefficient of \(A\).

For clarity, the equation on \(Q\) is integral. It has no \(v\)-fibre component since \(G\) on a finite fibre has nonzero quadratic term and at infinity has coefficient \(z\) in the \(v=\infty\) frame, and \(A,B,C\) never vanish together. Over the generic \(v\) it is a separable cubic in \(z\), since \(A^3+vB^3\ne0\) and \(H'\ne0\). Hence every component is invariant under the derivation, by differentiating the product. The cofactor interpolation in the quadric test applies to each component separately, so each positive degree over \(v\) is divisible by three. This proves integrality. Where \(B\ne0\) the affine or local equation on \(Q\) is smooth by the nonvanishing differential of \(G\) in local frames. At \(B=0\) immersion follows from the three branches just constructed. Thus the image passes the test and the chosen divisor excludes every proper hyperbolic étale quotient.
