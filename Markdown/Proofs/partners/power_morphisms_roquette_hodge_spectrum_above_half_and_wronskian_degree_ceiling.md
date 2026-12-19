# Proof

[Statement](../../Theorems/partners/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md)

## Descent on the marked sublines

A separating map of degree \(e\) commutes with the hyperelliptic involutions. Indeed pushing forward the hyperelliptic pencil gives a moving family of linearly equivalent pairs on the target, hence its hyperelliptic pencil. Its abscissa is therefore a separating rational function \(u(x)\) of degree \(e\) carrying \(\mathbf P^1(\mathbf F_Q)\) into \(\mathbf P^1(\mathbf F_q)\). Counting these points gives the lower bound and Hurwitz gives the upper one.

Write \(r=n\bmod m\). On the \(Q+1\) rational inputs the coefficient conjugate \(u^{(Q)}\) equals \(u^{p^r}\). For \(r>0\) the sum of their degrees is at most
\[
             (1+q/p)(Q-3)/(q-3)<Q+1
\]
since then \(q\ge9\). The two functions would coincide, contradicting separability. Thus \(m\mid n\) and the same comparison with \(2e<Q+1\) gives \(u\in\mathbf F_Q(x)\). The ordinate has only a sign choice, giving the asserted field of definition. The trace map works by telescoping.

## The square case

Suppose \(Q=q^2\). The degree is divisible by \(p\) by [complementation of the Dieudonné words](cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md#complementation-of-the-dieudonné-words). Otherwise the target \(p\)-torsion splits off, but the indecomposable dimensions have different two-adic valuations. The bounds give
\[
                 q\le e\le q+3+6/(q-3).
\]
For \(q=5\) the [weighted degree bound](degree_gap_from_shared_cartier_spaces_on_roquette_covers.md) gives \(e\le7\). Thus \(e=q+r\), with \(r=0\) or, only for \(p=3\), \(r=3\).

Write \(u=A/B\) in coprime polynomials and \(v_i=([x^i]A,[x^i]B)^t\). We have
\[
                 A^qB-AB^q=(x^{q^2}-x)H,\qquad \deg H\le(r+1)q+r-1 .
\]
The leading term on the left cancels in degree \((q+1)e\) because \(u(\infty)\) is rational over \(\mathbf F_q\). For \(r<i,j<q\), degree \(qi+j\) is in the gap on the right, with a unique contribution on the left. Thus \(\det(v_i^{[q]},v_j)=0\), using entrywise powers.

If all these middle vectors vanish, write \(u=U(x,x^q)\) with numerator and denominator of bidegrees at most \((r,1)\). The identity
\[
                       U(X,Y)=U^{(q)}(Y,X)
\]
holds after clearing denominators. Indeed on \(Y=X^q\) it holds for all \(q^2\) finite rational inputs, and the degree after substitution is at most \((r+1)(q+1)<q^2\). The substitution is injective on the relevant polynomials since the \(X\)-degree is less than \(q\). After cancellation both partial degrees are therefore equal and at most \(\min(r,1)\). This contradicts \(e=q+r\).

Otherwise the nonzero middle vectors lie on one line over \(\mathbf F_q\). Change target coordinates over that field so all middle coefficients of \(A\) vanish. Choose \(r+2\le i\le q-1\) with \((B_i,B_{i-1})\ne(0,0)\), using subscripts for coefficients. For \(0\le j\le r\) the same gap now gives
\[
                         B_i^q A_j+B_{i-1}^q A_{q+j}=0 .
\]
Thus the low and high blocks of \(A\) are proportional, allowing a zero block. Homogenized to degree \(q+r\), it has a linear factor to at least the \(q\)-th power. This point is rational over \(\mathbf F_Q\) by uniqueness. Both abscissae are branch values of their doubles there, so the index on the curves is also at least \(q\). For \(r=3\) this exceeds the available different, since \(q\ge9\) and \(Q-3-(q+3)(q-3)=6\).

Thus \(e=q\). Move the totally ramified input and its image to infinity over their respective fields. Now \(u\) is a polynomial and \(u^q-u=c(x^{q^2}-x)\) by degree and its rational zeros. Comparing coefficients gives \(u=\gamma x^q+\gamma^q x+b\) with \(\gamma\in\mathbf F_{q^2}^\times,\ b\in\mathbf F_q\). This is trace up to scaling the input and translating the output. The projectivities lift since they preserve the branch sets. Hyperelliptic inversion accounts for the sign of the ordinate.

## Tame maps and the differential test

Since \(d(q-1)=Q-1\), we have \(x^{d-1}y^2=x^{qd}-x^d\). For odd \(d\) the map is the quotient by \((x,y)\mapsto(\zeta^2x,\zeta y)\) for \(\zeta\in\mu_d\), by recovering \(x\) from \(x^d\) and then \(y\). For even \(d\), \(x\) has even divisor but cannot be a square, since its square root would have a single simple pole. On the double, \(w=y/t\) satisfies \(w^2=t^{2(Q-1)}-1\). The quotient by
\[
             (t,w)\longmapsto(\zeta t,\zeta^{-d}w),\qquad \zeta\in\mu_{2d}
\]
has coordinates \((t^{2d},t^d w)\). In both models the stabilizers have the stated orders. The ratio follows by Hurwitz.

For \(p=5\) the [Cartier kernel formula](the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md) gives the two residue classes indicated, and the primitive follows from \(2y\,dy=-dx\). In particular both indicated forms on \(R_5\) are exact.

Set \(u=B/A\). Then \(AB'-A'B=D^5\), so separability requires \(D\ne0\). The forced value \(v=yu'/A\) satisfies \(v^2=u^5-u\) if and only if
\[
                (x^Q-x)D^{10}=AB^5-A^5B.
\]
Compare residues zero and one modulo five and take fifth roots. The resulting equations
\[
 a_0B-b_0A=x^{Q/5}D^2,\qquad a_1B-b_1A=-D^2
\]
give the claimed system by inversion. All steps reverse, and the map extends by properness.
