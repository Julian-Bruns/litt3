# Five-sheeted refinements descend the Roquette ordinate over small marked fibres

Let \(k\) be algebraically closed of characteristic five, \(q=5^a\) with \(a\ge1\), and \(R_q:y^2=x^q-x\). Let \(f:W\to Y\) and \(r:W\to R_q\) be finite étale maps of smooth projective connected curves. Suppose \(f\) has degree five and \(f^{-1}(P)=r^{-1}(\infty)\) for some \(P\in Y(k)\). Then the ordinate \(r^*y\) belongs to \(k(Y)\). Exactly one of the following holds.

* The whole Roquette map descends to a pointed isomorphism \((Y,P)\simeq(R_q,\infty)\).
* The given \(W\to Y\) is a cyclic étale cover of degree five. Its group acts faithfully by translations on \(r^*x\), and \(r\) is equivariant for that translation action on \(R_q\).

In particular, on a specified degree-61 Bolza level \(Y\), existence of a five-sheeted refinement carrying an actual \(R_{125}\)-map with this fibre is equivalent to success of the [one-point residue test with additive rank one](../jacobians/two_polar_classes_measure_additive_roquette_descent.md) at one of the 366 candidate points, with the test at \(P\) itself when the point is prescribed. The input refinement may have arbitrary monodromy. The divisor equality is essential to the argument.

More generally replace \(P\) by a nonempty reduced divisor \(D\) with \(f^{-1}(D)=r^{-1}(\infty)\). If \(r^*y\notin k(Y)\), there is a nonempty reduced \(E\subseteq D\) such that **both** \(2E\) and \((q/5)E\) are exact pole divisors of rational functions on \(Y\). The functions are the trace of the abscissa and the fifth root of the trace of the ordinate. In fact \(|E|\ge3\), so the ordinate descends also for **two marked points**. If \(|E|=3\), then \(E=D\) and these two trace functions generate \(k(Y)\). Writing \(z=\operatorname{Tr}(x)\) and \(h^5=\operatorname{Tr}(y)\), the affine curve obtained by removing \(E\) then has an equation
\[
 h^6+A(z)h^5+B(z)=0,\qquad 2\deg A\le q/5,\quad \deg B=3q/5
\]
with \(A=0\) also allowed. Let \(b\) be the multiplicative order of \(5\) modulo \(q-2\). If \(3\nmid(5^b-1)/(q-2)\), this boundary case is impossible. In particular **for \(q=125\) the ordinate descends for every matched divisor of at most three points**. The degree-five refinement then either already has the whole Roquette map downstairs or is itself the cyclic abscissa torsor. Thus on a Bolza level of degree \(61n\), \(1\le n\le3\), a non-Galois five-sheeted refinement supplies no new Roquette map with the full inverse image of such a divisor as infinity fibre.

The auxiliary genus-184 curve \(h^6=z^{75}-z\) attains the three-point pole orders and the exact differential. The obstruction uses the field of the five phase sums as well as equality in the genus bound.

[Proof by fibrewise cancellation and pole orders](../../Proofs/quotient_geometry/five_phases_force_roquette_ordinate_descent.md)
