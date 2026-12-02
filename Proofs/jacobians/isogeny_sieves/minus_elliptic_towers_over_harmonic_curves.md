# Proof by cubic support and three-torsion jets

The map \(O_{3r}\to O_3\) is totally ramified over zero and infinity, and the degree-two map \(O_3\to E^-\) is ramified. A connected étale isogeny has connected pullback through both maps, since neither map has a nontrivial étale intermediate cover. In particular the entire deck group of the isogeny acts freely on its pullback source over \(O_{3r}\).

## Cartier support

As in the [balanced Kummer calculation](balanced_kummer_theta_restriction_bounds_equivariant_covers.md) and the [first elliptic quotient calculation](o63_elliptic_towers_reduce_to_tame_degree_twenty_seven.md), the invariant part of the Cartier kernel uses the elliptic restriction \(D_{\mathrm{base}}\) of Raynaud theta on \(O_3\). A nontrivial \(\mu_r\)-eigenspace with differential character \(-j\bmod r\) uses the restriction \(D_a\) of the twisted Frobenius determinant, with
\[
5j'=j+ar,\qquad 1\le j,j'<r,\qquad 0\le a\le4 .
\]
All six effective divisors have degree eight. The degree argument for the first elliptic quotient applies to this degree-two quotient as well. They miss the origin by ordinarity of the harmonic curves.

Use the cubic model \(Y^2=X_E^3+4X_E^2+3X_E+4\), with \(X_E=3/(u-2)\) and \(Y=3v/(u-2)^2\). The quartic infinity with \(v/u^2\to1\) gives \(O=(0,3)\) on that model, and a point \(P\) of the parameter curve denotes the line \(P-O\). The exact rank tests give the following supports.

| Locus | Geometric points found |
|---|---|
| \(D_{\mathrm{base}},D_0,D_4\) | two rational points of order \(3\), four points of order \(5\) in one degree-four orbit |
| \(D_1,D_3\) | the same eight points of order \(577\), in one degree-eight orbit |
| \(D_2\) | four nonrational points of order \(3\) in two degree-two orbits, four points of order \(25\) in one degree-four orbit |

The last two rows exhaust the degree with multiplicity one at each point. For the first row the list exhausts the support by the exact rank tests on the affine chart and boundary. The curve has Frobenius polynomial \(T^2+3T+5\), so the rational three-torsion is a line \(L\) in the geometric three-torsion \(V\). The order-three points of \(D_2\) lie outside \(L\).

The external replay restrict_to_minus_elliptic.sage in litt3-computation-data/o63-elliptic-theta-20261202 implements the following rank tests over finite fields. For \(D_a\) use the differential \(t^{-5}(A+Cy)dt/y\) with pole allowance \(5P_0^-+6P_\infty^++P_\infty^-\), and require it to vanish on five times the pullback of \(P\). For \(D_{\mathrm{base}}\), replace the two infinity allowances by \(5P_\infty^+\). The degrees of \(A,C\) are bounded by \(12,9\) or \(11,8\), respectively. Retain the pole equations and the equations \(\mathcal C(t^a\omega)=0\), taking \(a=0\) in the invariant case. For a regular affine point divide the five residue columns as in the first elliptic quotient, now with
\[
 y^5=\frac{v((u-1)T-1)}{u-2},\qquad T^2-uT+1=0,\qquad T=t^5 .
\]
The two points above \(u=2\) have \(t=1\), so both \(A,C\) must vanish modulo \((t-1)^5\). At the other points with \(v=0\), the two pullback points are Weierstrass and the same quadratic divisibility test as for the first quotient applies. The other infinity pulls back to \(P_0^++P_\infty^-\). At \(P_\infty^-\), retain its original allowance when imposing the fivefold zero. In the twisted case the net required order there is four, and the coefficients of degree at least three in \(A-Cy\) at infinity must vanish. Norms of the affine maximal minors provide a finite candidate list, and ranks at those candidates and the boundary give the displayed supports. The point count on the cubic yields trace \(-3\).

## Eliminate the large tame characters

Use the characters of the prime-to-five deck group of any elliptic pullback source. Tame centres outside these divisors remain absent with arbitrary wild layers, by the trivial-quotient filtration of the wild pushforward. All characters in the Cartier kernel therefore come from order-three points or the indicated order-\(577\) orbit. In particular, descent by the normalized canonical pair removes the common annihilator of these centres.

On the \(577\)-primary deck group the eight possible nonzero characters lie on one line over \(\mathbf F_{577}\). Frobenius has distinct eigenvalues there since its discriminant is \(-11\), and at most one eigenvalue can have order dividing eight, since its determinant is five and \(5^8\equiv-4\bmod577\). The degree-eight orbit lies in that eigenspace and the eigenvalue has order eight. Relative to a generator, its indices are a scalar multiple of the multiplicative subgroup \(S\) of order eight of \(\mathbf F_{577}^{\times}\).

Put \(Q=S\cup\{0\}\). The test \(5S\cap(Q+Q+Q)=\varnothing\) is an exact calculation in \(\mathbf Z/577\), using \(S=\{1,24,152,186,391,425,553,576\}\). It is unchanged by scaling \(S\). The [cubic support bound](../../../Theorems/cartier_and_spin/cubic_character_support_forces_bolza_descent.md) now forces both canonical pullbacks to be invariant under the entire \(577\)-primary group. The separating map to \(B\) descends. Together the tame descents leave only a subgroup of \(V=E^{-(1)}[3]\) as tame character group. Refine to all of \(V\) by pulling back the corresponding degree-nine isogeny together with the existing wild stage. The pullbacks are connected and we still have two finite étale maps on one source.

## Orders at a point over zero

Use \(x\) as uniformizer at every lift of a fixed point of \(O_{3r}\) over \(x=0\), and choose coordinates on the normalized canonical pair by writing it as \(\sum_{k\ge0} A_k x^k dx\), with each \(A_k\) a two-vector. The inertia action \(x\mapsto\zeta x\) shows that in order \(k=0,1,2\) the differential character is \(-j\) for \(j=r-1-k\). Thus the support of \(A_k\) is governed by \(D_{(k+1)/r-1\bmod5}\). The ordered list of loci at these orders is
\[
\begin{array}{c|c}
r\bmod 5 & (a_0,a_1,a_2)\\ \hline
1 & (0,1,2)\\
2 & (2,0,3)\\
3 & (1,3,0)\\
4 & (3,2,1).
\end{array}
\]
After the \(577\)-descent the normalized pair has zero components in the \(D_1,D_3\) weights. For \(r\equiv3,4\), this makes both canonical forms vanish over \(x=0\), incompatible with étaleness. For \(r\equiv1\), the first-order vector is zero, so the order-zero Wronskian vanishes and every lift maps to a Weierstrass point of \(B\). Let \(D\) be the order-three deck subgroup annihilating \(L\). The zeroth vector is nonzero and constant on a \(D\)-orbit, and the second vector has no invariant character there because \(D_2\)'s tame points lie outside \(L\). The zeroth vector gives both the common Weierstrass point and, upon fixing a target parameter there, the same nonzero derivative. A target canonical form with a double zero at that point then gives a nonzero constant second coefficient on that orbit, contradicting the absence of the trivial character.

## The wild descent and opposite jets for \(r\equiv2\bmod5\)

Let \(s\) generate the wild deck group if it is nontrivial. On every character outside \(L\) in \(V\), the Cartier kernel is supported only in \(D_2\) weights. These are simple centres, so the wild deck action is trivial on those Cartier blocks by the [elliptic Cartier block formula](elliptic_pullback_towers_truncate_without_prime_support.md). Their Frobenius orbits stay outside \(L\), and each adjacent sum in the [weighted wild conductor bound](../../../Theorems/jacobians/ordinary_covers/wild_deck_conductors_from_the_cartier_kernel.md) is at most two. The Jacobian of \(B\) is superspecial, so \(\varphi(5)=4>2\) excludes a nontrivial wild character in any of these tame sectors from contributing to a map to \(JB\).

Consequently \(h_*(1-s)(1-d)=0\) for a generator \(d\) of \(D\). The [mixed difference lemma](../../../Theorems/quotient_geometry/mixed_deck_differences_force_curve_maps_to_descend.md) applies because \(s,d\) commute and have coprime odd orders. Invariance under \(d\) would make \(A_0=0\), since \(A_0\) uses only \(D_2\). Hence \(h\) is invariant under \(s\). The quotient by the wild group preserves both finite étale maps. If we had first refined to full \(V\), invariance under the original refinement group holds as well, so the original map descends to the corresponding tame intermediate first leg.

Work on the resulting degree-nine pullback with full tame character group \(V\), and write \(V=L\oplus L_-\) for the rational and anti-invariant lines of Frobenius. Let \(\pi:V\to L\) be the projection. The replay jets_minus_elliptic.sage in the same sibling directory checks the following facts for the two points over \(x=0\).

- In \(D_0\), the leading coefficient of an exact differential can be nonzero only at the character \(\lambda\) on the negative point and only at \(-\lambda\) on the positive point, for some \(\lambda\in L\setminus\{0\}\).
- In \(D_2\), each of the four order-three characters \(\chi\) has \(\pi(\chi)\in\{\lambda,-\lambda\}\). In the one-dimensional space for \(\chi\) and a fixed \(\mu_r\)-weight governed by \(D_2\), the leading coefficient is nonzero at both points for every nonzero form in that space.

To check these assertions, use the same matrices as for the supports, taking their kernels at the order-three points. At the point over \(P_0^-\) the leading coefficient is tested by \(A(0)-C(0)\). At the point over \(P_0^+\) it is tested by the coefficient of degree five in \(A+C\sqrt{1+t^3+t^6}\), or of degree ten when \(P\) is the other infinity and the fivefold zero must be removed. These tests are up to multiplication by nonzero scalars from the differential and local line trivializations. The two \(D_0\) characters come from the points \(u=2\) and the other infinity. The latter is the negative of the former on the translated cubic. The dimension-one assertion for \(D_2\) also follows from simplicity of its points.

At either point, \(A_2=0\) by the \(577\)-descent. In the cubic identity the coefficient \(w=W(\alpha,\beta)/(dx)^3\) has \(w(0)=\det(A_0,A_1)\) and \(w'(0)=2\det(A_0,A_2)=0\). Taking the constant terms for both normalized differentials gives the vector equality
\[
A_0^{[5]}=\det(A_0,A_1)A_1
\]
on the full tame deck orbit. At the negative point, the right side has only projected characters \(\pi(\psi)+2\lambda\), where \(\psi\) ranges over the \(D_2\) three-torsion support. For \(\pi(\chi)=\lambda\), the projected character \(5\pi(\chi)=-\lambda\) cannot be such a sum, since that would require \(\pi(\psi)=0\). The \(\chi\)-coefficients of \(A_0\) with \(\pi(\chi)=\lambda\) therefore vanish. By the one-dimensional jet test the corresponding actual differential components vanish everywhere. At the positive point the same argument with \(-\lambda\) kills all the components with \(\pi(\chi)=-\lambda\). This removes the whole zeroth jet, contradicting étaleness of \(h\).

## All degree-two elliptic quotients of \(O_3\)

The automorphism group of \(O_3\) has order twelve by the [genus-two atlas calculation](../../../Theorems/deformations/genus_two_non_shimura_bolza_controls_shimura_collapse_and_p_divisible_no_go_barrier.md). It is generated by the order-three rotation of \(t\), the lift of \(t\mapsto1/t\) with \(y\mapsto y/t^3\), and the hyperelliptic involution, since these already give twelve distinct automorphisms. The six nonhyperelliptic involutions are the three reflected rotations of this lift and their products with the hyperelliptic involution. They form two conjugacy classes, represented by the two elliptic quotients studied here. All these conjugacies lift along \(t=x^r\) using scalings \(x\mapsto\zeta x\) with \(\zeta^{3r}=1\), inversion with \(y\mapsto y/x^{3r}\), and hyperelliptic inversion. Thus changing the elliptic map within either conjugacy class gives an isomorphic tower. The isomorphism identifying its elliptic quotient may translate the origin, which also leaves the family of isogeny pullbacks unchanged since any isogeny is surjective.
