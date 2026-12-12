# Proof by a flag of powers of a primitive

[Statement](../../Theorems/cartier_and_spin/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md). Use absolute Frobenius and write \(b=g-1\) on the current level. The bundle \(G=F_*\theta\) has the perfect symmetric pairing \(C(st)\) valued in the canonical line. Isotropic saturated lines \(N\subset G\) correspond to rational exact differentials up to multiplication by nonzero rational \(p\)-th powers. In fact a rational generator \(s\) gives \(s^2\). Conversely, for a rational frame \(\tau\) of \(\theta\), take
\[
                     s=\tau(\alpha/\tau^2)^{(p+1)/2}.
\]
The two constructions are inverse modulo \(p\)-th powers. Saturation gives local generators of orders \(j_Q\), because dividing by a uniformizer on the twist subtracts \(p\) from the order. Thus
\[
                       p\deg N=b-\deg R_\alpha .
\]
The [isotropic line theorem](squares_killed_by_twisted_cartier_via_isotropic_line_subbundles.md) gives a line of nonnegative degree, hence \(\delta_X\le1\). Common refinements give invariance since these orders pull back unchanged. The zero case follows from the definition of a Tango structure.

## A maximal isotropic flag

Take such an \(N\) of degree \(n\ge0\). On an open cover use local generators \(s\) and regular primitives \(t\) with \(dt=s^2\). They exist by the Cartier criterion and removal of polar \(p\)-th powers. Under a change of generator, \(s\mapsto a^p s\) and \(t\mapsto a^{2p}t+c^p\).

Put \(m=(p-1)/2\). For \(0\le i<m\) saturate the span over \(p\)-th powers of
\[
                        s,\ st,\ldots,st^i
\]
in \(G\), obtaining \(U_{i+1}\). The change of generator is triangular and \(t\) separates. All products are Cartier killed since \(t^jdt\) is exact for \(0\le j\le p-3\).

The degree of the successive line is
\[
         d_{i+1}=(2i+1)n+
                  \sum_Q\left\lfloor\frac{(2i+1)j_Q+i}{p}\right\rfloor .
\]
Indeed the new generator modulo the preceding ones transforms by the \((2i+1)\)-st power of the transition of \(N\). At a point adjust the primitive by a local \(p\)-th power to start at order \(2j_Q+1\), which is prime to \(p\) by exactness. The listed orders are now distinct modulo \(p\). Dividing each by its maximal uniformizer power from the twist gives independent vectors in the fibre, accounting exactly for saturation. This proves the formula even at large orders.

In particular \(d_1=n\) and these degrees are nondecreasing. In the last one each floor is at most \(j_Q\), hence \(d_m\le(p-2)n+\deg R_\alpha=b-2n\).

## Removing fixed zeros

Given \(P\) as in the statement, take a level with a line \(N\) of degree \(n>\deg P,\ n\ge0\). Use the nonnegative bound if \(\deg P<0\), and the definition of the infimum otherwise. The [flag movement theorem](../jacobians/moving_a_maximal_isotropic_flag_on_an_etale_level.md) applies to \(G\) and its evaluation \(F^*G\to\theta\), adjoint to the identity. It gives a maximal isotropic subbundle \(V\) with everywhere surjective evaluation, with \(V P^{-1}\) generated on a further level.

Consequently the sections from \(V P^{-1}\) have no common zero as sections of \(\theta P^{-p}\). They separate first jets at a general point. Indeed two generators independent generically in \(V\) have ratio outside the field of \(p\)-th powers, so their Wronskian is nonzero. A general section has no double zero on this open set by dimension, and avoids the remaining finite set as well as any prescribed points. A second general section avoids the zeros of the first. All pairwise products in this space are Cartier killed. Taking the rational frame of \(P=\mathcal O(-H)\) proves the assertion on exact differentials by avoidance of \(H\).

Finally the degree of the simple zero divisor is \(b-p\deg P\). Every required rational ratio occurs after clearing denominators on a preliminary level. Arbitrary prime-to-\(p\) cyclic degrees are available. For powers of \(p\), first obtain positive \(p\)-rank by a cover with ordinary Prym as in [positive line pullback](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md), then iterate cyclic \(p\)-covers, retaining positive rank by Deuring–Shafarevich.
