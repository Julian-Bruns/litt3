# Eliminating the quadratic term at every critical point in characteristic two

Let \(Y\) be smooth projective connected and hyperbolic over an algebraically closed field of characteristic \(2\). On some connected finite étale \(X\to Y\) there is a quadratic differential \(U\) with \(dU\ne0\) and the following expansion at **every** zero of \(dU\):
\[
                U=(A+C z^3+O(z^4))(dz)^2,\qquad A C\ne0 .
\]
In particular \(dU\) has only double zeros. Write \(D=\tfrac12\operatorname{div}(dU)\), of degree \(3(g_X-1)\).

* On any subset of \(D\) of size **less than \(g_X-1\)** one can additionally impose \(C^2=A^5\) after a further connected finite étale cover, simultaneously on every sheet. The critical divisor and the cubic coefficients pull back unchanged. There are no extra critical points.
* The remaining test at fixed \(dU\) is a **finite choice of principal-parts classes**. Let \(\theta\) be the canonical theta characteristic, \(K=\omega_X\), and write \(dU=s^2\) with \(s\in H^0(\theta^3)\). At each \(P\in D\) put \(a_P^4=U(P)\in\theta_P^4\). Then one can achieve \(C^2=A^5\) throughout \(D\) at fixed \(dU\) on \(X\) exactly when there exist fifth roots \(u_P\in\theta_P\) of the first derivative \(s'(P)\in(K\theta^3)_P=\theta_P^5\) (five choices per point) such that
\[
                    \left[(u_P-a_P)/s\right]=0\quad\text{in } H^1(K^{-1}).
\]
For any **fixed** choice of roots \((u_P)\) pulled back uniformly to all sheets, vanishing of this class is unchanged on further étale levels (whereas different root choices on different sheets remain allowed upstairs).

Achieving \(C^2=A^5\) throughout \(D\) gives the [ordinary genus-two target](one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md) after a last étale step of degree dividing twelve, with [exact degree](one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md#exact-degree-before-changing-the-source) three at two-rank zero. The construction below makes no assertion of vanishing of the class.

[Proof](../../Proofs/involutions/eliminating_the_quadratic_term_at_all_critical_points_in_characteristic_two.md)
