# Lifting on an intersection of kernels

[Statement](../../../Theorems/quotient_geometry/local_actions/finite_lifting_problems_on_the_common_kernel_of_all_ramified_maps.md)

For a ramified map replace its target by the largest étale intermediate to get a surjection on fundamental groups. The new genus is strictly smaller by Hurwitz. For targets of genus at least two there are only finitely many distinct maps up to target isomorphism by the [norm argument](../../jacobians/genus_loss_and_ramification_from_the_p_rank_of_pullbacks.md#uniformity-in-the-map). Combine the elliptic images and any abelian data into one quotient \(A\). An elliptic image or the full abelianization surjects onto \(\mathbf Z_\ell\) for every \(\ell\ne p\). This proves the reduction to the group formulation.

The hypotheses there persist on an open subgroup \(U\le\Pi\), with images as targets and joint kernel \(U\cap N\). Indeed the index of the image in each target is at most \([\Pi:U]\), and genus minus one multiplies by index. Every open subgroup of \(N\) occurs this way.

## Weak lifts

For every relevant prime \(r\) we have \(H^2(N,M)=0\) for all finite \(\mathbf F_r[N]\)-modules \(M\). Extend the action, with the same image, to an open \(U\supseteq N\) by choosing an open normal subgroup \(L\) of \(\Pi\) meeting \(N\) inside the action kernel and taking \(U=NL\). Cohomology on \(N\) is the direct limit over these neighborhoods by locally constant cochains. For \(r=p\) use \(p\)-cohomological dimension at most one. For \(r\ne p\) restrict from \(U\) to a smaller neighborhood \(U'\) of index divisible by \(r\), possible by the index condition. Group \(H^2\) injects naturally into étale \(H^2\) by the low-degree covering sequence, since every degree-one class upstairs dies after further finite étale pullback. By Poincaré duality restriction is dual to trace on degree-zero dual sections with Tate twist. The invariant spaces are the same since \(N\) already realizes the whole action, so this trace is multiplication by the index.

This suffices for weak lifts. Choose a minimal subgroup of \(H\) surjecting to \(G\). Its kernel is nilpotent, since the normalizer of each Sylow subgroup of the kernel already surjects by the Frattini argument. Lift successively through elementary abelian factors normal in the corresponding quotients. The obstructions in degree two vanish.

## Infinitely many degree-one classes

First take a simple \(\mathbf F_r[N]\)-module \(M\) with nontrivial action and extend to \(U\) as above. There is a quotient \(U/N\twoheadrightarrow\mathbf Z_\ell\) for some \(\ell\ne p\). Along its open levels \(U_j\) the dimensions \(h^1(U_j,M)\) grow without bound. For \(r=p\) use [positive leading coefficient](../../../Theorems/jacobians/p_rank_growth_in_every_abelian_tower_away_from_the_characteristic.md) after extending scalars. For \(r\ne p\) this follows from the Euler characteristic of an étale local system and growth of the genus. Restriction to \(N\) is injective by inflation-restriction since \(M^N=0\). For trivial coefficients and the abelian quotient alone the same argument works. The kernel of restriction then has bounded dimension since every closed subgroup of the finitely generated profinite abelian group \(A\) has bounded generator number.

For trivial coefficients with curve quotients present it suffices to ignore \(A\) first. Intersecting later with the abelian kernel costs at most this same bounded dimension by inflation-restriction. Write \(K_i\) for the curve kernels and \(L=\bigcap_i K_i\). Discard kernels containing another. With one kernel use the [genus drop](../../../Theorems/jacobians/genus_loss_and_ramification_from_the_p_rank_of_pullbacks.md) for \(r=p\). For \(r\ne p\), on corresponding covers of index \(d\) the difference of the two first cohomology dimensions is \(2d(g_C-g_{X_i})\). In both cases inflation-restriction gives infinitely many classes on \(L\).

Suppose at least two kernels remain. Fix \(\ell\ne p,r\). We claim there is an open \(U\supseteq L\) and a homomorphism
\[
           \psi:U/L\twoheadrightarrow\mathbf Z_\ell
\]
nonzero on each \((K_j\cap U)/L\). For each \(j\) choose \(i\ne j\). The image of \(K_j\) in \(\Pi_i\) is infinite. It is nontrivial and normal, and a finite nontrivial normal subgroup would form a direct product with a disjoint open normal subgroup. The product would have at least as many rational \(\ell\)-adic characters as the open subgroup, impossible by genus. Pull back a sufficiently small open normal subgroup of \(\Pi_i\) to \(U^{(j)}\). Its index \(d\) in \(\Pi\) is the index of the image in \(\Pi_i\), whereas the index of the image in \(\Pi_j\) is
\[
        d/[K_j:K_j\cap U^{(j)}].
\]
The denominator can be arbitrarily large. Thus the image in \(\Pi_i\) has larger genus than the image in \(\Pi_j\). Some rational \(\ell\)-adic character through the former is nonzero on \(K_j\cap U^{(j)}\). This persists on the intersection \(U\) of the finitely many neighborhoods. Take a linear combination outside finitely many proper subspaces and rescale.

On \(U/L\) take scalar characters \(\chi\) over \(\overline{\mathbf F}_r\) through \(\psi\) of increasing order \(\ell^j\). Eventually each is nontrivial on every one of the indicated normal subgroups. Then \(H^1(U/L,\chi)=0\). Indeed for any finite list of normal subgroups of trivial intersection with this property, the last subgroup commutes with the intersection \(D\) of the others. For \(x\) in the last subgroup with \(\chi(x)\ne1\), every cocycle satisfies
\[
      (\chi(x)-1)c(y)=(\chi(y)-1)c(x)\qquad(y\in D).
\]
Subtract a coboundary to kill the restriction to \(D\). If \(\chi\) is nontrivial there use inflation-restriction. Otherwise descend to the quotient by \(D\) and induct with the remaining subgroups. The one-subgroup hypothesis is impossible.

But \(H^1(U,\chi)\ne0\) for all large \(j\) by [finite character supports](../../../Theorems/jacobians/cohomology_of_all_finite_character_twists_at_finitely_many_primes.md) at \(r=p\), and by Euler characteristic otherwise. Thus \(H^1(L,\overline{\mathbf F}_r)\) contains infinitely many distinct character lines by restriction. These give infinite dimension over \(\mathbf F_r\) before scalar extension, since continuous cochains have finite image. This proves the claim for trivial simple modules too. Finally a simple submodule of an arbitrary nonzero finite module loses only finitely many classes in mapping to the cohomology of the module, by the degree-zero term of the long exact sequence.

## Nonabelian simple quotients away from \(p\)

For every nonabelian finite simple \(S\) of order prime to \(p\) there are infinitely many epimorphisms \(N\twoheadrightarrow S\). Take \(U\supset N\) of increasing index. For maps \(U\to S\) we can use the genus-\(a=g_U\) surface presentation by [prime-to-\(p\) specialization](https://stacks.math.columbia.edu/tag/0C0R). There are at least \(|S|^{2a-3}\) homomorphisms. Use two lists of \(\lfloor a/2\rfloor\) commutators with equal product, inverting and reversing one list and setting unused generators to one. Count equal products by Cauchy–Schwarz. Maps landing in proper subgroups are negligible, bounded by the sum of \(|T|^{2a}\) over proper \(T<S\).

An epimorphism killing \(N\) must kill one of the constituent kernels in \(U\), since otherwise their iterated commutator maps onto the perfect group \(S\). It cannot factor through the abelian quotient. The number through any one curve image of genus \(a_i\) is at most \(|S|^{2a_i}\), and \(a-a_i\) tends to infinity by strict genus loss. Thus unboundedly many epimorphisms restrict onto \(S\) from \(N\). Distinct ones for the same \(U\) stay distinct on \(N\), by normality and trivial centre.

## Proper lifts

We use one fact about open levels of high genus. Any fixed finite **split** problem with kernel of order prime to \(p\) has a proper solution there, uniformly in the initial epimorphism. Lift the smooth proper curve to characteristic zero and lift the given finite étale cover with it. For the profinite surface group the assertion holds in genus at least twice the cube of the order of the upper group by [Bary-Soroker, Stevenson and Zalesskii, Lemma 2.2](https://arxiv.org/pdf/1011.1419#page=2). On the subgroup of the lifted cover the solution maps into the prime-to-\(p\) kernel. Specialization on this subgroup is an isomorphism on maximal prime-to-\(p\) quotients, so the solution kills the entire specialization kernel and descends.

Under the index condition reduce a problem with \(p\)-solvable kernel to minimal normal kernels \(B\) by induction. For elementary abelian \(B\), change a weak lift by cocycles. Infinitely many lifts result. Any nonsurjective lift has image a complement since its intersection with \(B\) is normal and \(B\) is minimal. Only finitely many lifts can come from sections.

Otherwise \(B\) is a product of isomorphic nonabelian simple groups of order prime to \(p\). Take a weak lift with image \(G_0\) and solve instead the split problem \(B\rtimes G_0\to G_0\), using conjugation and composing with multiplication. The kernel \(B\) is still minimal normal since \(BG_0=H\). Extend \(N\twoheadrightarrow G_0\) to arbitrarily small open neighborhoods with the same image. Solve properly there by the preceding fact. The image of \(N\) is normal and projects onto \(G_0\). If it misses part of \(B\), its intersection with \(B\) is trivial, so it centralizes \(B\). The extension is therefore a direct product in these coordinates and minimality makes \(B\) simple. Choose an epimorphism of \(N\) to \(B\) independent of \(G_0\) by the preceding count. Indeed any failure of independence forces factorization through \(G_0\) by simplicity. This gives the desired proper solution.

For the additional split assertion with only \(A\), take many copies of the given split problem over the same \(G\). Extend to a high open level and solve the fibre product properly. The coordinate images \(H_i\) of \(N\) are normal in \(H\) and each projects onto \(G\). The product of \(H/H_i\) is a quotient of that level modulo \(N\), since the individual kernels of \(H\to G\) already surject onto the respective quotients. This abelian group has bounded generator number and the available primes are fixed. With enough copies some \(H_i=H\).

Finally all groups here are countably based since \(\Pi\) is finitely generated. In the class of finite \(p\)-solvable groups the proper lifting property characterizes the free pro-object of countably infinite rank. Indeed the free group on a sequence converging to one has the property by using spare generators. Alternately refining common finite quotients along countable neighborhood bases constructs an isomorphism of the two inverse limits.
