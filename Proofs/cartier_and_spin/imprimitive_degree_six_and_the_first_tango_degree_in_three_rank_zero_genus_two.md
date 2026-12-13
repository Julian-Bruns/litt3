# Proof by the two orders of the prime steps

[Statement](../../Theorems/cartier_and_spin/imprimitive_degree_six_and_the_first_tango_degree_in_three_rank_zero_genus_two.md). A Tango degree is a multiple of three by the canonical degree. No cubic over \(X\) carries a Tango class by [cubic descent](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#cubic-descent). A solvable primitive degree would be a prime power by the regular elementary abelian minimal normal subgroup.

## Cubic first

A connected étale cubic over \(X\) is non-Galois. Its quadratic resolvent \(D\) is a hyperelliptic double of \(X\) with elliptic quotient \(E\). Its Jacobian is isogenous to \(J_X\times E\) by the two involution eigenspaces. Thus \(E\) must be ordinary and the cyclic cubic over \(D\) is uniquely the pullback of its étale isogeny, since \(D\) has three-rank one. Hence the degree-three source \(C\) is the [hyperelliptic cubic](cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md). Its three-rank is zero. Indeed the Galois closure has three-rank one by Deuring–Shafarevich over \(D\), and its unique line of fixed forms comes from \(E\) and is negated by the involution fixing \(C\).

Write the base sextic in the cubic coordinates as \((t^3+t^2+c)(t^2+a t+b)\). The [quadruple critical root](../../Theorems/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md#degenerate-critical-sets) gives
\[
       a\ne0,-1,\qquad c=-(a+1)^4/a,\qquad b=(a+1)^3/a .
\]
In the upper coordinate \(w\), put \(x=w^3\). The binary Cartier polynomial with coefficients cubed is
\[
           P=(1+a)x^2+c\big((1-a)c-a+b\big)x+a c^4 .
\]
Its discriminant is \(-(a+1)^8/a^3\). With \(U=x^3-c^3 x+c^6,\ V=x^2\), the two resultants of \(P\) with the cubed branch factors \(x^3+x^2+c^3 x+c^6\) and \(U^2+a^3 UV+b^3 V^2\) are
\[
                 (a+1)^{39}/a^{12},\qquad (a+1)^{72}/a^{24}
\]
by substitution. The [invariant root test](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md#binary-test-for-zero-remainder) therefore fails on every étale level.

If a class on a double of \(C\) is fixed it descends. Otherwise its difference from its conjugate is an anti-invariant fixed form with triple divisor. Its class modulo cubes descends to \(C\) by dividing by any anti-invariant rational function cubed. There is only one cube root of \(K_C\) since \(C\) has three-rank zero. This contradicts the preceding test.

## Double first

Now let \(D\to X\) be the double. Again \(D\) has three-rank at most one. A cubic carrying a class forces three-rank one and cannot be cyclic by [cubic descent](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#arbitrary-degrees). Its trace is the unique fixed line on \(D\), from the elliptic quotient. We first treat hyperelliptic cubic sources.

### The conic

By the [conic theorem](a_conic_explains_the_extra_triple_zeros_after_a_genus_two_double.md) only four singles are possible. Use its notation. Put \(a=A-1\ne0,\ l=a\Delta,\ k=a^2\Delta\). The genus-two branch polynomial in \(z=a(u+\Delta/u)\) is, up to scale,
\[
 (z^2-k)(z^3-z^2+b z+c_0),\qquad
 b=a(\Delta-A^2),\quad c_0=a^2(a^2\Delta+A^2+\Delta^2).
\]
Indeed \(HG/u^4\) gives the cubic in the quotient coordinate and the two fixed values give the quadratic factor. The critical root must be quadruple at \(-1\), exactly when \(kb=c_0+k=1\). These equations in \(a,l\) give
\[
 a l^2-a^2(a+1)^2l=1,\qquad
 a(a-1)^2l=a^2(a+1)^2+1/a-1 .
\]
Thus \(a\ne1\). Put \(n=a^3(a+1)^2+1-a,\ d=a^2(a-1)^2\), so \(l=n/d\), and
\[
       P_0=(a n^2-a^2(a+1)^2 n d-d^2)/(-a)=0 .
\]

For clarity the parameter reduction can be checked using just rational arithmetic modulo \(P_0\). Translating \(z\) by \(-1\) gives \(z^5+B_0 z^3+A_0\), where
\[
        A_0=k^2-1/k,\qquad B_0=1/k-k-1 .
\]
After inversion the [geometric parameter](../../Theorems/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md) satisfies \(J=j^3=(B_0 A_0^2-B_0^6)^5/A_0^{12}\). Substitution gives \(J^3+J^2+J-1=0\). Here and below the small polynomial checks are given explicitly. In SageMath the reduction is

~~~python
R.<a> = PolynomialRing(GF(3))
n, d = a^3*(a+1)^2 + 1-a, a^2*(a-1)^2
P = (a*n^2-a^2*(a+1)^2*n*d-d^2) // (-a)
k = a*n/d
A, B = k^2-1/k, 1/k-k-1
J = (B*A^2-B^6)^5/A^12
assert gcd(J.denominator(),P) == 1
assert (J^3+J^2+J-1).numerator() % P == 0
~~~

Conversely take \(a^3-a^2+1=0,\ A=a+1,\ \Delta=-a^2,\ c=a\). These satisfy the conic equation and the two conditions above, with \(j=1-a\). The selected marks are disjoint from their images. Indeed \(l,c,c-1,\Delta\) and \((\Delta-A)^2-A^2\Delta\) are nonzero. The last condition avoids a fixed root of \(H\), and exchange of roots would force \(c=1\). The conic square root \(Q_0\) has two unbranched simple roots, as can be checked by

~~~python
K.<a> = GF(27, modulus=[1,0,-1,1])
R.<w> = PolynomialRing(K)
A, c = a+1, a
B = -a^2-A^2
U, V = w^3-c*w+c^2, w^2
L, M = A*U+B*V, U-A*V
F = (w^3+w^2+c*w+c^2)*(L^3*M+L^2*M^2+c*M^4)
Q = (A+1)*w^2-c*(B+A+c*a)*w+A*c^4
assert F.degree() == 15 and F.is_squarefree()
assert Q.degree() == 2 and Q.is_squarefree() and gcd(Q(w^3),F) == 1
~~~

## Nonhyperelliptic cubic sources

Use the [genus-three cubic test](all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md). Normalize the line involution to \(t\mapsto-t\). Then \(F\) is even and \(X\) has branch polynomial \(x F(\sqrt{x})\). Its derivative must have a quadruple root away from zero and infinity. Scale \(t\) to put that root at \(x=1\), retaining \(h=t\,dt/y\). Comparing coefficients gives
\[
 F=\lambda(t^8+t^6-t^2-1)+t^4,\qquad k=1/\lambda\ne0 .
\]
Write \(F=A B,\ B=\lambda B'\), with \(A,B'\) monic. In this part \(B'\) denotes a polynomial, not a derivative. Use \(s,r\) as in the test.

### Two and six

If the two selected marks are paired by negation, the [family in the test](all_tango_cubics_over_a_hyperelliptic_curve_of_genus_three.md#a-family-over-genus-two) applies. In its notation \(a^2+b^2=0\) gives the parameter \(j=1\) by the rank-zero formula, and conversely these choices give the required distinct maximum.

Otherwise put \(A=t^2+u t+v\), \(u\ne0\). Its conjugate divides \(B'\). Comparing coefficients with \(m=u^2+v\) gives
\[
 B'=(t^2-u t+v)(t^4+(1+m)t^2-1/v^2),\quad
 m=-v^2(1+v^2)/(1+v^4),\quad k=v^2-1/v^2-m(1+m).
\]
A zero denominator in \(m\) would force a zero numerator, impossible. Write \((r/s)^2=i v,\ i^2=-1\), by the fourth powers in the test. The two endpoint equations imply
\[
     B'_4=i v B'_2 .
\]
Indeed \(B'_5=-u,\ B'_1=u/v^2\), so the terms involving these coefficients cancel on eliminating the common scale. This becomes \(1+v+m+i(1+1/v+m/v^2)=0\), or \((v+i)^4=0\) after cancellation of nonzero factors. Then \(m=k=0\), impossible.

### Four and four

Only \(z=s/r\ne\pm1\) remains, since the other sources are hyperelliptic. Write \(a=A_2,\ b=B'_2\). The two necessary equations of the cubic test give
\[
     b(z+1)^2+z^2 a(z-1)^2=0,\qquad
     k=-a^2(z-1)^4 .
\]
If one mark was selected from each pair then \(B'=A(-t)\), so \(z^4=1\) and \(a=b\ne0\), contradicting the first equation.

For two complete pairs put \(v=A_0\), so \(z^2=i/v,\ i^2=-1\). Comparing coefficients gives
\[
   a=v(v+1)/(v^2+1),\quad b=1-a,\quad k=v-1/v+ab .
\]
Here \(v^2+1=0\) would force \(v(v+1)=0\). Substituting \(v=i/z^2\) in the two necessary equations gives coprime numerators.

For one complete pair write
\[
 A=(t^2-c)(t^2-u t+v),\qquad B'=(t^2-d)(t^2+u t+v).
\]
Then \(cd=-1/v^2,\ z^4=d/c\), so \(c=i/(vz^2),\ d=i z^2/v\) for one choice of \(i^2=-1\). Comparing coefficients with \(S=c+d\) gives
\[
 S=(v^2-1)/(v^4+1),\quad k=v^2-1/v^2-S(S+1).
\]
The denominator is again forced nonzero. Substituting \(a=v-c,\ b=v-d\) in the first necessary equation gives
\[
 L=v^2=i\,\frac{(z-1)^2+z^2(z+1)^2}{(z+1)^2+z^2(z-1)^2}.
\]
The two polynomials in the fraction have no common root. Now \(S^2=-(z^4+1)^2/(Lz^4)\) and the equation for \(k\) again give coprime numerators. Both gcd checks, valid for either conjugate \(i\), are

~~~python
K.<i> = GF(9,modulus=[1,0,1])
R.<x> = PolynomialRing(K)
z = R.fraction_field()(x)
def coprime(f,g):
    return gcd(f.numerator(),g.numerator()) == 1
v = i/z^2
a = v*(v+1)/(v^2+1)
assert coprime((1-a)*(z+1)^2+z^2*a*(z-1)^2, v-1/v+a*(1-a)+a^2*(z-1)^4)
L = i*((z-1)^2+z^2*(z+1)^2)/((z+1)^2+z^2*(z-1)^2)
S = (L-1)/(L^2+1)
assert coprime(S^2+(z^4+1)^2/(L*z^4), L-1/L-S*(S+1)+(L-i/z^2)^2/L*(z-1)^4)
~~~

This exhausts the two possible orders of the steps.
