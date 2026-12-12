# Reciprocal primitives act by the square of \(q\)-Frobenius

## A natural operation on any curve

On a smooth projective connected curve put \(N_e=\ker(F^e:H^1(\mathcal O)\to H^1(\mathcal O))\). It identifies by the boundary with \(H^0(F^e_*\mathcal O/\mathcal O)\) since constants have \(q\)-th roots. Thus pullback by a finite étale map is injective on \(N_e\) by étale base change. Each class specifies local regular functions modulo \(q\)-th powers, and hence a differential.

Use the [reciprocal primitive criterion](../../Theorems/cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md) at \(d=2\). Its \(V_D\) injects into \(N_e\) since any local \(q\)-th power of order at least \(m\) has root vanishing at the mark. When the associated differential has divisor \((m-1)D\) with \(D\) reduced, the lift to \(V_D\) exists exactly when the local functions are constant modulo order \(m\) at \(D\). Subtract those constants. At \(q=p\) this condition is automatic and the differential alone determines the class.

Project \(R(\alpha)\) to \(H^1(\mathcal O)\). When this lands in \(N_e\setminus0\) it gives another projective point, functorially for all étale pullbacks. We only need the operation where defined.

## The canonical curve

For finite \(a\) take
\[
 w_a=\frac{y(t-a)^m}{t^q-a},\qquad
             dw_a=-\frac12 (t-a)^{m-1}\frac{dt}{y}.
\]
It is regular except over \(b=a^{1/q}\). At a nonbranch \(b\) the polar parts are pure \(q\)-th powers of simple poles with opposite coefficients. Indeed the square of the numerator is congruent to \(-(t-a)^q\) modulo \((t-b)^q\). At a branch \(b=a\), use \(z^2=t-a\). The function has order \(-q\) with first correction in relative order \(2q-2\). The same holds for \(w_\infty=y\) in \(z^2=1/t\).

Subtracting the polar \(q\)-th powers gives local representatives of a class \(\alpha_a\in N_e\). By residues its projective point is exactly evaluation over \(b\) on polynomials of degree at most \(m-1\) times \(dt/y\). For two points the opposite polar signs add against the opposite signs of \(dt/y\). Thus these points span \(H^1(R,\mathcal O)=N_e(R)\) and form the canonical rational normal curve. The associated differential has divisor \((m-1)D_a\) off the branch labels and \((2m-2)D_a\) on them. In particular intersections cannot mix types.

At a nonbranch \(a\), \(w_a\) vanishes to order \(m\) on \(D_a\). The rational function
\[
               L_a=\frac{(a^q-a)y}{(t-a)^m(a^q-t)}
\]
agrees with \(1/w_a\) through the constant term there, since \(L_aw_a=1+O((t-a)^q)\). Its only other poles are simple, with opposite coefficients, over \(a^q\). Hence the reciprocal boundary in \(H^1(\mathcal O)\) is evaluation over \(a^q\), projectively
\[
                          [\alpha_a]\longmapsto[\alpha_{a^{q^2}}].
\]
In fact the boundary in \(H^1(\mathcal O(-D_a))\) is represented by the same opposite simple poles away from \(D_a\), up to a common scalar. When \(a^{q^2}=a\) these also represent the original lifted class, by the calculation with \(w_a\). The full reciprocal test holds.

If two fields share two distinct canonical points, take the ratios of the corresponding differentials. These are \((m-1)\)-st powers of projective coordinates up to constants. Thus the pulled-back hyperelliptic coordinates are projectively equivalent. Either shared differential then recovers the ordinate over this common line by the formula for \(dw_a\). The fields coincide. For a common nonbranch point the natural operation above supplies a second one unless both labels lie in \(\mathbf F_{q^2}\).

## All fields through a quadratic label

Use the [torus quotient model](../cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md#the-common-model-at-infinity). Its group on \(Y\) is \(G=\operatorname{PSL}_2(\mathbf F_q)\), and \(R=Y/T\) for a nonsplit torus \(T\) of order \((q+1)/2\). The model coordinate \(x\) on the double line takes the marked quadratic label to infinity. Indeed the branch set is a multiple of \(\mu_{q+1}\) and the projectivity can be taken as \(x=C(t-a^q)/(t-a)\). This works for every quadratic label. In the model notation put \(A=\Delta^{-1}\), \(v=2b-A\). Then
\[
 v^2=A^2+4x^{q+1},\qquad J=(v^q+v)/(2x^q).
\]
Here \(A^q=-A\). Since \(v\) is a constant multiple of \(y/(t-a)^{m+1}\), the class of \(J\) modulo rational \(q\)-th powers is a nonzero multiple of \(w_a\). Thus the model gives precisely the projective point under consideration.

A fixed projective point determines \(J\) up to \(\mu_{q+1}\) by normalization and uniqueness in the reciprocal criterion. All such scalings are realized on \(R\) by scaling \(x\) and fixing \(v\). Therefore every field through the point is an embedded copy of \(k(R)\) over the **same** \(k(J)\).

The torus \(T\) fixes its pair of conjugate eigenlines individually. Each nonidentity element has just these eigenlines. The stabilizer of one nonrational eigenline in \(G\) has order \((q+1)/2\) by the norm-one scalings in the diagonal basis modulo sign. Thus \(G\) is transitive on the \(q(q-1)\) nonrational points over \(\mathbf F_{q^2}\). The conjugate tori correspond exactly to their unordered pairs and any two distinct tori intersect trivially. Consequently the normal closure over \(J\) is \(k(Y)\), any two distinct conjugate fields generate it, and there are \(q(q-1)/2\) fields. Each realizes the point since \(J\) is unchanged. Whenever two occur on \(Z\), its map to \(Y\) is étale by the tower law. Starting with one field, a connected component of the pullback of \(Y\to R\) gives the promised cyclic étale step.

## Descent to the other endpoint

On the connected Galois closure over \(X\) an invariant nonbranch point at a quadratic label has invariant \(J^{q+1}\), which gives the stated common quotient. At any other nonbranch label the group preserves the unique field through that point. On \(R\) it fixes the label, and its image on the double line lies in \(\operatorname{PGL}_2(\mathbf F_q)\) because it preserves the branch set. A nonidentity element can fix only a point of degree at most two. Hence the image on \(R\) has order at most two, and its fixed field gives the quotient. For prime \(q\) the reduced inverse fibre already determines the projective differential by its divisor and hence the point, as required.
