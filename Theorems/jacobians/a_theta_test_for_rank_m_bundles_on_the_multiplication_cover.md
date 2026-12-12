# A theta test for rank \(m\) bundles on the multiplication cover

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Suppose \(m\ge2\) divides \(g\) and is prime to \(p\). Put \(d=g/m\). Choose an Abel map \(i:X\hookrightarrow J\), a symmetric principal theta line \(H\) on its Jacobian and \(L^m=i^*H\). On the étale pullback of \([m]\) write \(\pi:Y\to X,\ j:Y\to J\) for the two maps and put
\[
                      T=j^*H^m\otimes\pi^*L^{-1}.
\]
Then \(T^m=\mathcal O\).

* For **every** line \(A\) of degree at least \(d\), \(H^0(Y,\pi^*A\otimes T)\ne0\).
* For **every** bundle \(G\) of rank \(m\) and slope \(g-1\), the following are equivalent.
  1. \(G\) has a line subbundle of degree at least \(d\).
  2. \(H^0(Y,\pi^*(G\otimes\alpha)\otimes T)\ne0\) for every \(\alpha\in\operatorname{Pic}^0 X\).

In the absence of such a subline the exceptional twists with sections lie in the inverse image of a theta translate under multiplication by \(m\). The threshold is exact. The proof uses a [support bound for polynomial representations](polynomial_functors_preserve_the_sum_bound_on_fourier_mukai_support.md) in positive characteristic.

[Proof](../../Proofs/jacobians/a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md)
