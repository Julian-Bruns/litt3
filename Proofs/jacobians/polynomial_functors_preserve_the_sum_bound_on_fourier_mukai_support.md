# Proof by additive columns and descending cohomological degree

[Statement](../../Theorems/jacobians/polynomial_functors_preserve_the_sum_bound_on_fourier_mukai_support.md). Derived base change and Nakayama give the support description. Two rules for supports suffice,
\[
  \Sigma(V\otimes W)\subseteq\Sigma(V)+\Sigma(W),
  \qquad \Sigma(F^{j*}V)\subseteq[p^j]\Sigma(V)
\]
for absolute Frobenius \(F\). For the first, write both bundles as transforms from the dual by [Mukai inversion, Theorem 2.2](https://doi.org/10.1017/S002776300001922X). The tensor of the inverse transforms is the inverse transform of the derived convolution, up to a shift, by the projection formula and multiplicativity of the Poincaré line under addition. The convolution is supported on the sum. For the second, pull an inverse transform back by relative Frobenius. This pushes its input forward by the dual isogeny, by base change and the defining property of the Poincaré line. For absolute Frobenius first twist the input by the field Frobenius. On geometric points this gives relative Frobenius followed by Verschiebung, hence multiplication by \(p\). Iterate.

## The representation step

Every simple polynomial module of degree \(d\le r\) for \(\mathrm{GL}_r\) is a quotient of a tensor of Frobenius twists of the natural module, with exponents \(j_i\) satisfying \(\sum_i p^{j_i}=d\). This is the argument of [Touzé, Corollary B.4](https://arxiv.org/pdf/1508.06049#page=37) in matrix form.

Choose a nonzero weight vector \(v\) with as many positive weight entries as possible, say \(m\). Permute to put them first. The polynomial \(M\mapsto Mv\) on matrices (using the representation extended to the matrix monoid) depends on the first \(m\) columns with multidegrees the positive entries. It is additive in each active column. For \(m=r\) this follows from \(d\le r\). Otherwise split that column into two using an unused basis vector. More explicitly first send the corresponding \(e_i\) to \(e_i+e_{m+1}\), fixing the other basis vectors, then evaluate on a matrix with the two desired columns. In the first action on \(v\), any mixed weight would have \(m+1\) positive entries. Only the two pure terms survive, as seen by setting each of the two columns to zero in turn.

A nonzero homogeneous additive polynomial has degree a power of \(p\) and is linear in the corresponding powers of the coordinates, by the binomial formula. Thus this map factors multilinearly through the asserted twists. The resulting equivariant linear map is nonzero and the target is simple.

## Passing to quotients

Fix \(\alpha\) outside the indicated sum. The tensors just constructed have zero cohomology after twisting by \(\alpha\), by the two support rules. Prove vanishing of \(H^i\) there for **all** degree-\(d\) polynomial modules, by descending induction from \(i>\dim A\). For a simple module use its tensor surjection. The kernel is another polynomial module of the same degree, so its twisted \(H^{i+1}\) vanishes by induction. This proves the claim in degree \(i\) for simples and then for all modules by a composition series. Associated bundles preserve these exact sequences.
