# Coincidences on two pencils and the branch value gap for Roquette covers

All curves are smooth projective connected over an algebraically closed field.

## Counting coincidences on sheets

Let \(x,y:C\to\mathbf P^1\) generate \(k(C)\), with \(x\) separating of degree \(D\) and \(y\) of degree \(E\). For any finite list of distinct \(a\)'s choose one \(b_a\) over each. Let \(n_{a,i}\) count the sheets, with multiplicity, at points over \((a,b_a)\) with \(x\)-index \(i\). Then
\[
  \sum_a\left(\sum_i\frac{\binom{n_{a,i}}2}{i}
       +\sum_{i<j}\frac{n_{a,i}n_{a,j}}{j}\right)\le E(D-1).
\]
In particular, for indices at most two, with \(k_a\) total sheets and \(l_a\) unramified sheets at the chosen pair,
\[
                 \sum_a\left(\binom{k_a}2+\binom{l_a}2\right)\le 2E(D-1).
\]

## A branch value gap

Let \(q\ge5\) be an odd power of the characteristic. On a curve \(Z\) consider equal-degree pencils \(x,y\), with \(x\) separating, such that
\[
                       [x=y^q]=2\operatorname{Diff}(x).
\]
This is equality of divisors, using the diagonal on the product of lines. Let \(t\) be the number of branch values of \(x\). Normalize the joint image to \(C\), and write \(D\) for the common degree on \(C\).

* If \(D=1\), then \(t=q+1\) and \(Z\) shares a finite étale cover with \(R_q:v^2=u^q-u\), by a last step of degree at most two over \(Z\).
* Otherwise
  \[
               t\ \ge\ \frac{(q+1)^2D}{4D+q-3},
               \qquad t\ge 2q-2 .
  \]
  The second bound is sharp. For \(q\ge9\) equality requires \(D=2\) and \(g_C=1\). For \(q=7\) the only additional possibility is \(D=3,\ g_C=4\).

For every \(D\), the map \(Z\to C\) is uniformly of index two above the **unramified** coincidences on \(C\) and étale elsewhere. There are \((q-3)D+4-4g_C\) such points. Conversely take any two generating degree-\(D\) pencils on \(C\) with \(x\) separating, all its ramification of index two and contained in \(x=y^q\). A double branched at precisely the unramified coincidences gives the displayed equality. With none, take \(C\) itself. These curves and \(Z\) share a finite étale cover.

Thus minimizing \(t\) on the connected finite étale levels of any hyperbolic curve gives a common-cover invariant, with minimum \(q+1\) **exactly in the Roquette class**. Allow infinity for an empty set. In characteristic five at \(q=5\) it is always finite by [isotropic pencils](../cartier_and_spin/etale_levels_carry_isotropic_pencils_with_prescribed_jets_in_characteristic_five.md). The [eight-value classification](eight_branch_values_in_the_bolza_pencil_test.md) describes the next possibility.

## Iterating the rule

The rule \(x\mapsto y\) is single-valued even in the full étale tower. A step available after finite étale pullback already exists on the original level. Every later pencil descends to \(C\), and the successive joint fields can only decrease. Over a finite field closure every infinite chain is eventually periodic. These assertions also work up to projectivity, changing the next coordinate by the \(q\)-th root of the preceding projectivity.

In a cycle all adjacent pairs generate the same joint field. Their sets of unramified coincidences on that curve agree. In characteristic different from three, after finite étale pullback all the lines \(L_i=x_i^*\mathcal O(1)\) of the cycle on \(Z\) can be identified with one line \(L\) satisfying \(L^{(q-3)/2}=K_Z\). In particular at \(q=5\) the cycle then consists of canonical pencils of exact differentials with vanishing Cartier pairing.

[Proof](../../Proofs/quotient_geometry/coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md)
