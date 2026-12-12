# Comparison by two binary quadratics

Every line quotient \(N\) of \(E\) has positive degree. Indeed \(S\) has nonzero image in \(N^q M^{-1}\), since the projective derivative would otherwise be zero. If \(Q(s)=0\) for a nonzero solution, the roots of \(Q\) are rational over the function field since one is \(s\). Thus \(S\) is a \(q\)-th power direction, again impossible. Two independent solutions over \(\mathbf F_q\) remain independent over the function field, since any ratio between them equals its \(q\)-th power by evaluation.

## One nonsingular form

Its discriminant is a nonzero constant. The two roots define a finite étale scheme of degree two on the curve. In odd characteristic they split already on the curve. To see this use the canonical identification of determinant-valued quadratics with endomorphisms modulo scalars by \(A\mapsto(v\mapsto v\wedge Av)\). The trace-zero lift exists for odd characteristic, and its constant characteristic polynomial has distinct roots. The eigenlines give the splitting. In characteristic two work on a connected component of the root scheme if needed. Pullback is injective on the original solution space.

Write \(E=U\oplus N\) using the two roots, \(s=(a,b), S=(A,B)\) in the induced splittings, \(Q=\lambda xy\) with \(\lambda\) constant. Then
\[
                       \lambda ab=\lambda^q AB .
\]
On \(C\) the zeros of \(a,b\) occur respectively at the zeros of \(A,B\). Off \(C\) the assignment is reversed. Multiplicities agree in these comparisons, and off \(C\) they are one by the ramification assumption.

If all zeros lie on \(C\), the two summands of \(E'\) are isomorphic to the corresponding summands of \(E\) by matching the sections. Hence \((U/N)^{q-1}\) is trivial. If all lie off \(C\), the matching interchanges summands, giving \((U/N)^{q+1}\) trivial. The matching in both cases identifies the marked bundles. After trivializing the indicated torsion line by a cyclic étale step, the two pencils agree projectively in frames of the resulting sum of equal lines.

## A second form

Suppose first that some solution is nonsingular. In the split coordinates above, write another as
\[
                      R=cQ+d x^2+f y^2 .
\]
Here \(c\) is constant and \(d,f\) are sections of \(N/U,U/N\). If both are nonzero, they are units and \(U\simeq N\). If just one is nonzero take it to be \(d\). We have
\[
              (c-c^q)\lambda ab+d a^2=d^q A^2 .
\]
At a zero of \(a\), which exists by positivity, suppose \(c\ne c^q\). If \(A\) vanishes the right side vanishes to strictly higher order than the left. Otherwise \(B\) vanishes off \(C\), so the left has order one and the right order divisible by \(q\). Thus \(c=c^q\).

At a zero of \(d\) of order \(j>0\), \(a\) now vanishes to order \(\operatorname{ord}A+(q-1)j/2\). Hence \(B\) vanishes to order \((q-1)j/2>1\), while \(A\) and \(b\) are units. This would give projective ramification outside \(C\). Thus \(d\) is a unit. In all cases \(E\) is projectively trivial on the splitting cover.

If no solution is nonsingular, the discriminant of every combination of two solutions is identically zero, since its degree is two. In odd characteristic the smooth discriminant conic contains no line. In characteristic two all solutions have zero polar form. Two independent ones trivialize the rank-two subbundle of such forms, which has trivial determinant and nonzero generic determinant on this pair. Their evaluations generate \(L\) since squares of the two coordinates have no common projective zero. All further solutions are constant combinations, with coefficients in \(\mathbf F_q\) because the evaluation ratio is nonconstant.

## Comparing the two pencils

Suppose \(E=H^{\oplus2}\) and write \(z,z'\) for the pencils given by \(s,S\). Both are nonconstant by positivity, and \(z'\) is separating. The ratio \(h\) of our two constant quadratics, after cancellation, has degree one or two and
\[
                         h(z)=h^{(q)}(z').
\]
If this does not express \(z'\) as a projectivity of \(z\), the two separable quadratic covers have irreducible fibre product. Indeed a purely inseparable quadratic gives a projectivity immediately by taking square roots. The normalization of the irreducible product must ramify over the \(z'\)-line by Hurwitz. Above such ramification \(z'\) ramifies on \(X\), hence \(z'=z^q\) there. The two quadratics have equal local degrees there by Frobenius. In odd characteristic their tame local extensions match, contradicting ramification. In characteristic two the orders of \(z,z'\) in coordinates centered at the two values are equal by the displayed identity. Thus the local degree of \(z'\) equals the multiplicity in \(C\), which is odd, incompatible with ramification in the quadratic factor.

Therefore the two pencils agree up to projectivity. Their lines \(H,H^q M^{-1}\) are isomorphic. Make the projectivity the identity by a constant change of frame, using Lang's theorem for \(\mathrm{GL}_2\). The evaluation of binary quadratics on a nonconstant pencil is injective, so the solutions are exactly a common scalar times the three-dimensional space over \(\mathbf F_q\).

The two sections with a return also give this description after an étale step without assuming two forms initially. Indeed a return trivializes the projective bundle after étale pullback by Lang's theorem for \(\mathrm{PGL}_2\), using local projective frames fixed by the return. In the resulting frames the two pencils agree up to a constant projectivity. In the normalized coordinates \(C\) is exactly the inverse image of the rational projective line. The two distinct roots of a nonsingular solution are either both rational or a conjugate quadratic pair. Mixed zeros are therefore impossible.
