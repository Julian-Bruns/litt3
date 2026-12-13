# Proof by changing one step at a time and then moving on a conic

[Statement](../../Theorems/primitives/moving_a_maximal_isotropic_flag_on_an_etale_level.md). Normalize degrees by the degree of the current étale cover. Choose a positive rational \(e\) with \((m+1)e<\epsilon\), and also less than \((d_1-\deg P)/(m+1)\) if \(P\) is specified. We may give \(e\) a large denominator prime to \(p\) and start on a cyclic étale cover clearing that denominator. All later covers preserve the normalized inequalities. The adjunction hypothesis persists since Frobenius commutes with étale base change. It ensures that evaluation on the Frobenius pullback of any nonzero subbundle is nonzero generically.

We repeatedly use that an extension of positive lines becomes generated on an étale level. First generate the lines, then lift a generating set of the quotient after [killing its obstructions](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). The same argument works along a longer filtration. In a generated plane a general section is nowhere zero by the two conditions at a moving point. Its direction may simultaneously avoid any finite sets in finitely many fibres.

## Moving the hyperplane

Write \(U=U_m\). At each point evaluation defines a hyperplane in the fibre of \(G\), taking inverse Frobenius on scalars. Let \(v\) be its orthogonal line. The points with \(v\subset U\) are finite, since then evaluation kills \(U\). At all their lifts we will arrange \(v\not\subset V_{m-1}\).

Starting with \(V_0=0\), replace \(U_i\) for \(i=1,\ldots,m-1\) within \(U_{i+1}/V_{i-1}\). This plane has successive degrees \(d_i+(i-1)e,\ d_{i+1}\). Insert a line of degree \(d_i-e\), possible after étale pullback by applying generation to the plane twisted by the inverse of that line. At the marked points avoid \(v\) modulo \(V_{i-1}\) whenever \(v\subset U_{i+1}\). The previously achieved avoidance makes this a single forbidden direction. This supplies \(V_i\) and gives the asserted successive degrees for the next step.

Put \(S=V_{m-1}\). Then \(S^\perp\) has nonzero evaluation in every fibre, since otherwise \(v\subset S\). The evaluation on \(S\) itself can vanish at only finitely many points. At each of them it gives a nonzero functional on the fibre of the ternary bundle \(Q=S^\perp/S\), up to the scalar twist.

## Moving the last line

The nonsingular conic of isotropic lines of \(Q\) has the section \(A=U/S\) of normalized degree \(c=d_m+(m-1)e\). Put \(C=A^\perp/A\) in \(Q\), of square the canonical line. The conic is a bundle of lines in a plane
\[
                       0\to\mathcal O\to W\to C A^{-1}\to0 .
\]
Indeed projection from the section gives local projective-line coordinates with the section at infinity. Each change of coordinates lifts uniquely to an upper triangular matrix fixing the first basis vector. The quotient by that vector is the vertical tangent along the section, which is \(\operatorname{Hom}(A,C)\) by differentiating isotropy. The tautological line from \(Q\) has relative degree minus two and restricts to \(A\) along the section, hence is the square of the tautological line of \(W\) times the pullback of \(A\).

Insert a line of degree \(-me\) into \(W\). Indeed after the inverse twist the degrees are \(me\) and \(b-c+me>0\). At the finitely many zeros of evaluation on \(S\), avoid the at most two points on the conic killed by the indicated functional. The resulting isotropic line in \(Q\) has degree \(c-2me=d_m-(m+1)e\). Its inverse image \(V_m\) has the required evaluation everywhere. All successive degrees are within the tolerance, so the generation assertion follows by the same positive line argument.
