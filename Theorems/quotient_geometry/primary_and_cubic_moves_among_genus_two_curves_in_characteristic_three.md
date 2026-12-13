# Primary and cubic moves among genus-two curves in characteristic three

Over an algebraically closed field of characteristic three join genus-two isomorphism classes when they have a common smooth connected finite étale source satisfying at least one of these conditions.

* Both geometric monodromy groups have order a power of the same prime.
* Both maps have degree three, with no monodromy restriction.

Allow arbitrarily many moves, changing the prime and the source. All intermediate endpoints must have genus two. The possible component sizes are exactly
\[
             \boxed{1,\ 2,\ 10,\ 13,\ 15,\ 20,\ 25,\ 30,\ 31,\ 40}.
\]
In particular even with [non-Galois cubics](nine_pairs_of_genus_two_curves_with_a_common_non_galois_cubic_in_characteristic_three.md), **forty** is sharp. Write \(H_\lambda:w^3-w=x+\lambda/x\) for \(\lambda\ne0\).

| Parameter, including its negative | Size of the component |
|---|---:|
| \(1\) | 13 |
| root of \(L^3+L^2-L+1\) | 40 |
| root of \(L^2-L-1\) | 31 |
| root of \(L^3+L^2+L-1\) | 25 |
| all others | 20 |

The proof gives a finite procedure using only marked lines and the nine cubic pairs. For all nontriangular tame quotients and the fivefold triangle as well, use the [larger component theorem](quartic_maps_join_genus_two_classes_in_characteristic_three.md).

## The component of the score target

The [two-form target](../cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md#a-score-with-a-gap) is \(H_{-1}\). Its 2-primary class consists of itself and
\[
       y^2=t^6+t^4+1,\qquad y^2=(t^2-1)(t^4-i),\quad i^2=-1 .
\]
Every pair of distinct members already shares an étale double. The other ten constitute the 2-primary class of \(H_1\). On the set consisting of zero, infinity and the roots of \(s^3+s^2+s-1\), choose two points. Put them at zero and infinity, and take as branch points the square roots of the remaining three values. The ten choices are distinct up to isomorphism. The only cubic move between different members is \(H_{-1}\leftrightarrow H_1\), realized by cyclic cubics.

Use the [critical-value coordinates](four_critical_values_classify_genus_two_curves_in_characteristic_three.md) below for an extension-free test. The degrees exhibited to \(H_{-1}\) need not be minimal. Here \(c\) runs through all roots of the indicated polynomial.

| Three-rank | Coordinates | Common degree |
|---:|---|---:|
| 2 | \((0,-1,1)\) | 1 |
| 1 | \((1,0)\) | 2 |
| 2 | \((-1,-1,1)\) | 2 |
| 2 | \((0,1,-1)\) | 3 |
| 2 | \((c,1-c,-c^2),\ c^3+c^2+c=1\) | 6 |
| 2 | \((c,c-c^2,-1-c),\ c^3-c=-1\) | 6 |
| 2 | \((c,c^2,-1-c^2),\ c^3-c=-1\) | 12 |

In particular the [extremal genus-four curve with only three pairs attaining two distinct triple zeros](../cartier_and_spin/six_tango_classes_on_a_quadric_and_a_cubic_in_characteristic_three.md#classification-in-genus-four) shares a connected étale cover with \(H_{-1}\), of respective degrees two and six.

All thirteen have two-form score one and over a finite field closure [escaping mass](../cartier_and_spin/multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) two thirds. For a uniform reduced rational sextic divisor on the line over \(\mathbf F_{3^r}\), the exact probability of landing in this component is \(13/3^{3r}\) if \(3\mid r\), and \(4/3^{3r}\) otherwise.

[Proof](../../Proofs/quotient_geometry/primary_and_cubic_moves_among_genus_two_curves_in_characteristic_three.md) · [Test a given curve](../../Proofs/quotient_geometry/genus_two_branch_sets.py)
