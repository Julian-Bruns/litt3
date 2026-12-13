# A quadratic bound for sections above a subcanonical pencil

Let \(x:U\to\mathbf P^1\) be a finite separable pencil on a smooth projective connected curve over an algebraically closed field. Suppose
\[
  K_U\simeq x^*\mathcal O(2N),\qquad N\ge1 ,
\]
and suppose every field strictly above \(k(x)\) in the maximal étale field of \(U\) contains \(k(U)\). The latter holds for every [simply branched pencil of degree at least three](../quotient_geometry/recovering_both_legs_of_an_etale_span_from_two_pencils.md).

Take **any** connected finite étale \(Y\to U\). Write \(D\) for the pole divisor of \(x\) on \(Y\), \(d=\deg D\), \(h_i=h^0(Y,iD)\), \(s_i=h_i-h_{i-1}\). Then
\[
 \boxed{s_{i+j}\ge s_i+s_j-1\quad(i,j\ge0,\ i+j\le 2N+1).}
\]
In particular
\[
       h_i\le i+1+\frac{i(i+1)}{4N+2}(d-2)\qquad(0\le i\le 2N+1).
\]
In fact \((h_i-i-1)/(i(i+1))\) is nondecreasing from \(1\) to \(2N+1\). This holds even if the sections in low degrees factor through an intermediate curve and even when \(p\mid\deg(Y/U)\). See [cofinal growth](cofinal_section_growth_and_upper_bounds_for_cartier_kernels.md) for the resulting upper bounds on all sufficiently deep open subgroups.

[Proof](../../Proofs/jacobians/a_quadratic_bound_for_sections_above_a_subcanonical_pencil.md)
