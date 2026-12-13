# Arbitrarily small relative different from two branch values

Let \(Y_1,\ldots,Y_s\) be smooth projective connected curves of genera at least two over an algebraically closed field of characteristic **two, three or five**, \(s\ge2\). Write \(b_X=g_X-1\). For every \(\epsilon>0\) there is a smooth projective connected curve \(C\) and finite separable maps \(f_i:C\to Y_i\) of degrees \(d_i\) with
\[
 \operatorname{Diff}(f_i)=R\quad\text{for all }i,\qquad
       \frac{\deg R}{2d_i b_{Y_i}}<\epsilon,\qquad
       \frac{d_i b_{Y_i}}{b_C}>\frac1{1+\epsilon}.
\]
All completed projections at a given point have the same index \(e\), are elementary abelian and have different exponent \(2(e-1)\). Thus \(R=0\) would give actual finite étale maps. No individual projection is asserted to be étale.

This estimate holds **on every simultaneous étale pullback**. Replace the \(Y_i\) by arbitrary connected finite étale covers and take any connected component of the fibre product with \(C\). The ratios are unchanged. A small error does not imply injectivity on projective fundamental groups. In fact if a projection ramifies, its maximal étale subextension has degree at most half the degree of the projection.

## Quantitative form

For any shared parameters \(q,\alpha,\beta,N,h\) of the [two-point construction](tame_covers/two_point_maps_with_uniform_indices_on_every_etale_tower.md) with \(\beta\mid q-1\), one may take
\[
        \epsilon=\frac{2s h}{N},\qquad e\le q^{s-1}.
\]
The following choices make the error tend to zero. Here \(q\) runs through powers of the characteristic and \(\beta=q-1\).

| Characteristic | \(q\) | \(\alpha\) | Upper bound on \(\deg R/(2d_i b_{Y_i})\) |
|---|---|---|---|
| 2 | \(\ge16\) | \(q+5\) | \(12s/(4q-10)\) |
| 3 | \(\ge27\) | \(q+4\) | \(10s/(3q-8)\) |
| 5 | \(\ge125\) | \(q+2\) | \(6s/(q-4)\) |

In characteristic two, [matching the Frobenius algebras as well](simultaneous_frobenius_matching_with_small_relative_different.md) gives the stronger bound \(2/(q-2)\) independent of \(s\). The two-point proof works by making almost all wild completions identical. It gives no general vanishing result in larger characteristics.

[Proof](../../Proofs/quotient_geometry/arbitrarily_small_relative_different_from_two_branch_values.md)
