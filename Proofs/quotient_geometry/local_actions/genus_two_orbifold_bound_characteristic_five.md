# Proof of the sharp genus-two atlas bound

[Statement](../../../Theorems/quotient_geometry/local_actions/genus_two_orbifold_bound_characteristic_five.md).

Write \(n=\deg(X/\mathcal S)\), \(B\) for the coarse space, and \(e_i,\delta_i\) for the full inertia order and different at its stacky points. The local étale chart of a stacky point pulls back to copies of a strictly henselian disc. Since \(X\) is a scheme, the inertia acts freely on those copies. The coarse map is separable of degree \(n\), with \(n/e_i\) points of identical completed extension over that point. Riemann–Hurwitz gives
\[
2=n\left(2g(B)-2+\sum_i\delta_i/e_i\right).
\]
If \(g(B)\ge2\) this gives \(n=1\). If \(g(B)=1\), some stacky point contributes at least \(1/2\), so \(n\le4\). Assume \(B=\mathbf P^1\).

## The tame numerical list

A tame hyperbolic signature has positive orbifold canonical degree at least \(1/42\) by the triangle-signature inequality, so \(n\le84\). There are at least three marks by positivity. Seven or more would contribute at least \(7/2\) before subtracting the coarse canonical term two, giving \(2\ge3n/2\) and contradicting \(n\ge2\). For each \(2\le n\le84\), take the sorted tuples of length three through six from the divisors \(e\ge2\) of \(n\) with \(5\nmid e\). Keeping precisely the solutions of
\[
\sum_i(n-n/e_i)=2n+2
\]
gives the eight signatures with four or more marks and the sixteen triangles in the statement.

## The wild numerical list

At a wild point put \(Q=|I_1|\), \(m=e/Q\), and \(\epsilon=\sum_{j\ge1}(|I_j|-1)\). Then \(\delta=e-1+\epsilon\), \(4\mid\epsilon\), and \(m\mid\epsilon\) by the [tame-character and Swan lemma](../../../Theorems/quotient_geometry/local_actions/ramification_constraints.md). In particular \(\delta-e\ge3\). If two wild points existed, put them at zero and infinity. The nonzero pullback of \(dz/z\) would be holomorphic and have a zero of order at least three above either point, whereas a genus-two canonical divisor has degree two. Hence there is exactly one wild point in the remaining cases.

### One branch point

Let \(r=n/e\). The genus equation gives \(2=r(\delta-2e)\), so \(r=1\) or \(2\). Write \(s=2/r\). We have \(\epsilon=mQ+s+1\). Thus \(m\mid s+1\) and \(m+s+1\equiv0\pmod4\), using \(Q\equiv1\pmod4\).

If \(r=1\), these two restrictions force \(m=1\) and \(\epsilon=Q+3\). Let \(b\) denote the first positive lower break. First-break Swan divisibility gives \(5\mid\epsilon-b(Q-1)\), so \(b\equiv2\pmod5\). The initial \(b\) levels contribute \(b(Q-1)\le\epsilon\). Hence \(2(Q-1)\le Q+3\) and \(Q=5\). If \(r=2\), the restrictions instead give \(m=2,\ \epsilon=2Q+2\) and \(b\equiv3\pmod5\). Now \(3(Q-1)\le2Q+2\) gives \(Q=5\) again. The two degree and inertia pairs follow.

### At least one additional tame branch point

If \(\delta/e\ge2\), a tame point contributes at least \(1/2\), so \(n\le4\), contrary to \(5\mid n\). Assume \(1<\delta/e<2\). Three or more tame points give \(n<4\), also impossible. Two tame points with orders other than \((2,2)\) contribute at least \(1/2+2/3\), so \(n<12\). Then \(n=5\) or \(10\), whose only possible nontrivial prime-to-five divisor is two. For \((2,2)\) the equation reads \(2=(n/e)(\epsilon-1)\), impossible since \(\epsilon-1\ge3\).

It remains to consider one tame point. For weak wild inertia the [weak two-point bound](support/weak_two_point_orbifolds_power_of_two_euler.md) with \(2g-2=2\) gives \(Q\le7\), hence \(Q=5\). In its degree formula \(D\mid2,\ c\mid4,\ a=(5c+D)/3\le7,\ ct\le4\). Thus \(n=(2/D)aQct\le280\).

For nonweak inertia take any connected degree-eight cyclic étale cover \(U\to X\), using an order-eight line bundle on \(X\). Its genus is nine. The composite \(U\to\mathcal S\) has the same local signature and degree \(8n\). Apply the [two-point nonweak signature calculation, §§2–5](support/two_point_nonweak_orbifold_local_reduction.md). Its hypotheses in these sections are precisely a genus-nine étale atlas, a rational coarse curve with the two specified points, and nonweak wild inertia. The finite rows in (6), (11) and the \(Q=5\) subcase of (12) have degree at most 336000. In the only remaining family (12)–(13) the wild fiber of the genus-nine atlas has exactly \(da=2\) points. The wild fiber of \(U\) has eight times as many geometric points as the wild fiber of \(X\), excluding that family. This proves \(8n\le336000\). Neither this calculation nor the one-point argument assumes an ordinary atlas.

The same rows leave \(Q=5\) or exactly the two signatures of order-\(125\) wild subgroup, with \(I_2=\cdots=I_6\) of order five. For \(Q=5\) let \(e=5t\) and let \(m\ge2\) now denote the order at the tame point. The tame action on the single nontrivial graded wild quotient gives \(t\mid4b\), and the cyclic break \(b\) is prime to five. By the rows above and weak ramification, \(b\in\{1,2,3,4,6\}\). With \(r=n/(5t)\), Hurwitz gives
\[
(4b-1)r-2=5tr/m .
\]
Therefore \(m\le5t/(4b-3)\) and \(r=2m/(m(4b-1)-5t)\). For each such \(b\) and divisor \(t\mid4b\), keep the \(m\) prime to five in this range for which \(r\) is a positive integer and \(m\mid5tr\). This gives the twelve two-point cyclic signatures in the statement.

## Attainment and the cored consequences

The [free order-nine action on the Hermitian sextic](../../../Theorems/examples/hermitian_genus_two_test.md) gives a genus-two curve \(X=H/A\), where \(A\subset\operatorname{PSU}_3(5)\subset\operatorname{PGU}_3(5)\). As \(|\operatorname{PGU}_3(5)|=5^3(5^3+1)(5^2-1)=378000\), the representable étale atlas \(H/A\to[H/\operatorname{PGU}_3(5)]\) has degree 42000.

The largest lower break in the census is six. Lower numbering on an actual subgroup is obtained by intersection, giving the bound on individual elements. On the Hermitian curve in affine coordinates \(v^5+v=u^6\), translation \(v\mapsto v+c\) for nonzero \(c^5+c=0\) lies in the projective unitary group. At infinity \(u/v\) is a uniformizer, with \(v_\infty(u)=-5,\ v_\infty(v)=-6\). The change in this uniformizer has valuation seven, giving break six.

Use the [cored-span bridge](../../../Theorems/quotient_geometry/cored_orbifold_bridge.md) only for a span with a core. It supplies a common effective orbifold. If the other endpoint \(T\) has genus \(h\), equality of the orbifold canonical degree gives \(\deg(T/\mathcal S)=(h-1)\deg(X/\mathcal S)\). With either endpoint fixed, apply [bounded-atlas partner finiteness](../../../Theorems/quotient_geometry/bounded_atlas_partner_finiteness.md) to the resulting uniform bound for its own atlas degree.
