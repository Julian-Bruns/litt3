# What survives passage to finite étale covers?

In characteristic five the two curves

$$
y^2=x^{125}-x \qquad\text{and}\qquad y^2=x^{126}+x^{63}+1
$$

both have genus 62. The first has no connected étale cyclic cover of degree five. The second has 62 independent characters of order five. Their Jacobians have no common simple factor. Yet [one curve covers both, étale of degree 63 on each side](Theorems/quotient_geometry/tame_covers/ordinary_hyperelliptic_companions_and_minimal_four_point_atlases.md).

[Litt’s third problem](https://www.problemsilike.com/3) asks how far this can go. Fix a prime $p$ and work over $k=\overline{\mathbf F}_p$. **Do any two smooth projective connected curves $X,Y$ of genus at least two have a common finite étale cover?** We want one smooth projective connected curve $C$ and two maps unramified everywhere.

$$
X \xleftarrow{\text{finite étale}} C \xrightarrow{\text{finite étale}} Y
$$

**The problem is open.** What interests us is how much of a curve its étale fundamental group remembers.

[Results and proofs by question](Theorems/README.md) · [Terminology](Definitions/correspondences.md)

## A better object to compare

Passing to a connected finite étale cover replaces $\pi_1(X)$ by an open subgroup. So a common cover identifies open subgroups of the two fundamental groups. How much geometry would that identification explain?

First keep the geometry. Put the function fields of all connected finite étale covers of $X$ inside one separable closure and take their union $M_X$. Starting at any cover gives **the same field**. Conversely, if $M_X$ and $M_Y$ are isomorphic over $k$, put the two original fields inside that one field. [The field they generate gives a common cover](Theorems/quotient_geometry/cored_orbifold_bridge.md). This is what it means here for two curves to have the same tower.

## Where multiplication enters

The fundamental group [determines the spaces of regular differentials on every cover](Theorems/cartier_and_spin/the_fundamental_group_and_additive_cohomology_on_all_etale_covers.md), with pullback, trace and deck transformations. Individual finite quotients alone tell us little. [Every finite group occurs on every tower](Theorems/quotient_geometry/local_actions/every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md).

What else would suffice? Take the regular differentials fixed by the Cartier operator, span them over $k$ across the tower, and remember which sums of products of two of them vanish. A relation $ab=cd$ says that the functions $a/c$ and $d/b$ agree. There are enough such ratios to [reconstruct the entire field](Theorems/cartier_and_spin/quadratic_relations_on_cartier_fixed_forms_classify_etale_towers.md), even if we forget which cover each differential came from.

**We know how to recover the additive spaces from the group. We don't know how to recover these product relations from it.** The work on [growth of cohomology](Theorems/jacobians/cofinal_section_growth_and_upper_bounds_for_cartier_kernels.md), [Jacobians and Frobenius](Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md) and [families of abelian varieties](Theorems/curve_arithmetic/normalized_hodge_higgs_spectra_of_abelian_schemes.md) looks for restrictions that persist through the whole tower.

## Can we build the second map?

One suitable finite étale cover of $X$ supplies [a fixed finite system of quadratic relations](Theorems/cartier_and_spin/quadratic_relations_on_cartier_fixed_forms_classify_etale_towers.md#one-finite-system). Realize it by independent Cartier-fixed forms on some étale cover of $Y$ and we get the second map. The forms' common zeros measure its ramification. We need **no common zero**. We have no bound on how high to search.

This explains the work on [choosing sections with prescribed local values](Theorems/jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) and [constructing maps from exact differentials](Theorems/quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md). It also explains why approximation is deceptive. In characteristics two, three and five we can make [ramification arbitrarily small relative to genus](Theorems/quotient_geometry/arbitrarily_small_relative_different_from_two_branch_values.md) while the two maps still induce independent images on fundamental groups. To [recover a common cover from those maps](Theorems/quotient_geometry/recovering_etale_maps_from_the_common_part_of_first_cohomology.md), their kernels must agree.

One can also [realize every curve as a ramified double quotient](Theorems/quotient_geometry/tame_covers/universality_is_closure_under_small_cyclic_quotients_of_one_tower.md) of an étale cover of a fixed ordinary genus-two curve. A positive solution amounts to showing that its class stays closed under double quotients with four branch points, or two with jump one in characteristic two.

## Could two towers be different?

Study the symmetries of one field $M_X$. A symmetry gives two copies of $k(X)$ inside it, hence two maps to $X$. Count distinct images in $X\times X$ so that taking further covers adds no repetitions.

When the two fields share a nonconstant function, both maps lead to a common quotient. The [local ramification bounds](Theorems/quotient_geometry/local_actions/uniform_bounds_at_the_wild_fibre_of_large_orbifold_atlases.md) control diagrams of this kind. But [explicit correspondences](Theorems/examples/clumpless_correspondences_throughout_the_bolza_common_cover_class.md) show how to avoid a common quotient altogether. Then [local coordinates](Theorems/quotient_geometry/jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md) and [lifting the diagram modulo $p^2$](Theorems/deformations/witt_two_liftable_coreless_spans_have_one_clump_and_no_tangent.md) test how much geometry the two maps can still preserve.

The [dichotomy](Theorems/quotient_geometry/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) turns this into a question about a single curve. Either every pair in its class has finitely many images and one common orbifold explains them all, or every pair has infinitely many images without a common quotient. The infinite case occurs in [odd characteristic](Theorems/quotient_geometry/jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md) and [characteristic two](Theorems/quotient_geometry/a_coreless_etale_correspondence_preserving_seven_points_in_characteristic_two.md).

**One curve in the finite case would disprove universality.** We have no such example. To see the difficulty, return to characteristic five. The Bolza curve $y^2=x^5-x$ [shares a cover of genus 23](Theorems/quotient_geometry/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md) with $y^2=x^{25}-x$. Replace $25$ by $125$ and the construction fails. We can switch freely between the two curves at the top of this page. We still don’t know whether either shares a cover with Bolza.

---

These are AI-assisted research notes. Each statement links to its argument. Computations and the [earlier formalizations](Theorems/README.md#earlier-formalizations) have their own stated scope.
