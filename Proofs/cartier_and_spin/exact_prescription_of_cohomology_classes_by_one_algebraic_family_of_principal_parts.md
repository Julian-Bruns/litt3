# Proof by adding finitely many families of attainable classes

[Statement](../../Theorems/cartier_and_spin/exact_prescription_of_cohomology_classes_by_one_algebraic_family_of_principal_parts.md). Subtract the value at any \(s_0\in S(k)\), compensating by the corresponding constant shift of the target. Thus \(a(s_0)=0\). Write \(H=H^1(X,\mathcal O_X)\). In a parameter \(z\), expand
\[
             a(s)=\sum_{p\nmid m,\ j\ge0} c_{mj}(s)\,z^{-m p^j}
\]
using finitely many \(m>0\), with \(c_{mj}\) taking values in \(k^t\). The vectors \(c_{m0}(s)\) span \(k^t\) as \(m,s\) vary.

Use [binary choices at one pole](two_choices_at_one_pole_give_dense_cohomology_classes_in_every_characteristic.md) for the tuple of \(z^{-m}\). For a dense set of tuples \(w=(w_m)_m\) in the product of copies of \(H\), a single binary pattern on a cover represents \(w\). With exactly the same pattern, choosing \(a(s)\) on ones and zero elsewhere, we obtain the pullback of
\[
                     R_w(s)=\sum_{m,j} c_{mj}(s)\otimes F^j w_m
                     \quad\text{in }k^t\otimes H .
\]
The cover for \(w\) is independent of \(s\).

The images of these families generate a dense additive subgroup. Otherwise a minimal-degree polynomial relation is additive as in the binary choice proof. Extract \(p\)-th roots to give it nonzero linear part. For fixed \(s\) the composite with \(R_w(s)\) vanishes identically in \(w\) by density. Differentiation at zero makes the linear part vanish on every \(c_{m0}(s)\otimes H\), a contradiction.

Starting with zero, add one such family at a time to increase the dimension of the closure of the sum. A family always exists until the full space is reached. Indeed the closure is irreducible and each family contains zero. If none increases dimension, translation by every point in every family preserves the closure, contradicting density. Thus after at most \(gt\) families the constructible sum contains a dense open. Its difference with itself is the whole vector space, since any two dense opens intersect after any translation.

Take a connected common refinement for the chosen patterns. The two sums use at most \(2gt\) parameter values, and sheetwise their difference is a prime-field affine combination of these values of \(a\) and zero. By [affine distribution](finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) a sufficiently large cyclic ordinary Prym step followed by an elementary abelian step realizes the original choices. These covers can be fixed. Choose the cyclic degree for the bound \(2gt+1\) on list length, and kill the entire stable part of the resulting curve in the last step. Finally undo the initial shift.
