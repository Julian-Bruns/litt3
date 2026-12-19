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
where \(\lambda_Y\) is \(p\) times the supremum of the smallest normalized line degree in a full flag of \(B_1=F_*\mathcal O/\mathcal O\) on an étale level. One always has \(\lambda_Y/b_Y\ge p/(p-1)\). This elementary bound suffices for every row below. See also the [exact descent threshold](../sections/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md).

**Alternative for \(r=p\).** Keep the upper inequality when \(p<q\). In place of the lower one, it suffices to have a nonzero rational exact differential on an étale level whose orders are all \(0\) or \(-2\bmod p\), with fewer than \(2\alpha b/N\) of the second kind. Here \(p\) is odd and \(b\) is the genus minus one of that level. In particular a Tango structure suffices.

On a connected finite étale level \(X\to Y\) there is a separable map \(J:X\to\mathbf P^1\) branched only over zero and infinity. With \(b=g_X-1\),

* every zero has tame index \(\alpha\),
* there are \(2\alpha b/N\) poles, each of index \(q\beta\) with different exponent \(q\beta+q-2\),
* at each pole the completed extension has the form
  \[
                 T^\beta=J,\qquad u^q-u=c_P T,\qquad c_P\ne0 .
  \]

It is classified by \(c_P\bmod\mu_\beta\mathbf F_q^\times\) and is Galois exactly when \(\beta\mid q-1\). On **any subset of fewer than \(2\beta b/N\) poles** one can prescribe arbitrary nonzero classes after a further finite étale cover, simultaneously on all sheets. The pole divisor pulls back unchanged. The zeros may move. On one fixed final level this leaves an irreducible family of arbitrarily large dimension. For \(\beta\mid q-1\) one can require the classes at **all remaining poles** to have representatives linearly independent over \(\mathbf F_q\) modulo any given finite-dimensional \(\mathbf F_q\)-subspace of the ground field.

One can take \(J=U^\alpha/s^{q\beta}\) with \(s\) a section of \(A^{2\alpha}\), \(U\) a section of \(A^{2q\beta}\) and \(A^{2N}=K_X\). In compatible frames \(dU\) is a nonzero constant times \(s^{q-2}\), and \(U\) at each pole has constant term followed by a term of order \(q-1\).

## Choices of parameters

Use \(r=q\) in the first five rows and \(r=p\) in the last three. The latter give [arbitrarily small relative different](arbitrarily_small_relative_different_from_two_branch_values.md) for maps to any list of curves in the given characteristic.

| \(p\) | \(q\) | \(\alpha\) | \(\beta\) | \(N\) |
|---|---|---|---|---|
| 2 | 4 | 3 | 1 | 2 |
| 3 | 3 | 4 | 1 | 1 |
| 5 | 5 | 2 | 1 | 1 |
| 7 | 7 | 3 | 2 | 1 |
| \(\ge11\) | \(p\) | \((p-1)/2\) | \((p-3)/2\) | 1 |
| 2 | \(\ge8\) | \(2q-1\) | \(q-1\) | \(q^2-4q+2\) |
| 3 | \(\ge27\) | \(q+4\) | \(q-1\) | \(3q-8\) |
| 5 | \(\ge125\) | \(q+2\) | \(q-1\) | \(q-4\) |

For \(p\ge7\), the last row with the same bound on \(q\) works under the alternative above if at most \(2b\) orders are \(-2\bmod p\). In any row one can first divide \(\alpha,\beta,h,N\) by \(\gcd(\alpha,\beta)\) to obtain coprime indices without changing the inequalities or the proportion of poles available for interpolation.

## Uniformity criterion

Call a hyperbolic Galois cover \(H\to\mathbf P^1\) a model for these parameters if it has exactly the displayed local types with one class at infinity. Here are explicit models, with smooth projective curves understood.

* For \(\beta=1\), start with \(J=u^q-u\) and adjoin the \(\alpha\)-th roots of \((u-i)/u\) for every \(i\in\mathbf F_q^\times\). For \(q=3,\ \alpha=4\) this gives the Fermat quartic.
* For \((q,\alpha,\beta)=(4,3,1)\) a smaller choice is \(y^2+y=x+1/x+1/(x+1)\), of degree twelve over the line.
* Suppose \(\ell=(q-1)/\beta\) is integral and \(j=\ell\alpha-q\) is a positive divisor of \(\beta\). Take the Galois closure of
  \[
                          J=(x^\ell-1)^\alpha/x^q.
  \]
  This includes the row for seven, and the last three rows with the sole extra requirement \(4\mid q-1\) in characteristic three.

For **any** model \(H\) the following are equivalent.

1. Some connected finite étale \(X\to Y\) has a map with the displayed indices and local equations and \(c_P^{q-1}\) **constant at all poles**.
2. \(Y\) shares a finite étale cover with \(H\).

The last étale step over \(X\) has degree dividing the degree of the model. There is also a [comparison when some poles fail](arbitrarily_small_relative_different_from_two_branch_values.md#one-target-chosen-in-advance).

When \(\beta\nmid q-1\), matching local isomorphism classes does not suffice for the fibre-product argument since conjugate fields can differ.

[Proof](../../Proofs/pencils/two_point_maps_with_uniform_indices_on_every_etale_tower.md)
