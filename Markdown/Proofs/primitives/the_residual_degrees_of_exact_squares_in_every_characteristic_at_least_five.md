# Proof by a flag of powers of a primitive

[Statement](../../Theorems/primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md). Use absolute Frobenius and write \(b=g-1\) on the current level. The bundle \(G=F_*\theta\) has the perfect symmetric pairing \(C(st)\) valued in the canonical line. Isotropic saturated lines \(N\subset G\) correspond to rational exact differentials up to multiplication by nonzero rational \(p\)-th powers. In fact a rational generator \(s\) gives \(s^2\). Conversely, for a rational frame \(\tau\) of \(\theta\), take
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

After an étale double if necessary, take \(P^2=V^{-1}\) by divisibility of the Jacobian. Then \(\theta=A P^p\) is a theta characteristic. Take a level with \(n>\deg P,\ n\ge0\). Use the nonnegative bound if \(\deg P<0\), and the definition of the infimum otherwise. The [flag movement theorem](moving_a_maximal_isotropic_flag_on_an_etale_level.md) applies to \(G\) and its evaluation \(F^*G\to\theta\), adjoint to the identity. It gives a maximal isotropic subbundle \(W\) with evaluation onto the first \((p-3)/2\) coefficients everywhere and with \(W P^{-1}\) generated independently at any \(N\) points of the final level. The sections give the required space in \(H^0(\theta P^{-p})\), since the coefficient maps are surjective on the fibres and all products are Cartier killed by isotropy.

At a general point even the first \((p-1)/2\) coefficients are free by the same Wronskian argument as in the flag theorem, applied to all of \(W\). Thus vanishing twice costs two conditions away from finitely many points. A general section has only simple zeros and avoids those exceptional points and any prescribed finite set. A second general section avoids its zeros. Using the rational frame for \(P=\mathcal O(-H)\) now gives the exact differential with specified poles.

For \(p\ge7\) the space separates points and tangents. For a generating pair, the first two coefficients of the ratio in an appropriate chart are free everywhere, and the third is free off finitely many points. Thus higher ramification costs two conditions at a general point and any ramification can be avoided at the exceptions. At two distinct points ramification with common value costs three conditions by independent interpolation. Since the points vary in dimension one and two, a general pencil has only simple branching. The inertia transpositions generate monodromy since the line has no nontrivial connected étale covers. Transitivity then gives the full symmetric group.

The simple zero divisor has degree \(b-p\deg P\) and equals the residual divisor of the square in a rational frame. Every rational ratio above the infimum thus occurs after clearing denominators. Use cyclic étale covers for the prime-to-\(p\) part. For powers of \(p\), first get positive \(p\)-rank by an [ordinary Prym](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md), then iterate cyclic étale \(p\)-covers.

## Uniform zero orders

After an étale cyclic cover of degree \(m\), choose \(A^m=\omega\) by divisibility of the Jacobian. Put \(V=A^{(2-m)/p}\). The strict bound gives a section \(s\) as above, and \(s^m\) is exact since stripping off the \(p\)-th power of \(s^{(m-2)/p}\) leaves the Cartier-killed \(s^2\). Conversely \(mD\) has residual divisor \(D\), giving the weak bound.

An elliptic curve admits an exact rational differential of divisor divisible by \(p\). In the supersingular case take an invariant differential. In the ordinary case multiply one by a function of divisor \(p(P)-p(O)\) for \(P\ne O\) of order \(p\). Its Cartier image, if nonzero, has divisor at least \((P)-(O)\), impossible by degree and nonprincipality. More generally, if \(C\) admits a nonzero rational exact differential \(\alpha\) with \(p\mid\operatorname{div}(\alpha)\) on a connected finite étale cover \(C'\to C\) (taking \(C'=C\) when \(g(C)=1\)) and \(v:Y\to C\) is finite separable with \(p\mid\operatorname{Diff}(v)\) from a connected finite étale level \(Y\to X\), let \(Z\) be any connected component of \(Y\times_C C'\). Then \(Z\to Y\to X\) is finite étale, the projection \(v':Z\to C'\) is finite separable with \(\operatorname{Diff}(v')=(Z\to Y)^*\operatorname{Diff}(v)\) divisible by \(p\), and \((v')^*\alpha\) is a nonzero exact differential on \(Z\) with \(\operatorname{div}((v')^*\alpha)=(v')^*\operatorname{div}(\alpha)+\operatorname{Diff}(v')\) divisible by \(p\), giving a Tango structure on \(Z\) (hence \(\delta_X=0\)). In particular, a cyclic cover \(Y\to E\) of an elliptic curve of degree \(m\equiv1\pmod p\) whose branch points all have tame index congruent to \(1\bmod p\) (for instance \(z^{p+1}=f\) with \(\operatorname{div}(f)=\sum_{i=1}^r P_i-\sum_{i=1}^r Q_i\) for \(2r\) distinct points summing equally in \(E\)) has \(p\mid\operatorname{Diff}(Y/E)\) and hence a Tango structure, sweeping out \(2r\)-dimensional moduli loci for every \(r\ge1\).

## Bolza, the Fermat quartic, and all Roquette curves in characteristic five

Both curves map to the line with uniform tame indices \(8,2,3\) over \(0,1,\infty\) and no other branch values. For Fermat, quotient the fourth-power pencil of type \((4,4,4)\) by the six permutations of the marks. For Bolza, quotient the hyperelliptic line by \(u\mapsto2u\) and \(u\mapsto(u+1)/(u-1)\). They have orders four and two with product of order three, so generate \(S_4\), whose proper quotients have no element of order four. Its quotient has type \((4,2,3)\) by Riemann–Hurwitz. The orbit with stabilizer four is precisely the six hyperelliptic marks \(\mathbf P^1(\mathbf F_5)\). Matching completions gives a common étale cover by normalized fibre product.

Now pull either diagram back along the degree-ten function \(N/C^3\) on the \(t\)-line, from [Vidūnas, equation (31)](https://arxiv.org/pdf/math/0310436#page=15). For \(a^2=-2\) take
\[
 N=4t(t-1)(3at+a+2)^8,\qquad
 C=3at^3+(1-2a)t^2+(2a-1)t+a-2 .
\]
Indeed \(C^3-N=(t^5+4t^3+4t^2+3)^2\). The cubic and quintic are squarefree and coprime by Euclidean division. The profiles \((8,1,1),(2^5),(3,3,3,1)\) exhaust the different. Thus each normalized component is étale over the original curve and has indices \(8,8,3\) over \(t=0,1,\infty\), unramified elsewhere. On it the exact form \(t(t-1)\,dt\) has orders \(15,15,-10\) there. This gives residual degree zero.

Finally, for any \(n\ge1\) in characteristic five, put \(d=(5^n-1)/4=1+5+\cdots+5^{n-1}\equiv1\pmod5\). By the [tame power morphisms of Roquette curves](../partners/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md), either \(R_{5^n}\) itself (for odd \(n\)) or its connected étale double \(t^2=x\) (for even \(n\)) admits a finite separable map \(v\) to Bolza \(B=R_5\) that is tamely ramified of index \(d\) over \(0\) and \(\infty\) and unramified elsewhere. Every local different exponent is \(0\) or \(d-1\equiv0\pmod5\), so \(5\mid\operatorname{Diff}(v)\). Pulling back the Bolza Tango structure just constructed yields an explicit Tango structure on a connected finite étale cover of \(R_{5^n}\), giving \(\delta_{R_{5^n}}=0\) (and hence \(\delta_{O_{63}}=0\) for the commensurable ordinary companion \(O_{63}\)).
