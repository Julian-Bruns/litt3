# One marked Roquette fibre and the monodromy of the ordinate

Use the [full-fibre phase space](the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md) for \(Y\leftarrow W\to R_q\). Assume \(D=\{P\}\) and \(K_Y=(q-3)P\) up to linear equivalence, so the ordinate differential descends. Let \(G_y\) be the permutation group on the \(n\) distinct ordinate conjugates, and let \(A\) be the image of coefficient sum zero in the phase space. All claims allow arbitrary abscissa translation layers.

## The augmentation space

**No character of order dividing \(q-2\) occurs as a line in \(A\)**, including the trivial character. Consequently the following hold.

* If \(G_y\) has a normal \(p\)-subgroup with abelian quotient of exponent dividing \(q-2\), the ordinate already descends to \(Y\). In particular this holds for **all \(p\)-group monodromy** in every degree. For a \(p\)-group on the left leg the subcanonical assumption is automatic.
* If \(p\mid n\), the ordinate trace is zero. At each lift of \(P\) the sum of phases, counted with multiplicities, is zero. Moreover the second elementary symmetric function of the conjugate ordinates is constant. For \(p\ge5\) the second and fourth elementary symmetric functions of the phases vanish.
* More generally suppose \(Y'\to Y_0\to Y\) has top degree divisible by \(p\) and bottom monodromy of the indicated group type. Then the top trace vanishes and every block has zero phase sum. In characteristic five **a top step of degree five is impossible** in such a factorization.

## Replacement by translations

If the phase space contains a nonzero invariant vector, it gives a new connected common étale source in the Galois closure, with ordinate on \(Y\) and degree over \(Y\) dividing \(q\). This always applies when \(p\nmid n\). In that case the replacement degree even divides the original translation order \(|V|\). In particular degree prime to \(p\) on the left forces a pointed isomorphism. Failure of the [additive residue test](../jacobians/two_polar_classes_measure_additive_roquette_descent.md) rules out **all** ordinate degrees prime to \(p\).

If \(Y\) has a function of pole divisor \(2P\), any such invariant makes \(Y\) pointed isomorphic to \(R_q\). Thus a different hyperelliptic curve with a Weierstrass mark, in particular a different genus-two curve for \(q=5\), needs \(p\mid n\). In characteristic five \(n=5\) is excluded as well.

Suppose \(p\nmid n\). At one lift write \(s\) for the mean of the \(n\) phases. It is nonzero. Unless \(s^{q-2}=1\), the replacement is a pointed isomorphism. If \(s^{q-2}=1\), the second elementary symmetric function of the centered ordinates is constant. In this scalar case \(n=2\) is impossible, and in characteristic five \(n<5\) requires \(n=1\).

## No degree bound from the number of marks

For \(p\ge5\), **every** matched span with the differential descending, even with multiple marks, gives spans with the same marked endpoints and unbounded ordinate degree. Already over \(R_{125}\) with one mark there is a primitive example of ordinate degree \(250\), with just two distinct phases at a chosen lift. Thus the group hypothesis above cannot be omitted from the descent argument merely because the number of possible local coefficients is small.

[Proof](../../Proofs/quotient_geometry/one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md)
