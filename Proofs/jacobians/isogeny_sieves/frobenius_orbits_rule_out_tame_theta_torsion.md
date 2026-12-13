# Proof by Frobenius displacement on an abelian surface

Work on \(A=J(X^{(1)})\), with principal polarization class \(H\), and write \(\Theta\) for the Raynaud theta divisor. Its numerical class is \((p-1)H\), and each reduced irreducible component \(C_i\) is ample. Indeed [Tong, §1.2](https://arxiv.org/abs/0712.2046) gives the class, and a nonample component on an abelian surface would be an elliptic translate, excluded by the [Frobenius rank bound](../../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md). Put \(d_i=H\cdot C_i\). Then \(2\le d_i\), \(\sum_i d_i\le2(p-1)\), and \(C_i^2\le d_i^2/2\) by Hodge index. The first lower bound uses \(H^2=2\) and the fact that the positive self-intersection \(C_i^2\) is even by adjunction.

The stabilizer of \(C_i\) has at most \(C_i^2\) geometric points. One can choose a distinct translate \(C_i+t\), and the stabilizer acts freely by translations on the finite nonempty intersection \(C_i\cap(C_i+t)\). Thus if \(N\) has all its prime factors above \(2(p-1)^2\), no nonzero point of \(A[N]\) stabilizes an individual component. The same holds for any translate of the component. For \(k_i\) points of \(A[N]\) in a translate of \(C_i\), count the \(k_i(k_i-1)\) ordered differences. Each nonzero difference contributes at most \(C_i^2\) because the corresponding intersection is proper, and there are at most \(N^4-1\) possible differences. Summing \(k_i\le1+\sqrt{C_i^2}\,N^2\) gives the bound
\[
\#\bigl((\Theta+t)\cap A[N]\bigr)\le (p-1)+\sqrt2(p-1)N^2
\]
for any geometric translation \(t\), when \(N\) is prime to \(p\).

## Large primes and displacement

Let \(F\) be the \(q\)-power Frobenius and let \(L\) be as in the statement. By irreducibility, \(F\bmod\ell\) on \(T_\ell A\) is multiplication by a root of \(P_X\bmod\ell\). Its order is \(L\) on every nonzero point of \(A[\ell]\). The second polynomial condition gives \(F^L-1=\ell U\) with \(U\) invertible on \(T_\ell A\). Indeed, divide \(T^L-1\) by the monic \(P_X\). Its remainder is divisible by \(\ell\), and the divided remainder is nonzero in the degree-four residue field by the mod-\(\ell^2\) test. Cayley–Hamilton gives the formula. If \(e\) is prime to \(\ell\), \(F^{Le}-1\) has the same property by the geometric sum identity.

Choose \(e\) so \(F^{Le}\) fixes the components of \(\Theta\). The component permutation has order dividing \((p-1)!\), so \(\ell\nmid e\). If a point \(z\in \Theta\cap A[\ell^\infty]\) is moved by \(\sigma=F^{Le}\), its \(\sigma\)-orbit has \(\ell\)-power length at least \(\ell\). The [last primary orbit lemma](../../../Theorems/jacobians/torsion/uniform_torsion_cosets_on_bounded_degree_subvarieties.md) supplies a power of \(\sigma\) displacing \(z\) by a nonzero \(t\in A[\ell]\). This displacement is the same at every point of the \(\sigma\)-orbit, since \(\sigma\) fixes \(t\). If \(z\in C_i\), the entire orbit belongs to \(C_i\cap(C_i-t)\), whose cardinality is at most \(C_i^2<\ell\). Therefore \(z\) is fixed by \(\sigma\) and belongs to \(A[\ell]\). Every nonzero such point has an \(F\)-orbit of length \(L\). The point count bound for \(N=\ell\) excludes it under the last inequality. For abelian étale covers of \(\ell\)-power degree all nontrivial character lines therefore have zero Cartier kernel. The complementary summand to the base Jacobian is ordinary by the [character argument](fixed_prime_support_abelian_towers_truncate_for_nonordinary_targets.md). This does not require the origin to be outside \(\Theta\).

## Exact two-primary computation on the stated curve

For \(f=x^5+x^3+2x+2\), let \(X:y^2=f(x)\). The affine point counts with infinity give \(\#X(\mathbf F_5)=5\) and \(\#X(\mathbf F_{25})=31\), so the Weil polynomial is \(T^4-T^3+3T^2-5T+25\). The curve is ordinary. Its irreducible quintic gives three length-five Frobenius orbits of nonzero two-torsion, corresponding to the pairs of Weierstrass points. One orbit consists of pairs with infinity, and the other two consist of pairs of finite roots with separation one or two in the Frobenius cycle.

The computation tests the Raynaud locus using Mumford coordinates. Write a reduced divisor as \((u,v)\), with \(v^2\equiv f\bmod u\) and \(n=\deg u\le2\). The local exactness condition for the inverse line bundle is that a nonzero differential \((a(x)+b(x)y)\,dx/y\) vanish along five times the reduced divisor and have pole order at infinity at most \(5n\). The degrees are \(2\deg a\le2+5n\) and \(5+2\deg b\le2+5n\). On the \(\mathbf F_5\)-model one can use the same coordinates on the Frobenius twist, since the divisor of the pulled-back line bundle lies at the inverse Frobenius points and the Raynaud locus is Frobenius-stable. Inversion also preserves the locus, by the Cartier duality of the exact differential bundle.

Cartier vanishes precisely when \(af^2\) has zero coefficients in powers \(x^{5i+4}\). The \(b\,dx\) part has no such powers. At a finite Weierstrass point with \(x=r\), the local parity in the parameter \(y\) requires \(a\) divisible by \((x-r)^3\) and \(b\) by \((x-r)^2\). For the non-Weierstrass part \(u_{\mathrm{un}}\), the vanishing condition is
\[
af^2+bv^5\equiv0\bmod u_{\mathrm{un}}^5 .
\]
Here \(f\) is a unit at the selected points, and \(y^5=v^5\) modulo the indicated thickening. These are linear tests, also covering repeated non-Weierstrass points.

On the chart \(u=x^2-sx+t\) with \(u\) coprime to \(f\), split \(af^2\) into five residue blocks in \(x^5\). For \(n=2\) the \(b\)-coefficients are free in residues \(0,1,2,3\), and residue four gives the three Cartier equations. For the other four residues, the remainder modulo \(u\) of each block must be proportional to \(v\), in the \(x^5\)-coordinates on the twist. This yields a \(7\times7\) determinant on the seven \(a\)-coefficients. The symbolic chart uses the sign-free ratio \(w=v(0)/v_1\) when the linear coefficient \(v_1\ne0\). The relation \(v^2\equiv f\bmod u\) then gives
\[
F_1(w^2-t)-F_0(s+2w)=0,\qquad f\bmod u=F_0+F_1x .
\]
Pseudo-reducing the determinant in \(w\) modulo this quadratic gives \(D(s,t)w+E(s,t)\), clearing powers of \(F_1\). Away from \(F_1D=0\) the equation \(w=-E/D\) projects the remaining chart to one degree-eight plane curve over \(\mathbf F_{5^5}\). The replay verifies the factorization and checks each discarded chart, including \(v_1=0\), \(F_1=0\), \(D=E=0\), and divisors meeting a Weierstrass point.

For a representative two-torsion class \(T=(d,0)\), Cantor addition uses a numerator \(b_T=d(vd^{-1}\bmod u)\), where \(d\) is invertible modulo \(u\). The translated first coordinate is the monic normalization of \((f-b_T^2)/(ud)\), and the translated second coordinate is \(-b_T\) reduced modulo that polynomial. The calculation clears denominators and uses the known square of the scaling coefficient of \(v\). Substituting these into the determinant gives the second plane equation. Each of the three intersections is proper. To see the scope of this check, the source boundary on \(\Theta\) is finite by the nonzero univariate boundary equations and the coprime plane equations on \(F_1D=0\). A translated point on the boundary likewise gives finitely many choices. On the common open chart the replay verifies that the two plane equations have no common component. Hence each full translate intersection \(\Theta\cap(\Theta-T)\) has at most \(\Theta^2=32\) geometric points.

Each possible two-primary point in those intersections is rational over a two-power extension of \(\mathbf F_{5^5}\). The replay factors the resultants and checks one representative of every coordinate orbit of two-power degree on the common chart, then checks the boundary. The three common open intersections give \(7,1,1\) such residue orbits, with no point of two-primary order. The \(\mathbf F_{5^{10}}\)-rational two-Sylow subgroup of the Jacobian has order \(256\), computed from the Weil polynomial. The replay generates and checks every point of this subgroup. Now \(F^5\) fixes \(A[2]\), so \(F^{10}\) is the identity modulo four on \(T_2A\). If a two-primary point of \(\Theta\) lay outside the checked low group, the last primary orbit lemma for \(F^{10}\) would place it in one of the checked translate intersections. This proves the claimed absence.

## Mixed prime support

Let \(S_+\) be the seven listed odd primes and \(L_\ell\) the Frobenius orders in the table below. The replay checks irreducibility, the exact orders and the mod-\(\ell^2\) conditions. It also checks \(v_2(L_\ell)\le2\), that \(\ell\nmid L_{\ell'}\) for distinct listed primes, and for each nonempty subset \(I\subseteq S_+\) the inequality
\[
\frac{\operatorname{lcm}_{\ell\in I}(L_\ell)}
{\gcd(20,\operatorname{lcm}_{\ell\in I}(L_\ell))}
>4+6\left(\prod_{\ell\in I}\ell\right)^2 .
\]

| \(\ell\) | \(79\) | \(131\) | \(271\) | \(311\) | \(479\) | \(491\) | \(503\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| \(L_\ell\) | \(243438\) | \(1115530\) | \(1982934\) | \(14991910\) | \(54836638\) | \(59065090\) | \(127011020\) |

Suppose \(z=a+\sum b_\ell\in\Theta\), where \(a\) is two-primary and each \(b_\ell\) is \(\ell\)-primary. To isolate one large prime, take a power of \(F\) divisible by \(L_\ell\), the component permutation order, and all the other primary orbit lengths. The power can be chosen with exponent prime to \(\ell\) after division by \(L_\ell\). Indeed the other large-prime orbit lengths divide \(L_{\ell'}\ell'^{\,j}\) for some \(j\), and the two-primary orbit length divides \(5\cdot2^j\) for some \(j\). The argument on a single component then shows \(b_\ell\in A[\ell]\).

If some \(b_\ell\ne0\), let \(I\) be their support and \(L_I=\operatorname{lcm}_{\ell\in I}L_\ell\). Take \(\sigma=F^{\operatorname{lcm}(10,12,L_I)}\), which fixes those components, the summands \(b_\ell\), and \(A[4]\). If it moves \(a\), a nonzero two-torsion displacement puts \(z\) in a translate intersection defined over \(\mathbf F_{5^5}\). The \(F^5\)-orbit of \(z\) would have length at most \(32\), while its projection to the sum of the \(b_\ell\) already has orbit length \(L_I/\gcd(5,L_I)>32\). Thus \(\sigma\) fixes \(a\), and \(F^{20}\) fixes \(a\) because the two-primary orbit length divides \(5\cdot 2^j\) and the chosen exponent has two-adic valuation at most two. The orbit of \(\sum b_\ell\) under \(F^{20}\) now lies in the translate \(\Theta-a\) inside \(A[\prod_{\ell\in I}\ell]\). The point count bound contradicts the displayed inequality. The case \(I=\varnothing\) is excluded by the two-primary computation.

The Raynaud character test then makes each abelian étale \(S\)-cover ordinary, since each character kernel of Cartier vanishes. For a first-leg closure with normal Sylow \(5\)-subgroup \(P\), the quotient by \(P\) is one of these ordinary covers. Deuring–Shafarevich for the étale \(P\)-cover preserves ordinarity, so the closure and every intermediate source are ordinary. An étale map to a nonordinary endpoint would embed its Jacobian up to isogeny in the ordinary one, which is impossible.

## Replay

In the sibling directory litt3-computation-data/raynaud-two-primary-20261202, run certify_two_primary.sage and large_prime_orbits.sage using Sage. The first loads cartier_membership.sage, project_to_mumford_u.sage and two_power_arithmetic.sage. All calculations are exact finite-field arithmetic, polynomial elimination, and Jacobian arithmetic.
