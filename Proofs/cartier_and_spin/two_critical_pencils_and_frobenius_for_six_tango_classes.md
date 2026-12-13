# Proof by exchanging evaluation and the quartic section

[Statement](../../Theorems/cartier_and_spin/two_critical_pencils_and_frobenius_for_six_tango_classes.md).

## The two critical divisors

Simple zeros of the quartic imply that at most one pair coincides anywhere, by the [discriminant calculation](a_quartic_differential_and_a_signed_residue_test_for_tango_sextics.md#the-discriminant), which also works for six labelled roots. Thus the differences generate the canonical line. In the [quadric coordinates](six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#the-surface) put
\[
 A=v-z^3,\quad B=z-v^3,\qquad dz=A h,\quad dv=B h .
\]
The four forms \(h,zh,vh,zvh\) generate. Hence \(\operatorname{div}h=Z_\infty+V_\infty\), the sum of the pole divisors of \(z,v\). In the \(h\) frame the six logarithmic derivatives, up to translation, are
\[
                 -1-j^2-jt,\qquad 1+j^2+ju+t^2+u^2
                      \qquad(j\in\mathbf F_3).
\]
Their first two elementary symmetric functions vanish. The fourth, unchanged by translation, is
\((t^3-t)^2+(u^3-u)^2=AB\) by multiplication. Thus \(Q=ABh^4\), using pullback notation. The homogeneous equations \(v=z^3,\ z=v^3\) cut the ramification divisors, since
\[
       \operatorname{div}(dz)+2Z_\infty
          =\operatorname{div} A+3Z_\infty+V_\infty
\]
and likewise for \(dv\). Their sum is \(\operatorname{div}Q\), so they are reduced and disjoint. Both functions are nonconstant by independence. Riemann–Hurwitz gives the degree formulas.

To see the signs, write \(V\) for the ordered Vandermonde and \(r\) for the linear coefficient of the monic sextic in this frame. At a quartic zero the derivative of the sextic is constant \(r\), so \( (iV)^2=r^6\). The sign \(iV/r^3\) is the cube of the residue of the signed differential, by the [local formula](a_quartic_differential_and_a_signed_residue_test_for_tango_sextics.md#the-residue-calculation). It is unchanged by translation or frame scaling there. On each irreducible graph \(A=0\) or \(B=0\) the identity holds as a polynomial identity in the displayed six values, so the sign is constant wherever defined. No point of either critical divisor is at infinity since the corner belongs to both graphs. Exchanging \(t\) with \(-t\) interchanges the graphs and transposes two entries, reversing the sign.

## The base equations

The local determinant is \([f\,dx,g\,dx]=(fg'-gf')^{1/3}dx\) for exact forms. This follows by expanding in \(dx,x\,dx\). The [local frames](../quotient_geometry/a_finite_test_for_prescribed_simple_ramification_on_the_etale_tower_in_characteristic_three.md#the-local-frame) give the stated determinant and evaluation quotient. Exactness \(f''=0\) for the quartic coefficient is intrinsic since frame changes for the twist enter by cubes. For six classes it also follows from \(Q=(z-v^3)dz\,h^3\). Conversely, with this condition and simple zeros, the sections \(q_S,q_T\) are primitive everywhere.

The wedge and evaluation maps in the test are surjections with the same target. Once their quotients are identified, the map on kernels is the determinant map by the determinant exact sequence. Thus fixing it is linear. Two solutions differ by a map from the quotient to the target kernel, a section of \(K^{-3}(T)\). This line has negative degree because \(\deg S>2b\). The uniqueness works on every finite étale level.

Suppose first the classes are given on a connected finite étale level with the prescribed partition. Use rational frames
\[
       (a_0,a_1)=(dz,z\,dz)\otimes h,\qquad
       (c_0,c_1)=(dv,v\,dv)\otimes h
\]
of \(G_S,G_T\) there. These are projective trivializations, meaning local bases up to a common rational scalar, by the simple ramification description. In them \(q_S=(-v,1)\), \(q_T=(-z,1)\). The scalar identification \(F^*a_j\mapsto -c_j/(B^2 h^3)\) satisfies both equations. Indeed the quotient has row \((1,z)/B\) and the two determinants of the frames are \(Ah^3,Bh^3\). This rational map is everywhere invertible, since it is projectively constant in these trivializations and its determinant is a unit in the indicated line. The other identification follows by interchanging the letters. Uniqueness gives descent, using a connected Galois refinement.

## Recovering the pencils

Conversely the determinant condition makes both maps isomorphisms. Projectivize and compose after Frobenius to obtain a two-step return. On a connected finite étale level choose projective frames in which both identifications are the identity. Indeed order three distinct fixed points of the degree-nine fibre map of the return as in the [periodicity test](../quotient_geometry/a_finite_test_for_prescribed_simple_ramification_on_the_etale_tower_in_characteristic_three.md#periodicity-and-termination), then transport the frame by the first identification. In these coordinates the return is ordinary ninth powering. Ordered frames form a torsor for \(\mathrm{PGL}_2(\mathbf F_9)\), so a connected component is Galois with a subgroup as deck group.

Let \(z,v\) be the ratios of the respective evaluation rows. They have simple ramification precisely at \(S,T\), by the local frames. The kernel identifications say that \(q_S,q_T\) have projective coordinates \((-v:1),(-z:1)\). Evaluating \(F^*q_T\) gives \(Q\) with \(T\) removed, so \(v=z^3\) cuts exactly \(S\). Similarly \(z=v^3\) cuts \(T\). Consequently
\[
       h=dz/A,\qquad dv=\lambda B h,\qquad Q=kABh^4
\]
with \(\operatorname{div}h=Z_\infty+V_\infty\) and nonzero constants \(\lambda,k\), by taking divisors.

Use the same rational frames \(a_j,c_j\) as before. They give the chosen projective frames, since their evaluation ratios are \(z,v\) and any change between the projective trivializations is constant. Now
\[
       q_S=w_S(-v,1),\quad q_T=w_T(-z,1),
       \qquad w_S^3=k,\quad w_T^3=k/\lambda .
\]
The quotient equation forces \(J_S\) to have scalar \(-1/(k w_T\lambda B^2h^3)\) in these frames. Its determinant, using the frame determinants \(Ah^3,\lambda Bh^3\), is
\[
             \frac{(AB)^{-3}h^{-12}}{k^2w_T^2\lambda}.
\]
Thus \(k=w_T^2\lambda\), giving \(w_T=1,\ k=\lambda\). Interchanging \(z,v\) replaces \(h,\lambda,k\) by \(\lambda h,\lambda^{-1},k/\lambda^4\). The other equation therefore gives \(k=\lambda^3\). In particular \(\lambda=\pm1\). If it is negative choose \(s^4=-1\) and replace \(z,v,h\) by \(sz,s^3v,s^{-2}h\). Both constants become one.

These formulas give the six classes by the quadric criterion. Indeed the four forms generate by the divisor of \(h\), and linear dependence would make one pencil a projective transform of the other despite disjoint nonempty ramification.

## Monodromy

The [permutation action on the quadric](six_coefficients_classify_the_genus_four_curves_with_six_tango_classes.md#the-two-permutation-actions) is projectively faithful. A transposition negating \(t\) exchanges the rulings, so exactly the even permutations preserve both. On the first ruling this realizes \(A_6\) as \(\mathrm{PSL}_2(\mathbf F_9)\). Indeed the action is defined over \(\mathbf F_3\) on the nonsplit quadric, so has the form \((M,M^{(3)})\) for \(M\in\mathrm{PGL}_2(\mathbf F_9)\), with entrywise cubing. Use perfection and the order \(360\).

Deck transformations of the frame cover also act by \((M,M^{(3)})\). For \(M\) of determinant \(d\) and bottom row \((c,e)\), the two expressions \(dz/A,dv/B\) acquire factors
\[
       d^{-2}(cz+e)(c^3v+e^3),\qquad
       d^2(cz+e)(c^3v+e^3)
\]
respectively. Equality forces \(d^4=1\), hence square determinant. Thus they act by even relabellings, since the functions determine the classes. The action on either ruling is faithful. A further level trivializes that projective bundle precisely when the restricted action is trivial, as two projective frames on a common connected projective refinement differ by a constant. This proves minimality and, for an irreducible even sextic, identifies the cover with the Galois closure. The sign partition then descends. For genus two its degrees are \(4,4\) by the residue theorem and the strict inequalities.
