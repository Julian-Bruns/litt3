# Ramification in the field of an exact class over a critical double

Work over an algebraically closed field of characteristic three. Let \(t:U\to\mathbf P^1\) be a separable map of degree \(n\) with only simple ramification, \(S\) its critical set, and \(Y\to U\) a double branched precisely at \(S\). Use smooth projective connected curves with \(Y\) hyperbolic. This includes [all ordinary hyperelliptic curves](a_finite_test_for_prescribed_simple_ramification_on_the_etale_tower_in_characteristic_three.md#the-same-bundle-on-the-double) over their double line.

Let \(Z\to Y\) be **any finite étale level**. For a rational exact class on \(Z\) denote by \(R\) its reduced divisor of orders one modulo three. Take any intermediate field of \(Z/U\) over which the class is defined,
\[
              Z\xrightarrow{\ a\ } W\xrightarrow{\ d\ } U ,
\]
where the numbers are degrees. In particular use the smallest field, obtained by adjoining the projective coordinate of the class in the basis \(dt,t\,dt\) over cubes.

For \(v\in t(S)\) let \(c_v\) count the points of \(W\) ramified over points of \(S\) labelled \(v\) by \(t\), and \(c=\sum c_v\). Then
\[
  \boxed{\quad 4\deg R/a\ \ge\ nd-3(c-\max_v c_v).\quad}
\]
In the action on the \(d\) sheets, \(c_v\) counts the total number of transpositions in the inertia permutations with this label. Thus even a single Tango class requires at least \(nd/3\) transpositions after discarding **any one label**.

If \(W\to U\) is étale, then
\[
        \frac{\deg R}{g_Z-1}\ \ge\ \frac{n}{2(g_Y-1)}
                  =\frac{n}{2(3(g_U-1)+n)} .
\]
This bound is attained exactly when \(t\) has a fibre consisting entirely of critical points, using the class of \((t-v)dt\) at such a value, with \(dt\) for infinity. It applies in particular to invariant classes on the double after arbitrary connected étale base change on \(U\).

## A quadratic restriction from all conjugate pairs

For this part take the **smallest** field \(W\) and \(d>1\). The first bound below holds for any double \(Y\to U\) with nonempty reduced branch set \(S\), without a pencil. Write \(f_x\) for the number of fixed letters of inertia at \(x\in S\) in the \(d\)-letter action, and \(r=\deg R/[Z:Y]\). Then
\[
          \sum_{x\in S}\frac{f_x(f_x-1)}{d(d-1)}
                        \ \le\ \frac{2(g_Y-1)+8r}{3}.
\]

If a **positive** value \(c_0=r/(g_Y-1)\) minimizes normalized defect over the tower, then
\[
             \sum_{x\in S}\frac{f_x}{d}
                 \ \le\ \frac{2(g_Y-1)}3 (1-8c_0).
\]
In particular over a genus-two hyperelliptic curve the mean fraction of moved sheets must then be strictly above \(8/9\).

Return to the critical double and suppose the class is Tango. Let \(u:W\to\mathbf P^1\) be its parameter, so the class is \([(t-u^3)dt]\) with the usual convention at infinity. At \(x\in S\) let \(m_x\) count sheets where \(u^3\) misses \(t(x)\), counting a ramified point twice. Then
\[
 \begin{split}
 f_x&\le m_x,\qquad
 \sum_{x\in S} m_x=d|S|-2nd/3-2\deg u,\\
 \sum_{x\in S}\frac{m_x^2-f_x}{d(d-1)}&\le\frac{2(g_Y-1)}3.
 \end{split}
\]
For example on any ordinary genus-two hyperelliptic curve, as \(d\) grows, the mean fraction of moved sheets of the class field over the six branch points is at least \(2/3-O(1/d)\), and \(\deg u/d\ge 2/3-O(1/d)\).

## When the double produces a pair

On \(Y\) write \(\sigma\) for the involution, \(D\) for its fixed divisor and \(T\) for the composite with \(t\). This part persists under connected finite étale base change on \(U\).

Every [Tango class](../cartier_and_spin/tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) on \(Y\) gives a pair with its involution conjugate. Write the class uniquely as \([(T-u^3)dT]\) as in the [coincidence test](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#counting-coincidences-at-a-triple-different). The pair difference has **all zeros of order three** precisely when
\[
  u(P)^3=T(P)\quad(P\in D),\qquad
                   \Gamma(u,u\circ\sigma)-D\ \text{is reduced}.
\]
Here \(\Gamma\) is the coincidence divisor. Each missed mark forces a zero of order at least six. The test concerns this conjugate pair.

Equivalently one can work entirely on \(U\) to test whether **any double** with this branch set has a Tango class. Necessarily \(3\mid\deg t\). Take the [Cartier divisors](../cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md#tango-classes) for remainder the ramification divisor of \(t\). No class in this test is exact. A successful double exists precisely when one divisor is even. To have only triple zeros in the conjugate difference require also that its half be reduced and miss the ramification points.

[Proof and exact count](../../Proofs/quotient_geometry/ramification_in_the_field_of_an_exact_class_over_a_critical_double.md)
