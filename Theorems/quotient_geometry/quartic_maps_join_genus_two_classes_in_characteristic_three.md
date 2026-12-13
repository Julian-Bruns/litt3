# Quartic maps join genus-two classes in characteristic three

On genus-two curves over an algebraically closed field of characteristic three allow any sequence of the following moves, with all intermediate endpoints of genus two.

* A [primary or cubic move](primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md).
* A common tame orbicurve quotient **other than a triangle**, or the triangle of orders \(5,5,5\). Both endpoints must be finite étale atlases, with no restriction on their monodromy.

The exact component sizes are
\[
             \boxed{1,\ 2,\ 10,\ 20,\ 25,\ 40,\ 50,\ 60,\ 75}.
\]
Each component has one smooth connected curve covering all its members by finite étale maps. The bound concerns these moves only. Other triangles, wild quotients and coreless spans can require different arguments.

## The new move

For \(r\notin\mathbf F_3\) put \(w=(r^3-r)^2\). The following two marked lines have the same common-cover class.
\[
\begin{array}{c|c|c}
  &\text{order four}&\text{order two}\\ \hline
 T(w)&\infty&1,r,-r\\
 S(w)&\text{none}&-1,1,r,r+1,r-1
\end{array}
\]
The shared genus-two atlas is
\[
 A(w):\quad y^2=z^6-z^4+(r-r^3)z^3-z^2+1.
\]
It has degrees eight and four to the two lines respectively. The [theta divisor of exact forms](../jacobians/the_genus_two_theta_divisor_and_its_degree_four_incidence_curve.md) recovers the quartic and its connected degree-four pullback to \(X_r:y^2=x(x^4-x^2+r^2)\). Together with the fivefold triangle, these moves account for every merger beyond primary and cubic moves. The component of \(T(w)\) has size \(25\) except as follows.

| Condition | Size |
|---|---:|
| \(w=\pm1\) | 60 |
| \(w^3+w^2+w=1\) | 75 |
| \(w^2-w=1\) | 50 |
| \(w^2+w=1\) | 40 |

## The component of the Fermat quartic

Here the genus-two reference is \(H_{-1}\), with \(H_\lambda:t^3-t=x+\lambda/x\). The following disjoint list gives **realized common degrees** with \(H_{-1}\), possibly larger than minimal. Use the 2-primary classes over each indicated marked line, or of each indicated curve.

| Source of classes | Number | Degree on both legs |
|---|---:|---:|
| [Original primary and cubic component](primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md#the-component-of-the-score-target) | 13 | \(1,2,3,6,12\) as there |
| \(C_5:c^5=a(1-a)\) | 1 | 15 |
| \(T(-1)\) | 11 | 16 |
| \(T(1)\) | 15 | 24 |
| \(H_\lambda\) for the two roots of \(\lambda^2+\lambda=1\) | 20 | 192 |

In particular \(y^2=x^5-x^3-x\) occurs in the third row. By exact field of moduli of degree \(1,2,3,4,6\) over the prime field there are respectively \(6,14,18,16,6\) classes. The [test](../../Proofs/quotient_geometry/genus_two_elliptic_moves.py) generates the table from branch points and matches [geometric keys](four_critical_values_classify_genus_two_curves_in_characteristic_three.md) over the coefficient field. All sixty have [two-form score one](../cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md#a-score-with-a-gap) and [escaping mass two thirds](../cartier_and_spin/multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md).

[Proof](../../Proofs/quotient_geometry/quartic_maps_join_genus_two_classes_in_characteristic_three.md)
