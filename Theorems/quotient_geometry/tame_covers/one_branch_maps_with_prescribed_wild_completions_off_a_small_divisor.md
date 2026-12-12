# One-branch maps with prescribed wild completions off a small divisor

Let \(X\) be smooth projective connected of genus \(b+1\ge2\) over an algebraically closed field of characteristic \(p\ge5\). Take a reduced divisor \(H\) of degree \(h>0\). On connected finite étale levels use the same notation for pullbacks, scaling \(h,b\) with the degree.

## Uniformity at large powers on a single level

On **one** connected finite étale level there are a reduced divisor \(D\) disjoint from \(H\), and an exact differential with divisor \(2D-2pH\), such that for every sufficiently large \(q=p^a\) one can take a function \(f_q\) with
\[
           (f_q)_\infty=q(D+H),\qquad df_q=\omega .
\]
It is unramified elsewhere. The completed extensions are **all isomorphic over the completed line at the points of \(D\)**. At \(H\) the different exponent is \(2q-2p\), compared with \(2q+2\) at \(D\). No condition on the local fields at \(H\) is imposed.

The exceptional fraction is \(h/(b+(p+1)h)\). It can be arbitrarily small by first increasing the genus and marking one point. One may take every \(q>pM\) with \(M\) the least integer strictly above \(b/h+p\).

## A tame exceptional set at any fixed power

Given \(q=p^a\) with \((q+1)h\le b\), on some connected finite étale level one may instead take
\[
         (f)_\infty=qD+(2q-1)H,\qquad
         \operatorname{div}(df)=2D-2qH
\]
with \(D\) reduced and disjoint from \(H\). The completed extensions on \(D\) have the same form below, but the scalar classes can differ. They may be prescribed over any subset of fewer than \(h\) points of \(D\), on all sheets of a further étale level. For \(q=5\) see the [comparison with Bolza](monomial_quintic_poles_and_the_remaining_scalar_for_bolza.md).

## The common local form

Write \(g=\gcd(q-1,4),\ n=(q-1)/g,\ j=(q+3)/g\). At points of \(D\) the normal closure is
\[
                 W^n=f,\qquad u^q-u=A W^j,\qquad A\ne0 .
\]
The class \(A\mathbf F_q^\times\) determines the original extension up to isomorphism, and conversely. In the first construction one may take \(A^{1/q}=3A\) at every such point. For \(q>5\) these degree-\(q\) extensions are nonnormal, so matching them does not make every branch of a fibre product étale.

[Proof](../../../Proofs/quotient_geometry/tame_covers/one_branch_maps_with_prescribed_wild_completions_off_a_small_divisor.md)
