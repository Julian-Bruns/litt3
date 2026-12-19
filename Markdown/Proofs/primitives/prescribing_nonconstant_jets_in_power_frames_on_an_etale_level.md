# Proof by the valuations of the exponents

[Statement](../../Theorems/primitives/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md)

Write \(B=F_*\mathcal O/\mathcal O\), semistable of slope \(b=g-1\) by the [diagonal filtration](affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md#the-obstruction-at-one-step). Use the separate bounds. The first assertion takes \(n_i=\lfloor n/p^i\rfloor\), when the largest number of orders occurs at \(i=0\).

At index \(i\) put \(A=U^{P/p^{i+1}}\). In \(F_*A^p/A=B\otimes A\) the local coordinates are the powers \(z,\ldots,z^{p-1}\) over the series in \(z^p\). Truncate the \(j\)-th coordinate at length \(\nu_{x,i,j}\), and call the kernel \(E_i\).

A rank-\(r\) quotient bundle of \(E_i\) injects into a rank-\(r\) quotient of \(B\otimes A\), by saturating its kernel there. The total colength is at most \(L_{i,r}\). Indeed at each point choose \(r\) of the coordinate vectors mapping to a basis of the latter quotient. The kernel of truncation contains these vectors times the corresponding powers of the parameter. By the diagonal estimate the degree of the first quotient is at least
\[
                    r d_i+r(2p-1-r)b/p-L_{i,r}.
\]
This exceeds \((r-1)b\) as required. For an initial segment the total number of specified coefficients at \(i\) bounds every \(L_{i,r}\). With that common bound concavity leaves only \(r=1,p-1\), giving the stated minimum.

Filter the full kernel in \(F^a_*U^P\) by intersecting with the successive subbundles of \(p^i\)-th powers, \(0\le i\le a\). Its graded pieces are \(F^{a-i-1}_*E_i\) for \(i<a\) and \(U(-\sum c_x x)\) at the end. Indeed after removing the \(p^i\)-th power we keep just the terms with exponent prime to \(p\). Locally any such list in \(E_i\) lifts, by setting terms with divisible exponent to zero. This also shows that the map onto all the specified coefficients is locally surjective.

Each graded piece satisfies the [strict quotient bound](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md), which is preserved by Frobenius direct image. The filtered version therefore applies to the whole kernel of rank \(P\). Its uniform cover gives a positive filtration and kills first cohomology on pullback, so the exact sequence of coefficients gives all requested lifts on every sheet. Étale base change commutes with each Frobenius square. Include generation of the last positive line on the same cover. Adding a \(P\)-th power of a section of that line preserves the prescribed coefficients, and avoiding the finitely many forbidden values at remaining points just removes proper affine hyperplanes.
