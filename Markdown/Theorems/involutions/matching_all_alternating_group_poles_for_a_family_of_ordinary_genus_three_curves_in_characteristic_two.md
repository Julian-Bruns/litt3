# Matching the entire pole fibre for ordinary genus-three curves in characteristic two

Work over an algebraically closed field of characteristic two. For \(a\ne0\) let \(B_a\) be the smooth model
\[
         w^4+w=a z+a^2/z^2,\qquad J=z^3+z^{-3}.
\]
It is ordinary of genus three. The map \(J\) is Galois of group \(S_4\), branched only at infinity and zero, with completed fields
\[
 \begin{array}{c|c|c}
       &\text{inertia}&\text{equations}\\ \hline
 \infty&A_4&T^3=J,\quad u^4+u=aT\\
 0&C_2&v^2+v=1/J .
 \end{array}
\]

For each \(c\in\mathbf F_4^\times\) the ordinary genus-two curve
\[
 X_{ac,ac,1}:\quad y^2+y=t+\frac{ac}{t}+\frac{ac}{t+1}
\]
has the **same completed fields** by the degree-twelve map
\[
                    s=(t^2+t)/(ac),\qquad J=s^3+s .
\]
A single genus-three curve maps étale of degree two to all three. A genus-five source maps étale to \(B_a\) and to all three genus-two curves in degrees two and four respectively.

## Construction on every tower

Given **any** smooth projective connected hyperbolic \(X\) and any \(\epsilon>0\), there is a connected finite étale \(Y\to X\) and a separating function \(J\) on \(Y\) with these properties.

* **Every pole** has the indicated completed field for the prescribed \(a\).
* Every zero has index two. All but a fraction less than \(\epsilon\) have jump one. The others have jump five or seven.
* There is no other ramification.

At each jump-one zero in a parameter \(t\) write \(J=A t^2+D t^3+\cdots\). The local quadratic field has class \(v^2+v=c/J\) with
\[
                         c=A^3/D^2 .
\]
A common finite étale source for \(X,B_a\), or equivalently for \(X\) and any of these genus-two curves, exists **if and only if** such a \(J\) exists on some level with all jumps one and all local coefficients equal to one. Equivalently, the single Artin–Schreier equation \(v^2+v=1/J\) must be everywhere unramified on that level. In the sufficient direction a final étale step of degree dividing \(24\) for \(B_a\) or \(12\) for any specified genus-two curve suffices.

In fact, take any nonzero regular Cartier-fixed \(h\) with double zeros on a reduced divisor \(G\) and higher zeros on a reduced divisor \(H\), with \(4\deg G>\deg H\). One can use \(dJ/J=h\) after étale pullback. The poles are exactly \(G\). The higher zeros of \(h\) give zeros of \(J\) of jump \(1+\operatorname{ord} h\). The other \(6\deg G-\deg H\) zeros have jump one. On any further prescribed set disjoint from \(G+H\) of size \(s\) with
\[
                      2s<4\deg G-\deg H
\]
one may require zeros of \(J\) with arbitrary nonzero classes, on every sheet.

## The two maps before the last test

Take any connected component of the normalized product over \(J\) with \(B_a\). Both projections are étale over the full pole fibre. At a jump-one zero they are both étale for \(c=1\) and otherwise both locally quadratic of jump one. For a zero of higher jump \(j\) the projections to \(Y,B_a\) are locally quadratic of jumps \(1,2j-1\), respectively. In particular the projection to \(Y\) factors through the Artin–Schreier step \(v^2+v=1/J\) followed on the source side by an étale map.

[Proof](../../Proofs/involutions/matching_all_alternating_group_poles_for_a_family_of_ordinary_genus_three_curves_in_characteristic_two.md)
