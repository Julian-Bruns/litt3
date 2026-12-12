# The first free jet determines all orbit closures without an affine connection

Let \(X\leftarrow C\to Y\) be a clumpless finite étale span of smooth projective hyperbolic curves over \(\overline{\mathbf F}_p,\ p\ge3\). Assume there is no compatible rational affine connection. This is automatic if one endpoint has \(p\nmid g-1\). Use the [parametrized jet spaces and transport along paths](jet_density_for_clumpless_etale_correspondences.md).

Exactly one of the following holds.

1. Every orbit is dense at every order. For \(p\ge5\) this occurs precisely when there is no compatible rational projective connection.
2. There is a largest positive integer \(e\) for which the span preserves a [level-\(e\) Frobenius-projective structure](tame_covers/triple_ramification_by_elementary_modifications_in_characteristic_two.md#the-construction-at-higher-frobenius-levels). At every level with \(p^e>3\) where it exists it is unique. Put \(q=p^e>3\). In local projective coordinates on both curves, the closure of the orbit of a projectively parametrized point consists, fibre by fibre, of exactly the truncations of
\[
 z\longmapsto\frac{A(z^q)+B(z^q)z}{C(z^q)+D(z^q)z}
\]
in coordinates centred at the points, with unit denominator and determinant and zero constant term. Here \(A,B,C,D\) are formal power series in one variable. Other starting frames give right translates by changes of parameter. Thus beyond the two free initial coefficients a new coefficient is free precisely in degrees congruent to \(0,1,2\bmod q\). The first such degree is \(q\).

In particular for \(p\ge5\) a compatible projective connection on such a span must be dormant. In characteristic three the level-one condition is automatic and the first case permits just that level. No single span of this kind can preserve structures of unbounded level, even if the individual endpoints admit them. In the statement a projective structure means charts with invertible derivative and changes of coordinates fractional linear over local \(q\)-th powers. Compatibility uses this same condition between the two pulled-back systems on the actual source.

[Proof](../../Proofs/quotient_geometry/the_first_free_jet_determines_all_orbit_closures_without_an_affine_connection.md)
