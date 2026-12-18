# Jet density for clumpless étale correspondences

Assume the [tangent-orbit hypothesis](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md) in odd characteristic. In particular we may take a finite connected collection of smooth projective hyperbolic curves joined by finite étale spans, with **no finite point orbit** under transport in either direction. A single span between two copies is allowed. For one span this is exactly absence of a [clump](../../Definitions/correspondences.md).

Write \(P_n(X)\) for parametrizations of points of \(X\) to order \(n\), i.e. maps from \(\operatorname{Spec} k[z]/(z^{n+1})\) with nonzero first derivative. Lift a parametrization uniquely through a chosen point of one leg and project along the other.

The following are equivalent.

1. For **every** starting parametrization, the orbit is dense on every component at every order.
2. One orbit is dense on one component at order three.
3. Degrees two and three are both free.
4. There is neither a compatible rational affine connection nor a compatible reduction to fractional linear third jets.

For \(p\ge5\) these conditions are also equivalent to **absence of a compatible family of [rational projective connections](../../Definitions/projective_connections.md)**, or just to degree three being free. A sufficient condition in this range is a return germ \(z+c z^3+O(z^4)\), \(c\ne0\). In particular the [clumpless spans without projective connections in the Bolza class](../partners/clumpless_correspondences_throughout_the_bolza_common_cover_class.md) have dense orbits at every order. The assertion concerns varying paths. A separate argument gives [simultaneous tests on one connected source](one_etale_span_tests_all_fibres_against_a_finite_space_of_jet_functions.md).

[Proof](../../Proofs/actions/jet_density_for_clumpless_etale_correspondences.md)
