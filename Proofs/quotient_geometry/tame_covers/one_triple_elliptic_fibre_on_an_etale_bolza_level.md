# The Hermitian sextic has a Klein-group triangle quotient

Let \(K:X^3Y+Y^3Z+Z^3X=0\). The canonical plane action of \(G=\operatorname{PSL}_2(\mathbf F_7)\) on \(K\) is faithful of order 168 in characteristic five. Its quotient has orders \(2,3,7\), since its quotient has positive orbifold canonical degree \(4/168=1/42\), attained only by a genus-zero quotient of signature \((2,3,7)\) (enumerate ordered indices with reciprocal sum \(41/42\)). The Hessian determinant of the quartic, divided by \(-54\), is
\[
 XY^5+YZ^5+ZX^5-5X^2Y^2Z^2.
\]
This is a direct determinant calculation; see also [Elkies, *The Klein quartic in number theory*](https://dash.harvard.edu/bitstream/handle/1/2920120/Elkies%20-%20The%20Klein%20Quartic.pdf?isAllowed=y&sequence=2).

The last term vanishes in our characteristic. The partial derivatives of the remaining form are \(Y^5,Z^5,X^5\), so the sextic \(H\) is smooth of genus ten. In a Fourier eigenbasis for cyclic permutation of the three coordinates, only the monomials \(U_i^5U_j\) occur, since taking fifth powers is additive. Invariance under the permutation requires \(5i+j\equiv0\bmod3\), or \(j=i\). All three coefficients are nonzero by smoothness. Rescaling the coordinates thus identifies \(H\) with the Fermat sextic.

Hessians are covariant under projective change of coordinates, so the same group \(G\) acts on \(H\). The action remains faithful: the fixed locus of any nonidentity projectivity cannot contain a smooth plane sextic. It is tame, hence every point stabilizer is cyclic of order \(2,3,4\) or \(7\), the possible nontrivial element orders in \(G\). The quotient has orbifold canonical degree \(18/168=3/28\). Positive coarse genus is impossible: genus one with a cone has degree at least \(1/2\), and higher genus has degree at least two. Four or more cones on a rational line have positive degree at least \(1/6\), since four twos give degree zero. The unique triple from the allowed orders satisfying \(1-\sum 1/e_i=3/28\) is \((2,4,7)\). This also derives the needed instance of the Hermitian quotient without a genus-spectrum assumption. [Montanucci–Zini, §4.3, for the general unitary subgroup calculation](https://arxiv.org/abs/1804.03398).

## Two maps from one triangle

The orbicurve \((2,7,7)\) maps étale of degree two to \((2,4,7)\) by the symmetry interchanging its two order-seven points. The remaining marked point is fixed and gives order four; the other fixed point gives order two. It also maps étale of degree nine to \((2,3,7)\). Here is the latter map with target orders \(7,2,3\) at \(0,1,\infty\), respectively. Choose \(a^2+a+2=0\) and reduce the following fraction modulo five:
\[
 \frac{27t(t-1)(49t-31-13a)^7}
 {49\bigl(7203t^3+(9947a-5831)t^2-(9947a+2009)t+275-87a\bigr)^3}.
\]
The numerator and denominator are coprime and both have degree nine. The profiles of the three fibres are \((7,1,1),(2,2,2,2,1),(3,3,3)\). These tame indices account for the whole different of degree sixteen, and the three residual cone orders are precisely \(7,7,2\). The formula is from [Vidūnas, equation (68)](https://www.jstage.jst.go.jp/article/fesi/52/2/52_2_139/_pdf). The [Sage checker](../../../scripts/arithmetic/klein_hessian_triangle_atlas.py) verifies the reduced fibres, Hessian determinant, diagonalization and signature arithmetic.

In fact the two pulled-back \(G\)-covers of \(\mathcal R=(2,7,7)\) coincide as unlabelled covers. Pullback of \(H\) is connected since a subgroup of \(G\) of index dividing two must be all of \(G\). For the pullback of \(K\) the index divides both nine and 168, hence is one or three, and simplicity of \(G\) excludes index three. The index divisibility follows from the action of the triangle fundamental group on the cosets defining the intermediate cover. Both pullbacks are consequently connected \(G\)-covers of the same marked triangle with full inertia.

There is at most one such cover up to isomorphism over \(\mathcal R\) and relabelling \(G\). Since five is prime to 168, the geometric prime-to-five triangle fundamental group has the usual three-generator product-one presentation in the prime-to-five category, by tame specialization. For an ordered generating triple of orders \(7,7,2\) in \(G\), the first two elements have different fixed points on \(\mathbf P^1(\mathbf F_7)\): unipotents with the same fixed point cannot have product of order two. Conjugate by \(\mathrm{PGL}_2(\mathbf F_7)\) to put these points at infinity and zero. Use the unique lifts of trace two and then a diagonal projectivity to write their matrices as
\[
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad V=\begin{pmatrix}1&0\\c&1\end{pmatrix}.
\]
The product has projective order two precisely when its trace \(2+c\) vanishes. Thus \(c=-2\), and the third element is determined. Projective conjugations induce automorphisms of \(G\). This proves uniqueness for either geometric labelling of the two order-seven marks. Here the standard prime-to-characteristic presentation applies because the deck order 168 is prime to five.

Identify the pullbacks and call the resulting curve \(W\). It is étale of degree two over \(H\) and nine over \(K\); its genus is nineteen. Since the genus minus one on any common cover is divisible by both nine and two, this attains the smallest possible genus. The [free plane quotient](free_tame_abelian_actions_on_smooth_plane_curves.md) identifies the order-nine quotient of the Fermat sextic with Bolza. Its composition with the double above gives the claimed étale map of degree eighteen.

## Rotation on symmetric Ciani quartics

Take \(C_\lambda\) in the symmetric family of the statement, smooth precisely for \(\lambda\notin\{-2,-1,2\}\). Put \(x=a+b+c,\ y=a+\zeta b+\zeta^2c,\ z=a+\zeta^2b+\zeta c\). The rotation is diagonal in these coordinates and the equation becomes
\[
 A a^4+B a^2bc+C a(b^3+c^3)+D b^2c^2=0,\quad
 (A,B,C,D)=(3\lambda+3,1,4\lambda+2,4\lambda+3).
\]
The two fixed points are \(a=c=0\) and \(a=b=0\); \(A\ne0\) excludes the third eigenpoint. Their quotient \(E\) has genus one by tame Hurwitz. On \(a\ne0\) write \(v=bc/a^2,\ w=C(b^3-c^3)/a^3\). The quotient equation is
\[
 w^2=F(v)=(A+Bv+Dv^2)^2-4C^2v^3 .
\]
Indeed the sum and difference determine \(b^3/a^3,c^3/a^3\), leaving precisely the rotation. At the fixed points \(a/b\) or \(a/c\) vanishes to order two by the quartic equation, and \(v\) has pole order three on the original curve. Their images are the two distinct infinities \(P_\pm\) of the quartic model.

Their difference has order two if and only if \(F(v)=q(v)^2+d\) for some quadratic \(q\) and \(d\ne0\). Such an identity gives the divisor \(2P_+-2P_-\), up to sign, from the unit \(w-q(v)\). Conversely a function with that divisor is regular off infinity, so is \(a(v)+b(v)w\). It has pole order at most two at both infinities, and its conjugate under \(w\mapsto-w\) has the same bound. Adding and subtracting gives \(\deg a\le2,\ \deg b\le0\). The norm is a nonzero constant and \(b\ne0\), proving the criterion.

Choose \(q=Dv^2+ev+f\), matching the two leading lower coefficients of \(F\). This forces \(e=[v^3]F/(2D)\), \(f=([v^2]F-e^2)/(2D)\). In \(\mathbf F_5(\lambda)\) the coefficient of \(v\) in the residual has numerator proportional to
\[
 (\lambda+1)(\lambda-2)^2(\lambda^2+3\lambda+18)
\]
and denominator a power of \(\lambda+2\). On the smooth surviving locus one obtains the identity
\[
 F(v)=(Dv^2+2v+4\lambda+4)^2+2\lambda+4 .
\]
The quartic is squarefree and its binary invariant \(12F_4F_0-3F_3F_1+F_2^2\) is zero, where \(F_i=[v^i]F\). Thus \(j(E)=0\). The Ciani model at these two parameters is Klein in characteristic five; in the normalization \(x^4+y^4+z^4=(a+1)\sum x^2y^2\) this is \(a^2-a+16=0\). [Meagher and Top, §4(5)](https://home.mathematik.uni-freiburg.de/arithgeom/TwistsGenThreeCurve.pdf#page=11).

Composing \(C_\lambda\to E\) with the separable isogeny of kernel \(\langle P_+-P_-\rangle\) now gives exactly one full fibre of index three, with no further ramification. The isogenous elliptic curve is still supersingular, hence also has \(j=0\). Translate the one branch value to its origin. The [exact checker](../../../scripts/arithmetic/one_marked_cubic_elliptic_pencils.py) verifies the genus-two census, the Ciani coefficient identities, binary invariant and squarefreeness.
