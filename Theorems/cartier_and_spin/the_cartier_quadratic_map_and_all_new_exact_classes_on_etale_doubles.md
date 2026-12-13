# The Cartier quadratic map and all new exact classes on étale doubles

Let \(X\) be a smooth projective connected hyperbolic curve in characteristic three over an algebraically closed field. Let \(R\) be reduced effective with \(\deg R\equiv 2g-2\bmod 3\). On the affine space \(\mathcal A_R\) of rational differentials with divisor congruent to \(R\) modulo three, taken modulo nonzero cubes, put
\[
             \Psi([\alpha])=\frac{(\mathcal C\alpha)^3}{\alpha}
                       \in H^0(X,K_X^2(R)).
\]
The translation by a regular Cartier-fixed differential \(h\) multiplies the representative by any \(f\) with \(d\log f=h\). Then
\[
 \Psi([\alpha]+h)=\Psi([\alpha])-h^2-\alpha\,d(h/\alpha).
\]
Its zero set is the [configuration of exact classes](tango_pairs_and_five_term_relations_in_characteristic_three.md) \(\mathcal T_R\). For any affine combination over \(\mathbf F_3\) one has
\[
 \Psi\left(\sum_i c_i A_i\right)
   =\sum_i c_i\Psi(A_i)+\sum_{i<j}c_i c_j(A_i-A_j)^2 .
\]
For example, the mean of a Galois orbit of \(n\) exact classes, \(3\nmid n\), descends to \(X\). Its value is the sum of all unordered squared differences divided by \(n^2\).

## The whole double step

One pass through the \(3^{f_X}\) points of \(\mathcal A_R\), where \(f_X\) is the three-rank, lists the exact classes on **every** connected étale double of \(X\). Keep all old classes. For each nonzero value of \(\Psi(A)\) with even divisor take a square root \(w\) as a differential.

* If the square root is defined on \(X\), this gives the old pair \(A+w,A-w\).
* Otherwise adjoining it gives a connected étale double. On that double \(A+w,A-w\) is a new pair interchanged by the deck involution. Every new class occurs once in this list, paired with its conjugate.

In either case \(w\) is regular Cartier-fixed, with twice its divisor the pullback of \(\operatorname{div}\Psi(A)\). All operations commute with finite étale pullback. The recipe tests every first appearance at a double step, regardless of preceding monodromy.

[Proof](../../Proofs/cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md) · [Realizing one class in any characteristic](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) · [The genus-four test](a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md)
