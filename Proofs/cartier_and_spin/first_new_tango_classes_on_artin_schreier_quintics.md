# Proof by the small degrees and the wild triple

[Statement](../../Theorems/cartier_and_spin/first_new_tango_classes_on_artin_schreier_quintics.md). Scale to make the quintic monic, translate to remove its quartic term and subtract an Artin–Schreier difference to remove the cubic and constant terms. The unique wild jump is five. Riemann–Hurwitz and Deuring–Shafarevich give genus four, \(\operatorname{div}dx=6P\) and three-rank zero. The functions with poles only at \(P\) have basis \(x^iy^j\), \(i\ge0,\ 0\le j<3\), with distinct pole orders \(3i+5j\), by the smooth affine equation.

## The square norm

In the calculation through degree four write \(\alpha,\beta,f\) for the parameters \(a,b,F(x)\), and \(E,F\) for the auxiliary functions \(E_0,G\) in the statement. Write \(E=U+Vy\) with \(\deg U\le2,\ \deg V\le1\). Since \(F-xE^3\) is a cube of a function in \(L(9P)\), the quadratic coefficient of \(U\) vanishes. Indeed in \(xE^3=xU^3+xV^3(y+f)\) its cube gives the coefficient of \(x^7\). Neither \(F\) nor the cubes of \(1,x,y,x^2,xy,x^3\) can contribute to that monomial.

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

Write \(A=L+My+Ny^2\) with \(\deg L\le4,\deg M\le2\) and \(N\) constant. In \(\partial^2 A\) the coefficient of \(y\) is \(M''+Nf''\), so \(N=0\) by \(\deg f''=3\). Compare \(y^2\) in \((\partial A)^2=A^3-E^3 A\) to get \((M')^2=0\). Thus \(M\) is constant and \(L''-Mf''=E^3\) forces \(M=0\). Now \(A\in k(x)\) has even divisor on \(X\) since \(u\) belongs to an étale extension. Every index of \(x\) is odd, so \(A\) is a square already in \(k(x)\). Hence \(u\) is fixed. But the Klein four group negates \(u\) under a double transposition and \(uvw=-F\ne0\). This contradiction proves uniqueness.

## The degree-five boundary

If an invariant polynomial gives a class of degree five, its root \(1/c\) in the [polynomial test](tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md) defines a degree-five field over \(k(x)\), since irreducibility persists over \(k(X)\) by assumption. On its smooth curve \(M\),
\[
             1/c=x-z^3,\qquad h=c\,dx .
\]
Indeed \(dc=-c^2dx\). The polynomial splits over every completion of \(X\). Thus \(M\to\mathbf P^1\) is étale over the affine line, and over infinity all completions are trivial or the jump-five cubic. At least one is cubic, giving a triple pole \(O\) and two simple poles \(S\). Hence \(\operatorname{div}dx=6(O)-2S\) and \(M\) has genus two. The form \(h\) is regular outside \(S\) by pulling back to the compositum, unramified there over \(M\).

At a simple pole, if \(z\) is regular then \(h\) has residue \(-1\), otherwise it vanishes. The residue theorem excludes either one or two such residues. Thus \(\operatorname{div}h=S\). It follows that \(\operatorname{div}(x-z^3)=6(O)-3S\). Now \(z\) has a simple pole at \(O\) and lies in \(L(S+O)=L(S)\) by Riemann–Roch. This is impossible.

For sharpness take the [Bring curve](six_coefficients_classify_the_genus_four_curves_with_six_tango_classes.md) with its \(S_5\)-action. A 5-cycle has quotient a line with four branch points. Indeed Riemann–Hurwitz leaves only this possibility or an elliptic quotient with one branch point, impossible for a cyclic cover by Kummer theory. A generator of the order-four complement in the normalizer multiplies nonzero local Kummer exponents by a primitive unit modulo five. Thus all four exponents occur once, and the branch set is one orbit of length four under a homography of order four. Such a set is projectively equivalent to \(\mathbf P^1(\mathbf F_3)\). In fact after diagonalization it is a scalar multiple of the fourth roots of unity, and \((y-i)/(y+i)\), \(i^2=-1\), sends \(\mathbf P^1(\mathbf F_3)\) to that set up to scaling.

For \(a=b=0\), \(x^5=y^3-y\) has these four branch points with exponents \(1,1,1,2\), so the two Kummer fields are distinct. Their connected compositum is unramified over each by equality of the tame local fields. The six distinct classes of the Bring curve remain distinct by separability. This proves sharpness.

## The invariant classes on \(Y\)

Use the [elliptic calculation](../quotient_geometry/elliptic_sextics_for_artin_schreier_quintics_in_characteristic_three.md). Write \(\pi:Y\to E\) for the cyclic cubic and \(\sigma(y)=y+1\). This projection is branched exactly over the three points in \(S\), each with jump five and different exponent twelve. In particular \(g_Y=19\).

A class different from \([dx]\) has the form \([dx/c]\) with \(h=c\,dx\) regular and \(1/c=x-z^3\), by the [polynomial test](tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md). It is fixed by \(\sigma\) precisely when \(h\) descends to \(E\), since \(h=d\log(1/c)\) is its difference from \([dx]\). In that case \(z\) descends too. As before \(h\) on \(E\) can have only simple poles of residue \(-1\) along \(S\), and it vanishes at points of \(S\) where it has no pole. Hence it must have all three poles, by the residue theorem and genus one. Its zeros have orders divisible by three, by the [pair correspondence](tango_pairs_and_five_term_relations_in_characteristic_three.md) upstairs and étaleness away from \(S\). Thus
\[
          \operatorname{div}h=3(A)-S,\qquad
          \operatorname{div}c=3(A)+S-6(O).
\]
Here \(3A=T\). The identity \(dc=-c^2dx\) gives \(\operatorname{div}dc=6(A)-6(O)\). If \(2A=O\) on an ordinary curve, \(dc\) would be a cube times a nonzero invariant differential, impossible by Cartier. Conversely every \(A\) in the elliptic calculation supplies \(c=q_A/C\). The form \(h=-d\log q_A\) is regular upstairs with divisor \(3\pi^*(A)+9(\pi^{-1}S)_{\rm red}\). The class has degree six since \(q_A\) does not belong to \(k(x)\) by its divisor and the action of \(A_6\) is primitive.

## A moving class is impossible

Suppose there were a three-element orbit. The [triple construction](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#triple-construction) gives \(t\) with \(\sigma t=t+1\) after a possible sign change, \(f=t^3-t\in k(E)\), and a nonzero form \(\omega=d\log f\). This form upstairs is the trace of the three differences from \([dx]\), equivalently \((\sigma-1)^2\) applied to any one of them.

At each wild point \(\sigma-1\) raises orders of regular differentials by at least five, since \(\sigma r=r+O(r^6)\) in a uniformizer \(r\). Thus the trace has order at least ten, while a simple pole downstairs would give order nine. Hence \(\omega\) is regular on \(E\), which must be ordinary. For either choice of \(A\) write \(e=q_A^2 dx/\omega\). Its divisor is \(6(A)-6(O)\). The forms \(d\log e\) for the two choices are nonzero and opposite. Indeed the product of the two functions has divisor six times the principal divisor \((A)+(-A)-2(O)\), so is a cube. They are the two nonzero regular Cartier-fixed forms. Choose \(A\) with \(d\log e=\omega\).

At each point of \(S\) use \(s=1/x\). Since \(t-y\in k(E)\) one has \(f=F(x)+m^3-m\). Regularity and nonvanishing of \(df/f\) force \(m\) to have a double pole. Indeed order at most one leaves pole order five in \(f\), and pole order \(d>2\) gives \(\operatorname{ord}(df)\ge\min(-6,-d-1)>-3d\). Thus
\[
 f=c_0s^{-6}+s^{-5}+O(s^{-3}),\qquad
 df=(s^{-6}+O(s^{-3}))\,ds,\qquad c_0\ne0 .
\]
It follows that \(d\log(\omega/ds)=-\omega\) **at that point**. On the other hand
\[
        d\log(\omega/ds)=2d\log(q_A x)-\omega .
\]
Consequently \(d(q_A x)=0\) at all three points, since \(q_A x\) is a unit. But \(q_A x=C+q_A z^3\) and \(q_A\) has simple zeros there, forcing the degree-two function \(z\) to vanish at three distinct points. This proves completeness of the list.

## The conjugates

On the Galois closure over \(X\) label the six conjugates \(h_i=(q_i/C)dx\) of one such form. Their sum is zero since it descends to a regular Cartier-fixed form on \(X\) of three-rank zero. The classes therefore sum to zero. At infinity three values of \(h_i\) vanish and three are nonzero, according as the sheet limits to \(S\) or \(O\). Over the affine line the six different points in an elliptic fibre cannot have equal \(q_i\). At most one value is zero, and equality at a nonzero value would make \(z^3=x-C/q_i\) constant on the fibre, impossible by degree two. Thus the differences generate everywhere.

Use the coordinates \(h',t h',u h',(t^2+u^2)h',r h'\) of the [six-class theorem](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md), where \(r^3=tu(1-t^2-u^2)\). For any partition a deck transformation cycles just the first triple, so fixes \(h',u\) and sends \(t\) to \(t+1\) after choosing its direction. Hence \(r\mapsto r-u\). A linear expression for \(r\) in \(1,t,u,t^2+u^2\) would have increment in the span of \(1,t\). This contradicts independence.

## Distinct zeros

Use the ordinary row with \(T=O\) from the elliptic calculation. Write \(H=1+V,\ u=(v+B)/w\), so \(z=L(u+H)\). For two different sheets the identity
\[
           h_i-h_j=(z_i-z_j)^3(q_i q_j/C^2)\,dx
\]
shows where multiplicities occur. Over infinity, if both sheets limit to \(O\), the order is six. Indeed the completed cubic has jump five and \(z\) a simple pole, so \(z_i-z_j\) has order four and \(q_i,q_j\) each order \(-6\). If both limit to \(S\), the order is twelve. The three \(u\)-values there are distinct since any two points in one \(u\)-fibre sum to \(A\), which would put \(-A\) in \(S\), excluded by the elliptic calculation for \(-A\). Mixed pairs have order zero. The first two cases each occur on one fifth of the sheets over infinity by double transitivity.

Over finite \(x\) only pairs of distinct elliptic points with the same finite \(u\) and equal nonzero \(q\) can give zeros. In the coordinate \(u\) the two values of \(w\) satisfy
\[
 w^2-(u^2-1)w-B(1+u)=0 .
\]
This follows by substituting \(v=uw-B\), and also holds at \(-A\) by continuation. Reducing \(Vq\) by this quadratic gives coefficient of \(w\)
\[
 R_H(u)=u^4+(H-1)u^3+(2-H)u^2+(BH-H+1)u+B+H .
\]
If \(R_H\) is squarefree every such zero has order three. Indeed \(u\) is a local coordinate on the two distinct branches, and the difference of the two \(Vq\)'s is \(R_H\) times the nonzero difference in \(w\). Thus the two functions \(x=z^3+C/q\) have distinct derivatives in \(u\), so their inverse functions differ simply. For a level of degree \(d\) over \(X\) carrying the sheets, the number of distinct zeros is then
\[
      2d/5+\big(6d-18d/5\big)/3=6d/5 .
\]
Division by \(3d\) gives \(2/5\).

Finally the two choices of \(A\) use \(H,-H\) with the same \(B\). For \(\Delta(H)=\operatorname{disc}_u R_H\), expansion gives
\[
 \Delta(H)-\Delta(-H)=-BH(H^2+B-1)((B-1)H^2+1).
\]
If both vanish, writing \(W=H^2\ne1\), substitution in \(\Delta\) gives just the following possibilities:
\[
\begin{array}{c|c}
W=0 & B=1\\
 B=1-W,\ W\ne0 & W^2+W-1=0\\
 B=1-1/W,\ W\ne0 & W^3+W^2-W+1=0 .
\end{array}
\]
There are at most six pairs \((B,W)\), each allowing at most five values of \(L^2\) by the matching equation, and at most two signs of \(LH\). This excludes at most sixty of the 75 matches.
