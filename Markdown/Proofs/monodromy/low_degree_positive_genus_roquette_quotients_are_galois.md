# Rational Weierstrass fibres and the Galois quotient

## Counting rational pairs

Let \(g\) be the genus of the normalization of the bidegree-\((r,r)\) image and \(\Delta=(r-1)^2-g\) its singularity defect. The number of smooth rational pairs is at least
\[
 r(Q+1-h)-2(2g-2+2r)-2\Delta
 \ \ge\ r(Q+1-h)-4r(r-1).
\]
Indeed a ramified point of index \(e\) costs at most twice its different exponent in sheets. A singularity of defect \(\delta\) has at most \(\delta+1\le2\delta\) branches.

If the claimed bound fails, the last expression exceeds \(Q+1+2(r-1)^2\sqrt Q\). It also exceeds \(2r^2\), since failure implies \(\sqrt Q>2r-1\). This forces equality of the image with its Frobenius conjugate by intersection, so the image and its normalization descend to \(\mathbf F_Q\). The smooth pairs lift to rational points, contradicting Hasse–Weil.

## The fibre square

Let \(f:R_Q\to Y\) be the separating map, and first suppose \(Y\) has positive genus. Pushing forward the divisors of the hyperelliptic pencil gives linearly equivalent divisors \(f(P)+f(\iota P)\) of degree two on \(Y\), where \(\iota\) is the Roquette involution. They vary because \(f\) is surjective, and their linear system defines a degree-two map \(z:Y\to\mathbf P^1\). A fixed point of the linear system would give a degree-one map and force \(Y\) rational. The two involutions intertwine through \(f\), including when \(Y\) is elliptic and \(z\) is the pencil of the given degree-two divisor. There is an induced separating map \(\phi:\mathbf P^1_x\to\mathbf P^1_z\) of degree \(d\).

The involution sends a Weierstrass point to itself, so all \(x\in\mathbf P^1(\mathbf F_Q)\) map to branch values of \(z\). In an unramified \(\phi\)-fibre meeting \(\mathbf P^1(\mathbf F_Q)\), every point is a Weierstrass abscissa. Indeed composing the local degrees along the square gives \(2e_f=e_x\) at each such point.

If \(Y\) is rational, then \(g(R_Q)>d-1\) by the numerical hypothesis. Castelnuovo–Severi forces \(f=\phi(x)\) for a rational map \(\phi\) of degree \(d/2\). In an unramified \(\phi\)-fibre meeting \(\mathbf P^1(\mathbf F_Q)\), the local degree of \(f\) is two at the given Weierstrass point, so all its abscissae are Weierstrass by uniformity of the local degree.

Normalize any off-diagonal geometric component of \(\phi(x)=\phi(x')\). The two projections are separating of equal degree \(r\le d-1\), by composing with \(\phi\). Exclude as inputs only the rational **ramification points** of \(\phi\), at most \(h=2(d-1)\). When \(x\) is any other rational input and the first projection is unramified, the equality of composites forces \(\phi\) unramified at \(x'\) as well. Hence \(x'\) is rational by the same local-degree argument above, even if other points of that fibre ramify.

For \(r\ge2\) the count gives
\[
 Q+1\le2(d-2)\sqrt Q+8(d-1),
\]
impossible for \(\sqrt Q\ge2d\). Thus every component is a graph, and its projectivity is defined over \(\mathbf F_Q\) since at least three rational inputs have rational outputs. The graphs exhaust the generic fibre, giving the quotient of the line.

Each of these projectivities lifts to two automorphisms of \(R_Q\), since it preserves the full branch set. For positive-genus \(Y\), write \(k(Y)=k(z,w)\) with \(w^2\in k(z)\). Of the two lifts, one fixes \(f^*w\), since \(\iota\) flips its sign. For rational \(Y\) both lifts fix \(f=\phi(x)\). This gives \(d\) automorphisms over \(Y\), establishing the Galois assertion.

In characteristic five, the projective stabilizer of the branch set is \(\operatorname{PGL}_2(\mathbf F_Q)\), since any permutation of three rational coordinates by a projectivity determines a projectivity over the finite field. Its inverse image in the hyperelliptic automorphism group has order \(2Q(Q^2-1)\). This order is coprime to \((Q-3)/2\). The latter is odd and prime to \(Q\), and every odd prime dividing it sees \(Q^2-1\equiv 8\). An étale degree divides \((Q-3)/2\) by Hurwitz. A Galois first degree also divides the automorphism order. These divisibilities prove both consequences.

[Statement](../../Theorems/monodromy/low_degree_positive_genus_roquette_quotients_are_galois.md)
