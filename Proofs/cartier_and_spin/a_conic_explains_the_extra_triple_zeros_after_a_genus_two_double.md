# Proof by reconstructing the eight branch points

[Statement](../../Theorems/cartier_and_spin/a_conic_explains_the_extra_triple_zeros_after_a_genus_two_double.md). Every nontrivial double of \(X\) corresponds to a pair of its six branch points. Put that pair at zero and infinity and take square roots of the four other marks. This gives the claimed description of \(D\), including the two lifts. In coordinates away from the fixed points of \(T\), choose the four selected marks in the normalized form
\[
  H=t^3+t^2+c,\qquad
  u=t-A,\quad T(u)=\Delta/u,\quad \Delta=A^2+B\ne0,\quad
  H=u^3+u^2-Au+l,\quad l=A^3+A^2+c.
\]
Write \(G\) for the complementary quartic, so \(D:y^2=HG\). If there is a full pair, choose infinity in it. The trace line from \(E_+\) is spanned by \(q\,dt/y\), \(q=u^2-\Delta\). Indeed its divisor consists of the four fixed points of the lift with elliptic quotient, the ramification divisor of that quotient.

By [reconstruction from the trace](../../Theorems/cartier_and_spin/cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md#hyperelliptic-cubics-in-characteristic-three), the trace comes from this line exactly when \(G\) is proportional to the following quartic obtained by substituting \(W=q,\ b=2\):
\[
 (1-A)u^4+A u^3+(l-A\Delta)u^2-\Delta^2u+
                        \Delta\big(l+(1-A)\Delta\big).
 \tag{1}
\]

## Four singles

Here \(G=T^*H\) in binary degree four, explicitly
\[
             G=l u^4-A\Delta u^3+\Delta^2u^2+\Delta^3u .
\]
Comparison with (1) gives \(K=(A-1)\Delta-l=A^2+AB-B-c=0\), and then \(G\) is \(-\Delta\) times (1). The homogeneous conic has nonzero determinant for \(c\ne1\). If \(c=1\), disjointness rules out \(A=1\). The root \(t=1\) of \(H\) leaves two other roots whose \(u\)-coordinates have product \(-l/(1-A)=\Delta\), also impossible.

On \(K=0\), the square root in the cubic test, up to scale and with \(x=w^3\) in the upper coordinate, is
\[
            Q_0(x)=(A+1)x^2-c\big(B+A+c(A-1)\big)x+A c^4 .
\]
This follows by applying \(\mathcal L_2\) to \(q\) and cubing coefficients. For \(A=0,\ B=-c\) the four selected marks and their images are disjoint for \(c\ne0,1\). No fixed point can be a root of \(H\), and exchanging two roots would require the remaining one to be \(1\). Here \(Q_0=x(x-c^2)\). The point \(w=0\) misses the upper branch locus. Writing \(c=r^3\), at the other point \(w=r^2\) the elliptic cubic is \(r^4(1+r-r^2)\) and \(t=-r^2-r\) misses the roots of \(t(t^3+c t-c^2)\) for general \(r\). Thus the distinct maximum holds generically.

### No second divisor

Write \(G=\sum g_i t^i\), \(P=\sum p_i x^i\) for the extracted polynomial with coefficients cubed. Direct extraction, using \(U=w^3-cw+c^2,\ V=w^2\), gives
\[
 \begin{split}
 p_4&=g_4+g_3,\qquad p_3=c^2g_3-cg_2+g_1+g_0,\\
 p_2&=-c^3p_4+(c^2+c^3)g_2+c^2g_0,\\
 p_1&=c^6p_4-c^5(g_3+g_2),\qquad p_0=c^8g_3 .
 \end{split}
\]
Every square satisfies
\[
       D=(p_4 p_2-p_3^2)p_3+p_4^2p_1=0,\qquad
       D'=(p_0 p_2-p_1^2)p_1+p_0^2p_3=0 .
\]
In \(k[c,A,\Delta]\) both vanish on \(K=0\), an irreducible hypersurface. A second divisorial equation must divide both quotients by \(K\). The leading coefficients of \(D,D'\) in \(\Delta\), in degrees nine and six, are \(-(1-A)^3,-c^{15}(A^2-1)\), respectively. Thus the quotients have no common factor independent of \(\Delta\). Moreover a common factor of positive \(\Delta\)-degree retains that degree at \(A=0\) for generic \(c\), by the leading coefficient of \(D'/K\).

At \(A=0\),
\[
 (p_4,p_3,p_2,p_1,p_0)=
 (c,\Delta^2(\Delta-c),-c^4+c^2(c+1)\Delta^2,c^5(c^2-\Delta^2),0).
\]
Since the projective squares together with the zero form make a closed cone, at a root of that specialized factor this must still be a square. Thus \(p_1=0\), so \(\Delta=\pm c\). At \(+c\) the polynomial is \(cx^4+c^5x^2\), impossible. At \(-c\) the derivative of \(D\) in \(\Delta\) is \(c^7(1-c)\ne0\), so \(D/K\) does not vanish. This proves uniqueness.

## One full pair

Here \(l=0\), \(A\ne0,-1\). The other two roots of \(H\) in \(u\) satisfy \(u^2+u-A=0\). The complementary quartic is
\[
             G=(\Delta^2+\Delta u-Au^2)(u^2-e).
\]
If (1) is proportional to it, the cubic coefficient gives ratio \(A/\Delta\), the linear term gives \(e=\Delta^2/A\), and the top and constant terms give \((A-1)\Delta=A^2\) and \(\Delta=A-1\). This forces \(A=-1\).

For fixed \(A,\Delta\), varying \(e\) in the projective line gives a line of extracted quartics, by invertibility. It cannot consist of squares. Indeed after removing the common factor of a pencil, a general fibre of the resulting map of lines has all multiplicities equal to the inseparable degree, which is odd. The condition that the line meets the squares is closed in the two parameters by properness. At \(A=c=\Delta=1\), taking \(G\) up to sign, extraction gives
\[
                    -x^4+x^3+(e-1)x+1 .
\]
The three highest coefficients of a square would force constant term \(-1\). The member at infinity, \(x\) in binary degree four, is not a square either. The intersection therefore occurs only over a proper closed subset, with finite fibres.

## Two full pairs

The involution interchanging the two pairs of selected elliptic marks within themselves is translation by a nonzero two-torsion point on the elliptic double, modulo sign. Indeed the three translations give the three double transpositions. This translation lifts through the odd isogeny by the unique two-torsion lift. On the compositum of the upper line and \(D\) use the induced line involution together with the deck involution of \(D/X\). This is a free involution, and the hyperelliptic involution descends to its quotient with rational quotient line. Thus the resulting genus-four curve is hyperelliptic and étale cubic over \(X\).

For an elliptic trace one has \(l=0,\ \Delta=-A\) and can use (1) for \(G\). Put \(z=u+\Delta/u\). Then \(H/u^2=z+1\) and
\[
 G/u^2=(1-A)z^2+A z-(1+A)A.
\]
The genus-two quotient has branch polynomial \((z^2+A)(H/u^2)(G/u^2)\), since the two fixed values of the line involution must be added to the four paired branch images. Its [ordinary determinant](../../Theorems/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md) is \(-A^2(A+1)^2\ne0\).
