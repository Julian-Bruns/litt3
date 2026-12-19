# Proof by the valuations of the exponents

[Statement](../../Theorems/primitives/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md)

Write \(B=F_*\mathcal O/\mathcal O\), semistable of slope \(b=g-1\) by the [diagonal filtration](affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md#the-obstruction-at-one-step). Use the separate bounds. The first assertion takes \(n_i=\lfloor n/p^i\rfloor\), when the largest number of orders occurs at \(i=0\).

At index \(i\) put \(A=U^{P/p^{i+1}}\). The required coefficients of orders \(j\le n_i\) prime to \(p\) specify a quotient of \(B\otimes A\) via \(F_*A^p\). Locally the module has coordinates given by the powers \(z,\ldots,z^{p-1}\) over the series in \(z^p\), and we truncate each of these coordinates at the prescribed length. The quotient has length
\[
                l_i=(n_i-\lfloor n_i/p\rfloor)\deg D .
\]
Let \(E_i\) be its kernel. A rank-\(r\) quotient bundle of \(E_i\) injects with colength at most \(l_i\) into a quotient of \(B\otimes A\), by saturating the kernel there. By the diagonal estimate its degree exceeds \((r-1)b\) provided
\[
                        l_i<b+r d_i+r(p-1-r)b/p .
\]
The right side is concave in \(r\), so testing \(1,p-1\) suffices. This gives the stated minimum.

Filter the full kernel in \(F^a_*U^P\) by intersecting with the successive subbundles of \(p^i\)-th powers, \(0\le i\le a\). Its graded pieces are \(F^{a-i-1}_*E_i\) for \(i<a\) and \(U\) at the end. Indeed after removing the \(p^i\)-th power we keep just the terms with exponent prime to \(p\). Locally any such list in \(E_i\) lifts, by setting terms with divisible exponent to zero. This also shows that the map onto all the specified coefficients is locally surjective.

By the [strict quotient argument](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) each \(E_i\) admits a filtration by positive lines on an étale level. So does every Frobenius pushforward of such a bundle. Indeed push the filtration forward once and apply the same bound to each \(F_*H\) for a positive line \(H\), then iterate. The degree of \(F_*H\) is \((p-1)b+\deg H\), and it is semistable by the diagonal argument with grades \(H K^j\) for \(0\le j<p\). The constructions commute with étale pullback. This proves the filtration claim, so [positive line pullback](../../Theorems/sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) along the filtration kills the obstruction to lifting the coefficients.

Finally add a \(P\)-th power of a section of \(U\). It affects none of the specified nonconstant terms. The assertion on values follows by the same positive line result applied to \(U\) twisted down by the subset with prescribed values, and global generation of this positive kernel on a further level.
