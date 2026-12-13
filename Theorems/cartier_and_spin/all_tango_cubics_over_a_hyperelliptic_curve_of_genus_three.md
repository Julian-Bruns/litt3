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

For \(d>0\), put \(N=u^2 A-v^2 B\). The distinct zero count of \(Th\) is twice the number of distinct roots of \(N\), plus twice the number of common roots of \(u,v\) away from \(F=0\). All polynomials here are on the indicated line. The test does not require constructing the function field of \(Z\).

## Descent for the two-and-six split

When \(d=1\) the cubic source \(Y=Z/\langle(z,w,T)\mapsto(-z,-w,-T)\rangle\) itself has a **pair** of classes. Put
\[
               g=(s+r t)z/t,\qquad S=T-g .
\]
Their difference, up to sign, pulls back to \((1+g^2+S^2)h\).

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
