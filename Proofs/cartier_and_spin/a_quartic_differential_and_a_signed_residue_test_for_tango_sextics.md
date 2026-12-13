# Proof by the unique critical value

[Statement](../../Theorems/cartier_and_spin/a_quartic_differential_and_a_signed_residue_test_for_tango_sextics.md). Apply the [polynomial test](tango_classes_in_finite_etale_extensions_by_translation_of_a_polynomial.md). Each \(u_i\) satisfies \(\partial u_i=-u_i^2\). It is the coefficient of the logarithmic derivative of the class in the \(dy\) frame. If a reducible polynomial below has a zero root, it represents \([dy]\). In parameter \(z\) these coefficients become
\[
           (u_i-\beta)\alpha,\qquad
           \alpha=dy/dz,\quad\beta=\partial\log(dz/dy).
\]
They are integral for Tango classes. Conversely this integrality gives exactly the required orders modulo three.

The recurrence gives \(A\) as stated, since \(\partial^3=0\). Under translation and scaling the new cubic coefficient is \(P_z\), the quartic coefficient is \(q_z=q\alpha^4\), and \(r_z=(r-q\beta)\alpha^5\). The constant term is \(A(\beta)\alpha^6\), a cube. The formulas also hold starting with any \(P,H\) as in the construction, by substitution using \(\partial\beta=-\beta^2\) (the function \(dz/dy\) has zero second derivative).

## The discriminant

The derivative is \(-qU+r\). Separability forces \(q\ne0\). Thus
\[
 -\operatorname{disc} A=q^6 A(r/q)
 =\big(r^2+q\,(r^2(rP-q^2))^{1/3}+q^2 H\big)^3.
\]
Indeed \(rP-q^2\) has zero derivative. This gives the coefficients of \(N\) in any parameter.

On an étale Galois closure each difference \((u_i-u_j)dy\) is regular with triple divisor by the [pair correspondence](tango_pairs_and_five_term_relations_in_characteristic_three.md). The discriminant product gives the assertion about \(D\). The double trivializing a square root of \(N\) is the sign cover by the Vandermonde determinant, including the trivial case.

Use a local parameter for the following checks. At a simple zero of \(q\) the derivative of \(A\) is a unit. Where \(q\) is a unit, any repeated residual root is the unique critical point, of multiplicity two since the second derivative is a unit. Even order of \(N\) suffices for splitting there: lift the coprime factors by Hensel and use the square discriminant of the remaining quadratic.

At a multiple zero the reduction is a cube of a quadratic. If all roots coincide, translate by one of them. The coefficient \(q\) is unchanged and is a sum of products of four differences of order at least three. In the two-triple case take one root from each triple. At either root \(A'\) is a product divisible by the sixth power of the parameter. Subtraction gives the same divisibility for \(q\).

A primitive group on six letters is transitive on unordered pairs. Otherwise there is a nonempty invariant regular graph of valency one or two, taking complements if needed. A matching, two triangles or a six-cycle all give blocks. The difference counts on a Galois closure of degree \(n\) thus agree for all pairs. Together they count at least \(n|\operatorname{supp}D|\) distinct zeros with pair labels, with equality for reduced \(Q\). Divide by \(15n(g-1)\) for the [score](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md).

## The residue calculation

For a fixed \(Q\), two choices of \(P\) differ by a cube since their derivatives agree, and the parameter rule gives precisely the regularity of its differential coefficient. Given a sextic put \(\ell=\sqrt N/Q\). At a simple zero of \(Q\) use the local coefficients, suppressing the subscript \(z\). Then \(q=r(0)z+O(z^3)\) since \(r\) is a cube. Consequently
\[
       \frac{N}{Q^2}=
       \left(\frac1{z^2}+\frac{P(0)^{1/3}}{z}+O(1)\right)(dz)^2 .
\]
This gives exactly the two stated jets. Conversely the displayed recovery of \(H\) makes \(N=Q^2\ell^2\ne0\). In each parameter the discriminant determines the constant term uniquely. Thus the same recovery formula computes \(H_z\). It has no pole, by the jets at zeros of \(Q\) and directly elsewhere. All local coefficients are now integral and splitting follows from the preceding local checks. The polynomial recurrence supplies the exact classes.

Finally there are only finitely many such split polynomials on a fixed \(X\). The geometric étale fundamental group of a smooth projective curve is topologically finitely generated, hence there are only finitely many connected covers of degree at most six. On each, taking the third root of the divisor maps Tango classes injectively to the finite set of cube roots of the canonical line. If two solutions for the same signs existed, linear interpolation would give infinitely many. They give distinct polynomials up to the overall sign since \(P\) and \(\ell^2\) can be recovered. For trivial \(T\), if a nonzero \(\omega\) vanishes on one sign set, vary \(P\) by \((\omega/dy)^3\) and \(\ell\) by \(-\epsilon\omega\) with \(\epsilon\) the other sign. This preserves both jets, a contradiction.
