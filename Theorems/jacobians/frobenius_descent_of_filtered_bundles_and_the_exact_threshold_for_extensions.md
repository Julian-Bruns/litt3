# Frobenius descent of filtered bundles and the exact threshold for extensions

On a smooth projective connected curve \(X\) of genus \(b+1\ge2\) over an algebraically closed field of characteristic \(p>0\), use absolute Frobenius \(F\). Write
\[
  \lambda_X=p\,\eta(B_1),\qquad B_1=F_*\mathcal O_X/\mathcal O_X,\qquad
          \frac{p}{p-1}b\le\lambda_X\le2b
\]
using the [single étale line slope of \(B_1\)](etale_line_slopes_under_frobenius_and_tensor_products.md). On a finite étale level multiply degrees and \(\lambda_X\) by its degree.

Let \(E\) have a filtration by line bundles \(L_1,\ldots,L_r\), starting with the subline. If
\[
                  \deg L_j-\deg L_i<\lambda_X
                              \qquad(i<j),
\]
then for each \(q=p^a\), on a connected finite étale level there is a filtered bundle \(V\) with \(F^{a*}V\simeq E\) as filtered bundles, pullbacks understood. **Any** chosen \(q\)-th roots of the factors may be used, on the level where they are chosen followed by further étale pullback.

For two factors the threshold is exact for descent of all extension classes with specified roots. For any line \(N\) the natural map
\[
                  F:H^1_\infty(N)\longrightarrow H^1_\infty(N^p)
\]
on the étale tower is onto if and only if \(-p\deg N<\lambda_X\). Otherwise the cokernel is infinite-dimensional.

## Rank two

Every semistable rank-two bundle \(E\) admits such a Frobenius descent on the étale tower, for every \(q\). One can normalize the determinant to be trivial by twisting on an étale level. For trivial determinant, **any** line \(A\) with
\[
             b/2<q\deg A<\lambda_X/2
\]
can occur in
\[
            0\longrightarrow A^{-1}\longrightarrow V
                      \longrightarrow A\longrightarrow0 .
\]
This holds after further étale pullback with \(F^{a*}V\simeq E\). The interval is always nonempty in rational normalized degrees. An independently known saturated line in \(E\) suffices for the filtered assertion without the lower inequality.

[Proof](../../Proofs/jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md)
