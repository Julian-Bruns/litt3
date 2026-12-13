# Proof by a determinant with additional evaluation rows

[Statement](../../Theorems/jacobians/a_uniform_bound_for_extra_sections_at_torsion_twists.md). Absorb \(\beta\) into \(E\). Fix \(P_0\in X\) and a reduced effective divisor \(D\) so large that \(H^1(E(D-P_0)\otimes\alpha)=0\) for every degree-zero twist. This is possible by Serre duality and the slope bound for sections. The spaces \(H^0(E(D)\otimes\alpha)\) form a vector bundle of rank
\[
             N=\deg E+r(\deg D+1-g)
\]
on \(J\), using a Poincaré line and cohomology and base change. Evaluation at \(D\) gives rows with line bundle targets, using a basis of each dual fibre. Generically these rows have rank \(N-h\).

Keep \(N-h\) rows independent at a twist attaining the minimum. Append \(h\) more rows by evaluating at points of \(X\) against fixed covectors, giving an invertible matrix at that twist. This is possible since all point evaluations together detect every section. Its determinant defines an effective divisor \(Z\) on \(J\), possibly zero, with
\[
            \operatorname{mult}_{\alpha}Z\ge h^0(E\otimes\alpha)-h .
\]
Indeed the original rows all vanish on \(H^0(E\otimes\alpha)\), so the corank is at least this large. The determinant vanishes to at least the corank by expanding in a basis adapted to the kernel.

## Degree on the Abel curve

Pull back by \(P\mapsto\mathcal O(P-P_0)\). Use \(E(D-P_0)\) on the first factor of \(X\times X\) twisted by the diagonal. A common line twist from the parameter factor cancels between source and target of the determinant. Each target row now has degree one. The source fits into an exact sequence with constant subbundle \(H^0(E(D-P_0))\otimes\mathcal O_X\) and quotient \(E(D-P_0)\otimes T_X\), by restriction to the diagonal. Thus the determinant line has degree
\[
           N-\deg(E(D-P_0)\otimes T_X)=rg
\]
on the Abel curve.

## Multiplicity at the origin

The pushforward \(Z'=[m]_* Z\) has numerical class \(m^{2g-2}[Z]\), by the theorem of the square and the projection formula. Its multiplicity at zero is the sum of the multiplicities of \(Z\) at \(J[m]\), since multiplication is finite étale. Pull \(Z'\) back by the sum of \(g\) Abel maps \(X^g\to J\). This map is surjective by Riemann–Roch. Multiplicity at \((P_0,\ldots,P_0)\) is at least that at zero, and the degree along each coordinate is \(rg m^{2g-2}\).

For any effective divisor on a product of curves, its multiplicity at a point is at most the sum of its coordinate degrees. Remove the component given by fixing the first coordinate at that point, with its full multiplicity. This costs at most the first coordinate degree, by intersection with a general first-coordinate curve. Restrict the remainder to that component. Multiplicity cannot decrease on restriction, and the other degrees are unchanged. Induction proves the claim. This gives the stated bound after dividing by \(m^{2g}\). Riemann–Roch gives the first cohomology version.
