# A gap for correspondences preserving one Frobenius primitive

Let \(q\) be a power of the characteristic \(p\) of an algebraically closed field, \(2\le m<q/2\), \(p\nmid m\). On a smooth projective connected curve \(X\) of genus at least two take a regular function class \(\alpha\) modulo local \(q\)-th powers. Thus its regular local representatives differ by \(q\)-th powers. Suppose
\[
           \operatorname{div}(d\alpha)=(m-1)D,\qquad D\text{ reduced},
           \qquad s=\deg D .
\]
Require a representative vanishing to order \(m\) at each point of \(D\). For \(q=p\) the data amount to one regular exact differential with these zero orders. In that case the result holds more generally for **any regular differential** \(\omega\) of this divisor, using equality of the differential pullbacks.

Sum the degrees over the first factor of **all distinct joint images** of finite étale self-spans of \(X\) with equal pullbacks of \(\alpha\). Denote the sum by \(n(\alpha)\). Then
\[
         n(\alpha)\le ms\qquad\text{or}\qquad
         q=2m+1,\quad n(\alpha)=qms .
\]
The ratio \(n(\alpha)/s\) is unchanged by finite étale pullback. All the images together form the normalized self-product over a separable quotient of degree \(n(\alpha)\), unique up to isomorphism. The completed fields above any given point of the quotient coincide and are Galois over the completed base.

In the large case the quotient is rational with one branch value. In a suitable coordinate \(J\), the map has local form \(J=z^m+z^{-qm}\) at every pole and no other ramification. The class \(\alpha\) is represented by a polynomial \(\sum_{p^j<q} c_j J^{p^j}\), with \(c_0\ne0\). For the version with a differential, \(\omega\) is a nonzero multiple of \(dJ\). Conversely every such function and choice of data give the large case.

## An étale invariant with two outcomes at the top

For odd \(q\ge5\) set \(m=(q-1)/2\). Take the supremum of \(n(\alpha)/(ms)\) on all connected finite étale levels over \(X\), using zero for an empty set. It is at most one or is attained with value \(q\). The latter holds **exactly** when \(X\) shares a finite étale cover with \(R_q:y^2=x^q-x\).

Thus to certify membership it suffices to find more than \(ms\) sheets in any finite collection of distinct preserving joint images on one level. A bound by \(ms\) on every level would separate the curve from \(R_q\). The theorem supplies the gap, without claiming such an all-level bound.

[Proof](../../Proofs/quotient_geometry/a_gap_for_correspondences_preserving_one_frobenius_primitive.md)
