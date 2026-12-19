# Proof using one tame root and one additive extension

[Statement](../../Theorems/tango/realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md). Write \(d_P,e_P\) for different exponent and ramification index. The required orders are \(d_P=0\) off \(S\) and \(d_P=e_P\) over \(S\), by pulling back \(dt\) and \(dt/t\) in a local parameter. The identity suffices for empty \(S\).

## Clearing the degree

Put \(m=p-1\). If \(m\nmid s\) and \(g_Y>0\), first pull back by a connected cyclic étale cover of degree \(m/\gcd(m,s)\), available from a torsion line of that exact order. For the line with \(m\nmid s\) see the last step. We may now suppose \(m\mid\deg S\). Choose an \(m\)-th root of \(\mathcal O(S)\) by divisibility of the Jacobian. The resulting cyclic root cover \(B\to Y\) is totally ramified above \(S\) and étale elsewhere. A generator \(\sigma\) acts at every point above \(S\) by \(z\mapsto\zeta z\) in local parameters, for the same primitive root \(\zeta\in\mathbf F_p^\times\).

There is an Artin–Schreier extension of \(B\) with local classes \(1/z\) there, trivial elsewhere, given by \(u^p-u=h\) with \(\sigma^*h=\zeta^{-1}h\). Indeed for the prescribed list of principal parts \(b\) choose a finite list \(c\) such that \(b+(F-1)c\) has zero class in \(H^1(\mathcal O_B)\). The map from principal parts is onto by Riemann–Roch, and \(F-1\) on this cohomology is onto, being an additive morphism of vector groups with invertible differential. Lift the corrected list to a rational function. Project to the \(\zeta^{-1}\)-eigenspace by averaging. This preserves the prescription since all coefficients of the projector are in \(\mathbf F_p\) and the list \(b\) is already in that eigenspace.

The extension is connected by a simple local pole. Lift \(\sigma\) by \(u\mapsto\zeta^{-1}u\). On the smooth model take its cyclic quotient \(X\), of degree \(p\) over the replaced \(Y\). At a marked point the full extension has a unique point and different exponent \(2(p-1)+p(m-1)\) by the jump-one formula and transitivity. Subtracting the tame contribution \(m-1\) and dividing by \(m\) gives \(p\) on \(X\). All steps are étale elsewhere. This includes \(m=1\). Any solution with \(S\ne0\) must have wild ramification above every mark since the different equals the index there. Thus its degree is at least \(p\).

## The line

Choose two marks and take them to zero and infinity. On an ordinary elliptic curve take \(P-Q\) of exact order \(p\), and \(a\) of divisor \(pP-pQ\). The form \(da/a\) is regular and nonzero, since \(a\) cannot be a \(p\)-th power. Thus it has no zeros. This gives precisely the desired map over two marks, of degree \(p\). Apply the positive-genus construction to the reduced inverse image of the remaining marks, of degree \(p(s-2)\). No further ramification occurs over the first two. The composite satisfies the asserted orders.
