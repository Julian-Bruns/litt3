# Eliminating the quadratic term at every critical point in characteristic two

Let \(Y\) be smooth projective connected and hyperbolic over an algebraically closed field of characteristic \(2\). On some connected finite étale \(X\to Y\) there is a quadratic differential \(U\) with \(dU\ne0\) and the following expansion at **every** zero of \(dU\):
\[
                U=(A+C z^3+O(z^4))(dz)^2,\qquad A C\ne0 .
\]
In particular \(dU\) has only double zeros. Write \(D=\tfrac12\operatorname{div}(dU)\), of degree \(3(g_X-1)\).

* On any subset of \(D\) of size **less than \(g_X-1\)** one can additionally impose \(C^2=A^5\) after a further connected finite étale cover, simultaneously on every sheet. The critical divisor and the cubic coefficients pull back unchanged. There are no extra critical points.
* The remaining test is a **single principal-parts class**. Let \(\theta\) be the canonical theta characteristic, \(K=\omega_X\), and write \(dU=s^2\) with \(s\in H^0(\theta^3)\). At each \(P\in D\) let \(u_P\in\theta_P\) be the unique fifth root of the first derivative of \(s\) at its zero, using \(K\theta^3=\theta^5\). Put \(a_P^4=U(P)\) in the same fibre. Then
\[
                    \left[(u_P-a_P)/s\right]\in H^1(K^{-1})
\]
vanishes exactly when one can achieve the full test at fixed \(dU\). This remains true even if further étale levels are allowed, with \(dU\) pulled back exactly.

Achieving \(C^2=A^5\) throughout \(D\) gives the [ordinary genus-two target](one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md) after a last étale step of degree dividing twelve, with [exact degree](one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md#exact-degree-before-changing-the-source) three at two-rank zero. The construction below makes no assertion of vanishing of the class.

[Proof](../../Proofs/involutions/eliminating_the_quadratic_term_at_all_critical_points_in_characteristic_two.md)
