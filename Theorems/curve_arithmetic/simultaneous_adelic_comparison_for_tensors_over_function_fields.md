# Simultaneous adelic comparison for tensors over function fields

Let \(k\) be algebraically closed and \(F\) a tensor spectral point over \(k\) on fixed sites. Use the [local limits \(g_A(h)\), orders \(\nu\), generic values \(M\) and degree bounds \(D\)](local_orders_for_tensor_spectral_points_on_curves.md). Allow Laurent series by shifting orders. Write \(v(A)\) for the least coefficient order of a nonzero tensor \(A\).

## A common law on the formal disc

For every \(h>0\) there is one probability law on functions \(P\) of tensors over \(k((z))\), invariant in law under all changes of parameter, with the following properties.

* Each \(P\) extends \(F\), takes \(c\in k((z))^\times\) to \(e^{-hv(c)}\), adds on direct sums and multiplies on grouped tensor products. It cannot increase under separate integral matrices at the sites. It is continuous in the coefficients, vanishes at zero and satisfies
\[
                       e^{-hv(A)}\le P(A)\le g_A(h).
\]
* For **every** curve, tensor section \(T\) as in the degree bound and finite set \(S\) of points, use any local frames and parameters for the series \(T_Q\). Then
\[
          0\le \sum_{Q\in S}\big(\log M(T)-\mathbf E\log P(T_Q)\big)
                                      \le h D(T).
\]
For a rational tensor, after including every pole in \(S\), the sum is at most zero in rational coordinates. Equivalently, the total expected loss beyond the entry orders is at most \(h\) times the projective height of its coefficient vector.

## An additive order

There is a real function \(d\) on nonzero tensors of Laurent series algebraic over \(k(z)\), independent of algebraic changes of parameter and invertible integral frames. Use \(M(A)=\lim_{h\downarrow0}g_A(h)\). Then
\[
 \begin{aligned}
 d(A\otimes B)&=d(A)+d(B),\\
 d(A\oplus B)&=\frac{M(A)d(A)+M(B)d(B)}{M(A)+M(B)},\\
 d(c)&=v(c),\qquad d(A)\ge\nu(A).
 \end{aligned}
\]
Here tensor products are grouped. An integral operation at the sites preserving the generic value can only raise \(d\). We can arrange \(d(A(z^m))=m\,d(A)\) for **every** integer \(m\ge1\). This includes Frobenius powers and, up to parameter changes, all tame substitutions.

On all curves and sections as above one has
\[
                    \sum_Q d(T_Q)\le D(T).
\]
Use rational frames regular at \(Q\) and a uniformizer in the function field. In particular this order pulls up unchanged on étale levels and its sum divided by \(2g-2\) is preserved. For matrix rank \(d\) equals the normalized minimal order of a maximal minor. No uniqueness for general spectral points is asserted.

[Proof](../../Proofs/curve_arithmetic/simultaneous_adelic_comparison_for_tensors_over_function_fields.md)
