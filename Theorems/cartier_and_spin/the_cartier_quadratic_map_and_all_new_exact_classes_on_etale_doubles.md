# The Cartier quadratic map and exact classes on double covers

Let \(X\) be a smooth projective connected curve in characteristic three over an algebraically closed field. Let \(R\) be reduced effective with \(\deg R\equiv 2g-2\bmod 3\). On the affine space \(\mathcal A_R\) of rational differentials with divisor congruent to \(R\) modulo three, taken modulo nonzero cubes, put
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

Fix a reduced branch divisor \(B\), possibly empty. On a connected double \(\pi:Y\to X\) branched at \(B\) take the reduced remainder \(R_Y\) given by
\[
  (R_Y)_Q=
  \begin{cases}
     R_P & P=\pi Q\notin B,\\
     1-R_P & P\in B .
  \end{cases}
\]
This covers **every invariant remainder** on a double, including every pullback on an étale double.

One pass through the \(3^{f_X}\) classes of \(\mathcal A_R\), where \(f_X\) is the three-rank, lists the exact classes of remainder \(R_Y\) simultaneously on all such doubles.

* The invariant classes are precisely the pullbacks of \(\mathcal T_R\).
* For each nonzero \(\Psi(A)\) take the points where its order is odd. Keep the value exactly when this set is \(B\). Extract a square root \(w\) as a differential.
* A square root defined on \(X\) gives the old pair \(A+w,A-w\). Otherwise adjoining it gives a connected double with a **new pair** \(\pi^*A+w,\pi^*A-w\) interchanged by the involution. Every new class occurs once, paired with its conjugate.

Here \(w\) is regular Cartier-fixed. Twice its divisor is the pullback of \(\operatorname{div}\Psi(A)\) plus twice the ramification divisor. The test commutes with étale pullback, allowing a double to split.

## Tango classes

For zero remainder upstairs use \(R=B\). Unless \(3\mid 2g_X-2-\deg B\) there are no Tango classes. Otherwise for \(A=[\alpha]\) with \(\Psi(A)\ne0\) the test becomes
\[
                  B_\alpha=\tfrac13(\operatorname{div}\Psi(A)+B)=2L
\]
for an effective integral divisor \(L\) on \(X\). This is the [Cartier divisor](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md). Then \(\operatorname{div}w=3\pi^*L\). The pair difference has only triple zeros exactly when \(L\) is reduced and misses \(B\).

[Proof](../../Proofs/cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md) · [Realizing one class in any characteristic](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md) · [The genus-four test](a_binary_quartic_detects_all_mixed_tango_doubles_of_a_hyperelliptic_genus_four_curve.md)
