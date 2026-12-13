# Proof by intersecting the preimages of a perfect group

[Statement](../../../Theorems/quotient_geometry/local_actions/every_separating_family_of_normal_subgroups_is_cofinal.md).

Let \(\rho:G\to J\) be a finite quotient of a profinite group and \(M\le J\) a perfect subgroup. If closed subnormal subgroups \(L_i\) of \(G\) all have images containing \(M\), then
\[
                       \rho\big(\bigcap_i L_i\big)\supseteq M.
\]
Indeed, for two subnormal chains \(G=A_0\ge\cdots\ge A_s\) and \(G=B_0\ge\cdots\ge B_t\), induct on \(i+j\) using
\[
 [A_{i-1}\cap B_j,A_i\cap B_{j-1}]\ \subseteq\ A_i\cap B_j.
\]
The commutator on the left maps onto a subgroup containing \([M,M]=M\). Finite intersections are still subnormal by intersecting chains. For an arbitrary intersection apply compactness in each fibre over \(M\). The normal case of this argument also occurs in [Goel's coherent lifts, lines 34–64](https://github.com/david44hello/paper_cohomological-k-consistency-group-csps/blob/0c14b794879040bb7c07c5f2f6f4d0f4b4a87efa/lean/CosetCSP/Proofs/CoherentLifts.lean#L34-L64).

Fix a proper open characteristic subgroup \(W\) of \(\Pi\). Put \(D=\Pi/W\) and take a [wreath quotient](wreath_quotients_detect_normal_subgroups_of_geometric_deck_groups.md) \(\rho:\Pi\to J\le A^D\rtimes D\) above it, with \(M=S^D\le J\) a product of nonabelian simple groups. Any closed subnormal \(L\not\subseteq W\) has \(\rho(L)\supseteq M\). In fact fix \(x\in L\setminus W\). Its image moves every coordinate by regularity. At each step down the subnormal chain, if the upper image contains \(M\), the lower image contains \([M,\rho(x)]\) and is normalized by \(M\). Its intersection with \(M\) projects nontrivially to every factor, so contains them all. The preceding intersection argument shows that **all** these \(L\) contain a common nontrivial characteristic subgroup, their intersection.

Open characteristic subgroups are cofinal by finite generation. Thus the assertion for kernels follows by choosing \(W\) inside the kernel of any finite quotient that fails to factor through any individual image. The other direction uses residual finiteness. This also supplies \(K\) for any given \(D\).

For the bounded-index assertion take an open characteristic \(P\) contained in every subgroup of index at most \(h\), and put \(r=[\Pi:P]\). If no \(L_i\) lies inside a given open neighborhood \(U\) of \(1\), then no \(L_i\cap P\) lies inside a sufficiently small characteristic open \(W'\) of \(P\). Indeed \(\{x^r:x\in\Pi\setminus U\}\) is compact in \(P\) and omits \(1\) by [torsion-freeness](prime_power_groups_fix_one_point_on_etale_towers.md). Choose \(W'\) disjoint from it. Now \(L_i\cap P\) is subnormal in \(P\). Apply the result there, since \(P\) too is the fundamental group of a hyperbolic curve. The subgroup obtained is characteristic in \(\Pi\).

Finally the image of \(f_*\) is open. Every open subgroup containing it gives a connected étale level to which \(f\) lifts, hence has index at most \(\deg f\). Write \(X'\to X\) for the level of that image. If \(f\) ramifies, the separable map \(C\to X'\) has degree at least two, so \(g_{X'}<g\) by Hurwitz. The mod-\(\ell\) abelianization of \(\pi_1(X')\) has dimension \(2g_{X'}\), too small to surject onto \(D=H_1(C,\mathbf F_\ell)\). If \(f\) is étale, \(f_*\) is injective.
