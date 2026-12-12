# One-branch maps with monomial local equations on Tango towers

Let \(k\) be algebraically closed of characteristic \(p>0\), \(q=p^e\ge3\), and \(r\ge2\) prime to \(p\). Suppose
\[
          m=(q-1)(r-1)-2>0,\qquad
          H_{q,r}:\quad y^q-y=x^r
\]
with the smooth projective model understood. Let \(Y\) be smooth projective connected of genus at least two.

Suppose some connected finite étale level over \(Y\) admits a [Tango structure](../../cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md). **In characteristic two this holds for every \(Y\)**.

There is a connected finite étale \(X\to Y\) and a separable function \(f\) on \(X\) with the following properties.

* The pole divisor is \(qD\) with \(D\) reduced, and \(\operatorname{div}df=mD\). There is no other ramification.
* At each pole \(P\) the completed extension over \(k((1/f))\) is given by
  \[
                          v^q-v=A_P f^r,\qquad A_P\ne0 .
  \]
  Thus the whole local group is additive \(\mathbf F_q\) with single break \(r\). There are no lower terms in these equations.
* If \(s\) is the smallest power of \(p\) greater than \(r-1\), one may prescribe the classes \(A_P\mathbf F_q^\times\) above any subset of fewer than \(\deg D/s\) poles, on all sheets of a further étale level. Here one can change the function while keeping its derivative and pole divisor pulled back.

For \(r\equiv-1\bmod p\) existence of a map as above on some level is also **necessary and sufficient** for a Tango structure on some level.

## What remains for a common cover

For every \(Y\), sharing a finite étale cover with \(H_{q,r}\) is equivalent to obtaining such a map with **all** classes \(A_P\mathbf F_q^\times\) equal. From a solution the last étale step has degree dividing \(q\). In particular this gives a test for the full common-cover question in characteristic two using any one of these targets, for instance \(y^4+y=x^3\) or the Hermitian quintic \(y^4+y=x^5\).

[Proof](../../../Proofs/quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md)
