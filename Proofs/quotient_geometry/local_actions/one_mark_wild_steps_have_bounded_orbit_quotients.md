# Proof using fixed-sheet counts and the primitive-group normalizer

Write \(a=(Q-3)/2\). The [wild symmetry theorem](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_symmetry_controls_every_large_step.md) gives \(d\mid4\), \(dN\ge Q/18\), and \(e<180\), with \(dNe=20a\). It makes the first coarse map a Galois quotient and descends the involution \(\iota\) on both intermediate curves. All \(Q+1\) Weierstrass points of \(R_Q\) occur over the unramified value zero of the normalized coarse map to \(\mathcal D\). The deck group of order \(d\) preserves the Weierstrass set and acts freely on it. Thus \(d\mid Q+1\) and \(d\le2\), since \(Q+1\equiv2\pmod4\).

## Counting the pointwise fixed fibres

Let \(j\) count the \(\mathcal T\)-fibres over \(|\mathcal S_0|\) above zero that are pointwise fixed by the descended involution. Each contains \(N\) fixed points. Every point of \(R_Q\) with fixed image in \(\mathcal T\) is fixed by \(\iota g\) for some deck element \(g\). If \(g\ne1\), then \(\iota g\) acts nontrivially on the abscissa line, since the deck group omits \(\iota\). It fixes at most four points on \(R_Q\), those above its at most two fixed abscissae. Consequently
\[
 \frac{10j(Q-3)}{e}=jdN\le Q+1+4(d-1).
\]
As \(e\) is bounded, this gives \(10j\le e\) for all sufficiently large \(Q\).

If \(10\nmid e\), then \(j\le(e-1)/10\). The Weierstrass points have \((Q+1)/d\) distinct fixed images in \(\mathcal T\), so the total number of fixed points in the remaining fibres is at least
\[
 \frac{Q+1}{d}-jN
 \ \ge\ \frac{Q-3}{de}+\frac4d.
\]
Among at most \(e\) fibres, one contains more than \(N/(10e)\) fixed sheets. Its permutation is nonidentity by the choice of the remaining fibres, and it fixes its base point because it has a fixed sheet. This uses only the counts in an unramified fibre and the bounded error in the count of fixed images.

## Natural monodromy without a genus hypothesis

Assume \(5\nmid e\). By [the large-step theorem](../../../Theorems/quotient_geometry/local_actions/large_roquette_atlas_steps_are_almost_simple.md), geometric monodromy \(G\) is almost simple and each off-diagonal subdegree exceeds \(N/180\). The permutation \(\tau\) on the fibre just found normalizes \(G\) by the [pointed fibre argument](../../../Theorems/quotient_geometry/local_actions/equivariant_fibres_exclude_projective_roquette_monodromy.md). The group \(\langle G,\tau\rangle\) is almost simple with the same socle \(T\). Indeed, \(T\) is characteristic in \(G\) and transitive in the action. Its centralizer in the symmetric group is semiregular, so if nontrivial it would be transitive by primitivity of \(G\). This would make \(T\) regular, which is impossible for a transitive nonabelian simple socle of an almost simple primitive group. Hence the normalizer of \(T\) embeds in \(\operatorname{Aut}(T)\).

An alternating socle acts naturally by the large-step theorem, and the sporadic actions have bounded degree. For Lie-type socles other than \(\operatorname{PSL}_2(s)\), the [Liebeck–Saxl fixed-point-ratio theorem](https://seis.bristol.ac.uk/~tb13602/docs/burness_proceedings_3.pdf#page=10) applied to \(\tau\) bounds the group field size \(s\), since \(\operatorname{fpr}(\tau)>1/1800\). Its three exceptional socles have bounded order. With bounded \(s\), only unbounded rank could yield arbitrarily large degrees. The steps in the [short incidence and bounded field arguments](large_roquette_steps_have_projective_or_natural_monodromy.md#short-incidence-suborbits) use the subdegree bound, the unbounded-rank standard actions, and the equation \(N=c(5^n-3)/2\), with \(c=20/(de)\) in a fixed finite set. They exclude every such sequence without using the genus of the base.

For \(T=\operatorname{PSL}_2(s)\), use the [almost simple maximal-subgroup list, Proposition 4.2](https://seis.bristol.ac.uk/~tb13602/docs/BHall_final.pdf#page=11). With \(H=G_x\) and \(L=H\cap T\), the subdegree bound gives \(|H|>N/180\), and \(N=|T|/|L|\). Since \([G:T]\le 2\log_2(s)\), this implies \(|L|^2>|T|/(360\log_2(s))\). It excludes torus normalizers, bounded-order subgroups, and subfield groups of extension degree at least three, whose orders are \(O(s)\). A quadratic subfield group has degree \(P(w)\) or \(P(w)/2\) for \(P(w)=w(w^2+1)\), with \(s=w^2\). The [shifted polynomial test](bounded_lie_rank_limits_roquette_atlas_monodromy.md#the-shifted-polynomial-test) excludes these degrees. The Borel action is the projective-line action, where the [normalizer involution bound](../../../Theorems/quotient_geometry/local_actions/equivariant_fibres_exclude_projective_roquette_monodromy.md) forces \(s\) bounded. This proves natural monodromy.

## Factoring the norms

In the prime-to-five case, the natural simple socle has minimal faithful degree \(N\). If \(5\mid e\), the period hypothesis gives rationality of \(|\mathcal S_0|\) by the wild symmetry theorem. The same minimal degree property then follows from the natural or projective classification cited there. Since \(N\ge Q/(18d)\ge Q/36>M\), the [orbit quotient argument](component_norms_factor_through_small_tame_atlases.md#independence-over-the-large-step) applies to each component \(Y_0\) of \(Y\times_{\mathcal D}\mathcal S_0\). It uses the simple socle and the degree bound \(\deg(Y_0/\mathcal S_0)\le M\).

For each component it produces an intermediate orbicurve \(\mathcal A_0\to\mathcal S_0\) of degree \(b\mid d\). After pulling \(Y_0\) back to \(\mathcal A_0\) and choosing the associated connected component, the product with \(R_Q\) over \(\mathcal A_0\) is connected and gives the original component. The product and the intermediate pullbacks give the two representable finite étale legs to \(R_Q\) and \(Y\). The norm factors through \(J|\mathcal A_0|\) by the two Cartesian norm identities in the orbit quotient argument. The canonical degree \(eb/10<18b\) gives \(g(|\mathcal A_0|)<1+9b\le19\).

If \(5\mid e\), the coarse map \(R_Q\to|\mathcal A_0|\) has degree \(20a/(eb)\) prime to five because \(5\nmid a\). Its Jacobian splits off at five by pullback and norm. The [Roquette period](../../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) forces the coarse genus to be zero. A compatible common source factors finite étale through a connected component of the endpoint product. Its mixed norm multiplies the component norm by its degree over that component.

[Statement](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_steps_have_bounded_orbit_quotients.md)
