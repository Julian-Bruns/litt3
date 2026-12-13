# Ordinary quotients and tame pencils from hyperelliptic exact classes

Work in characteristic three over an algebraically closed field. Let \(X\) be hyperelliptic of genus \(b+1\), \(b\ge1\), with branch set \(S\). Take a rational exact class modulo cubes fixed by the involution. Let \(R\) consist of its points of order one modulo three. Write
\[
           r=\deg R>0,\qquad l=(2b-r)/3 .
\]
Assume \(9l\ge4b-5\). In particular this works for all \(0<r\le b/2\).

There is a diagram with **one smooth projective connected source** \(Y\)
\[
 X\ \xleftarrow{\quad 2m\quad} Y
       \xrightarrow{\quad 2\quad} U
       \xrightarrow{\quad mr\quad}\mathbf P^1 ,
        \qquad m=3^s,\quad 0\le s\le l+1 .
\]
* The left leg is finite étale Galois, with group \(\mathbf F_3^s\rtimes\{\pm1\}\) acting by translations and inversion on the final coordinate \(t\).
* \(U\) is **ordinary** of genus \(ml+1\). The function \(t\) on \(U\) has only simple poles and only simple ramification. The double \(Y\to U\) branches at exactly its ramification points.
* The composite \(T:Y\to\mathbf P^1\) has only tame ramification of index four. Its polar divisor is the pullback of \(R\), and \(dT\) represents the pulled-back exact class. Every double of \(U\) branched at the same points shares a finite étale cover with \(X\).

The [proof](../../Proofs/quotient_geometry/ordinary_quotients_and_tame_pencils_from_hyperelliptic_exact_classes.md#choosing-the-ordinary-curve) gives a necessary and sufficient replacement for the numerical hypothesis in the choice of ordinary subset. It computes \(m\) by Frobenius on the cohomology of a genus-\(l+1\) curve. For \(r=1\) one has \(m\ge 2l+3\).

There are \(4m(b-l)\) marked points on \(Y\), namely the ramification divisor of \(Y\to U\). Their \(T\)-values consist of \(4(b-l)\) cosets of a translation group of order \(m\), with repetition allowed. A value occurring \(j\) times proves the [defect bound](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#counting-coincidences-at-a-triple-different)
\[
                     \delta_X\le \frac rb-\frac{3j}{2mb}.
\]

[The field of an exact class](ramification_in_the_field_of_an_exact_class_over_a_critical_double.md) has a quantitative ramification constraint throughout this tower. In particular every Tango class on \(Y\) gives a pair with its involution conjugate.

[Proof and exact choice of branch subset](../../Proofs/quotient_geometry/ordinary_quotients_and_tame_pencils_from_hyperelliptic_exact_classes.md)
