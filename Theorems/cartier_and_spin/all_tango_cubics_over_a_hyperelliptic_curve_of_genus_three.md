# All Tango cubics over a hyperelliptic curve of genus three

Let \(D\) be hyperelliptic of genus three over an algebraically closed field of characteristic three. This test finds **every** connected étale cubic over \(D\) carrying a [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md), including nonhyperelliptic sources.

Take each nonzero regular Cartier-fixed form \(h\) up to sign with simple zeros. Choose coordinates
\[
           D:y^2=F(t),\qquad h=t\,dt/y,
           \qquad F_0 F_8\ne0,\quad F_1=F_7=0,\quad F_4=1.
\]
Subscripts denote coefficients. Use every split \(F=A B\) with \(A\) monic of degree \(2d=0,2,4\), once up to exchange in the equal case. Write \(A_*,B_*\) for leading coefficients. Use \(s,r\) up to simultaneous sign with
\[
                s^4=-B_0/A_0,\qquad r^4=-B_*/A_*.
\]
There are eight choices. The following conditions are necessary and sufficient.

* **Cyclic**, \(d=0\).
  \[
               F_2=s^2(1+sr),\qquad F_6=r^2(1+sr).
  \]
* **Two and six**, \(d=1\).
  \[
               s^2=B_2+(s/r)^3 B_5,\qquad
               r^2=B_4+(r/s)^3 B_1.
  \]
* **Four and four**, \(d=2\). Put \(M=A_0 A_4-A_1 A_3\). Require
  \[
   (s+r)\big(s^2r^2-B_2(s+r)^2\big)=0,\qquad
                 A_2s^2-1=r(s+r)^3 M .
  \]
  Then also \((s-r)(1-A_2(s-r)^2)=0\). The cubic is hyperelliptic exactly for \(s=\pm r\).

## Tests before moving the zeros

Use the original coordinates \(h=P\,dt/y\), \(P=u_2 t^2+u_1t+u_0\), \(y^2=F=AB\), treating forms as binary. Put
\[
 \Delta=u_1^2-u_2u_0,\quad N_P=\operatorname{Res}(F,P),\qquad
 c=\det(F_{3i+2-j})_{0\le i,j\le2}.
\]
Both \(\Delta,N_P\) are nonzero. Rescale the factors inversely at will.

* **Cyclic.** A necessary condition is
  \[
                 \Delta^6(c^2+N_P)^2=N_P(c\Delta^3-N_P)^2.
  \]
* **Two and six.** Put \(D=B_1B_5-B_2B_4\),
  \[
           Z=\operatorname{Res}(B,P)/\operatorname{Res}(A,P),\qquad
           p=(A_2u_0+A_1u_1+A_0u_2)^2/\Delta^3.
  \]
  A necessary condition is \((Z+D^2)^2=Z(Zp+D)^2\).

  An **exact test** uses the critical quartic
  \[
   Q=-B_5X^4+B_4X^3Y-B_2XY^3+B_1Y^4 .
  \]
  Try every simple root \(\theta=(X,Y)\) with \(P(\theta)\ne0\). Write \(\theta=v_++v_-\) along the two zero directions of \(P\), and \(\nabla Q(\theta)=d_\theta(Y,-X)\). Require
  \[
                  d_\theta^2 A(v_\pm)+\Delta B(v_\pm)=0
  \]
  for both signs at one root.
* **Four and four.** A hyperelliptic source exists for this trace and split iff
  \[
             P\mid B_2^2 A+\Delta B\qquad\text{or}\qquad
             P\mid A_2^2 B+\Delta A .
  \]
  A **nonhyperelliptic** source requires \(A_2B_2\ne0\). In this case put
  \[
    r_A=\frac{A_4u_0^2+A_3u_1u_0+A_2u_2u_0+A_1u_2u_1+A_0u_2^2}{A_2}
                +\frac{(A_1A_3-A_0A_4)\Delta}{A_2^2}
  \]
  and likewise \(r_B\). The exact test is
  \[
       r_A+r_B+\Delta=A_2B_2,\qquad r_A r_B=\Delta^2 .
  \]

The [SageMath implementation](../../Proofs/cartier_and_spin/genus_three_tango_cubics.py) for doubles of genus two rechecks every candidate with the polar equations and the differential identity.

## Constructing the forms

Use \(V:z^2=A,\ w^2=B,\ y=zw\), taking \(z=1\) if \(d=0\). Choose \(v\) of degree \(d+2\) by
\[
 v_0=s A_0,\quad v_{d+2}=-r A_*,\quad
 v_1=B_1 v_0/B_0,\quad v_{d+1}=B_{7-2d} v_{d+2}/B_* .
\]
For \(d=2\) add \(v_2=(s^2-B_2)/s^3\). Set
\[
 u=(Bv'-B'v)/t,\qquad f=(u z+v w)/t^3,\qquad
                  T^3-T=f .
\]
This gives a connected étale cubic \(Z\to V\). For \(d>0\) the required cubic over \(D\) is the quotient by simultaneous negation of \(z,w,T\). For \(d=0\) it is \(Z\) itself. The differential \(T h\) **on \(Z\)** is regular Cartier-fixed with zero orders divisible by three. Its zeros are all triple iff every zero of \(f\) has order three. This suffices for \(\tau(D)=2/3\).

## Counting all differences

Put \(n^3=u^2 A-v^2 B\). The distinct zero count of \(Th\) is the number of distinct roots of \(n\), plus the number of common roots of \(u,v\) away from \(F=0\), times **one** for \(d=0\) or **two** otherwise. This also handles the other two differences within the triple by translation.

Use the simultaneous Artin–Schreier equations
\[
       g^3-g=u z/t^3,\qquad S^3-S=v w/t^3,\qquad T=S+g
\]
on a connected component over \(V\). Then \(S-g\) gives a second triple of opposite trace. For the [nine cross differences](counting_differences_between_families_of_tango_classes_by_resultants.md), use the following counts on this component. Count distinct geometric points, including infinity.

* **Neither equation splits.** This is exactly \(d=2,\ s\ne\pm r\). The component has degree nine over \(V\). Form the binary sextic
  \[
                  W_0=(t^2 n^2+u^2 A+v^2 B)/t^3.
  \]
  For each root count the points of \(V\) over it, with weight four if \(n=0\) there and one otherwise. The total is the zero count of each cross difference.
* **One equation splits.** Use the split root \(g\) on \(V\) from the table. In the last row first exchange \((u,z,A)\) with \((v,w,B)\) and negate \(n\).

  | Case | \(g\) |
  |---|---|
  | \(d=0\) | \(s/t+c+rt,\ c^3-c=u_3\) |
  | \(d=1\) | \((s+rt)z/t\) |
  | \(d=2,\ s=r\) | \(rz/t\) |
  | \(d=2,\ s=-r\) | \(r^{-1}z/t\) after exchange |

  For each \(a\in\mathbf F_3\) count the zeros on \(V\) of the section of the pulled-back \(\mathcal O(2)\)
  \[
                     E_a=(t^2-n-t^2(g+a)^2)/t .
  \]
  Give a zero weight two if \(n=0\), one otherwise. The total is the zero count of each of the three differences \((1+(g+a)^2+(S+c)^2)h\) as \(c\) varies. Only a quadratic or its norm of degree four is needed.

  For \(d>0\) the two central classes \(T\,dT\) and \((S-g)d(S-g)\) descend to the cubic \(Y\) over \(D\). Their difference pulls back to \((1+g^2+S^2)h\), so use half the \(a=0\) count on \(Y\).

## A family over genus two

For \(a+b=1,\ ab(a-b)\ne0\) put \(P(x)=-b^2 x^3+b x^2+a x-a^2\). Every
\[
                 X:\quad y^2=x(x+1)P(x)
\]
has a nonhyperelliptic finite étale level of degree six carrying a regular Cartier-fixed form with four distinct triple zeros, so \(\tau(X)=2/3\).

This is exactly the two-and-six case when \(D\) is an étale double of a genus-two curve, \(h\) comes from its elliptic quotient, and the two selected marks are interchanged by the involution on the line. The three-rank of \(X\) is one except when \(a^2+b^2=0\), when it is zero.

For the [geometric parameters](../quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md#degenerate-critical-sets), the rank-zero member has key \(1\). The rank-one keys \((I,J)\) in the family are exactly
\[
 \begin{split}
 I&=\big(u^2(1-u)(1+u)^2\big)^3,\\
 J&=(1-u)(1+u)^4(1-u-u^2-u^3)^2(1+u-u^2)^2
 \end{split}
 \qquad(u\ne0,\pm1).
\]
Thus membership takes a single polynomial gcd over the key field.

[Proof](../../Proofs/cartier_and_spin/all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md)
