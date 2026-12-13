# Proof by counting the two kinds of critical point

[Statement](../../Theorems/quotient_geometry/ramification_in_the_field_of_an_exact_class_over_a_critical_double.md). Every index over \(U\) in \(Z\) is one off \(S\) and two on \(S\), so on \(W\) it is one or two. The tame inertia permutations give the stated transposition counts. On \(W\) write \(f\) for the pullback of \(t\) and use the [projective coordinate](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#testing-arbitrary-parameters) \(u\) of the exact class, which is represented by \((f-u^3)df\) or by \(df\) for \(u=\infty\).

Take the coincidence divisor of \(f,u^3\), of degree \(nd+3\deg u\). At each point move the common value to a finite chart. In the following table the last column counts the points of \(R\) contributed upstairs, divided by \(a\).

| Index of \(f\) | Contact | Contribution |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | \(1/2\) |
| 4 | 3 | 0 |
| 4 | 4 | 1 |

A miss contributes zero. Indeed at a point of index two in the table the map from \(Z\) has index two too, so the order of the differential changes from \(m\) to \(2m+1\). All other points pull up unramified. At index four the contact is three precisely for a hit with \(u\) unramified. These are all the options since \(f\) has leading order one, two or four and the other function is a cube.

Let \(H\) be the number of contacts of order three and \(E\) the number of contacts of order one. Then
\[
               4\deg R/a=nd+3\deg u-3H+3E .
\]
For any one label \(v\) at most \(\deg u\) of the contacts counted in \(H\) have that label, also for constant \(u\). All the others number at most \(c-c_v\). This proves the inequality.

For \(c=0\) equality needs constant \(u\) and \(E=0\). This means exactly the stated full fibre. Use \((g_Z-1)=ad(g_Y-1)/2\) to normalize. On a double invariance is descent of the projective coordinate, so this applies to all invariant classes.

## All conjugate pairs

Pass to the Galois closure \(C\) over \(U\) of \(Z\). This is étale over \(Y\), since \(Y/U\) is Galois and the conjugate covers are étale over \(Y\). Its group \(G\) over \(U\) permutes the \(d\) classes with the action on the sheets of \(W\). All have remainder degree \(r[C:Y]\).

Apply the [inertia bound](../cartier_and_spin/inertia_and_the_loss_of_distinct_triple_zeros_in_characteristic_three.md), averaging over all ordered pairs and multiplying by two. At a point above \(x\) two fixed letters with equal remainder bit cost at least one, since the descended difference must have odd order upstairs. A pair with unequal bits contributes zero. If \(q_x\) labels have bit one, at most \(2(d-1)q_x\) ordered pairs are lost. By transitivity on points above \(x\) one has \(\sum_x q_x/d\le r\). This gives the first bound, with \(2r\) added to \(2(g_Y-1+r)/3\).

For the positive-minimum bound, pass to the curve of the compositum \(k(W)k(Y)\) inside \(k(Z)\). If \(k(Y)\subset k(W)\), every \(f_x=0\), and [ordinary character improvement](../jacobians/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md) on \(W\) gives \(c_0\le1/8\). Otherwise the compositum has degree \(d\) étale over \(Y\) and is a double of \(W\) branched at exactly \(\sum_x f_x\) points. The class descends to it and keeps its normalized defect, since \(Z\) is étale over it. Apply the same improvement there. Positivity forces \(\rho<1/3\), so \(8c_0\le1-3\sum_x f_x/(2d(g_Y-1))\).

For Tango, the contact table shows that only ramified sheets can hit and every hit has order three on \(W\). The number of such points on \(W\) is \(nd/3+\deg u\). On \(C\) the different of the composite with \(t\) is three times the reduced divisor above \(S\). By the [pair divisor formula](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#counting-coincidences-at-a-triple-different), any pair of misses costs at least one, and an exchanged pair of misses at least two because the two parameters coincide. There are \(m_x(m_x-1)\) ordered pairs of misses and \(m_x-f_x\) exchanged ones among them. This proves the claimed quadratic inequality.

For the example \(n=4\), \(|S|=6\). Writing \(z=\sum_x m_x/d\) and using Cauchy gives
\(z^2/6-z/d\le(2/3)(1-1/d)\), so \(z\le2+O(1/d)\). Substitute in the two linear bounds.

## Conjugates

On \(Y\) the different of \(T\) is \(3D\). The coincidence test for a Tango class requires \(\Gamma(T,u^3)=3H\) for a nonempty reduced \(H\le D\). At each hit \(u\) must be unramified since \(T\) has index four and the contact has order three. Thus \(u\ne u\circ\sigma\). The conjugate has the same hit set, and \(\Gamma(u,u\circ\sigma)\ge D\). The divisor of the difference divided by three is
\[
               \Gamma(u,u\circ\sigma)-D+2(D-H).
\]
Its reducedness gives exactly the last test. All the ramification statements persist under the specified base change.

Finally any exact class on \(U\) with remainder the critical points of \(t\) would pull back to an invariant Tango class on \(Y\), just excluded. The [double test](../cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md#tango-classes) now gives the last formulation, since the critical divisor has degree \(2g_U-2+2\deg t\).
