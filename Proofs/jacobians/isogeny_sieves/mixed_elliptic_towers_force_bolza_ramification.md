# Proof by sparse support and a gap in canonical jets

The elliptic addition law gives \(f_4=(X_f(t),yY_f(t))\), with \(X_f\) of degree four and denominator \(D(t)^2\) for the squarefree polynomial
\[
D(t)=t^2+(4c+2)t+3c+3 .
\]
The two roots of \(D\) are outside the branch set of \(Y\to\mathbf P^1_t\). The \(f_4\)-fibre of the elliptic origin has four distinct points. For \(f_3\), direct substitution verifies the elliptic equation and the degree-three coordinate \(x_E\) gives \(\deg f_3=3\). Its origin fibre consists of the three Weierstrass points above the roots of \(D_3\). Both maps are separating because their degrees are prime to five. An étale intermediate over \(E\) for \(f_3\) would give a degree-one map from the genus-two curve to an elliptic curve.

For connectedness of isogeny pullbacks it suffices to rule out an étale intermediate of \(f\) of degree two. Degree four would give a degree-one map from \(Y\) to an elliptic curve. Before identifying their targets, the two bielliptic quotients have a common coordinate \(u=t+t^{-1}\), with quartics \(v^2=(u\pm2)(u^3-3u+1)\). Each of the three roots of \(u^3-3u+1\) gives one nonzero two-torsion class on either quotient. Their pullbacks to \(JY\) agree for a given root, both represented by the two Weierstrass points above that \(u\) minus a hyperelliptic fibre. Indeed each elliptic origin in the cubic models comes from the fourth root of its quartic, at \(u=\mp2\), and its pullback is the hyperelliptic fibre at \(t=\mp1\). The three pullback classes are distinct since each degree-two elliptic map is ramified and has injective pullback on two-torsion.

The target identification used in \(g_-\) sends the three root labels by \(u\mapsto1-1/u\). This permutes them in a three-cycle. Hence for any nonzero two-torsion class on \(E\), the two summands in its pullback by \(f\) are two distinct two-torsion classes in \(JY\). The sum cannot vanish. An étale degree-two intermediate would give a nonzero class with trivial pullback. This proves the claimed connectedness over \(Y\), and it persists along the totally ramified Kummer map \(X\to Y\). The maps from the resulting sources to \(X\) are finite étale.

## The six restricted loci

Use the [balanced Kummer calculation](balanced_kummer_theta_restriction_bounds_equivariant_covers.md) with \(Y=O_3\) and \(t=x^r\). On the elliptic parameter of tame character lines one has the base Cartier locus and the five twisted loci, denoted \(D_{\mathrm{base}},D_0,\ldots,D_4\). Each has degree \(4\deg f_i\) since the corresponding class is four times the principal polarization on \(JY^{(1)}\). These classes are computed by the same Poincaré determinant calculation as for the [degree-two quotients](o63_elliptic_towers_reduce_to_tame_degree_twenty_seven.md). All miss the origin by ordinarity. The exact support table is

| Locus | \(f_3\) | \(f_4\) |
|---|---|---|
| \(D_{\mathrm{base}},D_0,D_4\) | two each of order \(3,9\), four each of order \(5,25\) | two each of order \(3,9\), four of order \(5\), eight of order \(45\) |
| \(D_1,D_3\) | twelve points of order \(7850\) | the same sixteen points of order \(391777\) in one \(5\)-Frobenius orbit |
| \(D_2\) | twelve points of order \(3925\) | sixteen points of order \(391777\) in another \(5\)-Frobenius orbit |

Each list exhausts the degree, so all these points are simple. In the first row the points of order \(3,9\) have rational \(x_E\) and nonrational \(y_E\) over \(\mathbf F_5\), so lie in the anti-invariant cyclic factor of \(E(\mathbf F_{25})\) of order nine.

The replay in the sibling directory litt3-computation-data/o3-mixed-elliptic-theta-20261202 uses the dual Cartier test
\[
\omega=(A(t)+C(t)y)\frac{dt}{yD(t)^5},\qquad \mathcal C(t^a\omega)=0 .
\]
The degrees of \(A,C\) are at most \(12,9\) in the twisted case, and \(11,8\) in the base case. The latter uses \(a=0\). The bounds allow the poles \(5 f^*(O)\) and, for \(D_a\), one additional pole at each infinity. The Cartier equations use coefficients of degree four modulo five in \(t^a A(t)(t^6+t^3+1)^2\) and \(t^a C(t)\). In each case the resulting constant space has dimension sixteen. The differential must also vanish along five times the pullback of the character point.

At an elliptic parameter \((u,v)\) with \(v\ne0\) and quartic fibre polynomial, put \(T=t^5\) and use the coefficients of \(X_f,Y_f\) raised to their fifth powers. In the fibre one has \(X_f^{(1)}(T)=u\) and \(y^5=v/Y_f^{(1)}(T)\). For each residue block of \(A(t)(t^6+t^3+1)^2\) and \(C(t)\), use these identities and take the remainder modulo the quartic fibre polynomial. The denominators from \(Y_f^{(1)}\) are units on this chart, and the full quartic with multiplicities tests the required thickening. This gives a \(20\)-by-\(16\) matrix linear in \(v\).

Multiplying the matrix by the fourth power of the leading coefficient of the fibre polynomial clears the remainder denominators. The resulting entries have degree at most four in \(u\) and are linear in \(v\), since the polynomials taken modulo the quartic have degree at most seven. For a maximal minor, reduction modulo \(v^2=u^3+4u^2+u+1\) gives \(a(u)+v b(u)\) with both degrees at most \(88\). Interpolation from \(89\) distinct \(u\) at both signs of \(v\) is therefore exact. Norms of the minors give univariate candidate polynomials, and regular-chart ranks at those roots find the sixteen points accounting for the full divisor.

The degree-three replay in litt3-computation-data/o3-degree-three-elliptic-20261202 replaces \(D\) by \(D_3\), bounds the numerator degrees by \(16,13\) in the base case and \(17,14\) in the twisted case, and requires \(D_3^3\mid A,\ D_3^2\mid C\). These divisibilities account for the Weierstrass uniformizer at the three points in the origin fibre. After the Cartier equations the basis has dimension twelve. Reduction of polynomials of degree at most eight modulo the cubic gives a \(15\)-by-\(12\) matrix. Its denominators clear with the sixth power of the leading coefficient, giving degrees at most \(90\) for the two parts of the minors. The replay uses \(91\) evaluations at both signs and finds twelve rank drops, again exhausting the divisor. Both replays use generic exact-field matrix operations.

## The two orbits cannot supply a Bolza map

Put \(n=391777\). For the two orbits a discrete logarithm calculation in \(E(\mathbf F_{5^{16}})\) gives a common cyclic subgroup of order \(n\), generated by one point in \(D_1\). Relative to it, \(5\)-Frobenius multiplies by \(b=221205\bmod n\), and a point of \(D_2\) has index \(d=186906\bmod n\). The two sets of indices are
\[
S_1=\{b^i:0\le i<16\},\qquad S_2=dS_1,\qquad S=S_1\cup S_2\subseteq\mathbf Z/n .
\]
The replay checks that each set has sixteen elements and that
\[
5S\ \cap\ \big((S\cup\{0\})+(S\cup\{0\})+(S\cup\{0\})\big)=\varnothing.
\]

In any elliptic isogeny pullback the points of order divisible by five are outside the geometric tame character group. A tame centre with zero Cartier kernel remains absent in an arbitrary wild layer by the trivial-quotient filtration of the wild pushforward. At each simple centre the Cartier block has length one by the [elliptic Cartier block formula](elliptic_pullback_towers_truncate_without_prime_support.md), so the wild deck action is trivial throughout the Cartier kernel for both maps. The normalized canonical pair of any separating Bolza map is fixed by the wild group. The Wronskian reconstruction then descends the actual map through the wild group.

For \(f_4\) apply the [cubic character bound](../../../Theorems/cartier_and_spin/cubic_character_support_forces_bolza_descent.md) on the product of the \(401\)- and \(977\)-primary parts of the tame deck group. The order-three and order-nine centres project to zero. If any large centre is present, the cyclic subgroup it generates is the order-\(n\) group used in the calculation. The triple-sum disjointness therefore removes both large orbits from the normalized pair. For \(f_3\), the \(D_1,D_2,D_3\) centres are already excluded by their orders divisible by five. In both cases the remaining tame characters belong to the same cyclic order-nine subgroup of \(E(\mathbf F_{25})\). Wronskian reconstruction gives the claimed further tame descent. Every quotient used here is an intermediate étale first leg, and the proof applies to either sign of \(c\) by conjugation.

## Ramification over the Kummer endpoints

Only the invariant Kummer weight or weights from \(D_0,D_4\) can occur in the normalized pair. At a point over \(x=0\), use \(x\) as parameter. For \(0\le j<r-1\), the order \(j\) coefficient belongs to differential character \(-(r-1-j)\bmod r\), so its weight index is \((j+1)/r-1\bmod5\) by the balanced relation \(5j'=j_0+ar\). For \(a=4\), the coefficient index is \(j\equiv4\bmod5\), which vanishes for an exact regular differential. For \(a=0\), one has \(j\equiv r-1\bmod5\). Order \(r-1\) is invariant and has that same residue. At infinity use \(1/x\); the inversion of the inertia character gives weight index \(-(j+1)/r\bmod5\) for \(j<r-1\). Now \(a=0\) is the forbidden exact residue and \(a=4\) gives \(j\equiv r-1\bmod5\). Thus at both ends the only possible residue among the first \(r\) coefficients is \(r-1\bmod5\).

The [local different bound](../../../Theorems/cartier_and_spin/one_residue_of_canonical_jets_bounds_ramification.md) applied with \(R=r\) and the canonical pencil of \(B\) gives different exponent at least \(\lceil(r-2)/3\rceil\). For \(r\ge3\) this is positive. For \(r=2\), the surviving residue is one, so order zero already vanishes in both differentials and the different exponent is at least one. Each lift of any of the four points over zero and infinity satisfies the bound. There are exactly \(4\deg(Z/X)\) such lifts because the first leg is étale, giving the normalized inequality and exclusion.
