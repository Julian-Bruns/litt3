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

## Conjugates

On \(Y\) the different of \(T\) is \(3D\). The coincidence test for a Tango class requires \(\Gamma(T,u^3)=3H\) for a nonempty reduced \(H\le D\). At each hit \(u\) must be unramified since \(T\) has index four and the contact has order three. Thus \(u\ne u\circ\sigma\). The conjugate has the same hit set, and \(\Gamma(u,u\circ\sigma)\ge D\). The divisor of the difference divided by three is
\[
               \Gamma(u,u\circ\sigma)-D+2(D-H).
\]
Its reducedness gives exactly the last test. All the ramification statements persist under the specified base change.

Finally any exact class on \(U\) with remainder the critical points of \(t\) would pull back to an invariant Tango class on \(Y\), just excluded. The [double test](../cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md#tango-classes) now gives the last formulation, since the critical divisor has degree \(2g_U-2+2\deg t\).
