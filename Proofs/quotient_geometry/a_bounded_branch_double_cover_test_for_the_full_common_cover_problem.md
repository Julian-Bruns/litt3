# Proof by matching completed quadratic extensions

[Statement](../../Theorems/quotient_geometry/a_bounded_branch_double_cover_test_for_the_full_common_cover_problem.md). Use transitivity of \(\sim\) by taking a connected component of the fibre product over each middle curve. We first give the construction without a bound on the branch divisor.

## Prescribing quadratic ramification

At each of finitely many points of \(X\) prescribe one ramified quadratic extension of the completed field. In characteristic different from two use an even number of points. The local extension is then unique, and a double exists by taking a square root of the line bundle of the branch divisor, using divisibility of the Jacobian.

In characteristic two prescribe local Artin–Schreier principal parts. There is no parity condition. Indeed the obstruction for a collection of principal parts to come from a rational function lies in \(H^1(X,\mathcal O_X)\). Add \(b^2-b\) for a collection of principal parts \(b\) to cancel it. This is possible since principal parts surject onto \(H^1(\mathcal O_X)\) and Frobenius minus identity is surjective there. The latter map on the additive vector group has invertible differential and hence open image. Added terms preserve all local classes, including at auxiliary points where the prescribed class was zero. Regular local terms are Artin–Schreier differences. The global equation now gives the desired double, connected if the list was nonempty.

Two finite separable covers with identical trivial or quadratic completed extensions at every point on **every sheet** have a common étale source. Take a component of the normalized compositum. The completed extensions do not grow over either factor when the local extensions agree and are Galois, as they are throughout this proof.

## Linking arbitrary endpoints

Choose finite separable maps \(X,Y\to\mathbf P^1\) of degrees at least three with disjoint branch sets. Arrange exactly one ramified point per branch value, of index two and with different exponent one in odd or zero characteristic and two in characteristic two. For instance take a general function with a large reduced pole divisor. Away from the poles, independent jets through order three at one point and order one at two distinct points are available by Riemann–Roch. At a varying critical point the vanishing of the quadratic coefficient imposes a second independent condition, as does vanishing of the cubic coefficient in characteristic two. At two varying distinct points criticality and equal values impose three conditions. Thus a general function avoids all failures. The poles are simple, and a projectivity separates the two branch sets.

Let \(L\) be the smooth curve of the compositum of the two Galois closures over the line. At a branch value its completed extension is just the quadratic extension from the unique ramified sheet. Indeed all other sheets split locally and a separable quadratic extension is already Galois. Over \(X\) the completion of \(L\) is therefore trivial or quadratic at each point, with the same choice on every sheet. In characteristic different from two the number of ramified points on \(X\) is even. If \(r_X,r_Y\) count the branch values on the line and \(m=\deg(X/\mathbf P^1)\), it is \((m-2)r_X+m r_Y\), even by Riemann–Hurwitz.

Choose a double \(X'\to X\) matching this list, and likewise \(Y'\to Y\). Then \(X'\sim L\sim Y'\) by the compositum construction. Explicitly a common compositum of \(k(L),k(X'),k(Y')\) over the line, with the chosen embeddings of \(k(X),k(Y)\) in \(k(L)\), gives the two étale maps to \(X',Y'\).

## Bounding the branch support

Fix a list \(S\) of local quadratic extensions on \(X\) with the indicated differents. Write \(D_S\) for a realizing double and \(D_\varnothing=X\). The class is independent of the realization. Suppose \(\varnothing\ne S\subsetneq T\) with the data unchanged on \(S\). The normalized compositum of \(D_S,D_T\) is connected, since the distinct branch supports distinguish the quadratic fields. Over \(D_T\) it is étale. Over \(D_S\) it is a double branched precisely at the two lifts of each point of \(T\setminus S\), with the same local different.

In characteristic different from two, adding two points therefore preserves the class if the four-point test holds. Starting at size four gives every larger even size. A list of size two extends to size four, proving the comparison also in that case. In characteristic two add one point per step, starting at size two and comparing a singleton to an extension of size two. This proves \(X\sim X'\) and \(Y\sim Y'\), and transitivity gives the desired actual common cover. The converse is immediate. The genus and degree ratio follow by Riemann–Hurwitz.
