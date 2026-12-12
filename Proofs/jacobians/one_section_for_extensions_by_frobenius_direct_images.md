# Proof by varying principal parts at the zeros of a section

[Statement](../../Theorems/jacobians/one_section_for_extensions_by_frobenius_direct_images.md). The projection formula gives the displayed boundary. We may pass to any level, since pullback on \(H^1\) of a [negative line](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets) is injective and the remaining tower is cofinal.

Choose a nonzero kernel element \(s\) and pass to a level where \(s^{q_i}\beta_i=0\) in actual cohomology for every \(i\). Identify \(A=\mathcal O(D)\) by \(s\). By the restriction sequence, \(\beta_i\) is the boundary of a jet \(w_i\) of regular functions on \(q_i D\), unique up to one global constant. Write \(t=sf\). At each point of \(D\) vary an arbitrary principal part \(a\) bounded by \(D\). The joint principal parts
\[
                       (a,\ w_1 a^{q_1},\dots,w_r a^{q_r})
\]
are defined without choices of lifts. Indeed regular terms of \(f\) make only regular contributions, as do changes of lifts of the \(w_i\). A tuple \((0,v)\) of their boundary classes is exactly the condition for an \(f\) realizing \(v\), after a further level if necessary. The first coordinate permits a global function, and the others then give the cup products.

By [prescription for connected algebraic families](../cartier_and_spin/additive_relations_classify_prescription_by_algebraic_families_of_principal_parts.md), all additive polynomial rows vanishing on these families suffice to characterize the image in the limit. To apply that theorem take representatives of the desired classes on a common level. The parameter space at each point is affine and contains zero, and Frobenius-stable errors vanish in the limit.

Group a row by the total exponent \(p^h\) on \(a\). Each group vanishes separately by scaling \(a\). At a point of multiplicity \(d\), use \(a=z^{-d}\) in a parameter \(z\). Vanishing is equivalent to
\[
                 c_0+\sum_{a_i\le h} c_i w_i^{p^{h-a_i}}=0
                                      \pmod {z^{dp^h}} .
\]
Here \(c_0\) from the first coordinate is the same at every point. This is precisely the stated cohomology relation, by the restriction sequence on \(p^h D\). For heights between successive \(a_i\), or above the largest, taking roots of this jet identity reduces to the preceding listed height. The output relation is then a Frobenius power of one already imposed. This also shows that independence at the largest height excludes every nontrivial row.

A nontrivial relation does obstruct surjectivity, since [Frobenius on \(N\) is onto and \(N\ne0\)](../cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md). The same reference gives local nilpotence. Since \(H^1_\infty(A)=0\), surjectivity is equivalent to \(H^1_\infty(E)=0\). The [positive filtration criterion](positive_line_filtrations_and_cohomology_on_the_etale_tower.md) then gives generation on a level, hence a nonzero kernel element. This proves the equivalences. Finally take any nonzero section of \(A\) on some level. A common Frobenius power kills all its output classes. Apply the result to the changed data, also at any earlier power where the whole map vanishes.
