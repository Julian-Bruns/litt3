# Proof by trace and a comparison of total degrees

[Statement](../../Theorems/jacobians/etale_line_slopes_under_frobenius_and_tensor_products.md). We use the [positive filtration criterion](positive_line_filtrations_and_cohomology_on_the_etale_tower.md) throughout. Write \(H_{>t}E\) for the Harder–Narasimhan truncation with slopes strictly above \(t\).

## Comparing the two filtrations

One has
\[
                H_{>t+b}E\subseteq P_{>t}E\subseteq H_{>t}E .
\]
For the first inclusion twist down on a level by a line of normalized degree rational and just above \(t\). The minimum slope stays strictly above \(b\) in normalized units. Use [separable pullback of slopes](../quotient_geometry/slopes_and_subbundles_of_frobenius_algebra_representations_are_universal.md#separable-descent-facts) and the [strict quotient bound](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md). For the second, every line above \(t\) maps to zero in the quotient by \(H_{>t}\) on every level. This proves the ordinary slope inequalities.

## Counting jumps

For any bundle \(A\) of rank \(s>0\) the [line-map dimension bound](dimensions_and_maximal_lines_for_vector_bundles_on_curves.md) on large étale levels gives
\[
                   \deg A\le s\eta_1(A)+(s-1)b .
\]
Indeed on a level of degree \(n\) one can take line degree at least the floor of \(n(\deg A-(s-1)b)/s\). For \(s=1\) use the line itself. Apply this inequality to each successive quotient at a jump \(\lambda\). This quotient has no line above \(\lambda\) on any level because its inverse image would enlarge \(P_{>\lambda}\). Summing gives the upper bound. The lower bound follows from the ordinary slope inequalities. Lines and \(F_*^a\mathcal O\) give the extremes.

Under the strict inequality in the statement, \(db<2b\). If a nonzero proper bundle quotient had last jump at most \(T\), divide out its part strictly above \(T\) to obtain a nonzero quotient \(D\) with \(\eta_1(D)\le T\). Its nonzero kernel in \(E\) also has first jump at most \(T\). Applying the bound separately to these two bundles contradicts strictness.

For \(B_a\) use rank \(q-1\) and degree \((q-1)b\) by Riemann–Roch. Every rational line in it corresponds to a nonzero rational differential killed by iterated Cartier, modulo multiplication by \(q\)-th powers. Its saturation has divisor given by the floors of the orders divided by \(q\), by adjunction to the canonical line. This proves the formula and upper bound. At height one the lower bound follows from the line-map inequality. At \(T=2b/q\) the left side in the strict test is \(2b(1-1/q)\), as needed.

## Frobenius

The étale base change square for \(F^a\) is cartesian. Thus \(H^1_\infty(F_*^a E)\) is \(H^1_\infty(E)\) with the scalar change. The direct image of the positive part is therefore positive in the sense of the criterion. There can be no positive line in the remaining direct image on any level, by adjunction and the absence of such a line in \(E/P_{>0}E\). This proves the formula at zero. Twisting on a level by a line of arbitrary rational normalized degree and using the projection formula proves it at rational \(t\), hence at all thresholds by right continuity.

Apply the direct image formula to the successive factors
\(F_*^i B_1\) of \(D_a\), in order of increasing \(i\). Indeed \(D_j\subset D_a\) comes from the inclusion by \(p^{a-j}\)-th powers, and differentiation identifies \(D_1\) with \(B_1\) in a local parameter. The factors have single jumps \(\eta(B_1)/p^i\) in strictly decreasing order. For any threshold the initial factors above it give a filtration above it, and the remaining quotient has no line above it on any level by projection to the factors. This proves the claimed jumps. Finally \(F_*^{a-1}B_1\subset B_a\) by composition of Cartier operators, proving the improved lower bound for the Cartier kernel.

Pulling back a line filtration gives the second inclusion for pullback. For the other put
\[
 U=P_{>qt+2(q-1)b}(F^{a*}E),\qquad K=\omega_X .
\]
Apply the direct image formula to \(U K^{1-q}\). Its direct image is entirely above \(t\), so the map
\[
 F_*^a(U K^{1-q})\longrightarrow E\otimes F_*^a K^{1-q}
                                   \longrightarrow E
\]
lands in \(P_{>t}E\). The last arrow uses iterated Cartier on \(F_*^a K\) tensored with \(K^{-1}\). Generically this is the nonzero functional extracting the coefficient of order \(q-1\) in the power basis of a separating parameter. For any nonzero functional \(\ell\) on a field extension the pairing \((u,v)\mapsto\ell(uv)\) is nondegenerate. Applying the arrow to all scalar multiples of vectors of \(U\), then projecting modulo \(P_{>t}E\), proves the claimed inclusion generically and hence everywhere by saturation.

Taking ranks gives the pullback bounds. Applied successively they give monotonicity and boundedness of the normalized jumps. The comparison with ordinary slopes identifies their limits.

## Products

On a common level the tensor products of two subbundles filtered above \(t,u\) are filtered above \(t+u\), by the product filtration. Choose generic bases adapted to both flags. For any threshold \(c\), every basis tensor whose jumps sum to more than \(c\) lies in \(P_{>c}\), by choosing \(t,u\) just below the corresponding jumps. Counting gives the inequality. Apply this to Frobenius pullbacks, divide by \(q\) and pass to the limit. The resulting two lists have equal sum, since the sum of the limiting slopes is the degree and degrees obey the tensor product formula. Thus every entry agrees. Iteration and the pullback bounds prove the uniform estimate.

For the example use the direct image formula and [stability of the direct image of the trivial line](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md). After \(a\) pullbacks its diagonal filtration has lines \(K^i\), \(0\le i<q\), in descending degree. This remains a Harder–Narasimhan filtration after any more pullbacks. The last assertions follow.
