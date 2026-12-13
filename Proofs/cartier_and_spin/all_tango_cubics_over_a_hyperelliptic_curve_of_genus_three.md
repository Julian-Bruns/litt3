# Proof by the two polar coefficients

[Statement](../../Theorems/cartier_and_spin/all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md). By the [cubic criterion](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction), a Tango class gives a regular fixed form \(h=d\log f\) on \(D\) and a cyclic Artin–Schreier equation on \(D\) or an étale double \(V\), anti-invariant in the latter case.

Every such \(h\) has simple zeros. A binary quadratic gives the zero divisor as two hyperelliptic fibres. Order two is impossible by Cartier. Order four is also impossible. At a finite value of \(T\), the order of \(h\) is divisible by three by the triple construction. At a pole of order \(n\), the order of \(h\) is at least \(2n-1\) and congruent to \(n\) modulo three. Order four would give \(n=1\), when \(dT\) has order \(-2\) and \(h\) has order one. Use the two distinct unbranched fibres as zero and infinity. Cartier now gives the indicated three coefficients of \(F\).

The even splits of the eight marks, modulo complements, give the 63 nontrivial doubles. Indeed the corresponding products of linear factors have even divisors on \(D\), and such a product is a square in \(k(D)\) only if it or its ratio to \(F\) is a square on the line. In the cyclic case use the trivial split.

## Polar terms

The poles of \(T\) are simple at every point over the two fibres and nowhere else, by the same orders. Consequently
\[
         f=(u z+v w)/t^3,\qquad \deg u\le6-d,\quad \deg v\le d+2.
\]
This follows by splitting under the changes of signs, using regularity off zero and infinity and the pole orders of \(z,w\) at infinity. For \(d=0\) use the even and odd parts on \(D\). Put \(D_A(u)=Au'-A'u\), and likewise for \(B\). The equation \(df=f h\) is exactly
\[
                 D_A(u)=t v,\qquad D_B(v)=t u .
\]

At zero the polar part of \(f\) must be \(a^3/t^3-a/t\) for the leading coefficient \(a\ne0\) of \(T\), because the cover is étale. Write \(a=s z(0)+j w(0)\) by taking cube roots in the leading term of \(f\). Then \(u_0=s^3 A_0,\ v_0=j^3 B_0\). Since \(h=(t/(z(0)w(0))+\cdots)dt\), comparison in \(df=f h\) gives \(a=a^3/(z(0)w(0))\) for both signs of \(w(0)\). Hence
\[
             v_0=s A_0,\qquad u_0=j B_0,\qquad
                    j=-1/s,\quad s^4=-B_0/A_0 .
\]
At infinity reverse all polynomials in the indicated degrees. The minus in \(h\) then gives leading coefficient \(r z_*+r^{-1}w_*\) in the reciprocal chart and
\[
             u_{6-d}=r^3 A_*,\qquad v_{d+2}=-r A_*,
                        \qquad r^4=-B_*/A_* .
\]
Conversely these comparisons force precisely the required polar parts under \(df=f h\). The terms of order \(-2\) vanish by differentiation. Neither leading coefficient can vanish for either sign since the two squared summands are negatives of one another and nonzero.

## Solving the equations

The condition that \(u=D_B(v)/t\) be polynomial of degree at most \(6-d\) fixes \(v_1,v_{d+1}\) as stated. For \(d=0\) the two prescriptions coincide. Require \(u_0=s^3 A_0,\ u_{6-d}=r^3 A_*\). Since
\[
        u_0=B_2 v_0-B_0 v_2,\qquad
        u_{6-d}=B_* v_d-B_{6-2d}v_{d+2},
\]
these are exactly the two tests for \(d=0,1\). For \(d=2\) they fix \(v_2\) and give the first test there.

To check the remaining equation use \(\partial=d/h\) on functions. Since \(h\) is logarithmic, \(\partial^3=\partial\) by using \(1,x,x^2\) over the cubes for \(h=dx/x\). Thus
\[
    (\partial^2-1)(v w/t^3)=\big(D_A(u)/t-v\big)w/t^3
\]
is a cube on the curve \(w^2=B\), by separability. It is odd under negation of \(w\) and has poles of order at most five over zero and infinity, nowhere else. Its cube root must have at most simple poles there. Such an odd function is \(w/t\) times a polynomial of degree at most \(d-2\). Hence for \(d<2\) the error vanishes. For \(d=2\) it suffices to check \(A_2 u_0-A_0u_2=v_0\). Expanding gives
\[
 u_2=B_0 v_4-B_4 v_0+B_3 v_1-B_1 v_3
             =sr(s+r)^3(A_0A_4-A_1 A_3)
\]
using \(F_1=F_7=0\). This gives the second test. Exchanging the two summands in the calculation of the endpoint conditions, with parameters \(-1/s,1/r\), gives the additional necessary equation.

## Connectedness and the zeros

The polar parts split the equation on all completions. A global root, if present, would have only simple poles over the two fibres. In the \(w\)-component this is impossible for \(d<2\), as just seen. For \(d=2\) the only odd functions on either elliptic curve with these poles are scalar multiples of \(z/t\) or \(w/t\). A root would require both \(s=r\) and \(-1/s=1/r\), impossible. Here projection to each component commutes with the Artin–Schreier operator, by averaging with prime-field signs.

For \(d=2\) the component on the first elliptic curve is split precisely for \(s=r\), the second for \(s=-r\). Indeed matching the poles leaves at most a constant, removable over the algebraic closure. With one component split this gives the [elliptic construction](cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md). Conversely every hyperelliptic cubic is of this kind. Its quadratic resolvent is the fibre product of the selected elliptic double and the complementary double on the line. Thus \(d=1\) never gives a hyperelliptic source. Nor can an étale cyclic cubic have hyperelliptic source by the same classification.

The divisor condition in the cubic criterion follows from \(df=f h\) and the simple zeros of \(h\), exactly as in the [sign test](two_orthogonal_evaluation_spaces_and_the_sign_test_for_tango_triples.md#signs). The differential \(Th\) is regular and fixed since \(T^3 h-Th=df\). It is a unit at the poles of \(T\). Above any zero of \(f\) exactly one point has \(T=0\), with the same order. For \(d>0\) neither zero nor infinity can be a zero of the norm numerator \(N\), including in its full degree twelve, by the noncancellation of the leading terms. At a root of \(N\) outside \(F\), two of the four points have \(f=0\) unless both coefficients vanish, when all four do. At a root in \(F\), both points vanish. This proves the count.

## Two classes on the cubic

For \(d=1\), the component \(u z/t^3\) equals \(g^3-g\) with \(g=(s+r t)z/t\). Indeed this matches the polar parts and the remaining constant is odd under negation of \(z\). Thus \(S=T-g\) satisfies \(S^3-S=v w/t^3\). Negating \(z\) while fixing \(w,S\) sends \(T\) to \(S-g\) and negates \(h\). This gives a second triple with opposite trace, disjoint from the first since both are translation orbits. Both central classes, represented by \(T\,dT\) and \((S-g)d(S-g)\), descend through simultaneous negation. Their [cross difference](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#the-six-classes) is
\((1-(S+g)^2-(S-g)^2)h=(1+S^2+g^2)h\).

## A pair interchanged by the involution

For the elliptic trace, the above coordinate \(t\) makes the involution on the line negation, since its fixed points are exactly the two fibres of zeros. Thus \(F\) is even. Rescale \(t\) so \(A=t^2+1\), rescaling \(y\) to retain \(h=t\,dt/y\). Now \(B\) is even. The two-and-six test is just
\[
          s^2=B_2=a,\quad r^2=B_4=b,\quad
          B_0=-a^2,\quad B_6=-b^2 .
\]
Here \(a+b=1\) by \(F_4=1\), and \(B=P(t^2)\). The original genus-two quotient has coordinates \(x=t^2,\ ty\), as claimed. The polynomial \(P\) is separable since its sole finite critical argument \(a/b\) gives value \(a^2/b\). Also \(P(0)\ne0\) and \(P(-1)=a-b\). Thus the hypotheses are precisely smoothness in this presentation. The derivative of the genus-two branch polynomial is \((b x^3-a)(b x+a)\), which gives the [rank assertion](../../Theorems/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md).

Here \(v=s-r t^3,\ u=(a-bt^2)v\). Write \(\alpha^3=s,\ \beta^3=r\), so \(\alpha^2+\beta^2=1\). The norm of the coefficient of the cross difference satisfies
\[
 \prod_{j\in\mathbf F_3}(1+g^2+(S+j)^2)
      =(S^3-S)^2+(1+g^2)(g^2-1)^2
      =\left(\alpha\beta\,\frac{(\alpha-\beta t)^2}{t}\right)^3 .
\]
For the last equality use \(g^3-g=u z/t^3\) and \(v^2 B-u^2 A=v^2(a^2+b^2 t^6)\). Over \(t=\alpha/\beta\) one has \(x^3=a/b\) and \(P(x)=b x^2(x+1)^2\ne0\). There are four points of \(V\), each with \(g^2=1\) and \(S^3-S=0\). The cross difference vanishes at the two points with \(S=\pm1\) over each. Its orders are divisible by three, so these exhaust the canonical degree 24 on \(Z\). This gives four distinct triple zeros on \(Y\).

For the keys, let \(t_0^3=a/b\). The triple and simple critical arguments are \(t_0,-t_0^3\), distinct exactly for \(t_0^2+1\ne0\). In that case substitute \(x=(t_0 X+t_0^3)/(X-1)\), clearing the sixth power of the denominator. The rank-one formulas give the displayed pair with \(u=t_0/(t_0^2+1)\). Conversely any allowed \(u\) gives such a \(t_0\) by a quadratic, and \(a=t_0^3/(1+t_0^3)\). In the remaining case substitute \(x=t_0+1/X\). The quadruple-root formula gives key one using \(t_0^2=-1\).
