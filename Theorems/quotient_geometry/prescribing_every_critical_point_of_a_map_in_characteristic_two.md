# Prescribing every critical point of a map in characteristic two

Let \(X\) be a smooth projective connected curve of genus \(g\) over an algebraically closed field of characteristic two. Let \(D\) be **any** reduced effective divisor of degree \(d\), and \(T\subset D\) a set of \(s\) marked points. Suppose
\[
                            d\ge 11g+9s+3 .
\]
There is a separable map \(t:X\to\mathbf P^1\) with different **exactly** \(2D\). Its degree is necessarily \(d-g+1\).

* Off \(T\) all critical points have index two. Their images are pairwise distinct and avoid any given finite set, including the prescribed images.
* At every point of \(T\) prescribe the image and the simple principal part
  \[
               \frac{a}{b}\frac1z,\qquad
               t=t(P)+a z^2+b z^3+O(z^4),\quad b\ne0 .
  \]
  Use a finite target chart. This datum is independent of the two coordinates. Zero prescribes tame index three. A nonzero part prescribes weak index two.

In particular for \(T=\varnothing\) the monodromy may be required to be the full symmetric group. No change of source is needed.

## Moving the critical values at fixed determinant

The following criterion works in **any characteristic**. Let \(E\) be a rank-two bundle on a smooth projective curve \(Z\), and \(\phi:\mathcal O^2\to E\) have determinant with simple zero set \(D\). Write \(v_P=\ker\phi(P)\in\mathbf P^1\) at \(P\in D\). Let \(J\ge0\) be a divisor and \(U\subset D\) a reduced subset disjoint from \(J\).

Suppose the only binary quadratic with coefficients in \(H^0(Z,K_Z(J+U))\) vanishing on each \(v_P\) at \(P\in D\) is zero. Then the space of pairs of sections at fixed determinant and with restriction to \(J\) fixed is smooth at \(\phi\). The kernel directions at \(U\) move independently there. Vanishing uses evaluation in the indicated line bundle, also at its allowed poles.

[Proof](../../Proofs/quotient_geometry/prescribing_every_critical_point_of_a_map_in_characteristic_two.md)
