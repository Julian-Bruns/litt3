# Universality is closure under small cyclic quotients of one tower

Let \(k=\overline{\mathbf F}_p\). Fix a hyperbolic curve \(H\) with a cyclic degree-\(\ell\) map to the projective line as in any row. All curves are smooth, projective and connected.

| Map from \(H\) | Number of branch values needed on the line | \(r\) |
| --- | --- | --- |
| Double in odd characteristic | 5 | 4 |
| Double with only different exponent two in characteristic two | 3 | 2 |
| Cyclic triple outside characteristic three | 4 | 3 |
| Cyclic triple in characteristic three with jumps 2, 2, 1 | 3 | 3 |

In particular one may take **any ordinary genus-two curve in every characteristic**, using its hyperelliptic map. Outside characteristic three the **same genus-two tower** can realize both the double and cubic rows. Take \(y^2=x^6-1\) for \(p\ge5\), or \(y^2+y=x+1/x+1/(x+1)\) for \(p=2\). In characteristic three one can use \(s^3-s=x^2+1/x^2+1/(x-1)\) of genus six for the cubic row.

## Uniform domination

For **every** curve \(Y/k\) there is a diagram
\[
 H \ \xleftarrow{\text{finite étale}}\ Z
 \ \xrightarrow{\text{ramified cyclic of degree }\ell}\ Y .
\]
Wild double covers have jump one. Wild cubics have jumps one or two. The branch set on \(Y\) can include and avoid any two prescribed disjoint finite sets. The degree over \(H\) can avoid any prescribed finite list of prime factors, with a possible exception of two in the cubic row.

More precisely, for **any** configuration of the listed number of values on the line, \(Y\) admits a separable map to the line with only indices \(1,\ell\) branched inside those values. In the wild rows one may even specify the completed cyclic extension with the indicated jump at each value, the same on all ramified sheets there. Except for the wild cubic row the number of values is minimal for hyperbolic \(Y\) by Riemann–Hurwitz. Take the values and local extensions from \(H\) and normalize the fibre product to get the diagram.

## A restricted family of actual levels

In either double row one may also prescribe the local quadratic class at the points required to branch, weak in characteristic two. There is a factorization
\[
 Z\longrightarrow V\longrightarrow H
\]
of the étale leg in which \(V\) is hyperelliptic, \(V\to H\) has odd square degree and solvable monodromy of derived length at most four, and \(Z\to V\) has degree any sufficiently large prime \(n\) with full symmetric monodromy \(S_n\). For prime avoidance take \(n\) outside the list. The involution of \(Z/Y\) lifts the hyperelliptic involutions of both \(V\) and \(H\).

Thus universality is also equivalent to asking whether **every hyperbolic quotient by such a lifted involution** shares a finite étale cover with \(H\). In this formulation one can restrict \(n\) to any unbounded set of primes. The number of fixed points may be large.

The cubic rows have the corresponding factorization with \(V\) cyclic trigonal, the same bound on the solvable part and \(A_n\) in place of \(S_n\). One can take every sufficiently large \(n\) for \(p\ge5\), every sufficiently large \(n\equiv a(Y)+g(Y)-1\bmod2\) for \(p=2\), and a progression of step twelve prime to three for \(p=3\).

## Cyclic quotient criterion

For wild doubles test only jump one. For wild cubics test only covers with the **same jump at all three points**, either one or two. Write \(\sim\) for sharing a connected common finite étale cover. Then **every pair of hyperbolic curves over \(k\) is equivalent if and only if the following holds**.

> Whenever \(Z\sim H\) and \(Z\to Y\) is cyclic of degree \(\ell\) branched at exactly \(r\) points, with \(Y\) hyperbolic, one has \(Y\sim H\).

Equivalently, it suffices to test quotients \(V/P\) of actual connected finite étale levels \(V\to H\). Here \(P\le\operatorname{Aut}(V)\) has a free normal subgroup \(N\) of index \(\ell\), the map \(V/N\to V/P\) has exactly \(r\) branch points, and \(V/P\) is hyperbolic. The action on \(V\) need not preserve the projection to \(H\).

The uniform domination result leaves this test open. The right leg in the diagram has bounded degree but may have arbitrarily many branch points. The test bounds the number of branch points at the cost of allowing arbitrary common covers with \(H\).

[Proof](../../../Proofs/quotient_geometry/tame_covers/universality_is_closure_under_small_cyclic_quotients_of_one_tower.md)
