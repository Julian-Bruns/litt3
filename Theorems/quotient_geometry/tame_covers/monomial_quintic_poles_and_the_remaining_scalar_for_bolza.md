# Monomial quintic poles and the remaining scalar for Bolza

Let \(X\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic five. Write \(b=g-1\) on the current curve. Take a reduced divisor \(H\) of degree \(h\le b/6\). Allow \(H=0\) under the hypothesis
\[
           \delta_X<1/6
\]
on the [residual degrees of exact squares](../../cartier_and_spin/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md). This includes **every \(R_{5^n}\) with \(n\ge2\)**.

On a connected finite étale level \(Y\to X\) there is a function \(f\) with
\[
        (f)_\infty=5D+9H,\qquad \operatorname{div}(df)=2D-10H
\]
for a reduced divisor \(D\) disjoint from the pulled-back \(H\). At **every** \(P\in D\) the completed extension over the line has equation
\[
                    v^5-v=A_P f^2,\qquad A_P\ne0 .
\]
There is no linear term. In parameters with \(df=d(z^3)\) we arrange
\[
             f=a_P z^{-5}+z^3+O(z^5),\qquad
                   A_P^4=3^{-5}a_P^{-3}.
\]

## Prescribing coefficients

After fixing the differential, the nonzero \(a_P\), hence also the classes \(A_P\mathbf F_5^\times\), can be prescribed on the following subsets, on every sheet of a further étale level.

* For \(h>0\), on any subset of fewer than \(h\) points of \(D\).
* For \(H=0\), choose any rational \(1/6<\rho<(1-\delta_X)/5\). One may prescribe \(\mathcal O(D)\) as the pullback of any theta characteristic. There is a distinguished subset \(J\subset D\) of size \((1-5\rho)b\). One may prescribe the coefficients on **all of \(J\)** and on any further subset of size strictly below \((6\rho-1)b\).

In the second case even the constant terms can independently be set to arbitrary values at **all** poles. Zero gives the displayed equations. For \(R_{125}\) one can take \(\rho\) arbitrarily close to \(12/61\) from below.

## Comparison with Bolza

Take a connected component \(Z\) of the normalization of \(u^5-u=f^2\) over \(Y\). It maps to \(Y\) and to Bolza \(B:u^5-u=f^2\). Both maps are étale away from the pole fibre.

| Location on \(Y\) | Map to \(Y\) | Map to \(B\) |
|---|---|---|
| \(P\in D,\ A_P\in\mathbf F_5^\times\) | étale | étale |
| \(P\in D,\ A_P\notin\mathbf F_5^\times\) | cyclic of break two | cyclic of break two |
| \(H\) | cyclic of break eighteen | tame of index nine |

With any ramification the degrees are \(5\) and \(5\deg D+9h\). With \(H=0\) the two differents agree everywhere. A common étale cover exists exactly when some such \(f\) with \(H=0\) on some level has **all \(a_P^3\) equal**, allowing scaling. This test permits arbitrary input differentials. The construction proves only the stated partial prescription.

[Proof](../../../Proofs/quotient_geometry/tame_covers/monomial_quintic_poles_and_the_remaining_scalar_for_bolza.md)
