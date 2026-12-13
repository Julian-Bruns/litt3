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

## When the double produces a pair

More generally let \(U\) be any smooth projective connected curve with a separable \(t\) having only simple ramification. Let \(Y\to U\) be a connected double branched precisely there, with \(Y\) hyperbolic, involution \(\sigma\), ramification divisor \(D\) and composite \(T\). The next assertion persists upon connected étale base change on \(U\) with connected pullback.

Every [Tango class](../cartier_and_spin/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) on \(Y\) gives a pair with its involution conjugate. Write the class uniquely as \([(T-u^3)dT]\) as in the [coincidence test](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#counting-coincidences-at-a-triple-different). The pair difference has **all zeros of order three** precisely when
\[
  u(P)^3=T(P)\quad(P\in D),\qquad
                   \Gamma(u,u\circ\sigma)-D\ \text{is reduced}.
\]
Here \(\Gamma\) is the coincidence divisor. Each missed mark forces a zero of order at least six. The test concerns this conjugate pair.

Equivalently one can work entirely on \(U\) to test whether **any double** with this branch set has a Tango class. Necessarily \(3\mid\deg t\). Take the [Cartier divisors](../cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md#tango-classes) for remainder the ramification divisor of \(t\). No class in this test is exact. A successful double exists precisely when one divisor is even. To have only triple zeros in the conjugate difference require also that its half be reduced and miss the ramification points.

[Proof and exact choice of branch subset](../../Proofs/quotient_geometry/ordinary_quotients_and_tame_pencils_from_hyperelliptic_exact_classes.md)
