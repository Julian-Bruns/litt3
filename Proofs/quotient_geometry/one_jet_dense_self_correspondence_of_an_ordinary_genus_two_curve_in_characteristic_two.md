# Proof by a cubic tower on the supersingular elliptic curve

[Statement](../../Theorems/quotient_geometry/one_jet_dense_self_correspondence_of_an_ordinary_genus_two_curve_in_characteristic_two.md). Use the [cubic presentation](tame_covers/an_etale_triple_of_fermat_nine_covers_the_ordinary_genus_two_klein_partner.md)
\[
                   C:\quad T^3=(v^2+v+1)/(v+1).
\]
The seven marked points \(S\) are exactly those over \(\mathbf P^1(\mathbf F_4)\) in \(v\). Indeed they correspond to \(T=0,\infty\) and \(T^3=1\) under the change of parameter there.

## A bridge with no common quadratic character

Use \(E:w^2+w=z^3\) and put \(w=v^3\). Form \(D\) by adjoining \(z\) to \(C\). This is an étale cyclic triple since the three indices of the elliptic line projection divide the indices on \(C\) and the extension is nontrivial. For the latter, \(k(v,z)/k(v)\) is ramified just at the three cube roots of unity whereas \(C\) also ramifies at infinity. Write \(q=z/v\). Then \(E'=k(v,q)\), with \(q^3=v^3+1\), gives an étale cyclic triple of \(E\). Above it \(D\) adjoins a cube root of \(v+1\) by the equation of \(T\). The degree-nine map \(D\to E\) has exactly the triple fibre at the origin \(O\) as ramification.

The extension \(k(D)/k(E)\) is not Galois. Translating \(v\) by multiplication by \(\omega\), a primitive cube root of unity, gives a different Kummer class even up to inversion. Both functions have simple poles at the three points at infinity on \(E'\), ruling out inverse classes. Their ratio has divisor three times the difference of two distinct points on the elliptic curve and cannot be a cube. Therefore \(E'\) is its only cubic subfield. Indeed its normal closure has three-power order, so every cubic subfield is Galois, and two would make \(D\) Galois over \(E\).

Take the two maps \(D\to E\) using the given coordinates and then postcomposing by
\[
                 \alpha:(z,w)\longmapsto(z+1,w+z+\omega).
\]
The cubic subfields differ. The Kummer class of \(w\) corresponds to the point \((0,0)\) of \(E[3]\) via \(\operatorname{div}w=3((0,0)-O)\). Its line is moved by \(\alpha\) since the two nonzero members have \(z=0\). Hence the two copies of \(k(D)\) intersect in \(k(E)\).

Take \(N\) the smooth model of the compositum of the two normal closures over \(E\). The Galois group has three-power order. Local tame uniqueness shows \(N\) is étale over both copies of \(D\). The two maps \(u_i:N\to C\) have three-group monodromy. Moreover
\[
                   u_1^*H^1_{\rm et}(C,\mathbf F_2)
                   \ \cap\
                   u_2^*H^1_{\rm et}(C,\mathbf F_2)=0.
\]
Indeed the subgroups fixing the two copies of \(D\) generate the whole group. Its invariant cohomology is the cohomology of \(E\), zero here by supersingularity. This follows by taking invariants of the finite direct image of the constant sheaf, exact by odd group order. Finally \(u_1^{-1}S\ne u_2^{-1}S\), since the seven points pull back from the subgroup over \(w=0,1,\infty\) of \(E\), moved by \(\alpha\).

## Assembling the source

On either side pull the right leg of the [degree-192 span](a_coreless_etale_correspondence_preserving_seven_points_in_characteristic_two.md) back by \(u_i\). The [normal closure calculation](../examples/a_clumpless_finite_etale_correspondence_in_characteristic_two.md#the-normal-closures) gives solvable groups with primes two and three and no quotient of order three. Thus these pullbacks are connected with the same closure groups. Their closures over \(N\) are disjoint, since a nontrivial common quotient would give a common quadratic character. Take the full product over \(N\) and use the two outer maps. The same all-pairs argument as in the [clumpless example](../examples/a_clumpless_finite_etale_correspondence_in_characteristic_two.md#one-connected-product) excludes matched finite sets by \(u_1^{-1}S\ne u_2^{-1}S\).

## The third jets

The chart \(v\) gives a reduction on \(C\) to fractional linear third jets. Indeed all its local indices are one or three. At a triple point invert the vanishing coordinate and multiply by the fourth power of a uniformizer to obtain a parameter in its fourth-power projective orbit. Any two such reductions arising from charts differ by a regular exact form by the [third-order chain rule](../cartier_and_spin/a_shared_wild_fibre_forces_a_projective_structure_and_classifies_ordinary_genus_two_spans_off_coefficient_one.md), hence agree by ordinariness.

The degree-192 span preserves this reduction. In its construction one may use the chart \(j\) on \(C\), since it is fractional linear over fourth powers in a parameter at every point. At a pole use the tame index three. At a zero, \(1/j\) is \(r^4+r\) in the completion by the [two-point equation](tame_covers/two_point_maps_with_uniform_indices_on_every_etale_tower.md). Removing the fourth power and inverting gives a parameter. The same argument works on each Klein quartic for all the intermediate lines. These chart reductions coincide there too by ordinariness. They agree across the central product by the cube-root scaling. In these local arguments one can approximate the completed fourth-power projectivities by rational ones to keep order one.

On \(D\) the chart \(v\) has the same projective orbit as \(w=v^3\). But \(S(\alpha^*w,w)=dz\ne0\) by the [elliptic calculation](fermat_nine_gives_uniform_avoidance_of_all_finite_jet_tests_in_characteristic_two.md). Hence the two reductions on the outer copies do not agree on the constructed source.

To exclude even reductions given only by third jets, recall that the difference from the chart reduction is a quadratic differential. This follows by the third-order chain rule before taking square roots. If two reductions were compatible, the two differences pulled to the source would differ by the square of an exact differential, the change between the two chart reductions. Differentiating coefficients thus gives compatible cubic differentials, necessarily zero by clumplessness. The quadratic differences are therefore squares of regular differentials on the endpoints. Their roots differ on the source by an exact differential, so Cartier gives compatible regular differentials. They must again vanish by clumplessness, forcing the roots zero by ordinariness. This would give compatibility of the chart reductions, already excluded.

Now apply the [characteristic-two orbit criterion](two_initial_breaks_force_dense_jet_orbits_in_characteristic_two.md) with even genus.
