# Proof by extracting independent coefficients and eliminating Frobenius

[Statement](../../Theorems/primitives/additive_relations_classify_prescription_by_algebraic_families_of_principal_parts.md). Additive polynomial rows commute with the principal-parts boundary because taking a \(p\)-th power does. A base class dies on an étale level exactly when it is [Frobenius-stable](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets). These facts give necessity, taking the component of each successful choice in the disconnected case.

## One irreducible family independent modulo powers

Subtract the reference value, so \(a(s_0)=0\), and write
\[
             a(s)=\sum_{p\nmid m,\ j\ge0} c_{mj}(s)\,z^{-m p^j}.
\]
The hypothesis in the last paragraph of the connected case says the vectors \(c_{m0}(s)\) span \(k^t\) as \(m,s\) vary.

Use [binary choices](two_choices_at_one_pole_give_dense_cohomology_classes_in_every_characteristic.md) for the tuple of \(z^{-m}\). For a dense set of \(w=(w_m)_m\) in the product of copies of \(H\), one binary pattern on a cover represents \(w\). Choosing \(a(s)\) on ones and zero elsewhere gives the pullback of
\[
                  R_w(s)=\sum_{m,j} c_{mj}(s)\otimes F^j w_m
                        \in k^t\otimes H .
\]
The cover is independent of \(s\).

The images of these families generate a dense additive subgroup. Otherwise a minimal-degree polynomial relation is additive as in the binary choice proof. Extract \(p\)-th roots to give it nonzero linear part. For fixed \(s\) its composite with \(R_w(s)\) vanishes identically in \(w\) by density. Differentiating at zero makes the linear part vanish on every \(c_{m0}(s)\otimes H\), a contradiction.

Add one such family at a time to increase the dimension of the closure of the sum. This is possible until the full space is reached. The closure is irreducible and every family contains zero, so failure would make the closure invariant under a dense subgroup. After at most \(gt\) families the constructible sum contains a dense open. Its difference with itself is the entire vector space since any two dense opens meet after translation.

Use a common connected refinement for these patterns. Sheetwise the difference is a prime-field affine combination of at most \(2gt\) values of \(a\) and zero. By [affine distribution](finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) these choices can be realized using the original family. The extra covers can be fixed by using a cyclic degree large enough for \(2gt+1\) values and killing the whole stable part of the resulting curve. Undo the reference shift.

## Reduction to a matrix

For each irreducible component at each point take its family minus a reference value **in that component**. We may add these variations independently to any allowed baseline label. On each sheet this is an affine combination over the prime field of original choices, realizable by the same distribution argument. Common refinements preserve all the choices by repetition. The number of values used can be bounded independently of the target throughout, so these last steps can be fixed.

Write \(R=k[F]\) for the skew polynomial ring in the statement. For one of the variations, expand as above. For each \(m\) take a \(k\)-basis \(f_{m\alpha}\) of the span of all scalar entries of \(c_{mj}^{1/p^j}\) over all \(j\). These functions are regular on a common finite radicial change of parameter space, obtained by adjoining the needed roots and taking the reduction. This is still irreducible and has the same geometric choices. The tuple
\[
                         (f_{m\alpha}z^{-m})_{m,\alpha}
\]
is independent modulo \(p\)-th powers in the sense already proved, since all its entries vanish at the reference parameter and the functions for each \(m\) are independent. The variation is a matrix over \(R\) applied to this tuple, by expanding the coefficients in those bases and raising back to the indicated powers.

Concatenate the matrices for all components and points into \(M\). A row \(L\) satisfies \(LM=0\) exactly when it kills all variations. Indeed in a relation between the new entries and their Frobenius powers, compare the coefficients of each \(z^{-m p^j}\) and use independence of the \(f_{m\alpha}^{p^j}\). Constancy on each irreducible component is equivalent to constancy on each connected component because intersecting components agree.

## Elimination on cohomology

Invertible row and column operations over \(R\) bring \(M\) to rectangular diagonal form. Both divisions with remainder work by cancelling leading terms, using perfectness in one direction. For a nonzero pivot use left multiples to clear its column and right multiples to clear its row. A nonzero remainder gives a pivot of smaller degree. Once the row and column are clear continue in the complementary block. Since \(R\) has no zero divisors, the rows of the row transformation corresponding to zero rows generate the left kernel.

Work on the level where the baseline labels have been chosen. For connected families the baseline may be taken on \(X\). Apply the row operations to the residual tuple. The zero rows are stable by hypothesis, so can be killed together on an elementary abelian cover. Every nonzero diagonal entry \(A(F)\) is surjective on the [étale direct limit](../sections/cartier_and_frobenius_are_surjective_on_the_etale_tower.md). Indeed factor off a right power of \(F\), which is surjective there. The remaining operator has nonzero constant term and is invertible by a finite geometric series on each nilpotent factor, while stable classes vanish in the limit.

These lifts can be made on a single level for all passing base tuples. For each diagonal equation discard the stable component of its input by killing the full stable space of the starting curve. Invert the constant-term operator on the original nilpotent space. For the final Frobenius powers lift a basis on a common level, which suffices by semilinearity. Undo the column operations. At one chosen lift of each mark realize the resulting independent tuples by the first part, using the zero variation on the remaining sheets. Take common refinements and distribute the affine combinations as above. This proves sufficiency and the uniform assertion.

For a nonconstant scalar family no nonzero additive polynomial can be constant on it. At a pole order of maximal variation, the highest Frobenius term of such a polynomial gives an uncancellable coefficient in the difference from a reference value.
