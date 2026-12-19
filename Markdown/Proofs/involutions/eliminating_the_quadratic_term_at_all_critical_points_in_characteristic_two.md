# Proof using a level-two projective structure and a line quotient

[Statement](../../Theorems/involutions/eliminating_the_quadratic_term_at_all_critical_points_in_characteristic_two.md). We identify Frobenius twists by absolute Frobenius \(F\). The canonical theta characteristic \(\theta=F_*\mathcal O/\mathcal O\) has local frames squaring to \(dz\). Degree parameters refer to the current curve.

## The two projections

After a connected finite étale change, use a [level-two projective structure of trivial determinant](../pencils/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md). Thus there is a semistable rank-two bundle \(V\) of trivial determinant with an everywhere generating projection \(F^{2*}V\to\theta^{-1}\) whose projective derivative is everywhere nonzero. Concretely take \(F^*V=F_*\theta^{-1}\) after arranging even \(a\)-number as in that theorem, and use evaluation. Put \(E=V\otimes\theta^{-1}\). The resulting projection is
\[
                 \rho:F^{2*}E\longrightarrow\theta^{-5}.
\]

The semistable bundle \(E^\vee\) has rank two and degree \(2(g-1)\). By the [strict quotient bound](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) make it globally generated on a further étale level. A general section is nowhere zero, giving
\[
             0\longrightarrow K^{-1}\xrightarrow{i} E
                   \xrightarrow{b}\mathcal O\longrightarrow0.
\]
Restrict \(\rho\) along \(F^{2*}i\). This gives a section \(s\) of \(\theta^3\), nonzero with only simple zeros. Indeed in a local frame adapted to the displayed sequence the ratio of the two entries of \(\rho\) is a local parameter up to a constant wherever the denominator is nonzero.

## Correcting the lift

View \(s\) also as a map \(K^{-1}\to\theta\). On a further connected finite étale cover it extends to a map \(l:E\to\theta\), because the obstruction lies in \(H^1(\theta)\), killed by [positive line pullback](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Now \(F^{2*}l\) and \(s^3\rho\) agree on \(F^{2*}K^{-1}\), both being multiplication by \(s^4\). Write
\[
             F^{2*}l-s^3\rho=U\ F^{2*}b,\qquad U\in H^0(K^2).
\]
For a local lift of \(1\) under \(b\), denote the two corresponding values of \(l,\rho\) by \(t,r\), using the fourth-power lift for \(\rho\). Then \(U=t^4-s^3 r\) in local frames. At each zero of \(s\), \(r\) is a unit. Consequently the quadratic term is zero and the cubic term is nonzero.

More precisely \(dU\) is a nonzero constant times \(s^2\). It already vanishes to order two on the simple divisor of \(s\), which accounts for its full degree. Rescale \(s\) by a constant for the statement. Replacing \(l\) by \(l+v b\) adds \(v^4\) to \(U\) for any section \(v\) of \(\theta\). After étale pullback this positive line is globally generated, so one can avoid zero values simultaneously at the finitely many critical points.

For the interpolation use the same positive line theorem on \(\theta(-S)\), where \(S\) is the chosen subset. Specify fourth roots of the required changes of value there. Make the pulled-back kernel globally generated and use a general correction from it to avoid zeros elsewhere on the critical divisor.

## The exact obstruction at fixed derivative

If two quadratic differentials have the same derivative, their difference is a square of a regular differential. If both have vanishing quadratic term on \(D\), write the difference as \(\eta^2\). The coefficient of \(z\) in \(\eta/dz\) is zero there. Hence \(C_{\rm Cartier}(\eta)\) vanishes along \(D\), whose degree exceeds that of \(K\). Thus \(\eta\) is exact, equivalently the square of a section of the canonical \(\theta\). The initial difference is a fourth power. This also proves that \(dU=s^2\) in the stated theta convention, since the coefficient of \(dU\) in \((dz)^3\) is locally a square.

In such frames \(C\) is the square of the first derivative \(s'(P)\) at its zero, so \(C^2=A^5\) reads \((s'(P))^4=A^5=(a_P^5)^4\), equivalently \(a_P^5=s'(P)\) since fourth power is injective in characteristic two. Thus adding \(v^4\) (\(v\in H^0(\theta)\)) to \(U\) achieves the test throughout \(D\) precisely when \((a_P+v(P))^5=s'(P)\) for all \(P\in D\), i.e. \(v(P)=u_P-a_P\) for some choice of fifth roots \(u_P\in\theta_P\) of \(s'(P)\) (five choices per point, as \(\operatorname{char} k=2\ne5\)). The restriction sequence for \(\theta\) at \(D\) has kernel \(\theta(-D)\simeq K^{-1}\) via \(s\), giving the displayed obstruction class for each choice of roots. For a fixed choice \((u_P)\) pulled back uniformly to all sheets, vanishing is unchanged by further étale pullback since a global lift \(v\in H^0(\theta)\) on a Galois closure is unique modulo \(H^0(K^{-1})=0\) and hence descends.
