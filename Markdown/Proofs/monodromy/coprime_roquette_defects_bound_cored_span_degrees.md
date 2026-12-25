# The normalized atlas degree for coprime genus defects

For \(n=2m\), \(a_{2m}=(5^m+3)a_m+3\) and \(3\nmid a_m\), proving coprimality. On a given common cover with a core take its [common effective orbicurve](../../Theorems/towers/cored_orbifold_bridge.md). Apply the [orbifold bound for coprime genus defects](../../Theorems/towers/genus_two_orbifold_bound_characteristic_five.md) to the two actual endpoint atlases. It gives the stated normalized degrees, divisibilities and wild signatures. In the tame case the [Dieudonné period obstruction](../../Theorems/monodromy/roquette_p_torsion_periods_separate_tame_common_quotients.md) excludes positive coarse genus. The tame list then gives \(2\le k\le84\).

## Excluding cyclic wild quotients

Both endpoints have five-rank zero by [Cartier nilpotence](../partners/cartier_block_lengths_on_roquette_curves_and_their_separable_quotients.md). The [character bound for the full core](../towers/cored_orbifold_bridge.md#characters-of-the-full-core) excludes every cyclic quotient of order five of full inertia. In particular inertia cannot have order five. In the profile \((10,2;10)\) the tame involution acts trivially on the wild group since the lower break is two. Indeed conjugation on the leading nonlinear coefficient raises the tame multiplier to the break, up to inversion. Hence inertia again surjects onto \(C_5\), which excludes this profile too.

In the remaining one-mark profile the tame group of order two acts on the wild group \(C_5\) by inversion, since the break is three. The full inertia thus has no quotient of order five. A cyclic prime-degree quotient of the orbifold fundamental group of order different from five would give a cyclic approximate cover (not unramified, tame) of a rational line ramified at at most one point, impossible by Riemann–Hurwitz. A quotient of order five would be unramified since the inertia cannot surject onto it, also impossible. Therefore every finite quotient of this orbifold fundamental group is perfect.

The connected components of the fibre product of the two scheme atlases over \(\mathcal S\) are smooth projective curves with both projections finite étale. Over \(R_{5^n}\) each has degree at most the full fibre product degree \(k a_m\). This construction may replace the given shared source.

[Statement](../../Theorems/monodromy/coprime_roquette_defects_bound_cored_span_degrees.md)
