# Orders of shared tensors

[Statement](../../Theorems/towers/cored_ring_and_marking_spectrum.md). On the [simultaneous Galois refinement](cored_orbifold_bridge.md) let \(A,B_0\) be the deck groups over \(X,Y\). By étale descent the intersection consists of the invariants under \(G=\langle A,B_0\rangle\).

## The ring and its field

A nonzero rational differential on \(B\) pulls back to a rational frame, by separability. Dividing by the appropriate power shows that invariant rational tensors descend. The order of a pulled-back weight-\(m\) tensor over \(b_i\) is
\[
                         e_i\operatorname{ord}_{b_i}+m\delta_i.
\]
Thus regularity gives exactly the stated floors, compatibly with products. This is the canonical case of [Köck–Tait, Lemma 2.1](https://doi.org/10.4153/CJM-2014-015-2).

Write \(D_m=mK_B+\sum_i\lfloor m\delta_i/e_i\rfloor[b_i]\). Since \(\delta_i\ge e_i-1\), rounding loses at most \((e_i-1)/e_i\le\delta_i/e_i\) per mark. Hurwitz gives
\[
                \deg D_m\ge 2g(B)-2+(m-1)h/n_X.
\]
For \(m>1\) the last term is positive. For \(m=1\) the correction to \(K_B\) is nonzero precisely in the wild case. Riemann–Roch gives the dimensions. If the last term exceeds two, \(D_m\) is very ample, so its ratios generate \(k(B)\).

For tame quotients of positive coarse genus, weight \(42\) already gives degree at least \(2g(B)+1\), using at least one mark in genus one. On the rational line the ordered tame signatures with positive canonical degree dominate one of
\[
 (2,3,7),\quad (2,4,5),\quad (3,3,4),\quad (2,2,2,3),\quad (2,2,2,2,2).
\]
Indeed the reciprocal sum is less than the number of marks minus two. Increasing an order or adding a mark cannot decrease \(\deg D_m\). At weight \(42\) these five degrees are respectively \(1,1,3,7,21\), all sufficient. For \((2,3,7)\) every lower positive weight has degree at most zero.

## Compatible reduced divisors

A compatible pair pulls back to one reduced divisor on \(W\), invariant
under both deck groups and hence under \(G\). Its naturally linearized
ideal descends along \(W\to\mathcal S\) to a reduced effective Cartier
divisor. Conversely, such a divisor pulls back to a compatible pair;
faithfully flat descent makes these operations inverse.

A reduced divisor on \(\mathcal S\) consists of \(a\ge0\) ordinary points
and a subset of its exceptional residual gerbes. Their respective
degrees are \(1\) and \(1/e_i\); enough ordinary points exist over the
algebraically closed field. Pullback to \(X\) multiplies degree by
\(n_X\). This proves the marking spectrum, the canonical-size criterion,
and the smallest positive degree \(1/\max(1,e_i)\).

## Zero shared one-forms

Put \(D_1=\lfloor\pi_*R/n\rfloor\). Since it is effective, vanishing
of \(H^0(B,\Omega_B(D_1))\) forces \(B=\mathbf P^1\) and
\(\deg D_1\le1\). Wild inertia has
\(\delta\ge(e-1)+(|I_1|-1)\ge e\), strictly in odd characteristic. Thus at most one mark is wild. In the tame case the same five signatures give \(h/n_X\ge1/42\).

With one wild point, put \(c=\delta-e\) and let \(m_1,\ldots,m_t\)
be the tame orders. Then
\[
 h/n_X=t-1+c/e-\sum_j1/m_j.
\]
Positivity forces \(t\ge1\). In characteristic two all tame orders are at least three. In odd characteristic \(c>0\). For \(t\ge3\) the right side exceeds
\(1/2\). For \(t=2\) outside \((2,2)\) it exceeds \(1/6\).
In the \((2,2)\) case, \(h=(n_X/e)c\), so \(c\mid h\), while
\(c=\sum_{i\ge1}(|I_i|-1)-1\equiv-1\pmod{p-1}\).

For a jointly minimal source, \(Z=W/(A\cap B_0)\), so
\(\deg(Z/Y)=[B_0:A\cap B_0]\le[G:A]=n_X\).
This transfers each atlas bound to that source degree.
