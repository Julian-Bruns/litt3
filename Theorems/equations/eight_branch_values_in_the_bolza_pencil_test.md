# Eight branch values in the Bolza pencil test

Work over \(\overline{\mathbf F}_5\). For a hyperbolic curve \(X\) minimize the number of branch values of a separating \(x\) on a connected finite étale level, with another pencil \(y\) of the same degree satisfying
\[
                        [x=y^5]=2\operatorname{Diff}(x).
\]
The [branch value gap](coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md) gives minimum six in the Bolza class and at least eight otherwise. Every tower has eligible pencils.

**The minimum is at most eight if and only if \(X\) shares a finite étale cover with one of the following.**

* A [genus-two atlas for an elliptic curve with one double mark](../partners/one_marked_elliptic_atlases_and_bolza.md), for **any** elliptic curve. This includes the Bolza class.
* The genus-four curve obtained by normalizing
  \[
                 u^3=\frac{(r-1)^2(r+1)}{r^2},\qquad v^2=r+1 .
  \]
  Equivalently use any smooth atlas of the harmonic rational line with orders \(3,3,6,6\) at \(0,1,-1,\infty\), respectively.

The alternatives need not be disjoint. This is a union of classes, with no assertion that a pair from different entries shares a cover.

More precisely, if a particular pair has eight branch values, the normalization \(C\) of the joint image is either elliptic with both pencils of degree two, or the genus-two first equation in the second entry with both pencils of degree three. The latter joint image is unique up to projectivities compatible with the coincidence equation.

On a given level of genus \(g\) the elliptic case requires \(2\mid g-1\), and the genus-two case requires \(3\mid g-1\). In particular on an étale level of degree \(n\) over \(R_{125}\), eight values require \(2\mid n\) or \(3\mid n\). On \(R_{125}\) itself there must be **at least nine** values if there is any pair.

## A second step

For such an eight-value pair, \(y\) has a successor \(z\) satisfying the same rule **if and only if** \(C\) is elliptic with \(j(C)=1\). In that case \(z\) is projectively equivalent to \(x\), giving a cycle of period two on pencils. This occurs on an actual atlas of the once-double-marked \(j=1\) curve. It is not a period-one test for Bolza.

[Proof](../../Proofs/equations/eight_branch_values_in_the_bolza_pencil_test.md)
