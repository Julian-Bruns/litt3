# Frobenius descent of bundles and the exact threshold for extensions

Let \(X/k\) be a smooth projective connected curve of genus \(b+1\ge2\) over an algebraically closed field of characteristic \(p>0\). Use absolute Frobenius \(F\), \(q=p^a>1\), and the [étale line slope](etale_line_slopes_under_frobenius_and_tensor_products.md)
\[
 \lambda_X=p\,\eta(B_1),\qquad B_1=F_*\mathcal O_X/\mathcal O_X,\qquad
       \frac p{p-1}b\le\lambda_X\le2b .
\]
On a connected finite étale level multiply degrees and \(\lambda_X\) by its degree.

## Bundles of arbitrary degree

Fix \(q\) and a rank bound. On **one** connected finite étale \(u:Y\to X\), every vector bundle \(E\) within that bound admits a bundle \(V\) with \(F_Y^{a*}V\simeq u^*E\) in each of the following ranges.

* If \(\lambda_X=2b\), in particular in characteristic two, there is no further restriction.
* In every characteristic it suffices that the semistable factors of the Harder–Narasimhan filtration have rank at most two. If \(\lambda_X>3b/2\), in particular in characteristic three, rank at most three suffices.
* More generally for factors of rank at most \(r\ge2\) it suffices that \(w_r b<\lambda_X\) with the [flag width](line_flags_with_bounded_degrees_on_finite_etale_covers.md)
\[
 w_r=\begin{cases}
  2-1/(r-1),&2\le r\le5,\\
  2-2/((r-2)(r-3)),&r\ge6.
 \end{cases}
\]

The filtration by these factors descends too. One can prescribe the determinant root \((\det V)^q\simeq u^*\det E\) when chosen in advance, allowing further étale pullback.

## Filtered descent and jets

Suppose \(E\) has a line flag \(L_1,\ldots,L_r\), starting with the subline. If
\[
                   \deg L_j-\deg L_i < \lambda_X \qquad(i<j),
\]
the whole flag descends on a finite étale level with **any** prescribed roots \(M_i^q=L_i\), starting on the level where these are chosen.

More precisely let \(Z\) be an effective divisor, possibly zero. On \(qZ\) prescribe a basis adapted to the flag inducing on each graded line the Frobenius pullback of a basis of \(M_i|_Z\). This basis can be required to come from a basis of \(V|_Z\), on every sheet, provided
\[
               \deg L_j-\deg L_i+q\deg Z<\lambda_X\qquad(i<j).
\]
For \(Z=0\) or with the indicated jet bound, one level works for all the data on \(X\) of bounded rank at fixed \(q\).

The threshold for lifting **all** extension classes is exact. For any line \(N\) the map on the étale tower
\[
               F^a:H^1_\infty(N)\longrightarrow H^1_\infty(N^q)
\]
is onto precisely when \(-q\deg N<\lambda_X\). Otherwise the cokernel has infinite dimension.

More generally one can test extensions of two **bundles** \(V,U\), with a prescribed splitting on \(Z\). Put \(N=\operatorname{Hom}(V,U)(-Z)\). All extensions of \(F^{a*}V\) by \(F^{a*}U\) with splitting on \(qZ\), on every étale level, descend after further étale pullback if and only if
\[
       (F_*^a\mathcal O/\mathcal O)\otimes N
                  \quad\text{has positive last jump}.
\]
If this fails, the cokernel on extension classes in the limit is infinite-dimensional. It suffices that the last jump of \(N\) be greater than \(-\lambda_X/q\).

## Rank two

For semistable \(E\) of trivial determinant, any line \(A\) with
\[
             b/2<q\deg A<\lambda_X/2
\]
can occur in \(0\to A^{-1}\to V\to A\to0\). The interval is nonempty in rational normalized degrees. One can prescribe arbitrary determinant-one bases of \(E\) on finitely many jets \(qZ\) at marked lifts, to come from bases of \(V\) on \(Z\). First separate the marks and allow a sufficiently high level with one chosen lift per mark. No initial flag of \(E\) is required.

## Preserving finite actions

All sufficiency assertions hold simultaneously on finitely many intermediate curves in a finite étale Galois diagram, by [changing the base while preserving the original actions](changing_the_base_while_preserving_a_finite_etale_action.md). In this setting the marks must already be separated on an allowed level.

[Proof](../../Proofs/sections/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md)
