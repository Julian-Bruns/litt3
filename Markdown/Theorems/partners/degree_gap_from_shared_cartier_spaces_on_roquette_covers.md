# A degree gap for maps with the same Cartier space on Roquette levels

Fix \(p\ge5\), \(b=(p-1)/2\) and \(w=1-1/b\). Let \(X_q,X_r\) be hyperelliptic doubles with \(q+1,r+1\) branch points satisfying the [branch recognition hypothesis](cartier_zero_orders_recognize_roquette_branch_points.md), allowing missing and extra marks. The full comparison sets \(x=\phi(x)^p\) give the original case with \(q=p\deg\phi\), including \(R_q:y^2=x^q-x\) for powers of \(p\). Let \(f:V\to X_q\) be connected finite étale of degree \(j\), and suppose \(h:V\to X_r\) is finite separating. If the pullbacks of the two regular Cartier kernels span the same space over \(k(V)^p\), then
\[
 (r-3+w(r+1))\deg h\ \le\ j(q-3+w(q+1)).
\]
See also the [projective test for equality of rational spaces](../equations/primitive_powers_and_projective_changes_of_parameter_for_cartier_spaces.md). Each space has dimension \(b\), so one containment suffices. There is an exact signed rule including wild points. At an endpoint point \(x\) let
\[
  \sigma(x)=e_x(-1)^{[\,\text{abscissa of }x\in S\,]}\in\{1,-1,2,-2\},
\]
where \(e_x\) is the local degree of the double and \(S\) its comparison set. For the index and different of \(h\) at \(P\),
\[
 \sigma(f(P))\equiv 1+\delta_h+e_h(\sigma(h(P))-1)\pmod p .
\]
Thus at tame points the ratio of the two labels gives \(e_h\bmod p\) **with its sign**. For a full comparison set the labels are \(-2\) at marks and \(1\) elsewhere.

There is also a weighted degree inequality sensitive to missing and extra marks. Put \(c(x)\in\{1,\ldots,p-1\}\) equal to the inverse of \(\sigma(x)\) modulo \(p\), and set
\[
       D(X)=2g_X-2+\sum_x(1-1/c(x)).
\]
Then \((\deg h)D(X_r)\le jD(X_q)\), recovering the displayed bound on full sets.

For full comparison sets the Wronskian divisors modulo \(p\) have residue \(\binom b2\) on every Weierstrass point and zero elsewhere on the endpoints. For two étale legs use the [cross rank bound](../equations/local_orders_bound_cartier_pairings_and_exclude_additive_solutions_on_hyperelliptic_levels.md). On a direct separating map \(X_q\to X_r\) containment is automatic, so the degree bound is unconditional there. At \(p=r=5\) it reads \(10\deg h\le j(3q-5)\); for \(q=125,j=1\) it gives 37 instead of the degree 61 required for étaleness.

If \(\mathbf F_r\subsetneq\mathbf F_q\), the normalized fibre product on the same \(x\)-line is already a degree-two étale cover of \(R_q\) where the two Cartier spaces are transverse. Together they span the full \((p-1)\)-dimensional space of exact rational differentials over \(p\)-th powers. Its degree-two projection to \(R_r\) ramifies. Thus transversality is attainable on the first double and the degree gap uses the actual second map.

**Weierstrass zeros in arbitrary odd characteristic.** For \(q=p^a\) odd, \(g=(q-1)/2\ge2\), every nonzero Cartier-killed regular differential on \(R_q\) vanishes at most at
\[
 \frac{(p-2)q/p-1}{2}
\]
distinct Weierstrass points, including infinity. In characteristic five, every zero of exact order two is a Weierstrass point. Therefore, for every separating map from \(B_{5^a}\) to any elliptic curve, ramification with different exponent other than two contributes at least \(2(5^{a-1}-1)\) to the total different. In particular for \(a>1\) no such map can have only tame index-three ramification, regardless of degree or number of branch values. At \(q=125\) the bound is 37 triple points and at least 48 remaining units of different. In characteristic three, every coefficient of the elliptic different divisor is divisible by three.

[Proof](../../Proofs/partners/degree_gap_from_shared_cartier_spaces_on_roquette_covers.md).
