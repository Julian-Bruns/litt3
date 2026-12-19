# Proof by the two marked fibres and divisibility of the wild different

## The source orbifold

The hyperelliptic branch set is \(\mathbf P^1(\mathbf F_q)\). Its projective stabilizer is \(\operatorname{PGL}_2(\mathbf F_q)\), by moving three points, and every such projectivity lifts. The automorphism group therefore has order \(2q(q^2-1)\) with central kernel the hyperelliptic involution. Its full quotient has coarse genus zero and two marked points. The Weierstrass orbit has inertia order \(E=2q(q-1)\), with a translation subgroup of order \(q\) whose nonidentity elements have lower break two, and tame order \(M_0=2(q-1)\). This is the affine action at infinity, using \(x^{-1/2}\) as a completed parameter. The other orbit lies over \(\mathbf F_{q^2}\setminus\mathbf F_q\), and each point there has inertia \(e_1=q+1\) from a nonsplit torus. These are all the marked points because a nonidentity projectivity over \(\mathbf F_q\) has fixed abscissae of degree at most two. The two lifts of such a projectivity differ by inversion, so exactly one fixes a given point above a nonbranch fixed abscissa.

Write \(B_0=2(q-1)\) for the positive-group contribution to the wild different. The orbifold canonical degree is
\[
\eta=\frac{B_0-1}{E}-\frac1{e_1}=\frac{q-3}{E e_1}.
\]

## The target orbifold

Suppose the finite étale orbifold map has degree \(m\). Its coarse map is separable, so the target coarse curve has genus zero. At the image of the wild source mark, let \(P\) be the order of the wild inertia, \(M\) the tame order and \(B\) the sum of \(|I_j|-1\) over positive lower groups. Then \(P\ge q\), \(M_0\mid M\), and \(B\ge2(P-1)\). The wild group contains an order-\(p\) translation of lower break two. All positive breaks have the same residue modulo \(p\), so there is no break one and the first two lower groups are the full wild group. The [local constraints](../../Theorems/towers/ramification_constraints.md) give the congruence of breaks and \(M\mid B\). The latter also follows by the different formula in the tower through the fixed field of a tame complement.

Put \(A=(B-1)/(P M)\). The normalized different of this target mark is \(1+A\). The marked lift contributes \(1/E\) to \(m/(P M)\), so
\[
mA\ \ge\ (B-1)/E\ \ge\ (B_0-1)/E\ >\ \eta.
\]
Thus the target area \(\eta/m\) is less than \(A\). Since the coarse genus is zero, the sum of the normalized differents of all other marks is less than one. There is at most one other marked point, and it is tame if present. At each coarse fibre, an upstairs point with inertia \(e\) contributes local degree \(e_{\rm target}/e\), by the étale map of effective orbifolds.

## Counting both fibres at once

Allow order \(b=1\) if there is no second mark, using any ordinary second fibre. Let \(\epsilon=1\) if the source marks have the same image and zero otherwise. For \(t_0,t_1\) the counts of unmarked points in the two fibres put
\[
 \alpha=t_0+1/E+\epsilon/e_1,\qquad
 \beta=t_1+(1-\epsilon)/e_1 .
\]
The two degree counts and the area identity are
\[
                 m=PM\alpha=b\beta,\qquad
                 \beta=(B-1)\alpha-\eta .
\]

Put \(c=1\) in the merged case and \(c=e_1\) otherwise. Then \(d=c\beta\) divides \(m\) since \(c\mid b\). Also \(J=qM\alpha\) is integral since \(M_0\mid M\) and, when merged, \(e_1\mid M\). We have
\[
               m=(P/q)J,\qquad qd=c(B/M)J-qc(\alpha+\eta).
\]
As \(M\mid B\), the positive integer \(qc(\alpha+\eta)\) is divisible by \(\gcd(d,J)\). The remaining factor \(d/\gcd(d,J)\) divides \(P/q\). Hence \(d\le Pc(\alpha+\eta)\), or
\[
               (B-1-P)\alpha\le(P+1)\eta .
\]
Now \(B\ge2(P-1)\) and \(\alpha\ge1/E\) give
\[
                  \frac{P-3}{P+1}\le E\eta=\frac{q-3}{q+1}.
\]
Since \(P\ge q\), all inequalities are equalities. Thus \(P=q,\ \alpha=1/E,\ B=B_0\), and \(M_0\mid M\mid B_0=M_0\). This forces \(m=1\).

## Consequences on the shared étale tower

For a compact overgroup of the \(R_q\) normalizer, the core of the geometric deck group inside the overgroup is compact open and gives a common finite Galois étale level. Taking its finite quotient stacks exhibits the full Roquette orbifold as a finite étale atlas over the overgroup's quotient, of degree the index of the normalizer. The result above makes this index one. It applies also to Bolza by \(q=5\).

On any shared tower, unramified Hurwitz on a common connected level makes the Haar measure of each deck group proportional to the reciprocal genus defect. This also proves unimodularity by applying it to two copies of one endpoint. The normalizer index over the deck group is \(2q(q^2-1)\), giving the asserted ratio. The function \(H(q)\) is strictly increasing for \(q\ge5\), and \(H(5)/H(125)=61/16275\) in lowest terms. Dividing both measures by that of the intersection gives the two indices. A compact normal subgroup multiplies each maximal compact to a compact overgroup, so lies in both. The indices are unchanged on quotienting and the quotient remains unimodular.
