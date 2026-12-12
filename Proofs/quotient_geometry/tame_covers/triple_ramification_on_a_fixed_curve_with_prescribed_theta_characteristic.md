# Proof by splitting odd poles independently

[Statement](../../../Theorems/quotient_geometry/tame_covers/triple_ramification_on_a_fixed_curve_with_prescribed_theta_characteristic.md). Write \(T\) for the reduced divisor of points where images are prescribed. Take the target coordinate so those images are finite. We first give the deformation criterion. We then construct pencils meeting it in every sufficiently large degree.

## A criterion on a fixed source

For now assume \(p\ge5\). Suppose \(f_0\) has poles of odd orders \(m_i\ge3\) prime to \(p\), and its only other ramification is triple, at a set \(S\) disjoint from \(T\). At \(P\in S\) use the linear functional
\[
 \ell_P(Q)=\operatorname{Res}_P(Q/df_0),\qquad
 Q\in H^0(C,\omega_C^2(T)).
\]
Assume \(\deg f_0>g(C)-1\) and that the \(\ell_P\) span the dual space even on removing any two or fewer of them. Then one can split all the poles into triple ramification while fixing the images on \(T\), separating all branch values and avoiding any given finite set of values.

Indeed for a map of sufficiently large degree the scheme of maps with source and target fixed is smooth at \(f_0\), with tangent space \(H^0(C,f_0^*T_{\mathbf P^1})\). The obstruction group \(H^1(C,f_0^*T_{\mathbf P^1})\) vanishes by degree. Locally at a point of tame index \(m\), in suitable parameters the map is \(t^m\). In the completed deformation space one can put the deformed map in the form
\[
 t^m+\sum_{j=0}^{m-2} b_j t^j
\]
by changing the source parameter, with each \(b_j\) zero at the origin. In each successive power of the maximal ideal remove the terms divisible by \(t^{m-1}\) using the derivative \(mt^{m-1}\). This also shows the first variations are the local classes modulo \(t^{m-1}\). Use \(1/f\) at the poles and \(f-f_0(P)\) at the finite triple points.

Take **all** these coordinates at the poles, \(b_1\) at every point of \(S\), the evaluation at every point of \(T\), and optionally \(b_0\) at up to two points of \(S\). They are independent formal parameters. To see this, first take the full local data, including all \(b_0\)'s. The exact sequence
\[
 0\longrightarrow T_C(-T)\xrightarrow{df_0} f_0^*T_{\mathbf P^1}
 \longrightarrow J\longrightarrow 0
\]
has quotient precisely that full infinitesimal data. Its cokernel on global sections is \(H^1(T_C(-T))\). A constant variation at \(P\in S\) maps by the connecting homomorphism to the principal part of \(1/df_0\), pairing with \(Q\) by \(\ell_P(Q)\). Thus the omitted constant variations surject onto the cokernel. The selected coordinates have surjective differential, as claimed.

Set all \(b_1\) at \(S\) to zero and hold the evaluations fixed. The old triple points persist. For each odd pole order \(m=2k+1\) choose a monic polynomial \(P_m\) of degree \(m\) with vanishing coefficient in degree \(m-1\), derivative a scalar times the square of a squarefree degree-\(k\) polynomial, and distinct finite critical values. Here is an elementary construction.

* If \(p\nmid k(k+1)\), integrate \(m(t^k+1)^2\). If \(p\mid k\), use \(m(t^k+t+1)^2\), and if \(p\mid k+1\), use \(m(t^k+t)^2\). The inner polynomials are squarefree. In each case no exponent actually occurring in the square is \(-1\bmod p\).
* At the \(k\) distinct critical points the polynomial has index three. In the space of monic polynomials one can independently prescribe the first variations of value and linear term at all \(k\) points by interpolation through degree \(2k-1\). Equivalently, impose vanishing of the first and second derivatives at moving points. The third derivatives are units there, so moving the points solves the second derivative equations. Thus the critical values vary freely on this locus near the given polynomial. Take them distinct and translate the variable to kill the coefficient of degree \(m-1\).

In the formal family use \(s^m P_m(t/s)\) at a pole, with a formal parameter \(s\). This prescribes only allowed coefficients, all zero at the origin except the leading one. It gives \(k\) triple points and accounts for the whole local different. Independent added constants of positive parameter order separate the values between poles, and keep them off the forbidden list. These choices can be made along one formal arc. For clarity, adjoin independent variables for the added constants and \(s\), and leave the unused smooth coordinates free. Equalities between old branch values, or with a forbidden value, are proper closed conditions in this power series space, by the independence with either one or two optional \(b_0\)'s even after the pole substitutions. Old and new values have different specializations. Avoid the finitely many failures by a general line through the origin, using the lowest nonzero terms.

The arc gives an actual family over \(k[[s]]\) by the scheme of maps. The local critical sections are actual sections, by substitution in the completed local rings at their specializations. Riemann–Hurwitz leaves no other ramification. The half ramification divisor specializes to the original half ramification divisor, since \(k\) new sections specialize to the pole of order \(2k+1\). Subtracting the pullback of infinity gives the half divisor of the differential. Its line bundle is constant since the scheme of square roots of \(\omega_C\) is finite étale. All the required conditions are of finite type, using marked ramification points and the Picard scheme, so existence on the generic fibre gives existence over the algebraically closed field.

## Building the initial maps

Adapt the [spin section argument](../odd_tame_pencils_with_one_pole_and_only_triple_finite_ramification.md) to \(p\ge5\). Identify the points of the first Frobenius twist with those of \(C\). On the twist put \(E=F_*L\), with perfect symmetric pairing \(\langle v,w\rangle=\mathcal C(vw)\) valued in the canonical line \(\mathcal L\) of the twist. In a formal spin frame squaring to \(dz\), the fibre is the length-\(p\) jets with pairing given by coefficient \(p-1\) of the product. In its smooth quadric of isotropic lines, jets divisible by \(z^2\) have codimension two. The remaining equation after the two linear conditions is nonzero since the square of \(z^{(p-1)/2}\) has coefficient one there.

Choose a point \(O\) outside \(T\), and on the affine complement \(U\) split
\[
 E=\mathcal O e\oplus\mathcal L\oplus N
\]
with the first two summands a hyperbolic plane, orthogonal to \(N\). Indeed Tsen gives a totally isotropic plane at the generic point, by splitting twice since \(p\ge5\). Saturate it on \(U\) and split off a free summand using the structure of projective modules over a Dedekind domain. This gives \(e\). Split pairing against \(e\) by affineness and subtract half the self-pairing in the \(e\)-direction to make this splitting isotropic. In the resulting chart, sections
\[
 \sigma=e-\tfrac12\langle v,v\rangle+v,\qquad v\in N,
\]
are isotropic, with the middle term in the second summand.

We want \(\sigma^2=df_0\). Choose three disjoint sets in \(U\setminus T\), each giving a basis of the dual of \(H^0(\omega_C^2(T))\) by the following functionals. In local coordinates prescribe a jet proportional to
\[
 \sigma=(z+u z^2+\cdots)\sqrt{dz}.
\]
It can be made isotropic by choosing coefficient \(p-2\) to kill coefficient \(p-1\) of the square. The residue functional on \(Q=(q_0+q_1z+\cdots)dz^2\) is proportional to \(q_1-2u q_0\). These functionals span even off an arbitrary finite set, since one can vary \(u\) wherever a given nonzero \(Q\) does not vanish. This proves the asserted choice of bases.

Arrange that the chart contains the selected isotropic lines. At one fibre, isotropic duals pairing to one with \(e\) span the whole fibre by their quadratic parametrization. One can choose such a dual not orthogonal to the prescribed jet. The choices globalize at all selected points simultaneously, since changing the isotropic splitting is parametrized by \(\operatorname{Hom}(\mathcal L,N)\) with the quadratic correction along \(e\), and \(U\) is affine. Fix the resulting chart.

## Controlling the degree

Extend the second summand and \(N\) separately as saturated subbundles in \(E\) at \(O\). Call a local generator of the former \(b\), with order \(j\) as a spin section on \(C\), \(0\le j<p\). In these frames write the middle term of the chart as \(q(v)b\) for a generically nondegenerate quadratic form with rational coefficients. Let \(c\) be their minimum valuation at \(O\) on the twist.

For a large integer \(M\), allow \(v\) pole order \(M\) at \(O\) on the twist, and order one at each of \(r\) further fixed points away from the imposed conditions, \(0\le r<4p\). Choose these further points where the second summand has spin order zero. This is possible since any nonzero rational spin section has only finitely many zeros and poles. Use general sections of this twist of \(N\) subject to the selected chart values. By Serre vanishing, arbitrary fibre values at any other point are available, including arbitrary leading coefficients at the allowed poles. The bound is uniform in that other point by the family of degree-one divisors, and one can fix the lists in advance for the finitely many \(r\).

Thus at \(O\) the coefficient \(q(v)\) has order \(c-2M\), by avoiding the zero set of the nonzero reduced quadratic form after scaling. Its contribution dominates the fixed \(e\) and the at most order-\(M\) pole of \(v\) in \(E\). At each further pole the quadratic term also dominates, by nondegeneracy there. So the spin pole orders on \(C\) are
\[
 m_* = p(2M-c)-j\quad\text{at }O,\qquad 2p\quad\text{at each further pole}.
\]
Away from these poles a general section has only simple zeros by the codimension-two calculation over a one-dimensional base. It is nonzero at \(T\), since the isotropic chart is dense in each quadric. All selected jets remain as required.

Cartier vanishes on \(\sigma^2\), so there is a primitive regular away from the poles by the exact Cartier sequence on their affine complement. Locally at a spin pole of order \(a\), the highest pole term of the primitive with exponent prime to \(p\) has order \(2a-1\), necessarily prime to \(p\). Remove larger poles at the further points by subtracting a \(p\)-th power, using approximation with an arbitrary pole at \(O\). Then remove larger poles at \(O\) by \(p\)-th powers with pole only there, possible by Riemann–Roch since \(m_*\) is large. Another \(p\)-th power of bounded pole order at \(O\) gives the prescribed values on \(T\). The degree is
\[
 d=2m_*-1+r(4p-1).
\]
The choices of \(r\) give all residues modulo \(4p\), then increasing \(M\) covers every sufficiently large degree. At every finite point the differential has order zero or two. This forces index one or three since \(p\ge5\). The three bases ensure the deformation criterion. The spin line is \(L\) by construction and stays so after splitting. Finally the inertia generators are single 3-cycles, giving [alternating monodromy](triple_ramification_by_elementary_modifications_in_characteristic_two.md#degrees-and-monodromy).

## Weak cubics in characteristic three

Here are all the changes in the argument when \(p=3\). In a fibre of \(E\), isotropy says that the jet \(a+bz+cz^2\) satisfies \(b^2=ac\). A nonzero such jet has spin order zero or two. We exploit this to get different exponent four.

**Construction of the chart.** Use \(R=0\) for even genus and a sum of three distinct auxiliary points for odd genus, disjoint from \(O,T\). On \(U\) use \(E(R)\), with pairing valued in \(\mathcal L(2R)\). A nowhere zero isotropic section still exists. Indeed saturate a generic isotropic line given by Tsen and split off its hyperbolic plane as above, now allowing a line bundle \(I\) in place of the free line. The orthogonal complement is a line \(N\) with \(N^2=\mathcal L(2R)\). Up to this line factor the quadratic bundle is \(\operatorname{Sym}^2(\mathcal O\oplus D)\otimes D^{-1}\), \(D=I/N\), with the discriminant pairing. This follows by writing the three summands as \(D, \mathcal O,D^{-1}\) and rescaling the hyperbolic pairing. Choose a line \(J\) with \(J^2=D/N\). This is possible since the Picard group of the punctured curve is divisible, being a quotient of the degree-zero Picard group. Embed \(J\) as a direct summand of \(\mathcal O\oplus D\) by the determinant classification over a Dedekind domain. Its square gives the trivial isotropic subline \(J^2 D^{-1} N\). Now use the chart with a free first summand as before.

Take \(v\) general with high pole bound \(M\) at \(O\) and no other poles in this chart. Require spin order zero at \(T\) and, in the twisted frame, at \(R\). Thus \(\sigma\) has spin pole order three at each auxiliary point. At \(O\) the same leading term calculation gives spin pole order \(m_*=3(2M-c)-j\). All zeros have order exactly two. Their total degree forces \(m_*\equiv 3\deg R+1-g(C)\equiv1\bmod2\), since \(\deg L=g(C)-1\).

As before take a primitive \(f_0\) of \(\sigma^2\), reducing poles by cubes. The pole orders \(m=2m_*-1\) at \(O\) and five at each auxiliary point are prime to three and one modulo four. Impose the desired values on \(T\). At each zero of \(\sigma\) the derivative has order four, so in a parameter \(z\) the function has expansion
\[
 f_0(P)+a z^3+b z^5+O(z^6),\qquad b\ne0 .
\]
We can arrange \(a\ne0\) at every such point by adding a general cube of a function vanishing at \(T\) with bounded pole at \(O\). Riemann–Roch allows a nonzero first derivative at each point separately with a uniform bound, and avoiding finitely many proper conditions suffices. This gives index three. The local extension is cyclic since its discriminant has even valuation four, hence is a square in the local field. A cyclic cubic with different exponent four has lower jump one, so is given by a simple Artin–Schreier pole. The number of such points tends to infinity with \(M\), since all zeros of \(\sigma\) have order two.

**Splitting the poles.** At each of the finite ramification points use an arbitrary source coordinate \(z\). In a formal deformation first move the point to make coefficient four vanish. This is possible and unique since \(5b\ne0\). Then set coefficients one and two to zero. This keeps the displayed local type with \(ab\ne0\). The infinitesimal data in \(J\) there are coefficients zero through three, and moving the point does not affect any of them to first order. Leave coefficient three free. Its connecting class pairs with \(Q\) by \(\operatorname{Res}(z^3 Q/df_0)\), a nonzero multiple of evaluation. Thus these free variations alone span the cokernel for large \(M\), since a nonzero section of \(\omega_C^2(T)\) cannot vanish at that many points. We may now even prescribe all variations of the constant terms.

For each pole of order \(m=4k+1\), \(k\equiv0,1\bmod3\), use a polynomial with derivative \(m G^4\), where \(G=t^k+t+1\) for \(k\equiv0\) and \(G=t^k+1\) for \(k\equiv1\). Both choices are squarefree. The polynomial \(G^3G\) has no exponents two modulo three, so it integrates. Add a general multiple of \(t^3\) to make the cubic coefficients at the critical points nonzero and the critical values distinct, then translate as before. This gives \(k\) weak cubic points per pole. The same formal splitting and specialization of the half ramification divisor work, now with multiplicity two at each weak point. The degree grows by twelve for each increase of \(M\) by one. It is prime to three since the auxiliary contribution is a multiple of three. Riemann–Hurwitz gives the parity. Each inertia generator still acts as a single 3-cycle.
