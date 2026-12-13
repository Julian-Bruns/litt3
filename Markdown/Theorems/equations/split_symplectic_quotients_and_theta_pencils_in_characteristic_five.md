# Split symplectic quotients and theta pencils in characteristic five

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic five. Write \(K=\omega_X\), fix \(\theta^2=K\) and use the symplectic bundle \(B\) of locally exact forms. Let \(\omega\) be a regular exact form with simple zeros. The following are equivalent on \(X\).

* The [marked quotient](testing_a_bolza_differential_in_a_lagrangian_plane.md) \(Q_\omega=\omega^\perp/\mathcal O\omega\) is \(\theta\oplus\theta\).
* There is a basepoint-free pair \(a,b\) of sections of \(\theta\) such that \(a^2,ab,b^2\) are exact and \(W(a,b)=\omega^2\), after scaling.

The pencil is unique for this \(\omega,\theta\). Its three products span a system \(U\) whose [Cartier pairing](the_cartier_pairing_on_an_exact_rational_normal_curve_recognizes_roquette_covers.md) gives another generating conic \(V\). In compatible coordinates
\[
             \omega^3=a r^5+b v^5,\qquad
             V=\langle r^2,rv,v^2\rangle,\qquad r,v\in H^0(\theta).
\]
The two pencils are \(b/a\) and \(-r/v\). Conversely any generating exact conic with generating Cartier output gives these data after at most an étale double.

## The remaining condition

With \(Q_\omega\) split as above, all [additive solutions](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) for this input on the entire étale tower already occur on \(X\). Their dimension is that of the largest subspace of \(V\) carried into itself by
\[
           V\longrightarrow U,\qquad P(r,v)\longmapsto P^{(5)}(-b,a)
\]
for binary quadratics \(P\), raising the coefficients to the fifth power. Thus the reciprocal test is exactly \(U=V\). In this case \(X\) itself maps finite étale to \(Y:z^3=t^5-t\), the genus-four triple over Bolza. In particular \(h^0(\theta)=2\) would suffice.

## Construction on a tower

If the [residual infimum for exact squares](../primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) is strictly below one, then for **every** chosen \(\theta\) the equivalent conditions hold on some connected finite étale level, with a new \(\omega\) allowed there. Both pencils then have degree \(g-1\) on the resulting level, the first has only triple ramification, and
\[
                    [b/a=(-r/v)^5]=3\operatorname{div}\omega .
\]
When \(\delta_X<1/6\), including on higher Roquette towers, [one can also impose a common pole fibre and get one additive solution](theta_pencils_with_a_common_pole_fibre_and_one_bolza_solution.md). Equality of the systems remains open.

[Proof](../../Proofs/equations/split_symplectic_quotients_and_theta_pencils_in_characteristic_five.md)
