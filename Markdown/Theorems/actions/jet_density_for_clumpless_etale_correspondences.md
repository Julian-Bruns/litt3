# Jet density for clumpless common covers

Assume the [tangent-orbit hypothesis](clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md) in odd characteristic. In particular we may take a finite connected collection of smooth projective hyperbolic curves joined by common covers, with **no finite point orbit** under transport in either direction. A common cover between two copies is allowed. For one common cover this is exactly absence of a [clump](../../Definitions/correspondences.md).

Write \(P_n(X)\) for parametrizations of points of \(X\) to order \(n\), i.e. maps from \(\operatorname{Spec} k[z]/(z^{n+1})\) with nonzero first derivative. Lift a parametrization uniquely through a chosen point of one leg and project along the other.

The following are equivalent.

1. For **every** starting parametrization, the orbit is dense on every component at every order.
2. One orbit is dense on one component at order three.
3. Degrees two and three are both free.
4. There is neither a compatible rational affine connection nor a compatible reduction to fractional linear third jets.

For \(p\ge5\) these conditions are also equivalent to **absence of a compatible family of [rational projective connections](../../Definitions/projective_connections.md)**, or just to degree three being free. For a return germ \(a=a_1z+a_2z^2+a_3z^3+\cdots\) at a fixed point put \(v(a)=a_3/a_1-(a_2/a_1)^2\). For \(p\ge5\) it suffices that the equations
\[
                        v(a)=(a_1^2-1)c
\]
for the returns there admit no common scalar \(c\). In particular one return tangent to the identity with \(a_3\ne a_2^2\) suffices. For \(p=3\) this last condition suffices if also \(a_2\ne0\). These density conclusions persist under full finite étale pullbacks of the diagram. In particular the [clumpless common covers without projective connections in the Bolza class](../partners/clumpless_correspondences_throughout_the_bolza_common_cover_class.md) have dense orbits at every order. The assertion concerns varying paths. A separate argument gives [simultaneous tests on one connected source](one_etale_span_tests_all_fibres_against_a_finite_space_of_jet_functions.md).

[Proof](../../Proofs/actions/jet_density_for_clumpless_etale_correspondences.md)
