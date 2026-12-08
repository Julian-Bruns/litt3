# Proof by the two marked fibres and divisibility of the wild different

## The source orbifold

The hyperelliptic branch set is \(\mathbf P^1(\mathbf F_q)\). Its projective stabilizer is \(\operatorname{PGL}_2(\mathbf F_q)\), by moving three points, and every such projectivity lifts. The automorphism group therefore has order \(2q(q^2-1)\) with central kernel the hyperelliptic involution. Its full quotient has coarse genus zero and two marked points. The Weierstrass orbit has inertia order \(E=2q(q-1)\), with a translation subgroup of order \(q\) whose nonidentity elements have lower break two, and tame order \(M_0=2(q-1)\). This is the affine action at infinity, using \(x^{-1/2}\) as a completed parameter. The other orbit lies over \(\mathbf F_{q^2}\setminus\mathbf F_q\), and each point there has inertia \(e_1=q+1\) from a nonsplit torus. These are all the marked points because a nonidentity projectivity over \(\mathbf F_q\) has fixed abscissae of degree at most two. The two lifts of such a projectivity differ by inversion, so exactly one fixes a given point above a nonbranch fixed abscissa.

Write \(B_0=2(q-1)\) for the positive-group contribution to the wild different. The orbifold canonical degree is
\[
\eta=\frac{B_0-1}{E}-\frac1{e_1}=\frac{q-3}{E e_1}.
\]

## The target orbifold

Suppose the finite étale orbifold map has degree \(m\). Its coarse map is separable, so the target coarse curve has genus zero. At the image of the wild source mark, let \(P\) be the order of the wild inertia, \(M\) the tame order and \(B\) the sum of \(|I_j|-1\) over positive lower groups. Then \(P\ge q\), \(M_0\mid M\), and \(B\ge2(P-1)\). The wild group contains an order-\(p\) translation of lower break two. All positive breaks have the same residue modulo \(p\), so there is no break one and the first two lower groups are the full wild group. The [local constraints](../../../Theorems/quotient_geometry/local_actions/ramification_constraints.md) give the congruence of breaks and \(M\mid B\). The latter also follows by the different formula in the tower through the fixed field of a tame complement.

Put \(A=(B-1)/(P M)\). The normalized different of this target mark is \(1+A\). The marked lift contributes \(1/E\) to \(m/(P M)\), so
\[
mA\ \ge\ (B-1)/E\ \ge\ (B_0-1)/E\ >\ \eta.
\]
Thus the target area \(\eta/m\) is less than \(A\). Since the coarse genus is zero, the sum of the normalized differents of all other marks is less than one. There is at most one other marked point, and it is tame if present. At each coarse fibre, an upstairs point with inertia \(e\) contributes local degree \(e_{\rm target}/e\), by the étale map of effective orbifolds.

## Distinct images of the source marks

The other target mark is required and has tame order \(b\) divisible by \(e_1\). Let \(t_0,t_1\) count unmarked source points over the two target marks, in order. Write \(a=1+E t_0\), \(d=1+e_1 t_1\), \(M=M_0 u\) and \(B=M k\). The degree equalities, and the identity \(m\deg K_{\mathcal S}=\eta\), give
\[
m=(P/q)u a=(b/e_1)d,\qquad
t_1=(B-1)t_0+(B-B_0)/E.
\]
In particular \(d\mid m\). The second equation gives the integer identity
\[
q d=e_1 u k a-(1+q e_1 t_0).
\]
Thus \(\gcd(d,ua)\mid 1+q e_1 t_0\), and the divisibility \(d\mid (P/q)ua\) gives \(d\le (P/q)(1+q e_1t_0)\). The lower bound \(B\ge2(P-1)\) gives the opposite inequality with the explicit difference
\[
d-(P/q)(1+q e_1t_0)
\ \ge\ \frac{2(P/q-1)}{q-1}+e_1(P-3)t_0.
\]
Equality is forced. Hence \(P=q\), \(t_0=0\) and \(B=2(q-1)\). The tame complement now acts on the size-\(q\) jump-two layer by the square of its derivative character. Its order is at most \(2(q-1)\) since that scalar action is free on each nonzero character coefficient. Therefore \(M=M_0\) and \(m=1\).

## A common image of the source marks

Write \(L=\operatorname{lcm}(M_0,e_1)\), \(s=\gcd(M_0,e_1)\) and \(J_0=(E+e_1)/s\). Then \(E e_1=q s L\) and
\[
J_0/L=q/(q+1)+1/(2(q-1)),\qquad J_0+(q-3)/s=L.
\]
In this case \(M=L u\), \(B=M k\) and \(m=P M(t_0+1/E+1/e_1)\) for the number \(t_0\) of unmarked points above the common image. If no other target mark exists, the area identity is
\[
\eta=(B-1-PM)(t_0+1/E+1/e_1).
\]
The right side would be at least \(1/E+1/e_1\) whenever positive, which is greater than \(\eta\).

Thus there is another tame target mark of order \(b\), with \(t_1=m/b\) unmarked lifts. Put \(J=q L t_0+J_0\). The area identity becomes
\[
m=(P/q)u J,\qquad q t_1=u k J-(q t_0+1).
\]
Since \(t_1\mid m\) and \(\gcd(t_1,uJ)\mid q t_0+1\), it follows that \(t_1\le P t_0+P/q\). But the same area identity reads
\[
t_1=(B-1)t_0+\frac{(B-1)J_0/L-(q-3)/(sL)}q.
\]
The first term is at least \(P t_0\) and the numerator of the second exceeds \(P\), since \(B-1\ge2P-3\), \(J_0/L>5/6\) and \((q-3)/(sL)<1/2\). This contradicts the upper bound. The merged case is impossible.

## Consequences on the shared étale tower

For a compact overgroup of the \(R_q\) normalizer, the core of the geometric deck group inside the overgroup is compact open and gives a common finite Galois étale level. Taking its finite quotient stacks exhibits the full Roquette orbifold as a finite étale atlas over the overgroup's quotient, of degree the index of the normalizer. The result above makes this index one. It applies also to Bolza by \(q=5\).

For \(q=125\), the two deck groups on an actual shared tower have Haar-measure ratio \(61\), by unramified Hurwitz on the given source. Their normalizers have indices \(240\) and \(3906000\) over the deck groups. The ratio for the normalizers is therefore \(61/16275\), in lowest terms, which gives the intersection indices and excludes conjugacy in the unimodular commensurator. Unimodularity follows from equality of the two indices for each étale self-correspondence over a fixed endpoint. A compact normal subgroup multiplies either maximal compact to a compact overgroup, so it lies in both. The intersection indices are unchanged on quotienting by that subgroup.
