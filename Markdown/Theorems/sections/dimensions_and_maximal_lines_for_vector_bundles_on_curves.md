# Dimensions and maximal lines for vector bundles on curves

Let \(G\) be a bundle of rank \(r\ge2\) and degree \(d\) on a smooth projective connected curve \(C\) of genus \(g=b+1\ge2\) over an algebraically closed field \(k\) of any characteristic. Let \(I_t\) be the projective scheme of nonzero maps \(M\to G\) from a line of degree \(t\), up to isomorphism of the source. Include nonsaturated images. Let \(W_t\subset\operatorname{Pic}^t C\) be its image. Put
\[
  T=\max\{t:I_t\ne\varnothing\},\quad
  \epsilon=\dim I_T,\quad \nu=\dim W_T,\quad
  e_t=d-rt-(r-1)b .
\]

## How dimension grows

One has \(0\le\epsilon\le r-1\). For \(t<T\) the dimension increases by between one and \(r\) on going from \(I_{t+1}\) to \(I_t\). A jump by \(r\) forces \(\dim I_t=e_t\). Consequently for every \(t\le T\)
\[
 \max\{T-t+\epsilon,e_t\}
 \le\dim I_t\le
 \max\{(r-1)(T-t)+\epsilon,e_t\}.
\]
Whenever \(e_t\ge0\), \(I_t\) is nonempty. If \(\dim I_t=e_t\), it is a local complete intersection purely of this dimension and \(\dim W_t=\min\{g,e_t\}\).

The image has a direct application to [generation from a theta component](generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md). In particular, for **every rank-two bundle** and \(t\le T\),
\[
 \boxed{\dim I_t=\max\{T-t+\epsilon,d-2t-b\},\qquad
 \dim W_t=\min\{g,\max\{T-t+\nu,d-2t-b\}\}.}
\]
For \(t<d-b-T-\epsilon\) every component is generically saturated. Here \(\epsilon=\nu\) except when \(G\) is a direct sum of two copies of one line, in which case \((\epsilon,\nu)=(1,0)\).

## Counting isolated maximal lines in rank two

Suppose \(G\) is semistable of rank two and \(I_T\) is finite. Write \(s=d-2T\), so \(0\le s\le b\). Each maximal line has a unique inclusion up to scalar. There is a weighted bound
\[
                \boxed{\displaystyle
                  \sum_{M\in I_T(k)} 2^{h^0((\det G) M^{-2})}
                       \ \le\ 2^{s+1}.}
\]
Thus a positive-dimensional tangent space costs at least a factor of two. See the [application to exact classes and Frobenius pencils](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md).

[Proof](../../Proofs/sections/dimensions_and_maximal_lines_for_vector_bundles_on_curves.md)
