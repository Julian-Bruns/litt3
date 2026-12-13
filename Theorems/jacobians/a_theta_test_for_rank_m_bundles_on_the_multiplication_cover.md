# A theta test for rank \(m\) bundles on abelian covers

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field. Let \(P\subset J_X\) be an abelian subvariety of dimension \(h=ms>0\). Suppose the kernel of its restricted principal polarization \(\lambda:P\to\widehat P\) is killed by \(e\), with \(em\) invertible in the field.

Compose an Abel map with the dual of the inclusion, using the Jacobian polarization, to get \(f:X\to\widehat P\). Form the connected étale cover \(u:Y\to X\) by pulling back \(m\lambda:P\to\widehat P\) along \(f\). There is one character \(T\) on \(Y\) of order dividing \(em\) with both properties below.

* For every line \(A\) of degree at least \(s+g-h\) one has \(H^0(Y,u^*A\otimes T)\ne0\).
* For every bundle \(G\) of rank \(m\) and slope \(g-1\), let
  \[
                 W_s(G)=\{L\in\operatorname{Pic}^s X:H^0(G L^{-1})\ne0\}.
  \]
  Then the following are equivalent.
  1. \(W_s(G)\) meets every coset of \(P\) in \(\operatorname{Pic}^s X\).
  2. \(H^0(Y,u^*(G\otimes\alpha)\otimes T)\ne0\) for every \(\alpha\in J_X\).

More precisely, choose \(L_0\in\operatorname{Pic}^s X\) as in the proof. For fixed \(\alpha\), consider sections in (2) with \(\alpha\) replaced by \(\alpha z\), \(z\in P\).

* If \(L_0\alpha^{-1}P\) meets \(W_s(G)\), sections exist for every \(z\).
* Otherwise sections can occur only when \(\pm m\lambda(z)\) belongs to a translate of the sum of \(h-1\) copies of \(f(X)\).

For \(P=J_X\) one can take \(e=1\). This is the multiplication-by-\(m\) cover, \(s=g/m\), and (1) means exactly that \(G\) has a subline of degree at least \(s\). The exceptional set when (1) fails lies in the preimage of a theta translate under multiplication by \(m\).

[Proof](../../Proofs/jacobians/a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md)
