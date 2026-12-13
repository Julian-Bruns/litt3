# Two-point maps with uniform indices on every étale tower

Let \(Y\) be smooth projective connected of genus \(b_Y+1\ge2\) over an algebraically closed field of characteristic \(p>0\). Take \(q=p^a\), \(a\ge1\), and positive integers \(\alpha,\beta\) prime to \(p\) with
\[
          h=\alpha-\beta>0,\quad N=qh-2\alpha>0,\qquad t=h/N .
\]
Suppose some power \(r=p^j\), \(1\le j\le a\), satisfies
\[
      \frac12<\frac{qt}{r},\qquad
      \frac{qt}{r}<\frac{\lambda_Y}{2b_Y}\quad\text{if }r<q,
\]
where the [threshold for Frobenius descent](../../jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md) satisfies \(\lambda_Y/b_Y\ge p/(p-1)\).

On a connected finite étale level \(X\to Y\) there is a separable map \(J:X\to\mathbf P^1\) branched only over zero and infinity. With \(b=g_X-1\),

* every zero has tame index \(\alpha\),
* there are \(2\alpha b/N\) poles, each of index \(q\beta\) with different exponent \(q\beta+q-2\),
* at each pole the completed extension has the form
  \[
                 T^\beta=J,\qquad u^q-u=c_P T,\qquad c_P\ne0 .
  \]

It is classified by \(c_P\bmod\mu_\beta\mathbf F_q^\times\) and is Galois exactly when \(\beta\mid q-1\). On **any subset of fewer than \(2\beta b/N\) poles** one can prescribe arbitrary nonzero classes after a further finite étale cover, simultaneously on all sheets. The pole divisor pulls back unchanged. The zeros may move.

One can take \(J=U^\alpha/s^{q\beta}\) with \(s\) a section of \(A^{2\alpha}\), \(U\) a section of \(A^{2q\beta}\) and \(A^{2N}=K_X\). In compatible frames \(dU\) is a nonzero constant times \(s^{q-2}\), and \(U\) at each pole has constant term followed by a term of order \(q-1\).

## Choices of parameters

Use \(r=q\) in the first five rows and \(r=p\) in the last three. The latter give [arbitrarily small relative different](../arbitrarily_small_relative_different_from_two_branch_values.md) for maps to any list of curves in the given characteristic.

| \(p\) | \(q\) | \(\alpha\) | \(\beta\) | \(N\) |
|---|---|---|---|---|
| 2 | 4 | 3 | 1 | 2 |
| 3 | 3 | 4 | 1 | 1 |
| 5 | 5 | 2 | 1 | 1 |
| 7 | 7 | 3 | 2 | 1 |
| \(\ge11\) | \(p\) | \((p-1)/2\) | \((p-3)/2\) | 1 |
| 2 | \(\ge16\) | \(q+5\) | \(q-1\) | \(4q-10\) |
| 3 | \(\ge27\) | \(q+4\) | \(q-1\) | \(3q-8\) |
| 5 | \(\ge125\) | \(q+2\) | \(q-1\) | \(q-4\) |

## Uniformity criterion

For the first four rows the following are equivalent.

1. Some connected finite étale \(X\to Y\) admits a map as in the row with \(c_P^{q-1}\) **constant at all poles**.
2. \(Y\) shares a finite étale cover with the following fixed hyperbolic curve \(H_p\), taking smooth projective models.
   * For \(p=2\) take \(y^2+y=x+1/x+1/(x+1)\). From a uniform map the last étale step over \(X\) has degree dividing twelve.
   * For \(p=3,5\) use the extension of \(k(u)\) adjoining the \(\alpha\)-th roots of \( (u-i)/u \) for every \(i\in\mathbf F_p^\times\). In characteristic three this is the Fermat quartic.
   * For \(p=7\) use the Galois closure over \(J\) of \(J=(x^3-1)^3/x^7\).

When \(\beta\nmid q-1\), matching local isomorphism classes does not suffice for the fibre-product argument since conjugate fields can differ.

[Proof](../../../Proofs/quotient_geometry/tame_covers/two_point_maps_with_uniform_indices_on_every_etale_tower.md)
