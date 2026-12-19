# Proof by changing one step at a time and then moving on a conic

[Statement](../../Theorems/primitives/moving_a_maximal_isotropic_flag_on_an_etale_level.md). Normalize degrees by the degree of the current étale cover. We describe one move, allowing repetition. Write \(c_i\) for the current normalized successive degrees and \(\Delta=\max|c_i-d_i|\). Take a small positive rational \(e>2\Delta\) of denominator prime to \(p\), using a cyclic étale cover to clear it. A move increases the error by at most \((m+1)e\). For any fixed number of moves the final error can thus be arbitrarily small, by starting with \(\Delta=0\) and taking successive \(e\)'s in a sufficiently rapidly increasing geometric progression.

Use [interpolation for a positive filtration](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) to generate bundles with positive line factors after étale pullback. In a generated plane a general section is nowhere zero by the two conditions at a moving point. Its direction can simultaneously avoid any finite sets in finitely many fibres.

## Evaluation

In the line case take \(r=1\). In the theta case put \(r=m-1\), and use evaluation to jets of length \(r\). The latter map is well-defined since derivatives of order below \(p\) see only the constant coefficient of a \(p\)-th power. In either case evaluation on the Frobenius pullback of **any** rank-\(r\) subbundle is generically onto, even after étale change. For a line this is the adjoint hypothesis. For jets the \(r\) sections in a rational frame are independent over \(p\)-th powers, so have nonzero Wronskian. Indeed divide through by the first function, expand along the constant column and induct on the remaining derivatives, independent since the kernel of differentiation consists of \(p\)-th powers.

In each fibre of \(G\) write \(B\) for the orthogonal of the evaluation kernel, undoing the Frobenius twist on scalars. In the jet case \(B\) is isotropic. In the local theta frame squaring to \(dz\), the basis \(1,z,\ldots,z^{p-1}\) pairs in reverse order, and \(B\) consists of the last \(r\) terms. For a maximal isotropic plane \(U\), jet surjectivity is therefore equivalent to \(B\cap U=0\). Indeed \(U^\perp/U\) is a nonsingular line, so every isotropic vector of \(U^\perp\) lies in \(U\).

## Moving the hyperplane

Write \(U=U_m\). At the finitely many points with \(B\cap U\ne0\), choose a line \(v\) in that intersection. These are among the points of deficient evaluation. We construct a hyperplane \(S\subset U\) avoiding all the chosen lines on all sheets.

Starting with \(V_0=0\), replace \(U_i\) for \(i=1,\ldots,m-1\) within \(U_{i+1}/V_{i-1}\). This plane has successive degrees \(c_i+(i-1)e,\ c_{i+1}\). Insert a line of degree \(c_i-e\), possible after étale pullback since twisting down by this degree leaves positive factors by \(e>2\Delta\). Avoid \(v\) modulo \(V_{i-1}\) whenever \(v\subset U_{i+1}\). The preceding avoidance makes this a single forbidden direction. This supplies \(V_i\) and gives the asserted degrees at the next step.

Put \(S=V_{m-1}\) and \(Q=S^\perp/S\). Evaluation on \(S\) can be deficient at only finitely many points since \(m-1\ge r\). Only there must we control the new isotropic line of \(Q\).

## Moving the last line

The nonsingular conic of isotropic lines of \(Q\) has the section \(A=U/S\) of normalized degree \(c=c_m+(m-1)e\). Put \(C=A^\perp/A\) in \(Q\), of square the canonical line. The conic is a bundle of lines in a plane
\[
                       0\to\mathcal O\to W\to C A^{-1}\to0 .
\]
Indeed projection from the section gives local projective-line coordinates with the section at infinity. Each change of coordinates lifts uniquely to an upper triangular matrix fixing the first basis vector. The quotient by that vector is the vertical tangent along the section, which is \(\operatorname{Hom}(A,C)\) by differentiating isotropy. The tautological line from \(Q\) has relative degree minus two and restricts to \(A\) along the section, hence is the square of the tautological line of \(W\) times the pullback of \(A\).

Insert a line of degree \(-me\) into \(W\). Indeed after the inverse twist the degrees are \(me\) and \(b-c+me>0\). The resulting isotropic line of \(Q\) has degree \(c-2me=c_m-(m+1)e\). Write \(V_m\) for its inverse image.

* For line evaluation, \(B\not\subset S\) everywhere. Thus at a zero of evaluation on \(S\) we get a nonzero functional on \(Q\). Avoid its at most two zeros on the conic. One move suffices.
* For jets, the image of \(B\cap S^\perp\) in \(Q\) is totally isotropic, hence at most a line. Avoid that direction wherever evaluation on \(S\) is deficient. Then \(B\cap V_m=B\cap S\) at every point. Its dimension has fallen by one wherever positive before the move, by avoidance of \(v\). At most \(r\) moves suffice.

Keep the final error below \(\epsilon\), also below \(d_1-\deg P\) if specified. The factors of \(V_mP^{-1}\) are then positive. The same interpolation theorem on a final cover proves the assertion about sections.
