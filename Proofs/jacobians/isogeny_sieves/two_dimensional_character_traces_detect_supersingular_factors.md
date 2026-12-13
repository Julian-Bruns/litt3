# Proof by duality at every prime over \(p\)

[Statement](../../../Theorems/jacobians/isogeny_sieves/two_dimensional_character_traces_detect_supersingular_factors.md)

Average a polarization to make it invariant. It pairs the roots for \(\chi^{-1}\) with \(q^2/\alpha\) for the roots \(\alpha\) for \(\chi\). Character projection puts the characteristic polynomial in \(\mathbf Q(\zeta_m)\) and commutes with coefficient conjugation. Indeed traces of Frobenius powers composed with group elements are rational by the characteristic polynomial theorem for abelian varieties. The coefficients are integral since the eigenvalues are.

Inversion preserves each prime over \(p\) by the cyclotomic hypothesis. Hence at every such prime the two slopes, normalized by \(v(q^2)=1\), are symmetric about \(1/2\). One supersingular root therefore forces both slopes to be \(1/2\) everywhere, giving the divisibility. Conversely unequal slopes would give the trace the smaller slope. Divisibility rules that out. Dividing the roots by \(q\) gives algebraic integers with all conjugates of absolute value one, hence roots of unity by Kronecker.

## Four rational branch points

Primality forces \(n\) to be a power of two by factoring \(p^n+1\) if \(n\) has an odd factor greater than one. Thus \(\operatorname{ord}_\ell(p)=2n\), since \(p^n\equiv-1\bmod\ell\). Each nontrivial character occurs twice by the tame Euler characteristic formula. There is no invariant part.

Use a rational coordinate over \(\mathbf F_p\) with a branch point at infinity. Divide the defining function by an \(\ell\)-th power to remove all finite zeros and poles of order divisible by \(\ell\).

Let \(N_j\) count the nonbranch affine values of \(u\) for which the defining function has logarithm \(j\bmod\ell\) with respect to a generator of \(\mathbf F_{q^2}^\times\). The trace of a nontrivial character is \(-\sum_jN_j\zeta_\ell^j\) up to a change of primitive root. The character has dimension two. By the criterion above, it supplies a supersingular factor precisely when this trace belongs to \(q\mathbf Z[\zeta_\ell]\). The integral power basis of the prime cyclotomic field shows that this occurs exactly when all \(N_j\) have the same residue modulo \(q\).

Their sum is \(q^2-3\). Since \(2\ell\equiv1\bmod q\), their common residue is \(q-6\). Write \(N_j=q-6+q c_j\) with \(c_j\ge0\), so that \(\sum_jc_j=\ell+2\). Frobenius permutes the affine inputs and multiplies their logarithms by \(p\). Therefore the \(c_j\) are constant on the nonzero orbits of length \(2n\), and \(c_0\equiv\ell+2\equiv3\bmod 2n\). The cyclic curve has genus \(\ell-1\) and point count \(\ell N_0+4\). Its Weil bound gives \(N_0\le4q-6\), hence \(c_0\le3\). It follows that \(c_0=3\) and the curve is maximal. Conversely maximality makes every eigenvalue equal to \(-q\).
