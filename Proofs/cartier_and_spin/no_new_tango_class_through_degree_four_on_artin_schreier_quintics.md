# Proof by the square norm and a cubic resolvent

[Statement](../../Theorems/cartier_and_spin/no_new_tango_class_through_degree_four_on_artin_schreier_quintics.md). Scale to make the quintic monic, translate to remove its quartic term and subtract an Artin–Schreier difference to remove the cubic and constant terms. The unique wild jump is five. Riemann–Hurwitz and Deuring–Shafarevich give genus four, \(\operatorname{div}dx=6P\) and three-rank zero. The functions with poles only at \(P\) have basis \(x^iy^j\), \(i\ge0,\ 0\le j<3\), with distinct pole orders \(3i+5j\), by the smooth affine equation.

## The square norm

Write \(E=U+Vy\) with \(\deg U\le2,\ \deg V\le1\). Since \(F-xE^3\) is a cube of a function in \(L(9P)\), the quadratic coefficient of \(U\) vanishes. Indeed in \(xE^3=xU^3+xV^3(y+f)\) its cube gives the coefficient of \(x^7\). Neither \(F\) nor the cubes of \(1,x,y,x^2,xy,x^3\) can contribute to that monomial.

The norm \(U^3-UV^2+V^3 f\) is a square in \(k[x]\) by evenness of the divisor. If \(V=0\) this forces \(U\) constant, and a nonzero constant \(V\) gives the impossible degree five. Otherwise scale so \(V=x+t\), and put \(U=Bx+C\). Comparing the four leading coefficients below the leading term of the monic square gives the square root
\[
                  x^4-(t^3+\alpha)x-\beta .
\]
In degrees three and two one obtains \(B^3=B\) and \(C=Bt-r^2\), where \(r=t^3-\alpha\). In degrees one and zero the equations reduce to
\[
               r(\beta+tr)=0,\qquad -r^6+r^2t^2=\beta^2.
\]
Thus \(r=0\), which makes \(E=(x+t)(y+B)\). Among the three points over \(x=-t\), at least two are simple zeros, a contradiction.

## The degree-four case

By the [polynomial test](tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md) a new class would have degree four. Its coefficient \(a\) has irreducible polynomial
\[
           Z^4-FZ+E^3,\qquad \partial F=E^3,\quad \partial=d/dx .
\]
Here \(a\,dx\) is regular. Hence \(F\in L(18P)\), \(E\in L(8P)\) and \(E\) has even divisor by the discriminant. We just proved \(E\in k^\times\).

The discriminant is now a square, so the transitive Galois group lies in \(A_4\). It must be the Klein four group, since \(A_4\) would give an étale cyclic cubic quotient. Write the four roots as
\[
 u+v+w,\quad u-v-w,\quad -u+v-w,\quad -u-v+w
\]
using half the sums of the first root with each of the others. The group changes an even number of signs. Thus \(A=u^2\in k(X)\), and \(A\in L(12P)\). Direct comparison gives
\[
 u^2+v^2+w^2=0,\quad F=-uvw,\quad
 E^3=(u^2-v^2)^2,\quad A^3-E^3 A=F^2 .
\]
Differentiating yields \(\partial A=F\) and \(\partial^2 A=E^3\).

Write \(A=L+My+Ny^2\) with \(\deg L\le4,\deg M\le2\) and \(N\) constant. In \(\partial^2 A\) the coefficient of \(y\) is \(M''+Nf''\), so \(N=0\) by \(\deg f''=3\). Compare \(y^2\) in \((\partial A)^2=A^3-E^3 A\) to get \((M')^2=0\). Thus \(M\) is constant and \(L''-Mf''=E^3\) forces \(M=0\). Now \(A\in k(x)\) has even divisor on \(X\) since \(u\) belongs to an étale extension. Every index of \(x\) is odd, so \(A\) is a square already in \(k(x)\). Hence \(u\) is fixed. But the Klein four group negates \(u\) under a double transposition and \(uvw=-F\ne0\). This contradiction proves uniqueness. The final assertion follows from the [pair correspondence](tango_pairs_and_five_term_relations_in_characteristic_three.md).
