# Proof by taking a root of the two divisors

[Statement](../../Theorems/equations/sharp_pole_counts_for_primitives_with_two_marked_fibres.md). At a regular mark the differential has order \(r-1\). Since \(r<p\), the zero there has order exactly \(r\). Thus \(r\deg(D-J)\le q\deg J\), with equality exactly when there are no other zeros.

## The line and its two sections

Put \(H=D-J\). In the equality case \(rH\sim qJ\). Choose integers \(i,j\) with \(iq+jr=1\). Then \(L=\mathcal O(iH+jJ)\) satisfies \(L^q=\mathcal O(H)\), \(L^r=\mathcal O(J)\), and \(L^{(q+r)(r-1)}=K\) by the differential divisor. Take sections \(R,w\) with these divisors. Rescale to obtain \(f=R^r/(r w^q)\). Since \(df\) and \((Rw)^{r-1}\) have the same divisor, choose the identification with \(K\) making them equal. Differentiation gives \(dR=w^{q+r-1}\). The frame changes of \(L^q\) have zero derivative. The calculation reverses.

If \(w^{q+r-1}\) is locally exact, differences of regular local primitives in \(L^q\) are \(p\)-th powers in \(L^{q/p}\). Their roots give a cocycle in this positive line. [Positive line pullback](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) gives a global primitive on a connected finite étale level. On a further level vary it by \(p\)-th powers of sections of the generated line \(L^{q/p}\). Avoid zero above the prescribed points and the zeros of \(w\). Every other zero is simple by the derivative formula. Necessity follows since Cartier commutes with étale pullback.

## Applying the residual bound

For \(r=3\) the local test is Cartier vanishing on \(w^2\), since the extra factor \(w^q\) is a \(p\)-th power in frames. With \(L^{q+3}=\theta\) the simple divisor \(J\) is the residual divisor of this exact square, of degree \(3b/(q+3)\). This proves necessity.

Conversely, make \(b\) divisible by \(q+3\) by cyclic étale pullback of degree prime to \(p\) and take a \((q+3)\)-rd root \(L\) of the chosen theta characteristic, using divisibility of the Jacobian. The [exact-square theorem](../primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) with \(P=L^{q/p}\) gives the required \(w\) on a level under the strict bound. Indeed \(\theta P^{-p}=L^3\). On \(R_{125}:y^2=x^{125}-x\), the differential \(dy\) has divisor \(122[\infty]\), giving \(\delta_X\le1/61\).
