# Projective images of generating Cartier-fixed systems by Frobenius descent

Over an algebraically closed field \(k\) of characteristic \(p>0\), prescribe a nondegenerate integral curve in \(\mathbf P^{r-1}\), with normalization \(Y\), function field \(L\) and coordinate ratios \(1=t_0,t_1,\ldots,t_{r-1}\). Assume these common cover \(L\) over \(L^p\). The following test decides whether this is the image of \(r\) regular Cartier-fixed differentials generating the canonical line of some smooth projective connected \(X\).

1. Require a \(p^{-1}\)-linear \(T:L\to L\) with \(T(t_i)=t_i\), necessarily unique. Choose a separating \(t\in L\) and put
\[
              B=\sum_{j=0}^{p-1} t^{p-1-j} T(t^j)^p .
\]
2. At every \(y\in Y\) form the weight
\[
        w_y=\frac{\operatorname{ord}_y B}{p-1}
                       -\operatorname{ord}_y dt-\min_i\operatorname{ord}_y t_i .
\]
Require \(w_y=1\) or \(w_y=1-1/m\) with \(m\mid p-1\).

Both requirements together are necessary and sufficient. In a realization the induced map \(f:X\to Y\) is separable, and at every point over \(y\) the different exponent is the index times \(w_y\). Thus the test prescribes étaleness at weight zero, tame index \(m\) at weight \(1-1/m\), and different equal to index at weight one.

Conversely given such an \(f\), the forms exist after an étale cyclic step of degree dividing \(p-1\). On \(X\) itself one needs precisely a root \(z^{p-1}=f^*B\). The forms are then \(t_i\,dt/z\) using pulled back functions. More intrinsically, put \(Y'\) equal to the normalization of \(Y\) in \(L(B^{1/(p-1)})\) and mark the reduced divisor \(S\) above weight one. **All realizations** factor through \(Y'\). The remaining maps \(X\to Y'\) are exactly the [logarithmic canonical pullbacks](realizing_logarithmic_canonical_lines_by_finite_separable_pullback.md) for \(S\). In particular they are étale when \(S\) is empty.

## Rational normal curves over the prime field

For \(r\ge p\), a rational normal curve **defined over \(\mathbf F_p\)** can occur only for \(r=p\). Up to a prime-field change of basis the system is
\[
                t^i\,\frac{dt}{t^p-t},\qquad 0\le i<p .
\]
It occurs exactly for separable \(t:X\to\mathbf P^1\) étale away from \(\mathbf P^1(\mathbf F_p)\) with different equal to index above all these points. Such systems exist in every characteristic. Necessarily \(p\mid\deg t\) and \(2g_X-2=(p-1)\deg t\). Degree \(p\) suffices for \(p=2,3\) and degree \(p^2\) suffices in general. In characteristic three this includes every smooth plane conic over \(\mathbf F_3\).

The test allows the source to vary freely. On an étale tower the map with the prescribed different still has to be found.

[Proof](../../Proofs/tango/projective_images_of_generating_cartier_fixed_systems_by_frobenius_descent.md)
