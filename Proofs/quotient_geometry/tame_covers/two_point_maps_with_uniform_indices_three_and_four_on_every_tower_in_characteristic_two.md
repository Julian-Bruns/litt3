# Proof via a quadratic differential and its derivative

[Statement](../../../Theorems/quotient_geometry/tame_covers/two_point_maps_with_uniform_indices_three_and_four_on_every_tower_in_characteristic_two.md). Use the [quadratic differential construction](../../cartier_and_spin/eliminating_the_quadratic_term_at_all_critical_points_in_characteristic_two.md) on a connected finite étale \(X\to Y\). Put
\[
                        J=U^3/(dU)^2.
\]
All zeros of \(U\) are simple and \(dJ=U^2/dU\). Thus the zeros of \(J\) have index three and away from zeros and poles there is no ramification. At each of the \(3(g_X-1)\) distinct zeros of \(dU\), write \(U=(A+Cz^3+\cdots)(dz)^2\), with \(AC\ne0\) and the omitted terms of order at least four. Then
\[
                     J=(A^3/C^2)z^{-4}+(A^2/C)z^{-1}+O(1)
\]
since the square of the derivative has no intermediate terms through degree seven. This gives the degree and the different exponent \(8-2=6\).

## The completed extensions

Take \(b_P^3=C^2/A^5\). The displayed polar part of \(b_P J\) has fourth-order coefficient equal to the fourth power of its simple-pole coefficient. Thus \(t^4+t=b_P J\) splits over \(k((z))\), by removing a simple pole and solving the regular equation. Over \(k((1/J))\) it has degree four by valuations. Hence it gives exactly the completed extension. Translations by \(\mathbf F_4\) are all its automorphisms. Its three quadratic subextensions have Artin–Schreier classes \(\epsilon b_P J\) for \(\epsilon\in\mathbf F_4^\times\), by applying \(t\mapsto(\epsilon t)^2+\epsilon t\). Distinct simple-pole coefficients give distinct classes. This proves the classification and weak ramification. The interpolation assertion now follows directly from the construction of \(U\).

## The common-cover criterion

On \(H\) use
\[
               J_H=\frac{(x^2+x+1)^3}{x^2(x+1)^2}.
\]
The rational expression on the \(x\)-line is invariant under \(\mathrm{PGL}_2(\mathbf F_2)\). Every such transformation lifts to \(H\) since \(x\mapsto x+1\) changes the right side of its equation by one, and \(x\mapsto1/x\) also changes it by a constant. Thus the degree-twelve map is Galois. Its local data are those just computed with \(b_P^3=1\). Indeed use the [quadratic differential on \(H\)](../../cartier_and_spin/one_quadratic_differential_recognizes_a_fixed_genus_two_target_in_characteristic_two.md) built from \(\alpha,\beta=x\alpha\), which gives \(J_H\) by cancellation. Pullback along a genuine common cover proves necessity.

For sufficiency scale \(J\) to make the common class trivial in \(k^\times/\mathbf F_4^\times\). Over zero the completed extensions agree by tame uniqueness, and over infinity they agree by the calculation. Normalize the fibre product with \(H\) over the line. On any connected component both projections are finite étale, and the degree over \(X\) divides twelve by Galoisness.
