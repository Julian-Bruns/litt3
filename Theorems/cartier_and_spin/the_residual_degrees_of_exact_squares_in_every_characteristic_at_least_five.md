# The residual degrees of exact squares in every characteristic at least five

Let \(X\) be smooth projective connected and hyperbolic over an algebraically closed field of characteristic \(p\ge5\). For a nonzero rational exact differential \(\alpha\) on a connected finite étale level \(Y\to X\), put \(b_Y=g_Y-1\) and
\[
    R_\alpha=\sum_Q j_Q Q,\qquad 0\le j_Q<p,\quad
                       2j_Q\equiv\operatorname{ord}_Q\alpha\pmod p .
\]
Let \(\delta_X\) be the infimum of \(\deg R_\alpha/b_Y\) on the tower.

* This spectrum is a common-cover invariant. It contains every rational number strictly above \(\delta_X\), where \(0\le\delta_X\le1\). Attainment of zero is equivalent to a [Tango structure](affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md) on the tower.
* Fix any theta characteristic \(\theta\) and any line \(P\) on \(X\) satisfying
  \[
                      p\deg P < (1-\delta_X)(g_X-1).
  \]
  On a connected finite étale level one can take \(s\in H^0(\theta P^{-p})\) with **only simple zeros**, avoiding any prescribed finite set pulled back from \(X\), with \(C(s^2)=0\) in the pulled-back frames. In fact there is a basepoint-free pencil of such sections with Cartier-killed pairwise products, and a general member has the indicated zeros. These members realize the normalized residual degree \(1-p\deg P/(g_X-1)\).
* In particular for **any nonempty effective divisor** \(H\) there is, on a level, an exact meromorphic differential with polar divisor \(2pH\) and only double zeros. If \(\delta_X<1\) one may take \(H=0\), obtaining regular exact squares in any given theta characteristic.

Here lines and divisors are pulled back to the current level. The construction works in characteristic five as well, where [Lagrangians in the exact forms](lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md) identify the determinant ratio with \((6-\deg R_\alpha/b_Y)/5\).

[Proof](../../Proofs/cartier_and_spin/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md)
