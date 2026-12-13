# Common étale covers of curves

**Open problem.** Fix a prime $p$. Over $\overline{\mathbf F}_p$, can any two smooth projective connected curves $X,Y$ of genus at least two be covered by the **same** smooth projective connected curve, with both maps finite and étale?

$$
X \xleftarrow{\ f\ } C \xrightarrow{\ g\ } Y
$$

This is [Daniel Litt’s Problem 3](https://www.problemsilike.com/3). An étale map has no ramification anywhere. The common curve would identify open subgroups of the two étale fundamental groups. We want to understand which features of those groups survive passage to every finite cover.

[Results by subject](Theorems/README.md) · [Terminology](Definitions/correspondences.md) · [Proof of the main result](Proofs/quotient_geometry/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md)

## A route to a counterexample

Start with just one curve $X$ and look at diagrams with $Y=X$. Taking a further cover of $C$ repeats the same pairs of points in $X\times X$. Count each such image **once**.

The [dichotomy](Theorems/quotient_geometry/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) gives two possibilities for the entire class of curves sharing a cover with $X$.

* **Finitely many images.** All curves in the class map compatibly to one [orbifold](Definitions/orbifolds.md), a quotient curve that remembers the local group actions.
* **Infinitely many images.** Every pair in the class has infinitely many images for which the two maps have no common nonconstant function. Even the primes dividing the orders of the two monodromy groups can be kept in one finite set for that pair.

There are examples of the second kind in [odd characteristic](Theorems/quotient_geometry/jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md) and in [characteristic two](Theorems/quotient_geometry/a_coreless_etale_correspondence_preserving_seven_points_in_characteristic_two.md). **Finding a single curve of the first kind would disprove the conjecture.** We have no such curve. Showing that all curves have infinitely many images would still leave open whether the classes coincide.

## Why the obvious searches stop short

* **Degree.** Even pairs that share a cover can [miss every degree up to any prescribed bound](Theorems/quotient_geometry/prescribing_the_degrees_of_common_etale_covers_up_to_any_finite_bound.md). The genera in this construction vary. We have no bound for a first solution for a given pair.
* **Ramification.** In characteristics 2, 3 and 5, [two maps can have arbitrarily little ramification relative to genus](Theorems/quotient_geometry/arbitrarily_small_relative_different_from_two_branch_values.md) while their fundamental groups vary independently. [An exact test](Theorems/quotient_geometry/recovering_etale_maps_from_the_common_part_of_first_cohomology.md) decides whether two supplied maps factor together through a common étale cover. It cannot rule out other maps.
* **Existence.** A [reduction to double covers](Theorems/quotient_geometry/tame_covers/universality_is_closure_under_small_cyclic_quotients_of_one_tower.md) gives a precise alternative goal. Starting with an ordinary genus-two curve, prove its class stays closed under taking certain ramified double quotients. The closure step is open.

These are AI-assisted research notes. Each result links to its argument. The proofs are offered for checking, and computations have the scope stated on their pages. The [earlier Lean project](https://github.com/Julian-Bruns/litt3/tree/20d4380cf1a8d2d3c07d848aa573d5a2e77c4d8f/Formalization) checks parts of an older collection. The results above are prose proofs.
