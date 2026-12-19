# Proof of the dichotomy

[Statement](../../Theorems/towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md)

Use the [description by double cosets](cored_orbifold_bridge.md). An image is a double coset \(UaV\). It has a core exactly when \(U\) and \(aVa^{-1}\) generate a compact group.

Two estimates do different jobs. The [degree bound at fixed primes](bounded_prime_support_bounds_the_degree_of_an_orbifold_atlas.md) controls every diagram built from a finite set of maps. The [bound on one wild fibre](uniform_bounds_at_the_wild_fibre_of_large_orbifold_atlases.md) rules out an infinite increasing union of compact open groups, where the primes could change.

## Starting with one diagram

Put the two endpoint fields in \(M\) using the supplied maps. Let \(A=\langle U,V\rangle\). Use the bipartite graph
\[
        A/U\ \longleftarrow\ A/(U\cap V)\ \longrightarrow\ A/V .
\]
It is connected since the vertex groups generate \(A\). At each vertex the stabilizer acts on incident edges by the monodromy of the corresponding normalized leg. Its primes thus belong to the input set \(S\), since normalization only takes a quotient of the sheet action.

Let \(N\) be the kernel on the graph. Every finite quotient of \(U/N\) and \(V/N\) uses only primes in \(S\). Indeed the kernels fixing successive balls have quotients in products of the local permutation groups on the boundary. Their intersection is \(N\), so compactness gives the assertion.

If \(A\) is compact, consider the action on \(A/U\). Modulo its kernel this is the Galois closure group of the atlas from \(X\) to the quotient by \(A\). Its point stabilizer is a finite quotient of \(U/N\). The atlas bound gives
\[
              [A:U]\le D(g_X,p,S),\qquad [A:V]\le D(g_Y,p,S).
\]
Since \([U:U\cap V]\le[A:V]\) and conversely with \(U,V\) exchanged, this bounds both degrees. Only finitely many images have those bounds.

The coarse core has genus at most \(\min(g_X,g_Y)\) by separability. Riemann–Roch supplies a nonconstant function on it with pole divisor of degree at most one more than its genus. Pulling back gives the two asserted degree bounds.

One may also test without searching for functions. Start with the normalization of the joint image and alternately take Galois closures over the endpoints. All steps are étale. In the compact case they stay in \(M^N\), of degree over the core at most \([A:U]![A:V]!\) by the two vertex actions. Exceeding that bound over an endpoint excludes a core. Stabilizing over both proves a core since the two deck groups then act on one hyperbolic curve with finite automorphism group. A bounded increasing chain stabilizes.

If \(A\) is noncompact it contains infinitely many double cosets, each compact. Every \(UaV\) occurs on a path from \(U\) to \(aV\). Translate the original normalized diagram along each edge. Intersecting the vertex stabilizers gives a common field level with matching maps at shared vertices. Its field is the compositum of the edge fields, so it realizes a component of the alternating product. One can start instead with the original source by taking a component above it. The outer joint image gives \(UaV\). Both monodromy orders still use only \(S\) since \(N\) fixes all vertices. By the compact case only finitely many images have a core.

## A larger ambient group

For arbitrary compactly generated \(A\) containing \(U,V\), join the base vertex of \(A/(U\cap V)\) to its images by a compact symmetric generating set and translate the edges. This connected graph has finite valence by compactness. With \(N\) its kernel, the same ball argument bounds the primes in finite quotients of \((U\cap V)/N\) by the valence. Passing to \(U/N,V/N\) adds only the primes in their finite indices over that subgroup. Thus a single finite prime set works throughout \(U\backslash A/V\).

For compact \(U\le K\le A\), the kernel of \(K\) on \(K/U\) contains \(N\). The atlas bound again bounds \([K:U]\). Now apply the [count of overgroups by self-images](cored_orbifold_bridge.md#counting-diagrams).

## Ascending chains

Suppose \(K_n\) are strictly increasing compact open groups. The first contains the deck group \(U\) of some finite étale level \(X\), by the topology on \(M\). The resulting orbifold atlases from \(X\) have degrees \(d_n=[K_n:U]\to\infty\), impossible in characteristic zero by Hurwitz.

In positive characteristic every sufficiently large atlas has just one wild value. Fix a tower point above it at the first such stage. Its stabilizers in \(K_n\) act faithfully on the same formal disc. Indeed, divide first by the normal core of \(U\) in \(K_n\). This core acts simply transitively on the lifts of the point from its finite level, so the stabilizer maps isomorphically to the inertia there. All completions above \(X\) are unchanged.

The wild groups \(P_n\), the kernels on the tangent line, are therefore nested. The point remains wild. The wild fibre bound gives bounded positive integers \(a_n,T_n,m_n\) with
\[
 |P_n|=\frac{d_n}{a_n T_n},\qquad
 \epsilon(P_n)=\frac{T_n}{m_n}|P_n|+1+\frac{2g_X-2}{a_n}.
\]
Here \(\epsilon\) is the Swan conductor of the regular representation. The [increasing union lemma](bounded_mean_ramification_and_increasing_unions_of_wild_groups.md) forces stabilization of \(P_n\), contradicting the degree growth.

For compact \(H\), the subgroup \(W=\bigcap_{h\in H}hUh^{-1}\) is open since \(H\) has finite orbit on the conjugates of \(U\). Then \(HW\) is compact open and lies in a maximal such subgroup. For the assertion on fields, start with one deck group and adjoin another whenever it enlarges the generated group. This ends by stabilization or upon reaching a noncompact open subgroup, which already gives constant intersection.

## The two alternatives

If \(G\) is compact, double cosets are open so there are finitely many. The [common quotient construction](cored_orbifold_bridge.md#common-quotients) for all endpoint fields gives the orbifold. Any finite étale map lifts to an identification of maximal étale fields. In \(M\) this changes the chosen embeddings by elements of \(G\), so the maps to the quotient agree up to isomorphism.

If \(G\) is noncompact, it contains a noncompact compactly generated open subgroup. Otherwise start at \(U\) and repeatedly adjoin one element outside the previous compact open, contradicting stabilization. Adjoin the compact deck groups \(U_i\) of all requested endpoints. Use the same graph argument with the intersection of all the \(U_i\), giving one kernel \(N\) and one prime set. Choose \(a_i\) successively in this noncompact group. For each earlier \(a_j\) exclude those \(a_i\) with \(a_j^{-1}a_i\) in a double coset \(U_j a U_i\) having a core or either degree too small. Only finitely many compact sets are excluded. The field fixed by \(\bigcap_i a_iU_i a_i^{-1}\) supplies one connected source with all the maps. Since this intersection contains \(N\), each leg still has monodromy supported on the chosen primes.
