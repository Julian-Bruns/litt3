# Jet density for clumpless étale correspondences

Let a finite connected collection of smooth projective hyperbolic curves over an algebraically closed field of characteristic \(p\ge5\) be joined by finite étale spans. Here connected refers to the graph of curves, and a single span between two copies is allowed. Transport points along edges in either direction. Suppose **no point has finite orbit**. For one span this is exactly absence of a [clump](../../Definitions/correspondences.md).

Let \(P_n(X)\) consist of parametrizations of a point of \(X\) to order \(n\), i.e. maps from \(\operatorname{Spec}k[z]/z^{n+1}\) with nonzero first derivative, \(n\ge1\). Lift a parametrization uniquely through a chosen point of one leg and project along the other.

The following are equivalent.

1. There is no compatible family of [rational projective connections](../../Definitions/projective_connections.md) on the curves, meaning that the pullbacks agree on each span.
2. For **every** starting parametrization, its orbit is Zariski dense in \(P_n(X)\) on every curve, for every finite order \(n\).
3. One orbit is dense on one curve at order three.

A sufficient condition is a path fixing a point whose germ has the form \(z+c z^3+O(z^4)\), \(c\ne0\). In particular the [clumpless spans without projective connections in the Bolza class](../examples/clumpless_correspondences_throughout_the_bolza_common_cover_class.md) have dense orbits at every order. The assertion is about varying paths. A separate argument gives [simultaneous tests on one connected source](one_etale_span_tests_all_fibres_against_a_finite_space_of_jet_functions.md).

[Proof](../../Proofs/quotient_geometry/jet_density_for_clumpless_etale_correspondences.md)
