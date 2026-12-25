# The first free jet determines all orbit closures without an affine connection

Let a finite connected diagram of common covers of smooth projective hyperbolic curves over an algebraically closed field of odd characteristic \(p\) have no finite point orbit. This includes a single clumpless common cover \(X\leftarrow C\to Y\). Assume there is no compatible rational affine connection, equivalently [height zero](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md#frobenius-height). This is automatic if one vertex has \(p\nmid g-1\).

Use [parametrized jets](jet_density_for_clumpless_etale_correspondences.md) and let \(m\) be the first free degree after two, with \(m=\infty\) if none occurs.

* If \(m=3\), every orbit is dense at every order. For \(p\ge5\) this occurs precisely when there is no compatible rational projective connection.
* If \(3<m<\infty\), then \(m=q=p^e\). This \(e\) is the largest level of a compatible [Frobenius-projective structure](../pencils/triple_ramification_by_elementary_modifications_in_characteristic_two.md#the-construction-at-higher-frobenius-levels). In local projective coordinates centred at the points, the canonical orbit closures consist fibrewise of exactly the truncations of
\[
 z\longmapsto\frac{A(z^q)+B(z^q)z}{C(z^q)+D(z^q)z},
\]
with power series coefficients, unit denominator and determinant, and zero constant term. Thus beyond degree two the free degrees are precisely \(0,1,2\bmod q\).
* If \(m=\infty\), the canonical groups at every order are the fractional linear jets fixing zero. Compatible structures then exist at every level. **This case cannot occur over \(\overline{\mathbf F}_p\)**.

A level-\(a\) structure, \(a\ge1\), consists of charts with invertible derivative whose changes are fractional linear over local \(p^a\)-th powers, including across every pulled-back pair. Two atlases define the same structure when their union is such an atlas. Such a structure exists exactly when \(p^a\le m\), and is unique when it exists. In characteristic three level one is automatic. For \(p\ge5\) any compatible projective connection here is dormant. Other orbit closures are right translates of the canonical ones.

[Proof](../../Proofs/actions/the_first_free_jet_determines_all_orbit_closures_without_an_affine_connection.md)
