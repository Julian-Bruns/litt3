# Proof by translating truncated parameters

[Statement](../../Theorems/actions/the_first_free_jet_determines_all_orbit_closures_without_an_affine_connection.md). By the [height and degree bounds](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md), degree two is free and the stated numerical condition suffices. Apply [jet density](jet_density_for_clumpless_etale_correspondences.md) when degree three is free. Only the exclusion of unbounded levels uses the finite field hypothesis.

## Below the next free degree

Write \(J_i\) for the fractional linear jets fixing zero at order \(i\). We claim \(H_i=J_i\) for \(2\le i<m\), starting with \(J_2=G_2\). At a first deviation \(j\ge3\), the unique lift of \(z+t z^2\bmod z^3\) differs from \(z/(1-tz)\) at degree \(j\) by \(c t^{j-1}\), by scalar conjugation. The difference is additive in \(t\) by composition. Since scalars and these substitutions generate \(J_{j-1}\), a deviation requires \(c\ne0\) and \(j-1\) a power of \(p\). Hence \(j\ge4\) and \(p\nmid j\).

[Recentre](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#moving-centres) both substitutions by \(\epsilon\) with \(\epsilon^2=0\) to order \(j-1\). Both results belong to \(J_{j-1}\), the first by induction and the second by fractional linearity. They agree through degree two but differ in degree \(j-1\) by \(j c t^{j-1}\epsilon\). This is impossible since two coefficients determine a centred projectivity over any test ring.

## The first free degree

If \(3<m<\infty\), the [binomial rule](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#free-degrees) gives \(\binom mi=0\bmod p\) for \(3\le i<m\). Hence \(m\) is a power of \(p\). For \(m<p\) use \(i=m-1\). Otherwise any nonzero higher base-\(p\) digit gives a nonvanishing coefficient at the corresponding power of \(p\), so that power must equal \(m\).

## From a reduction to charts

The following argument works also in characteristic two for \(q=p^a\ge3\) whenever \(H_2=G_2\). A compatible \(J_{q-1}\)-reduction exists precisely when \(H_{q-1}\subset J_{q-1}\), and is then unique by the [canonical quotient](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#canonical-quotient). Since \(J_{q-1}\to G_2\) is an isomorphism, the inclusion is equality. For our odd-characteristic diagram this happens exactly when \(q\le m\), since a free coefficient beyond degree two excludes the inclusion.

Over the twist the [algebra frame reduction](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#algebra-frames-and-descent) is then a torsor under the projectivities with denominator invertible at zero and constant term of \(q\)-th power zero. Indeed translation and a centred projectivity give exactly these substitutions. The first three coefficients, including the constant, recover the projectivity uniquely.

Extend this torsor to \(\operatorname{PGL}_2\). The standard inclusion of the truncated disc in the projective line is equivariant, so it descends to a map from the curve into the resulting projective line bundle over the twist, above Frobenius. After pullback this is a section with everywhere nonzero derivative in local projective coordinates. The projective line bundle is Zariski locally trivial by Tsen's theorem and extension of a rational section over a smooth curve. Local trivializations thus give charts with changes over \(q\)-th powers. Conversely restricting charts to the varying Frobenius fibres gives the reduction, since \(q\)-th powers are constant there. To see that these constructions are inverse, take a frame in the reduction. It identifies the descended map on its disc with the standard inclusion up to a projectivity. Conversely the transition projectivities of an atlas are recovered on those discs by the same uniqueness. Both constructions commute with étale pullback.

For \(p\ge5\), a compatible projective connection forces \(m>3\), hence \(m\ge p\). In the level-one charts the potential zero gives a compatible projective connection, necessarily the given one since the difference would be an invariant quadratic differential. The local equation \(u''=0\) makes it dormant.

## Finiteness over the algebraic closure of a finite field

Choose a finite field of definition of the diagram. By uniqueness the compatible reductions descend to it, and so do the associated rank-four endomorphism algebras on the twists. At level \(a\) write \(\mathcal A_a=\operatorname{End}(E_a)\) geometrically on one vertex of genus \(g\). After \(a\)-fold Frobenius pullback the section gives a quotient line of the rank-two bundle. Its kernel is the quotient tensored by \(\omega\), by the nonvanishing derivative. The induced filtration of the endomorphisms has graded lines \(\omega,\mathcal O,\mathcal O,\omega^{-1}\) in descending degree. Thus the maximal slope is \(2g-2\), and further Frobenius pullback scales it exactly.

The \(\mathcal A_a\) have degree zero and maximal slope at most \(2g-2\) by pulling back subbundles. Only finitely many can occur over the fixed finite field, allowing the finitely many twists. Indeed the duals twisted by one sufficiently positive line have vanishing first cohomology and are generated, by duality and the slope bound. The resulting quotients of a fixed free bundle are parametrized by a finite type Quot scheme. If levels were unbounded, two indices \(a<b\) would give the same bundle after identifying twists by absolute Frobenius conventions. Pulling back \(b\) times would give maximal slopes \(p^{b-a}(2g-2)\) and \(2g-2\), impossible.

## All higher coefficients

Let \(q=m>3\) be finite. In the compatible charts the substitutions displayed in the statement form a closed irreducible subgroup at each order. Composition and inversion preserve this form since a \(q\)-th power remains a \(q\)-th power under substitution. Normalize \(C=1\). In successive blocks the coefficients in degrees \(kq,kq+1,kq+2\) determine the corresponding new coefficients of \(A,B,D\) triangularly, since the constant term is zero and the linear term a unit. The remaining coefficients are forced. The charts give a compatible reduction to this subgroup, so it contains \(H_n\).

For equality apply the [commutator rule](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#free-degrees). Starting with \(kq\), use degree two twice to obtain \(kq+1,kq+2\). Combining \(kq+1\) with \(q\) gives \((k+1)q\). Thus the dimension bound is attained in every truncation, giving equality by irreducibility. The canonical quotient gives the asserted description of all orbit closures.
