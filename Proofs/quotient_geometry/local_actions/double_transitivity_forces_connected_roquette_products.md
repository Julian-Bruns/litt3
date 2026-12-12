# Proof using component incidence and Roquette torsion

Delete the orbifold marks and take the joint geometric monodromy group on the sheets of the two atlases. A component \(D\) corresponds to one orbit in the product of those sheet sets. Use its zero-one incidence matrix \(L\), with columns indexed by the sheets of \(X\) and rows by those of \(Y\). The column sums are \(a\) and row sums are \(b\). Double transitivity on the \(X\)-sheets makes the off-diagonal entries of \(L^{\mathsf T}L\) constant. Its diagonal entries are \(a\) and its row sums are \(ab\). Thus
\[
L^{\mathsf T}L
 = \frac{a(N-b)}{N-1}\operatorname{Id}
  +\frac{a(b-1)}{N-1}\mathbf 1\mathbf 1^{\mathsf T}.
\]
Both coefficients are integers. The [integral orbit correspondence](../../../Theorems/cartier_and_spin/permutation_summands_obey_roquette_periods.md) takes \(L\) to \(h_*f^*\) and transpose to its polarized transpose. The all-ones matrix factors through the single sheet of the coarse quotient, whose Jacobian is zero. This yields \(\alpha^\dagger\alpha=[\lambda]\).

If \(\lambda\) is prime to \(p\), the maps \(\alpha\) and \([\lambda]^{-1}\alpha^\dagger\) split \(JX[p]\) inside \(JY[p]\), where the inverse is taken modulo \(p\). This contradicts disjoint indecomposable types when \(X\) has positive genus. For the Roquette application the two types are disjoint by the [period theorem](../../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md).

By coprimality and equality of the total degree of \(D\) over the orbicurve, its two degrees have the form \(tB,tA\) with \(1\le t\le k\). If the product is disconnected, each component has \(t<k\), and
\[
0<\lambda=\frac{tAB(k-t)}{kA-1}.
\]
Since \(A,B\equiv1\bmod5\), the required divisibility of this integer by five gives the strict inequality of valuations. For \(2\le k\le5\), the numerator is a unit at five for \(0<t<k\). For \(k=6\) it has valuation at most one, and \(6A-1\) has valuation at least one. The argument from the \(Y\)-sheets uses the same calculation with \(A,B\) exchanged. In the connected case the incidence matrix is all ones and its mixed norm factors through the rational coarse curve.

If the larger atlas is doubly transitive, a proper component would have \(\lambda>0\). Then \(L^{\mathsf T}L\) is invertible over \(\mathbf Q\), since its two eigenvalues \(\lambda\) and \(ab\) are positive. This would require at least as many rows of \(L\) as columns, contrary to the larger atlas degree. With double transitivity on the smaller atlas, integrality of \(\lambda\) gives \(kB-1\mid t(k-t)A\), since \(B\) is coprime to \(kB-1\). Modulo \(kB-1\) one has \(kq\equiv 3k+2\), so multiplication by \(2k^s\) gives
\[
kB-1\mid t(k-t)\bigl((3k+2)^s-3k^s\bigr).
\]
This is a positive integer at most the right side of the displayed size bound in the statement. That bound excludes a proper component. For bounded \(k\) and \(s=o(m)\), the right side grows subexponentially in \(m\), while \(kB-1\) grows exponentially.

The projections of \(D\) are the base changes of the two representable finite étale atlases. Since the source atlases are curves, \(D\) is also a smooth projective curve with those two actual finite étale projections. Any compatible common source is finite étale over \(\mathcal S\) through one of its legs, so its map to the product factors through a component and is finite étale there.

[Statement](../../../Theorems/quotient_geometry/local_actions/double_transitivity_forces_connected_roquette_products.md)
