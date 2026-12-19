# Generic stability of the adjoint quotient on finitely many étale levels

Let \(X/k\) be a smooth projective connected curve of genus at least two over an algebraically closed field of characteristic \(p>0\). Fix finitely many connected finite étale maps \(Y_i\to X\). Take a general rank \(n\ge2\) bundle \(E\) of trivial determinant.

On **each** \(Y_i\), the pullbacks of \(E\) and of
\[
  \mathfrak{psl}(E)=
  \operatorname{End}_0(E)/
  (\mathcal O_X\,1\cap\operatorname{End}_0(E))
\]
are stable. Here the subscript means the kernel of trace. The denominator is zero unless \(p\mid n\).

More generally fix finitely many representations of \(\mathrm{SL}_n\) with no proper nonzero subspace stable both under the diagonal torus and under the differentials of all root subgroups. The same holds for their associated bundles and any prescribed finite list of Frobenius pullbacks. The open set may depend on the list of covers and representations.

## A dichotomy on arbitrary Galois covers

Suppose \(E\) and \(\mathfrak{psl}(E)\) are stable on \(X\). If \(p=2,\ n\equiv2\bmod4\), also require stability of \(E\) on every connected étale double of \(X\). These are open conditions satisfied by a general \(E\).

For every connected finite étale Galois cover \(f:Y\to X\), either \(f^*E\) is stable or
\[
                        f^*E=M^{\oplus n},\qquad M^n=\mathcal O_Y .
\]
Thus failure of stability on **any** connected finite étale cover trivializes the projective bundle on its Galois closure. In the second case the projective action of the Galois group on the fibre is irreducible and primitive, meaning it preserves no nontrivial direct sum decomposition even up to permutation.

[Proof](../../Proofs/recognition/generic_stability_of_the_adjoint_quotient_on_finitely_many_etale_levels.md)
