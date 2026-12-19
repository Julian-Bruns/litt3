# Finite local actions transferred through an unmarked étale span

Let \(X\gets C\to Y\) be an actual finite étale span of smooth projective connected hyperbolic curves over an algebraically closed field. Suppose a finite group \(P\subset\operatorname{Aut}(Y)\) fixes \(y\in Y(k)\). For any \(c\in C\) over \(y\) there is a further connected smooth projective étale cover \(D\to C\) of degree at most \((\deg(C/Y))^{|P|-1}\) on which \(P\) acts faithfully fixing a point \(d\) above \(c\), with the original local action under the completion isomorphism. The action is compatible with \(D\to Y\). Write \(K=k(X)\subset k(D)\) using the actual first leg.

* If \(\bigcap_{s\in P}sK\ne k\), there is an effective orbifold atlas of \(X\) whose inertia at some point contains this full local action of \(P\), with its ramification filtration.
* For any nonidentity \(s\in P\), the joint image of the maps \(D\to X\) and \(D\xrightarrow{s}D\to X\) normalizes to an actual non-diagonal étale self-correspondence of \(X\). At the image of \(d\) its pointed branch has germ conjugate to \(s\).
* If \(X\) has genus two in characteristic five and \(s\) has order five with lower jump \(b\), the degree of this minimal self-correspondence over each copy of \(X\) is at least \((b+1)/4\). It is coreless whenever \(b+1>84000\). Already \(b>6\) forces \(\bigcap_{j=0}^4s^jK=k\).

[Proof](../../Proofs/towers/pointed_finite_actions_on_common_covers.md).

## Orbit size of a target through a fixed point

Let a finite group \(P\) act faithfully on a smooth connected projective curve \(D\) over an algebraically closed field, fixing \(d\). If a finite separable map \(f:D\to X\) to a smooth projective curve is unramified at \(d\), the stabilizer \(S\) of \(f^*k(X)\) in \(P\) embeds into \(\operatorname{Aut}(X,f(d))\), with the same action in completed local coordinates. The orbit of \(f\) up to postcomposition by target automorphisms has size \([P:S]\). If the pointed automorphism group has finite order \(a\), this orbit size is divisible by \(|P|/\gcd(|P|,a)\). The orbit preserves étaleness when \(f\) is étale. For the characteristic-five Bolza target its distinct members have distinct pulled-back canonical two-planes.

For Roquette curves \(R_q,R_Q\) in the same odd characteristic and of genus at least two, suppose \(D\to R_q\) carries the full affine action fixing \(d\) above infinity and is étale there. Let \(f:D\to R_Q\) intertwine the central involution with hyperelliptic inversion and be étale at \(d\). Send \(f(d)\) to infinity. In the completed quotient coordinate \(z=x_{R_q}\), write \(f^*x_{R_Q}=A z+C+O(z^{-1})\). The orbit of its first two Laurent coefficients, modulo affine changes of \(x_{R_Q}\) over \(\mathbf F_Q\), has size
\[
\frac{q(q-1)}{|A\mathbf F_q\cap\mathbf F_Q|\,m},\qquad
m=
\begin{cases}
|\mathbf F_q^\times\cap\mathbf F_Q^\times|,& C\in A\mathbf F_q+\mathbf F_Q,\\
1,& C\notin A\mathbf F_q+\mathbf F_Q.
\end{cases}
\]
For \(q=125,Q=5\) the four possible sizes are \(775,3100,3875,15500\). This bounds the number of distinct maps in the orbit from below using only two coefficients.

If a tame element stabilizes the Bolza field and acts by \(z\mapsto \lambda z\) after centering \(z\) and the target abscissa, the coefficient at \(z^{-j}\) vanishes whenever \(\lambda^{j+1}\ne1\). If a translation of order five stabilizes the Bolza field, normalize the two translations to be by one. The difference of the two abscissas descends to its source quotient and is regular at every translation-fixed point. At each such point the two abscissas have the same leading pole coefficient.

On any full affine refinement with \(q=5^a\) and \(a\) odd, a Bolza map sending the affine point outside the Weierstrass locus has pencil stabilizer of order dividing two.

## Pointed groups on a genus-two tower

By the [compactness criterion](cored_orbifold_bridge.md) and [dichotomy](one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md), a finite pointed group that cannot act on a Galois level together with the deck transformations generates coreless self-correspondences of unbounded degree at fixed monodromy primes.

For \(X\) of genus two in characteristic five this applies to any pointed group of order \(25\) all of whose nonidentity elements have lower break two, or to a pointed subgroup of order \(31\). The genus-two inertia classification excludes both from a finite Galois étale level. In particular, for any actual common span of a genus-two curve with \(R_q:y^2=x^q-x,\ q=5^a\), the transferred subgroups of order \(25\) of translations at infinity (when \(a\ge2\)) and the pointed scaling subgroup of order \(31\) (when \(3\mid a\)) each generate such unbounded coreless families together with the deck group of the genus-two tower. This includes \(R_{125}\) and Bolza.
