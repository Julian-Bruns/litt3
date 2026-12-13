# Proof by affine logarithmic derivatives on the cyclic cubic

[Statement](../../Theorems/cartier_and_spin/tango_classes_on_doubles_of_cyclic_cubics_over_genus_two.md). In a coordinate with the simple critical argument at infinity, the coefficients of degree six and four are nonzero and that of degree five is zero. Scale \(x,y\) to make both nonzero coefficients one and translate a finite critical argument to zero. This gives the stated model. The [critical-value formulas](../../Theorems/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md) now give the claimed list.

## The cyclic covers

At the two infinities \(y=\pm(x^3-x)+O(1)\), so the Artin–Schreier cover is étale. It is connected since a primitive on \(X\) would have at most simple poles there, hence would be linear in \(x\), incompatible with the opposite polar terms. Its cohomology class in \(H^1(X,\mathcal O_X)\) has principal parts \(\pm x\) there up to simultaneous sign. By residues its annihilator among canonical forms is the line of \(\omega\). These lines distinguish the choices of infinity. The number of choices equals the number of nonzero Artin–Schreier characters up to sign, namely four in the ordinary case and one in three-rank one. For \(B\ne0\) the fixed direction in the annihilator is \(\sqrt B\,\omega\). Any moving triple on a cyclic cubic gives a fixed line in that annihilator. Indeed in the [genus-two construction](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#genus-two) the local Artin–Schreier primitives have at most simple poles at the two zeros of the logarithmic form and no others. Thus their principal parts pair to zero with that form. Conversely a cyclic cubic produced there for a given line has exactly that annihilator. Thus the [cyclic Tango test](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md#genus-two) for this cubic is \(B=-1\). Three-rank one admits no cubic with a Tango class by the three-group bound.

On \(C\), the four functions \(1,x,S,u\) times \(\omega\) are independent regular differentials and hence a basis. Indeed \(S=\pm x+O(1)\) over infinity. The canonical equations are the smooth complete intersection
\[
  S^2=x^2+u,\qquad
  u^3+u^2-u x^2+u=A x^3+(B-1)x^2+E
\]
homogenized in the four coordinates. The affine equations are equivalent to the original ones. At infinity they give six distinct points \(S=\pm x,\ u^3-u x^2=A x^3\), so no further component or singularity occurs.

## Enumerating all classes

For a rational differential representing a class with triple divisor take the logarithmic derivative of its ratio to \(\omega\). The required residues are \(-1\) at the six infinities and there are no other poles. The form \(xS\omega\) has exactly these residues and is Cartier-fixed by \(S=S^3-y\) and \(\mathcal C(x\omega)=x\omega\). Hence all possibilities are \(\Lambda\omega\), where
\[
  \Lambda=(x+g)S+r+s x+t u,\qquad
  g^3=B g,\quad t^3=B t,\quad
  s^3=s-(B+1)A t,\quad r^3=B r-(B+1)E t .
\]
Indeed Cartier on \(\omega,S\omega\) multiplies each by \(B^{1/3}\). On \(u\omega\) the cubed coefficients in the canonical basis are
\((-(B+1)E,-(B+1)A,0,B)\), by expanding \(S^2=(S^3-y)^2\) and extracting degrees \(2\bmod3\). Conversely every such logarithmic form gives a unique class since the kernel of \(d\log\) consists of cubes.

Translation \(S\mapsto S+i\), \(i\in\mathbf F_3\), adds \((-i t, i g+i^2t,i,0)\) to \((g,r,s,t)\). Negating \(S,y\) negates \(r,s,t\) and fixes \(g\). Thus for \(t\ne0\) arrange the indicated \(t\) and \(g=0\) by symmetries. For \(t=0\) translating \(x\) to \(x+g\) as new coordinate keeps the normal form because \(g^3=B g\), and gives \(g=0\). Translation of \(S\) now sets \(s=0\), and negation identifies opposite \(r\).

For these representatives the [Cartier quadratic map](the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md) gives
\[
           \Phi=(B-\Lambda^2-y\,d\Lambda/dx)\omega^2 .
\]
This follows directly by applying the second-derivative formula to a representative \(f\omega\) with \(d\log f=\Lambda\omega\). Substitute \(y\,dS/dx=x^3-B x\) to obtain the displayed equation in the statement. All zero orders are multiples of three. Since there is no Tango class on \(C\), \(\Phi\) is nonzero and cannot already be a square of a differential on \(C\). The double test is precisely evenness of its divisor.

## Three projections suffice

Write \(\operatorname{div}\Phi=3D\), so \(\deg D=4\). On the smooth canonical quadric use \(z=S+x,\ v=S-x\). Then \(S=-z-v,\ x=v-z,\ u=zv\). The curve has bidegree \((3,3)\), and \(\Phi\) is the restriction of a section of bidegree \((2,2)\). The corner \((\infty,\infty)\) misses \(C\).

If \(z_*D,v_*D\) are both even and \(D\) is not, its odd points form a rectangle. Indeed the graph on the two sets of coordinates has positive even degrees at all used vertices and at most four edges. Its only possibility is a four-cycle. A rectangle has non-even pushforward by \(x=v-z\). At infinity two remaining values are distinct, and on the affine chart matching both opposite pairs of differences would give twice the difference of the two \(z\)-coordinates zero. This proves the equivalence. If \(D\) is even then \(D/2\) has two distinct points exactly when at least one of the first two projections separates them. For the square of a quadratic the middle coefficient is its discriminant in characteristic three.

For \(z\) take the resultant in homogeneous \(v\) of the stated bidegree equations, and conversely for \(v\). Its divisor on the line is the pushforward of \(\operatorname{div}\Phi\) by the local intersection formula for the resultant (equivalently the determinant of multiplication on the finite cubic). For \(x\) write \(\Phi/\omega^2=Q_0+S Q_1\) and take the norm of
\(Q_0^2-(x^2+u)Q_1^2\) along the monic cubic in \(u\). This polynomial has binary degree twelve since \(\omega\) has precisely the six simple zeros over infinity. All three are cubes of the quartics in the statement. Cubing their coefficients instead of extracting roots leaves the tests unchanged.

### Computing the first rejection over smaller fields

For \(t^2=B\ne0\) use \(X_0=x/t,\ R=r/t,\ L=A/t,\ D=1+B\). The two equations for \(R,s\) become
\[
             R^3-R=-DE/B,\qquad s^3-s=-BDL .
\]
Over the splitting field of the four critical values we know \(B,E,L\) without extracting \(t\). Both equations split after at most one cubic field extension. Under \(t\mapsto-t\) keep \(R,s,L\) and negate \(x\). This leaves the test unchanged, so one may also quotient the choices of \(R,s\) by field Frobenius.

The \(x\)-projection suffices to discard most candidates before adjoining \(t\). Write \(f=y^2\) in \(X_0\). The norm of \(\Phi/\omega^2\) to the genus-two base has logarithmic derivative \(B\,dX_0/y\), since that of \(\Phi/\omega^2\) is \(-\Lambda\omega\). Write the norm up to scalar as \(H+yG\). Then
\[
             B H=fG'-f'G,\qquad G=a+bX_0+cX_0^3 .
\]
For explicit coefficients put \(Z=R+1-B\). Up to simultaneous scaling they are
\[
\begin{aligned}
 a&=sR(R-1)((R+1)(s^2-1)-RB+B^2),\\
 b&=BD(R-1)(Z^2-s^2),\\
 c&=s^6+(1-B)s^2(s^2+D^2)+B^2DZ^3 .
\end{aligned}
\]
To verify, reduce \(\Phi/\omega^2\) to \(a_0+b_0 S+c_0 S^2\) by \(S^3=S+y\). Its norm is
\[
 c_0^3 y^2+(b_0^3-b_0c_0^2)y+a_0^3-a_0b_0^2-a_0^2c_0+a_0c_0^2.
\]
Substitute \(y^2=f\), multiply by \(D/B\) and collect the coefficient of \(y\). This gives the three displayed entries. The quartic for the first rejection is read off from \(H^2-fG^2\) in powers of \(X_0^3\). The code checks the shortcut against the three original Sylvester determinants.

## The direct tests

For \(r=s=t=0\), divide by \(S\mapsto-S\). Its quotient is the displayed smooth plane cubic in \(x,u\), and the quotient map branches exactly at \(u=-x^2\) in the affine chart. The coefficient of \(\Phi\) is the conic equation. On the conic the plane cubic equation becomes the cube of the stated line up to scalar. Indeed \(1+x^2=T^2/(1+B)\), and the identity holds also after homogenizing. Thus the cubic meets the conic in three times the intersection with the line. Multiplication by the ramification indices gives the two cases for parity and distinctness. The dual conic equation gives the tangency condition after cubing.

When \(B=0\) the line is vertical or at infinity. Its two distinct intersections cannot both be branch points. Tangency means \(A^2+E^2=0\). Then \(T=0,\ x^2=-1\) at the contact, which is not a branch point. The reciprocal model has rank-one keys \((E,A^2)\). This proves the assertion for the whole three-rank-one locus.

Finally take \(s=t=0,\ r^2=B\ne0\). Then \(\Phi/\omega^2=(S-r x)^2-u^2\). For \(B=1\) take \(r=1\). The expression is \(v^2(1-z^2)\), and the two distinct fibres of \(z\) in the last factor each have odd degree three. Evenness is impossible.

For \(B\ne1\) the two linear factors have disjoint sections on the curve. A common point forces \(u=x=S=0\), whereas \(E\ne0\). In the plane \(S=r x+\epsilon u\), \(\epsilon=\pm1\), the conic is
\[
 u^2-(1+\epsilon r x)u+(B-1)x^2=0.
\]
It is smooth. On it the cubic becomes \((\epsilon r(1-B)-A)x^3-E=0\), homogenized. For instance substitute \(u=kx,\ x=k/(k^2-\epsilon r k+B-1)\) to verify the identity. Both vertical lines must be tangent. Their discriminant condition is \(1-\epsilon r x+x^2=0\). Cubing and putting \(c_\epsilon=\epsilon r(1-B)-A\) gives
\[
                 c_\epsilon^2-\epsilon r^3 E c_\epsilon+E^2=0 ,
\]
which also excludes a line at infinity. Adding and subtracting gives the two stated conditions. Each tangent gives one point of order six, proving the maximum.

## The four cross differences

The midpoints have logarithmic derivatives \(\Lambda\omega,(\sigma\Lambda)\omega\) in the same frame and \(g=0\). Their difference up to sign is \(d\omega\ne0\). The two pairs cannot intersect. A shared class would be defined over both connected quadratic extensions, hence on \(C\) if they are different, contradicting movement by the involution. If they agree it would give the same orbit and midpoint. The [two-pair count](counting_differences_between_families_of_tango_classes_by_resultants.md#two-pairs-on-doubles) now gives the assertion since \(g_C-1=3\).

For the computation, substitute \(u=S^2-x^2\) and eliminate \(S\) between \(D\) and
\[
             (S^3-S)^2=x^6+x^4+A x^3+B x^2+E .
\]
For each root \(x\) of the resultant, take the geometric support of the gcd in \(S\), imposing the extra vanishing tests by further gcds. At infinity use the homogeneous canonical equations with \(x=1,\ S=\pm1,\ u^3-u=A\). The substitution for \(\sigma\) in the homogeneous frame \([w:x:S:u]\) is \(S\mapsto S+w,\ u\mapsto u-S+w\).
