# One differential and an additive test for Hermitian étale covers

Fix \(q=p^e>2\) over an algebraically closed field of characteristic \(p\). Use the smooth Hermitian curve \(H_q:u^q-u=f^{q+1}\), a form of the Fermat curve of degree \(q+1\). Write \(r=q^2-q-1\). On a connected smooth projective hyperbolic \(X\), choose a regular exact differential
\[
                  \operatorname{div}\omega=(r-1)D,\qquad D\text{ reduced}.
\]
At \(P\in D\) fix a parameter \(z\) with \(\omega=d(z^r)\). Choose \(A=A_P\) with \(A^r=-1\).

**The test** uses absolute Frobenius \(F\) on \(H^1(\mathcal O_X)\). Choose any rational primitive \(f_0\) of \(\omega\). Let \(\delta\) be the principal-part class of the \(p\)-th roots of the polar parts of \(f_0\), at all its poles. Put
\[
   v=\sum_{P\in D}[A_P^{1/p} z^{-q/p}].
\]
Require
\[
                          v+F^{2e}v=\delta .
\]
When this holds there is a unique function \(J\) up to an additive constant with \(dJ=\omega\) and precisely the polar parts \(A^{q^2}z^{-q^3}+A z^{-q}\) at \(D\). Write \(J_i\) for its coefficient of \(z^i\) at a point of \(D\). Require these two conditions.

1. For \(q<j<q^2\), \(q\nmid j\), \(j\ne q+1\), require \(J_{q^2-j}=0\). For \(2\le j<q\), require \(A^q J_{q^2-j}+(A^q J_{q^2-qj})^{1/q}=0\).
2. \(J_0 + A^{q^2-q} J_{r+1}^q\) is independent of the point.

There is a common finite étale cover of \(Y\) and \(H_q\) **if and only if** this test passes on some connected finite étale \(X\to Y\), for some \(\omega\) and choices of roots. From a solution the remaining étale step has degree at most \(q^3\). For fixed data including the labels, passage or failure persists under every étale pullback.

For \(q=3\) the first jet condition just says \(J_3=0\), the last is constancy of \(J_0+A^6 J_6^3\), and the last degree is at most 27. An [exact fourth power exists on every tower](../quotient_geometry/tame_covers/exact_fourth_powers_and_uniform_break_four_on_every_tower_in_characteristic_three.md). The [two-triple construction](exact_canonical_triples_with_two_shared_gauss_coordinates_in_characteristic_three.md) achieves zero quadratic coefficient in the local Artin–Schreier equations while the leading coefficients are still free.

[Proof](../../Proofs/cartier_and_spin/one_differential_and_an_additive_test_for_hermitian_etale_covers.md)
