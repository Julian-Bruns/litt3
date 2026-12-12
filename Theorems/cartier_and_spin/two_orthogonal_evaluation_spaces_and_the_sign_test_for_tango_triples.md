# Two orthogonal evaluation spaces and the sign test for Tango triples

Let \(X\) be a smooth connected projective hyperbolic curve over an algebraically closed field of characteristic three. Let \(h\ne0\) be a regular Cartier-fixed differential with **only simple zeros**, and \(D=\operatorname{div}h\). At each \(P\in D\) choose a parameter with \(h=(z+O(z^3))\,dz\). Put \(b=g_X-1\).

For \(\epsilon=\pm1\) define \(L_\epsilon\subset k^D\) by taking the coefficients at \(z^{-3}\) of a single function
\[
                 u\in H^0(\mathcal O(3D)),\qquad du=\epsilon u h .
\]
These are \(k\)-linear spaces of dimension \(b\), with \(L_- = L_+^\perp\) for the dot product. Their intersection has dimension the \(a\)-number of \(X\).

## Translation space

A regular Cartier-fixed form \(w\) on an étale level whose conjugates over \(X\) differ by \(\mathbf F_3\)-multiples of \(h\) gives a vector \(v\) of values of \(w/dz\) at \(D\). The values are independent of the sheets. Their space consists exactly of the solutions
\[
                     v^{[3]}+v\in L_+,\qquad v^{[3]}-v\in L_- .
\]
Here cubing is coordinatewise. The [residue pairing](residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md) becomes the dot product. On an ordinary curve this is \(v^{[3]}=R v\) for the orthogonal involution \(R\) acting by \(\pm1\) on \(L_\pm\).

## Sign test

A [Tango triple](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md) with associated logarithmic form \(h\) exists after an étale step, with its three classes permuted by **translations** over \(X\), precisely when \(L_+\) contains a vector of signs \(\{\pm1\}^D\). A cyclic cubic étale step or the identity suffices. Equivalently test for a vector of signs in the translation space. For existence somewhere in the tower the translation requirement costs no generality, since the triple may first be defined on the chosen level.

In particular a common cover with any curve carrying such a triple forces some simple-zero fixed form passing this test on the other tower. This necessity alone gives no second étale map.

[Proof](../../Proofs/cartier_and_spin/two_orthogonal_evaluation_spaces_and_the_sign_test_for_tango_triples.md)
