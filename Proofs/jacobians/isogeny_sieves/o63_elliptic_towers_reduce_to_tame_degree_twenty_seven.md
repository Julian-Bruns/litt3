# Proof by alternating Cartier weights and inertia

Put \(t=x^{21}\) on \(O_3\), and write its equation as \(y^2=h(t)=t^6+t^3+1\). For the elliptic map take
\[
u=t+t^{-1},\qquad v=y(t+1)/t^2,\qquad v^2=(u+2)(u^3-3u+1).
\]
The cubic model in the theorem is obtained by setting \(z=1/(u+2)\), \(w=v/(u+2)^2\), and using \((X_E,Y)=(-z,-w)\). Choose the point \(O\) at infinity with positive sign on the quartic as origin of the line-bundle calculations, so a coordinate point \(P\) represents \(P-O\). The power map and the elliptic map have no nontrivial étale intermediate covers. The same holds for their composite by the [elliptic truncation proof](elliptic_pullback_towers_truncate_without_prime_support.md).

## The six restricted loci

The [balanced Kummer calculation](balanced_kummer_theta_restriction_bounds_equivariant_covers.md) applies to \(x^{21}=t\). Write \(D_{\mathrm{base}}\) for the pullback of Raynaud theta on \(O_3\) to \(J(E^{(1)})\), and \(D_a\) for the pullback of the twisted Frobenius locus of index \(a\), \(0\le a\le4\). In the source eigenspace of the Cartier map indexed by exponent \(-j\bmod21\), with \(1\le j<21\), use \(D_a\) for
\[
 j=5j'\bmod21,\qquad a=\lfloor5j'/21\rfloor,\qquad 1\le j'<21 .
\]
The invariant eigenspace uses \(D_{\mathrm{base}}\). This indexing follows because the coefficient Frobenius map goes from the \(j'\)-space to the \(j\)-space, while Cartier is dual to it.

Each divisor has degree eight. For \(D_{\mathrm{base}}\) this is the pullback of the theta class by the degree-two elliptic map. For \(D_a\), both \(H^1\)-bundles in the Frobenius map come from negative-degree lines on \(O_3\) tensored with a varying line pulled back from \(E\). Their determinant degree on \(JE\), before the Frobenius pullback of the target parameter, is two. Indeed the pushforward of the fixed negative line to \(E\) has rank two, and Riemann–Roch on \(E\times JE\) gives determinant degree minus its rank for derived cohomology. The contribution comes from half the square of the normalized Poincaré class, of degree \(-1\). Here zeroth cohomology vanishes, so the \(H^1\) determinant has degree two. The target parameter is pulled back by the degree-five Verschiebung of \(E^{(1)}\), giving degree ten. Their difference is eight. The determinants are nonzero at the origin since \(O_{63}\) is ordinary.

The exact calculation gives the following geometric points. The numbers in parentheses are point orders in \(J(E^{(1)})\).

| Locus | Geometric points found |
|---|---|
| \(D_{\mathrm{base}},D_0,D_4\) | two of order \(3\), two of order \(9\), four of order \(5\) |
| \(D_1,D_3\) | two of order \(3\), four of order \(25\) |
| \(D_2\) | four of order \(9\), four of order \(25\) |

All prime-to-five points in the table are rational over \(\mathbf F_{25}\). The first and third rows exhaust the degree with multiplicity one at each point. In the middle row the two points of order three are the two nonzero \(\mathbf F_5\)-rational points, and are negatives of one another. Each \(D_a\) is invariant under inversion on \(JE\): the hyperelliptic involution of \(O_3\) fixes \(t\) and the permitted pole divisor and acts by inversion on \(JE\). The two order-three points therefore have equal multiplicity, at most two because there are four other points in the same divisor. These bounds suffice without specifying the multiplicities of the order-\(25\) points.

## Exact local calculation on the elliptic parameter

Represent a character line by \(P-O\) on the elliptic Frobenius twist. In the dual Frobenius test the differential on \(O_3\) has the form
\[
\omega=t^{-5}(A(t)+C(t)y)\,dt/y .
\]
For \(D_a\), it has pole allowance \(5P_0^++6P_\infty^++P_\infty^-\) and vanishes along five times the pullback of \(P\). The signs denote the two points over \(t=0,\infty\), with the plus points over \(O\). For \(D_{\mathrm{base}}\), replace the two infinity allowances by \(5P_\infty^+\). The test is \(\mathcal C(t^a\omega)=0\), with \(a=0\) in the invariant case. Since \(dt/y\) has order one at both infinities, \(A,C\) have degrees at most \(12,9\), or \(11,8\) in the invariant case. Vanishing of unwanted pole coefficients at the two minus points uses the series \(\sqrt{1+s^3+s^6}\) at zero and in the inverse coordinate at infinity. Cartier vanishing uses exactly the coefficients of powers congruent to four modulo five in \(t^a A h^2\) and \(t^a C\). Multiplication by \(t^5\) does not affect Cartier vanishing.

On the regular chart \(u\ne-2,\ v\ne0\), put \(U=T^2-uT+1\) with \(T=t^5\) in the relative Frobenius calculation. The fifth power of the lifted \(y\)-coordinate reduces to \(v((u+1)T-1)/(u+2)\) modulo \(U\), since \(v=y(t+1)/t^2\) downstairs. Split \(Ah^2\) and \(C\) into five residue blocks in \(T\). The required vanishing gives two linear equations for each residue block by taking the remainder modulo \(U\), with the indicated value of \(y^5\). This is an exact test also at \(u=2\), where the doubled point of the elliptic pullback uses the repeated root of \(U\).

The replay restrict_to_elliptic.sage in the sibling directory litt3-computation-data/o63-elliptic-theta-20261202 computes a constant basis for the pole and Cartier equations. The remaining matrix is tested through maximal minors reduced on \(v^2=(u+2)(u^3-3u+1)\). Norms of nonzero minors give a univariate candidate polynomial, and exact rank tests on its roots check the regular chart. At \(u=-2\), the pullback has both signs at \(t=-1\), so \(A,C\) must both be divisible by \((t+1)^5\). At the other points with \(v=0\), the pullback is two Weierstrass points, requiring \(A\) divisible by \((t^2- ut+1)^3\) and \(C\) by its square, using inverse Frobenius coordinates on \(O_3\). At the other infinity the vanishing is tested at the two minus points. The existing pole allowance at \(P_\infty^-\) gives a net required order of four for \(D_a\) and five for \(D_{\mathrm{base}}\). This verifies the table and its field degrees. The origin is outside every locus by ordinarity.

## Descent of both primary parts

On a pulled-back étale source \(Z\), decompose by the tame character of the elliptic isogeny and by \(\mu_{21}\), which acts over \(E\) and commutes with the isogeny deck group. The tame elliptic character lines having a nonzero exact-differential kernel belong to \(E^{(1)}(\mathbf F_{25})\), even in the presence of a \(5\)-layer. Indeed, a zero kernel at the starting tame character stays zero after tensoring by the wild filtration, or by the twisted Cartier block formula. The same formula applied on each eigenspace makes the wild nilpotence bound at most the corresponding multiplicity in \(D_a\) or \(D_{\mathrm{base}}\). It applies character by character since the tame character projectors commute with the local exact differential construction.

For \(\mu_{21}\)-exponent \(-j\), a wild block of length two can occur only for \(a=1,3\), namely at
\[
j\in\{4,9,14,19\}\ \cup\ \{2,7,12,17\}.
\]
Under multiplication by five or its inverse modulo \(21\), the only adjacent pair within this set is \(7,14\), which is trivial on \(\mu_7\). Thus on a nontrivial \(\mu_7\)-orbit every two adjacent Cartier bounds sum to at most three. The [weighted wild conductor bound](../../../Theorems/jacobians/ordinary_covers/wild_deck_conductors_from_the_cartier_kernel.md) with length two for a supersingular target shows that no nontrivial \(5\)-power character can contribute there, since \(\varphi(5)=4\).

For an actual étale map \(h:Z\to B\), let \(s\) generate the cyclic \(5\)-primary elliptic deck group, when it is nontrivial, and let \(d\) generate the order-seven inertia subgroup of \(\mu_{21}\). The action of \(d\) has fixed points above \(t=0\), and \(d,s\) commute. The preceding character bound gives \(h_*(1-s)(1-d)=0\) on Jacobians. The [mixed difference lemma](../../../Theorems/quotient_geometry/mixed_deck_differences_force_curve_maps_to_descend.md) forces invariance under \(s\) or \(d\). Invariance under \(d\) is impossible for a finite étale map with nontrivial fixed-point automorphism. This descends \(h\) through the entire \(5\)-primary factor.

The remaining Cartier character support is contained in the tame subgroup of line bundles \(E^{(1)}(\mathbf F_{25})\). The intersection of their kernels in the deck group fixes the canonical pair pulled back from \(B\). The [Wronskian reconstruction](../../../Theorems/cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md) then fixes the map itself, giving tame descent. The group \(E^{(1)}(\mathbf F_{25})\) has order \(27\), and contains full geometric three-torsion since the Frobenius polynomial of \(E\) is \(T^2-3T+5\), with distinct roots \(1,-1\) modulo three. Its exponent is nine. The isogeny with this tame character subgroup exists by duality, and its pullback dominates every descended source. Both descended legs are finite étale.

## The order-three orbit excludes the family in unbounded degree

For \(r\ge6\) with \(r\equiv1\bmod5\), the same six loci apply to \(O_{3r}\) by the balanced Kummer calculation. Tame descent by the canonical pair applies exactly as above, also in the presence of a \(5\)-layer. After that descent refine to the pullback of the degree-\(27\) tame isogeny together with the existing wild isogeny. Their fibre product is connected over \(E\) by coprimality, and the two maps from \(O_{3r}\) through \(O_3\) to \(E\) again have no nontrivial finite étale intermediate covers. The refined source is therefore connected and both legs stay étale.

The tame character group is the product of \(\ker(F+1)\), cyclic of order nine, and \(E(\mathbf F_5)\), cyclic of order three. Here \(F\) denotes \(5\)-power Frobenius on \(E(\mathbf F_{25})\). The stated orders follow from trace three and \(F^2=1\) on this group. Let \(D\) be the order-three deck subgroup annihilating the order-nine character factor. Whether a character is trivial on \(D\) is unchanged by inversion or multiplication by five, the conventions relating line bundles to differential characters.

Take the plus point over \(x=0\), and use \(x\) as parameter at each point over it. A form of \(\mu_r\)-exponent \(-j\) contributes only in orders congruent to \(r-1-j\bmod r\), because \(x\) diagonalizes inertia. The invariant part has order at least \(r-1\). Order \(k=0,1,2\) therefore uses \(j=r-1-k\). In the equation \(5j'=j+ar\), reduction modulo five gives \(a=k\) since \(r\equiv1\bmod5\). For these three orders the character-line support is contained in the prime-to-five points of \(D_0,D_1,D_2\), respectively, even in a wild layer. Indeed a tame line outside the corresponding locus still has no Cartier kernel with the wild filtration.

The replay jets_degree_27.sage verifies that the four prime-to-five points of \(D_0\) lie in the order-nine factor, and that the four of \(D_2\) all have nonzero order-three coordinate. One way to see the exhaustiveness of this check is that the script finds four such points in each case even after requiring the leading coefficient \(A(0)+C(0)\) to be nonzero. The full loci have exactly four each by the table. The two prime-to-five points of \(D_1\) are the nonzero points in the order-three factor. It follows that order zero has only the trivial character on \(D\), while orders one and two have only nontrivial characters. This conclusion requires only the character supports of the centres. It holds for arbitrary \(5\)-levels.

Suppose \(h:Z\to B\) is a finite étale second map on the refined source and \(\alpha,\beta\) its pulled-back normalized canonical pair. On a \(D\)-orbit of three points, the order-zero coefficient vectors are constant, and the order-one coefficient vectors have zero invariant part. The leading Wronskian is the determinant of these two vectors, so it has zero invariant part as well. In the Bolza identity \(W(\alpha,\beta)^2=\alpha\beta^5-\alpha^5\beta\), its square must be constant on the orbit. A function on an order-three orbit of the form \(a\eta+b\eta^2\) has square with nontrivial coefficients \(a^2\) and \(b^2\), where \(\eta\) is a nontrivial character. Hence a constant square forces that function to vanish. The canonical vanishing sequence of \(B\) then forces every point of the orbit to map to a Weierstrass point.

The order-zero coefficient vector is nonzero and constant on the orbit. Its projective ratio identifies a single Weierstrass point on the hyperelliptic pencil of \(B\). Choose a target differential nonzero there, a second one vanishing to order two there, and a local parameter at that point. The first differential's constant pulled-back leading coefficient determines the same nonzero derivative of \(h\) at all three source points. The second differential's coefficient of order two is its target leading coefficient times the cube of that derivative. It too would be constant and nonzero on the orbit. The order-two support has no trivial character, so the three coefficients sum to zero. A nonzero constant cannot have zero sum in characteristic five. This excludes the refined source for every stated \(r\) and every wild level.

## Wild affine jets for \(r\equiv3,4\bmod5\)

The same degree-\(27\) tame truncation and refinement apply to these congruences. Write \(U\) for the order-nine deck subgroup pairing with the anti-invariant character factor, and \(D\) for the order-three deck subgroup pairing with the rational factor. Use the uniformizer \(x\) on the fibres of the two points of \(O_{3r}\) over zero. Denote the paired coefficients of two normalized canonical pullbacks by \(A_0,A_1,A_2\). The weight formula now gives \((D_1,D_3,D_0)\) for \(r\equiv3\) and \((D_3,D_2,D_1)\) for \(r\equiv4\).

For \(D_1,D_3\) the only tame characters are the two nontrivial characters of \(D\). At each of the two points over zero, the tame leading jet uses just one of these characters. It is the same character for \(D_1\) and \(D_3\) at a given point and is the opposite one at the other point, by jets_degree_27.sage. The \(D_0\) characters have nontrivial restriction to \(U\), and the \(D_2\) characters have indices \(\{2,7\}\) on \(U\) for a suitable generator.

If there is a wild stage with generator \(s\), the \(D_1,D_3\) blocks have \((s-1)^2=0\) by their multiplicity bound. At a fixed point above zero and fixed \(U\)-coordinate, put \(\eta=\chi(d)\) on \(D\) where \(\chi\) denotes the tame character supported by the leading jet at that point. On \(s^\tau d\) the coefficient vector of each such weight has the form
\[
(P_0+\tau P_1)\eta+Q_0\eta^{-1},\qquad \tau\in\mathbf F_5.
\]
Indeed, its wild difference is the pullback of a tame form, whose jet uses only \(\chi\). In the \(\chi\)-space the leading coefficient detects every nonzero wild difference. If the determinant order is one, the wild difference is zero. At order two either both Smith blocks have length one and the difference is zero, or the tame space has dimension one with a nonzero leading jet. Thus if \(P_1=0\) at both base points, where the character \(\chi\) is opposite, the whole indicated \(\mu_r\)-weight is wild invariant. For the zero wild stage use the tame supports directly.

The constant term of the cubic identity for the two differentials is
\[
A_0^{[5]}=\det(A_0,A_1)A_1+\det(A_0,A_2)A_0.
\]
Here \(w'(0)=2\det(A_0,A_2)\) and \(-4=1\) in the formula for the cubic tensor. In the case \(r\equiv3\), project onto the trivial \(U\)-character. This gives \(A_0^{[5]}=w A_1\), where \(w=\det(A_0,A_1)\). Étaleness makes \(A_0\) nonzero, so \(w\) is nonzero everywhere on these fibres.

Fix \(\eta\). As functions of \(\tau\), both \(A_0,A_1\) are affine and \(w\) is quadratic at most. Since \(\tau^5=\tau\), equality of the polynomials of degree at most three on all five values forces \(w\) to be constant if \(A_1\) varies. If \(A_1\) is constant, then \(w\) is affine and \(w^5=\det(A_0^{[5]},A_1^{[5]})=w\det(A_1,A_1^{[5]})\). Thus \(w^4\) is constant, which also forces this affine \(w\) to be constant. Now write
\[
A_0=(P_0+\tau P_1)\eta+Q_0\eta^{-1},\qquad
A_1=(R_0+\tau R_1)\eta+S_0\eta^{-1}.
\]
If either linear coefficient is nonzero, both are nonzero and comparing them gives \(P_1^{[5]}\eta^{-1}=w(\eta)R_1\eta\). Hence \(w(\eta)=c\eta\) for a nonzero \(c\). Comparing the constant terms in \(\tau\) forces \(Q_0=S_0=0\), since the right side has no \(\eta\) term and the left has no trivial term. This makes \(w=\det(A_0,A_1)\) have only character \(\eta^2\), a contradiction. Both linear coefficients vanish. Applying the same argument at the other base point shows that both weights are wild invariant. Their leading coefficients now have the same single character at each point. The left side of \(A_0^{[5]}=w A_1\) has character \(\chi^5\ne1\), while the right side is invariant, again a contradiction.

For \(r\equiv4\), \(A_0\) is \(U\)-invariant and \(A_1\) uses only indices \(2,7\) on \(U\). Thus \(w^2\) is constant on a \(U\)-orbit by the Bolza Wronskian equation. If the constant is nonzero, divide \(w\) by one square root, obtaining an \(\mathbf F_5\)-valued function. Its Fourier support must be stable under multiplication by five, while \(\{2,7\}\) and its fivefold multiple are disjoint modulo nine. So \(w=0\) and all points in these fibres map to Weierstrass points. The cubic identity reduces to \(A_0^{[5]}=A_0\det(A_0,A_2)\).

Write \(A_0=P\eta+Q\eta^{-1}\), \(A_2=R\eta+S\eta^{-1}\), with \(P,R\) affine in \(\tau\) and \(Q,S\) constant. For every fixed \(\tau\), \(P,Q\) must be independent. If they were dependent, the nonzero \(A_0\) would give one Weierstrass point along the \(D\)-orbit, with derivative proportional to a nowhere-zero scalar function \(a\eta+b\eta^{-1}\). The second jet of the form with a double zero there would be proportional to its cube. That cube has invariant coefficient \(a^3+b^3\), which must vanish by the \(D_1\) support for \(A_2\). But \(a^3+b^3=0\) makes \(a\eta+b\eta^{-1}\) vanish at some cube root of unity. This contradicts étaleness.

Project \(A_0^{[5]}=A_0\det(A_0,A_2)\) to the trivial \(D\)-character. Independence gives \(\det(P,R)=\det(Q,S)=0\), since their respective coefficients are \(P,Q\). Put \(c=\det(P,S)+\det(Q,R)\). The other two projections give \(P^{[5]}=cQ\) and \(Q^{[5]}=cP\). Thus \(Q^{[25]}=c^6Q\) with \(Q\ne0\) constant, so \(c^6\) is constant. The function \(c\) is affine in \(\tau\), and \(c^6=c^5c\) on \(\mathbf F_5\) is a quadratic polynomial whose top coefficient is the sixth power of the linear coefficient of \(c\). Hence \(c\), and then \(P\), is constant. Applying this at the other base point makes the zeroth weight wild invariant. Its leading jet must then have a single tame character, contradicting the independence just proved.

## The order-nine orbit for \(r\equiv2\bmod5\)

The three weights are now \((D_2,D_0,D_3)\). On an orbit of \(U\) the supports of \(A_0,A_1,A_2\) lie in \(\{\pm2\},\{\pm2,\pm3\},\{0\}\) in \(\mathbf Z/9\), respectively. These bounds follow from the exact loci, so they apply with arbitrary wild layers. Put \(w=\det(A_0,A_1)\). Its support is contained in \(\{0,\pm1,\pm4\}\). By the Wronskian relation its square has support in \(\{\pm1,\pm3\}\), the sum of \(\{\pm2\}\) and its fivefold multiple.

Write \(c_i\) for the \(i\)-th Fourier coefficient of \(w\). The coefficients of \(w^2\) at \(\pm2\) are \(c_{\pm1}^2\), so \(c_{\pm1}=0\). Its coefficients at \(\pm4\) now give \(2c_0c_{\pm4}=0\). If \(c_0\ne0\), both \(c_{\pm4}\) vanish, contrary to the zero constant term of \(w^2\). Hence \(c_0=0\) and the constant term gives \(c_4c_{-4}=0\). The support of \(w^2\) therefore has at most one character, of index \(1\) or \(-1\).

Write \(A_0=P\eta^2+Q\eta^{-2}\) on this orbit, with \(\eta\) a primitive character of \(U\). In \(\det(A_0,A_0^{[5]})=w^2\) the coefficients at \(3,-3\) are \(\det(P,P^{[5]})\) and \(\det(Q,Q^{[5]})\). Both vanish. If \(P,Q\) were independent, each of \(P^{[5]},Q^{[5]}\) would be a nonzero scalar multiple of its own vector, so both coefficients at \(1,-1\) would be nonzero. Thus \(P,Q\) are dependent and \(w^2=0\). Along the whole orbit \(A_0\) now identifies a single Weierstrass point and gives derivative proportional to a nowhere-zero scalar function of support \(\{\pm2\}\). Its cube has no invariant part, since the triple sum of these indices is \(\{\pm2,\pm6\}\). The second coefficient of the pulled-back form with a double zero at that Weierstrass point is proportional to the cube, but \(A_2\) is \(U\)-invariant. This is impossible for a nonzero derivative.
