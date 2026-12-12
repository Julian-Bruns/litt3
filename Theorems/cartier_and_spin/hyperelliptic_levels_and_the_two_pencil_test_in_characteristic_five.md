# Hyperelliptic levels and the two-pencil test in characteristic five

Let \(Z\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic five. Write \(K=K_Z\), and \(V_Z\) for the space of regular exact forms, of dimension \(a(Z)\). Take equal-degree pencils satisfying
\[
           [x=y^5]=2\operatorname{Diff}(x),\qquad x\text{ separating}.
\]
They have degree \(2g-2\). Call a pencil canonical if its line is \(K\).

## The test on the level itself

If **both pencils are canonical**, the two forms giving \(x\) span a plane \(P\subset V_Z\) equal to its own perpendicular in \(V_Z\) under the [Cartier pairing](pairing_of_regular_exact_differentials.md). In particular if \(a(Z)>2\), the radical of that pairing has dimension at most one. Every such input plane contains the radical.

If \(Z\) is **hyperelliptic**, a canonical \(x\) is possible exactly when
* \(a(Z)=2\), and
* the Wronskian of a basis of \(V_Z\) has only simple zeros.

Then \(V_Z\) gives the unique possible \(x\) up to projectivity, and \(y\) is canonical as well. If \(Z\to X\) is finite étale with \(a(X)\ge2\), both pencils then descend to \(X\).

## A moved pencil on a hyperelliptic curve

Suppose hyperelliptic inversion acts by a **nonidentity projectivity** on \(x\). Normalize it to \(x\mapsto -x\). At every Weierstrass point \(x\) has index one and the values of \(x,y\) are \(0,\infty\) in some order. Split the branch set into \(S,T\) according as \(x\) is zero or infinite there. Both parts are nonempty and even.

On the connected étale double of \(Z\) given by this split, the two pencils become canonical. Each of the two hyperelliptic factors branched at \(S,T\) must carry a regular exact form **nonvanishing above every branch point of the other factor**.

In particular on \(R_q:v^2=t^q-t\) for \(q=5^j>5\), a pencil on which inversion acts projectively must be moved and satisfy
\[
                    \min(|S|,|T|)>q/5+1 .
\]
For \(q=125\) it requires both parts to have at least 28 points. In addition, **no hyperelliptic finite étale level over \(R_q\)** admits a canonical input pencil, regardless of degree.

These restrictions apply before minimizing the [number of branch values](../quotient_geometry/coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md) on the full tower. A pencil can also move to a different pencil under inversion. Higher levels can be nonhyperelliptic.

[Proof](../../Proofs/cartier_and_spin/hyperelliptic_levels_and_the_two_pencil_test_in_characteristic_five.md)
