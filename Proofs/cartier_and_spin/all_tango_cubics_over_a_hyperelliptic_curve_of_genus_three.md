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

## Changing coordinates in the tests

Let \(M\) have determinant \(d_0\) and \(P\circ M=kXY\). Then \(k^2=\Delta d_0^2\). The normalized octic is \((F\circ M)/(k^2 d_0^2)\). The determinant \(c\) becomes \(c/\Delta^3\). Indeed before rescaling the octic its weight is twelve by Cartier equivariance on the three differentials with numerator of degree two. The change of basis is \(d_0\operatorname{Sym}^2 M\) of determinant \(d_0^6\), and the matrix gives the **cubes** of the new Cartier coefficients. The product \(F_0F_8\) in the normalized chart is \(N_P/\Delta^6\) by the binary resultant.

For \(d=0\) work in this chart, and put \(z=F_0F_8,\ c'=F_2F_6-z,\ \lambda=-s^2r^2,\ \mu=-(1+sr)^2\). The polar test gives
\[
           \lambda^2=z,\qquad \lambda\mu=c'+z,\qquad
           (\mu-\lambda)^2+1=\mu+\lambda.
\]
Thus \(c'^2+z=\lambda(c'-z)\). Squaring gives the first filter.

### Two and six

Let \(A'=(A\circ M)/(k^2d_0^2), B'=B\circ M\), without making \(A'\) monic. In this chart use \(a=A'_2,\ l=A'_1,\ d'=A'_0,\ b_j=B'_j\). Set
\[
 r_1=b_6/a,\quad r_2=b_0/d',\quad z=r_1r_2,\quad
 R=r_2/r_1,\quad D'=b_1b_5-b_2b_4 .
\]
Then \(b_5=-r_1l,\ b_1=-r_2l=Rb_5\). Making \(A'\) monic for the polar test shows that it is equivalent to finding \(\rho=s/r\) with
\[
       \rho^4=R,\qquad b_2=\rho^2 b_4,\qquad (b_4+\rho b_5)^2=-r_1 .
\]
In fact \(r^2=a(b_4+\rho b_5)\). Multiplying \(r_1+(b_4\pm\rho b_5)^2\) over the two signs gives
\[
 0=r_1^2-r_1(b_4^2+\rho^2 b_5^2)+D'^2/R.
\]
Thus \(z+D'^2=-r_1\rho^2(b_1b_5+D')\). The binary resultant gives \(z=d_0^{12}Z\), and \(l^2=p/d_0^6\) by the middle coefficient of the substituted quadratic, so \(b_1b_5=d_0^6 Zp\). Also \(Q_{B'}=d_0 Q_B\circ M\) by differentiation. The determinant of the matrix of \(Q\) in \((X^3,Y^3)\) against \((X,Y)\) is \(-D\), so \(D'=d_0^6 D\). This proves the filter.

The same transformation of \(Q\) gives \(d_{\theta'}'=d_0^2 d_{M\theta'}\), so the two tests at a root transform by a common scalar. In the normalized chart write \(\theta'=(\rho,1)\). The two tests say \(d_{\theta'}'^2=-r_2=-r_1\rho^4\), giving \(\rho^4=R\). Now \(Q_{B'}(\theta')=0\) is precisely \(b_2=\rho^2 b_4\), and \(d_{\theta'}'=-\rho^2(b_4+\rho b_5)\). This proves both directions, including simplicity.

### Four and four

The middle coefficient of a binary quartic has weight two. For roots \(t_j\) of \(A\), the numerator \(A_2^2r_A\) is
\[
 A_4^2\sum_{j<k}(t_j-t_k)^2P(t_l)P(t_m)
\]
where \(l,m\) are the complementary indices, by expansion. Hence its weight under simultaneous substitution in \(A,P\) is six, also for a root at infinity by the polynomial identity. Dividing by the new middle coefficient squared and rescaling \(P\circ M\) to \(XY\) replaces \(r_A\) by \(r_A/\Delta\). The product \(A_2B_2\) scales in the same way after normalizing \(F\). The divisibilities are covariant as well since \(k^2 d_0^2=\Delta d_0^4\).

Write the normalized octic as \(A B/C\) with **both** quartics monic in this paragraph. Put \(R=B_0/A_0,\ M_0=A_0-A_1A_3\). Then
\[
    B_3=-A_3,\quad B_1=-R A_1,\qquad C=(1+R)M_0+A_2B_2 .
\]
For \(s=r\) the polar test reduces to \(R=1,\ B_2^2=-C\), with \(r^2=B_2/C\). For \(s=-r\) it gives \(R=1,\ A_2^2=-C\), with \(r^2=1/A_2\). These are precisely the two divisibilities, since the trace vanishes at zero and infinity.

Otherwise put \(\rho=s/r,\ x=\rho^2,\ k_0=r^2\), so \(x^2=R,\ k_0^2=-1/C\). The polar equations including the exchanged one are equivalent to
\[
  A_2 k_0(\rho-1)^2=1,\qquad C=(x-1)^2 M_0,\qquad A_2B_2=x M_0 .
\]
Indeed use the first to eliminate \(k_0\) from \(A_2 x k_0-1=-(\rho+1)^3 M_0/C\) and \(x k_0=B_2(\rho+1)^2/C\). It follows that
\[
 r_A=-M_0/A_2^2=(\rho-1)^2/(\rho+1)^2,\quad
 r_B=-R M_0/B_2^2=1/r_A,\qquad r_A+r_B+1=A_2B_2/C .
\]
Conversely let \(x=A_2B_2/M_0\), defined and nonzero by the product equation. Then \(x^2=R\), hence \(C=(x-1)^2 M_0\ne0\). The two square roots \(\rho\) of \(x\) give reciprocal values of \((\rho-1)^2/(\rho+1)^2\) with sum \(A_2B_2/C-1\). Choose the one giving \(r_A\). The first equation recovers \(k_0\) with the required square.

## Connectedness and the zeros

The polar parts split the equation on all completions. A global root, if present, would have only simple poles over the two fibres. In the \(w\)-component this is impossible for \(d<2\), as just seen. For \(d=2\) the only odd functions on either elliptic curve with these poles are scalar multiples of \(z/t\) or \(w/t\). A root would require both \(s=r\) and \(-1/s=1/r\), impossible. Here projection to each component commutes with the Artin–Schreier operator, by averaging with prime-field signs.

For \(d=2\) the component on the first elliptic curve is split precisely for \(s=r\), the second for \(s=-r\). Indeed matching the poles leaves at most a constant, removable over the algebraic closure. With one component split this gives the [elliptic construction](cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md). Conversely every hyperelliptic cubic is of this kind. Its quadratic resolvent is the fibre product of the selected elliptic double and the complementary double on the line. Thus \(d=1\) never gives a hyperelliptic source. Nor can an étale cyclic cubic have hyperelliptic source by the same classification.

The divisor condition in the cubic criterion follows from \(df=f h\) and the simple zeros of \(h\), exactly as in the [sign test](two_orthogonal_evaluation_spaces_and_the_sign_test_for_tango_triples.md#signs). The differential \(Th\) is regular and fixed since \(T^3 h-Th=df\). It is a unit at the poles of \(T\). Above any zero of \(f\) exactly one point has \(T=0\), with the same order. Neither zero nor infinity is a zero of the norm numerator \(u^2A-v^2B\), including in its full degree twelve, by noncancellation of the leading terms. At any other root outside \(F\), half the points in the fibre have \(f=0\) unless \(u=v=0\), when all do. At a root in \(F\) all points vanish. This proves the primary count.

## The two triples and their zeros

Write \(R=u z/t^3,\ L=v w/t^3\). Both Artin–Schreier equations are étale. Indeed the sign change of \(w\) gives the second étale equation with right side \(L-R\) up to sign, and one can add and subtract. Also \(d\log(L-R)=-h\). On a connected component the two triples are disjoint. Both right sides \(R+L,L-R\) give connected cubic covers by the sign change. Some deck translation moves both coordinates by nonzero constants. A shared class would then identify the two triples, contradicting their opposite nonzero traces.

The product \((R+L)(R-L)\) is a cube, giving \(n\), with nonzero constant and leading coefficients by the polar calculation. The preceding splitting proof handles \(d=2\). If both components are nonsplit, the sign involution puts their Artin–Schreier classes in opposite eigenspaces, so they are independent. In the other cases the listed roots match the polar parts. For \(d=1\) the possible constant error is odd under negation of \(z\). For \(d=0\) the coefficient of \(t^3\) in \(u\) fixes the constant equation. In each split case connectedness of the original cubic ensures that the other equation remains nonsplit.

Use the [product formulas](counting_differences_between_families_of_tango_classes_by_resultants.md) with \(i=n/t^2\). The trace has simple zeros and \(i\) has poles there. The differential \(dt/y\) identifies the pulled-back \(\mathcal O(2)\) with the canonical line of \(V\). In this frame \(W\) has coefficient \(W_0\) in the cubed frame, and the row differentials have coefficients \(E_a\). Regularity proves polynomiality and the degree bounds. For \(d>0\) in a split case \(E_0\) is a quadratic on the line. The other rows are \(E_0-t\pm tg\), exchanged by a sign change. Their common norm on the line is \((E_0-t)^2-t^2g^2\). At a root there is one choice of \(z\) unless \(tg\) vanishes off \(A\), when both work. Include one or two choices of \(w\) according as \(B\) vanishes or not. This also applies at infinity in the degree-two frame. For \(d=0\) every row polynomial is on the line itself.

In the split cases with \(d>0\), simultaneous negation sends \(T,S-g\) to their negatives, so the two central classes descend. The displayed difference follows from the cross formula. The source change from \(Y\) to the joint cover has degree two.

## A pair interchanged by the involution

For the elliptic trace, the above coordinate \(t\) makes the involution on the line negation, since its fixed points are exactly the two fibres of zeros. Thus \(F\) is even. Rescale \(t\) so \(A=t^2+1\), rescaling \(y\) to retain \(h=t\,dt/y\). Now \(B\) is even. The two-and-six test is just
\[
          s^2=B_2=a,\quad r^2=B_4=b,\quad
          B_0=-a^2,\quad B_6=-b^2 .
\]
Here \(a+b=1\) by \(F_4=1\), and \(B=P(t^2)\). The original genus-two quotient has coordinates \(x=t^2,\ ty\), as claimed. The polynomial \(P\) is separable since its sole finite critical argument \(a/b\) gives value \(a^2/b\). Also \(P(0)\ne0\) and \(P(-1)=a-b\). Thus the hypotheses are precisely smoothness in this presentation. The derivative of the genus-two branch polynomial is \((b x^3-a)(b x+a)\), which gives the [rank assertion](../../Theorems/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md).

Here \(v=s-r t^3,\ u=(a-bt^2)v\). Write \(\alpha^3=s,\ \beta^3=r\), so \(\alpha^2+\beta^2=1\). Here \(E_0=\alpha\beta(\alpha-\beta t)^2\) by substitution using \(v^2 B-u^2 A=v^2(a^2+b^2t^6)\). Over \(t=\alpha/\beta\) one has \(x^3=a/b\) and \(P(x)=b x^2(x+1)^2\ne0\). There are four points of \(V\), each with \(n=0\). The weight-two rule gives eight zeros on \(Z\), hence four distinct triple zeros on \(Y\).

For the keys, let \(t_0^3=a/b\). The triple and simple critical arguments are \(t_0,-t_0^3\), distinct exactly for \(t_0^2+1\ne0\). In that case substitute \(x=(t_0 X+t_0^3)/(X-1)\), clearing the sixth power of the denominator. The rank-one formulas give the displayed pair with \(u=t_0/(t_0^2+1)\). Conversely any allowed \(u\) gives such a \(t_0\) by a quadratic, and \(a=t_0^3/(1+t_0^3)\). In the remaining case substitute \(x=t_0+1/X\). The quadruple-root formula gives key one using \(t_0^2=-1\).
