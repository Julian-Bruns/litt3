# Proof by avoiding finite unions of translates

[Statement](../../Theorems/sections/a_dense_locally_cyclic_subgroup_avoiding_a_proper_closed_set.md). If \(Z\subset A\) is fixed closed of dimension \(b\), then
\[
                         |Z\cap A[n](k)|=O_Z(n^{2b}).
\]
On each component of dimension \(d\) intersect the pullbacks under \([n]\) of \(d\) general very ample hyperplanes through zero. Their common base locus is finite, and the intersection number grows as \(n^{2d}\) since \([n]\) multiplies numerical divisor classes by \(n^2\).

Let \(g=\dim A\). The intersection numbers are unchanged by translating \(Z\). For a closed set of codimension \(c\) and prime \(\ell\) different from the characteristic, at most \(O_Z(\ell^{2g-2c+1})\) points of \(A[\ell]\) have some nonzero multiple modulo \(\ell\) in the set. Indeed each such multiplication permutes the \(\ell^{2g}\) points. Apply this to the union of the translates of \(D\) by the finite subgroup already chosen, adding any further proper closed set. Take \(\ell\) new and sufficiently large. This proves the avoidance including mixed sums.

To ensure density, fix a projective embedding and test restricted homogeneous polynomials of each degree in turn. Until evaluation on the chosen points is injective in a degree, avoid the zero locus of one nonzero restriction still in the kernel. This costs finitely many stages per degree over any algebraically closed field. Removing finitely many points preserves density by irreducibility.

For a Jacobian use [Raynaud's divisor](../../Definitions/theta_cartier.md). The Kummer characters are independent by coprimality. On their product the nontrivial character lines \(T\) avoid the divisor, so Frobenius from \(H^1(T)\) to \(H^1(T^p)\) is injective by the exact sequence for locally exact forms. Frobenius thus acts bijectively on the sum of these spaces, giving the ordinary Prym.
