# Two-point maps with uniform indices on every tower in odd characteristic

Let \(Y\) be smooth projective connected of genus at least two over an algebraically closed field of characteristic \(p\). In each row there is a connected finite étale \(X\to Y\) with a separable map \(J:X\to\mathbf P^1\) branched only over zero and infinity. Every point over zero has tame index \(\alpha\). Every pole has index \(p\beta\), with the completed extension specified below. Write \(b=g_X-1\).

| \(p\) | \((\alpha,p\beta)\) | number of poles | interpolation length |
|---|---|---|---|
| 3 | \((4,3)\) | \(8b\) | \(<2b\) |
| 5 | \((2,5)\) | \(4b\) | \(<2b\) |
| 7 | \((3,14)\) | \(6b\) | \(<4b\) |
| \(p\ge11\) | \(((p-1)/2,p(p-3)/2)\) | \((p-1)b\) | \(<(p-3)b\) |

At each pole \(P\) the completed extension over the base field is given by
\[
               T^\beta=J,\qquad u^p-u=c_P T,\qquad c_P\ne0.
\]
It has different exponent \(p\beta+p-2\), and is classified by \(c_P\bmod\mu_\beta\mathbf F_p^\times\). For \(p=3,5,7\) it is weakly ramified, Galois and classified by \(c_P^{p-1}\). For \(p\ge11\) it is **not** Galois. In every row one can take \(J=U^\alpha/s^{p\beta}\) for \(U\) a section of \(K^{p\beta}\) and \(s\) a section of \(K^\alpha\), with \(K=\omega_X\). At any subset of poles of the indicated length one may prescribe **arbitrary nonzero classes** after a further finite étale cover, simultaneously on all sheets. The pole divisor pulls back unchanged. The zeros may move.

## Uniformity criterion

For \(p=3,5,7\) the following are equivalent.

1. Some connected finite étale \(X\to Y\) admits a map as in the row with \(c_P^{p-1}\) **constant at all poles**.
2. \(Y\) shares a finite étale cover with the following fixed hyperbolic curve \(H_p\), taking smooth projective models.
   * For \(p=3,5\) use the extension of \(k(u)\) adjoining the \(\alpha\)-th roots of \( (u-i)/u \) for every \(i\in\mathbf F_p^\times\). In characteristic three this is the Fermat quartic.
   * For \(p=7\) use the Galois closure over \(J\) of \(J=(x^3-1)^3/x^7\).

For the [characteristic-two version](two_point_maps_with_uniform_indices_three_and_four_on_every_tower_in_characteristic_two.md) the indices are \(3,4\). For \(p\ge11\), matching local isomorphism classes does not suffice for the fibre-product argument since conjugate fields can differ.

[Proof](../../../Proofs/quotient_geometry/tame_covers/two_point_maps_with_uniform_indices_on_every_tower_in_odd_characteristic.md)
