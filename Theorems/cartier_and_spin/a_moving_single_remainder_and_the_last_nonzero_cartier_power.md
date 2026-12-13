# A moving single remainder and the last nonzero Cartier power

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field of characteristic three. Consider the condition
\[
  \tag{1}
  \text{for every }P\in X,\quad
      \operatorname{div}\alpha_P=3D_P+P
      \quad\text{for some nonzero rational exact differential }\alpha_P .
\]
An infinite set of \(P\) suffices. Poles are allowed. Under (1) the genus is divisible by three, the three-rank is zero and each [class modulo cubes](tango_pairs_and_five_term_relations_in_characteristic_three.md) is unique.

Let \(e\) be the nilpotence index of Cartier on regular forms and \(m=\operatorname{rank}\mathcal C^{e-1}\). Then
\[
            3\le m\le g/e,\qquad 3^e\le 2g-2 .
\]
In fact the following are equivalent under (1).

* \(m=3\).
* \(e=1\).
* \(g<9\).
* \(X\) is the Fermat quartic.

Every plane Hermitian curve of degree \(3^a+1\), \(a\ge1\), satisfies (1). For Artin–Schreier cubics and their involution quotients a [digit test](a_digit_test_for_one_moving_remainder_on_artin_schreier_cubics_and_their_involution_quotients.md) classifies (1) and computes \(e,m\). These two families exhaust [rank four](the_rank_four_curves_with_one_moving_remainder.md), including every genus-nine example.

## A finite test on a product

Assume \(3\mid g\) and the three-rank is zero. Set \(q=3^e\) and let \(F:Z=X^{(-e)}\to X\) be the relative Frobenius of degree \(q\). In a separating coordinate \(x\) on \(X\), let \(\lambda(x,z)\,dx\) be the unique logarithmic differential in the first variable with residues
\[
                           F(z)-\operatorname{div}(dx) \pmod 3
\]
and no other poles. It is obtained by applying \(\mathcal C^e\) to any differential of the third kind with these residues. The following are equivalent as identities at the generic point of the product.
\[
 \begin{aligned}
 &(1),\\
 &\partial_x\lambda+\lambda^2=0,\\
 &\partial_x B=\lambda B,\qquad B=\partial_z\lambda ,
 \end{aligned}
\]
where \(z\) also denotes a separating coordinate on \(Z\).

Even before the test, \(\beta=B\,dx\,dz\) is an intrinsic **regular** tensor in \(H^0(K_X)\otimes H^0(K_Z)\), of rank exactly \(m\), killed by Cartier in both variables. A passing tensor satisfies
\[
                 \boxed{B B_{xz}-B_x B_z=B^3.}
\]
In rank three this is [closure under cube roots of Wronskians](generating_linear_series_closed_under_roots_of_wronskians_are_hermitian_planes.md) in both factors.

[Proof](../../Proofs/cartier_and_spin/a_moving_single_remainder_and_the_last_nonzero_cartier_power.md) · [Étale maps from complete families](../jacobians/a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md)
