# One-branch maps with monomial local equations on Tango towers

Let \(k\) be algebraically closed of characteristic \(p>0\), \(q=p^e\ge2\), and \(r\ge2\) prime to \(p\). Suppose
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

For every \(Y\), sharing a finite étale cover with \(H_{q,r}\) is equivalent to obtaining a map with the indicated poles, derivative and local equations and **all** classes \(A_P\mathbf F_q^\times\) equal. From a solution the last étale step has degree dividing \(q\). In characteristic two one can use any single target, including \(y^2+y=x^5\).

## Freedom in the construction

The local form used in the proof is
\[
        f=a_P z^{-q}+c_P z^{m+1}+O(z^{q(r-1)}),\qquad
        A_P^{q-1}=(-(r c_P)^{-1})^q a_P^{-(m+1)} .
\]
There are two ways to obtain the gap.

* With affine coordinates at level \(qs\), a single interpolation of values suffices. One can choose \(s\) to be any \(p\)-power at least \(r\), with the corresponding bound on prescription. This also works for \(q=2\).
* For \(q\ge3\) one only needs affine coordinates of level \(q\) when the derivative coefficient \(t\) in the proof is an \(s\)-th power. In this case the intermediate coefficients at orders \(0,q,\ldots,q(r-2)\) may instead be prescribed arbitrarily at every pole, with the same leading-term freedom. The monomial equations use zero for those coefficients.

The common-cover test imposes no particular construction. The first construction can itself preclude equality. For \(r=Q+1\) with \(Q\) a power of \(p\), \(Q\ge q\), it **never** makes all the classes equal if \(s\ge(q-1)Q\). This always applies when \(q=p\). For \(q=2\) there is a [stronger restriction using just two primitives](two_primitives_can_preclude_uniform_quadratic_completions_in_characteristic_two.md).

[Proof](../../../Proofs/quotient_geometry/tame_covers/one_branch_maps_with_monomial_local_equations_on_tango_towers.md)
