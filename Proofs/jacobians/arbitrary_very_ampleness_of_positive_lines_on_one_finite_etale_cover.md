# Proof by retaining the invariant sections at the last cyclic step

[Statement](../../Theorems/jacobians/arbitrary_very_ampleness_of_positive_lines_on_one_finite_etale_cover.md). We first make every pullback of a positive line very ample. Start with the [uniform generation cover](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) \(U\to X\). Increase the level if needed so \(m=g_U\ge3\) is prime to the characteristic, as in that construction. In particular one can first obtain positive \(p\)-rank by an ordinary Prym and then take an étale degree-\(p\) cover. Generation of the original lines persists.

Let \(i:U\hookrightarrow J\) be an Abel embedding, \(H\) a symmetric principal theta line, and \(A^m=i^*H\). Pull back \([m]\) along \(i\), with projections \(\pi:W\to U,\ j:W\to J\), taking a connected component. The map \(j\) is a closed immersion by base change. The line
\[
                T=\pi^*A\otimes j^*H^{-m}
\]
has order dividing \(m\). Put \(d=[U:X]\) and take the connected cyclic trivializing cover \(w:V\to W\) of \(T^d\) of degree its exact order. Under its deck group the chosen trivialization transforms by a faithful character.

Every degree-one line from \(X\) on \(W\) has the form
\[
             j^*(H^{md}\otimes[m]^*P')\otimes T^d.
\]
Here we used \(i^*:\operatorname{Pic}^0 J\simeq\operatorname{Pic}^0 U\). The first factor is very ample since every degree-zero twist of this theta power is a translate and \(md\ge3\).

On \(V\) use two spaces of sections of the pullback of each degree-one line. The first comes from that very ample factor by the trivialization. It separates tangent vectors since \(w\) is étale, and separates all points mapping to distinct points of \(W\). It has no base points and transforms through a faithful scalar character. The second space comes from \(U\), is invariant and also has no base points. Together they distinguish any two points in a common fibre of \(w\), by comparing one nonzero value from each space. This proves very ampleness. Any higher degree line on \(X\) is a product of a degree-one line and another positive line, whose pullback is generated.

## Higher jets and filtrations

First take a connected cyclic étale cover of degree divisible by some integer \(n\ge r\) prime to the characteristic. On it each positive line from \(X\) has a positive \(n\)-th root by divisibility of the Jacobian. Apply the uniform very ampleness just proved to all these roots. Powers of exponent \(n\) of very ample lines restrict surjectively to every subscheme of length at most \(n+1\). For example take an affine chart of the embedding containing the subscheme. Polynomials of degree at most \(i\) on it grow in dimension at every step until the full coordinate ring of the subscheme is reached, since equality at one step gives stability under all coordinates. Homogenize on that chart.

For the bundle assertion first take a connected étale cover of degree at least two. Twist every pulled back bundle down by the same degree-one line \(B\) there. Every quotient line of the given filtration is still positive. Iterate the [uniform positive-line theorem](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) as many times as the rank bound. At each step lift generators of the already generated quotient through the next positive subline by killing its first cohomology on pullback. The subline itself becomes generated at that same step. Then make the pullback of \(B\) separate the requested subschemes on a further cover. Products with generating sections give the result, since taking sections is exact on a finite subscheme.

For the avoidance assertion include the characteristic in the prescribed set. Choose all auxiliary cyclic degrees for taking roots or raising degrees outside that set. Use the [iterable Galois construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#avoiding-prescribed-quotients) through generation and genus adjustment, so \(m\) is prime to the set. The last two steps have orders prime to the set even in the relative Galois closure. Only use that closure to check the group property. Keep the actual last level \(V\) for separation.
