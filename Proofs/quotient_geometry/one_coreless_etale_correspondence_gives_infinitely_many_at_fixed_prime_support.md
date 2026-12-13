# Proof by the primes in a vertex stabilizer

[Statement](../../Theorems/quotient_geometry/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md)

## Two deck groups

Start with the two given maps. The maximal étale field \(M\) of the source is maximal étale over either endpoint, by composition and pullback of étale covers. Give \(\operatorname{Aut}_k(M)\) the topology of pointwise convergence on the discrete field. The geometric deck groups \(U,V\) are compact open. The field \(M^{U\cap V}\) is the compositum of the endpoint fields, so the associated smooth curve gives their jointly minimal span. Replacing the source by this curve leaves the intersection of the endpoint fields unchanged. Each new monodromy group is a quotient of the original one.

The open subgroup \(A=\langle U,V\rangle\) is compact exactly when the span has a core. For a core use the [simultaneous Galois refinement](cored_orbifold_bridge.md). The deck group of \(M\) over the refinement is normalized by \(U,V\), with quotient acting on that hyperbolic curve, whose automorphism group is finite. Conversely for compact \(A\), the normal core of \(U\) in \(A\) is open and its fixed curve is finite étale over \(X\). Taking the further quotient by the finite group gives the field
\[
                      M^A=k(X)\cap k(Y).
\]

## Controlling all the branches of a word

Use the connected bipartite graph with vertex sets \(A/U,A/V\) and edges \(A/(U\cap V)\) given by incidence of cosets. Connectedness is generation by \(U,V\). The action of a vertex stabilizer on the adjacent edges is the sheet action of the corresponding leg, up to conjugacy. Thus its order in this local action has only primes in \(S\).

Let \(N\) be the kernel on the graph. Every finite continuous quotient of \(U/N\) or \(V/N\) has all its primes in \(S\). Indeed the successive kernels for fixing larger balls act, modulo the next kernel, inside products of local permutation groups on the boundary. The ball stabilizers in the compact vertex stabilizer decrease to \(N\), so any open subgroup containing \(N\) contains one of them.

For compact \(A\), the quotient by the normal core of \(U\) gives the Galois closure of the atlas from \(X\) to the effective quotient by \(A\). Its point stabilizer is a quotient of \(U/N\). Equivalently, on the finite curve \(M^N\) first divide by the subgroup of \(A/N\) acting trivially on \(A/U\). This subgroup acts freely since it is in \(U/N\). Now apply the [atlas bound](local_actions/bounded_prime_support_bounds_the_degree_of_an_orbifold_atlas.md) to obtain
\[
          [A:U]\le D(g_X,p,S),\qquad [A:V]\le D(g_Y,p,S).
\]
The two joint degrees satisfy \([U:U\cap V]\le[A:V]\) and \([V:U\cap V]\le[A:U]\). There are finitely many possible joint sources over \(X\) by finite generation, and finitely many étale maps from each to \(Y\) by rigidity and bounded degree. Indeed at a map \(h\) the tangent space is \(H^0(h^*T_Y)=0\), and fixed-degree maps are of finite type.

This also gives the test on a specified pair. Start with the joint normalization. For compact \(A\) the common field \(M^N\) above it has degree \(|A/N|\) over the core, at most \([A:U]![A:V]!\) by the two vertex actions. Alternate taking Galois closures over the two endpoints. These operations stay étale, and in the compact case they stay in \(M^N\). Exceeding the bound in degree over an endpoint excludes a core. Stabilizing over both proves a core by the finite automorphism group of the resulting curve. Thus one of these events must occur.

## Distinct double cosets

For any \(a\in A\), take the joint normalization for \(k(X),a k(Y)\) inside \(M\), with the indicated identification of \(k(Y)\). Its deck intersection is \(U\cap aVa^{-1}\). The two maps are finite étale because this group is open in both compact groups. These spans are isomorphic over \(X,Y\) exactly on one double coset. Indeed an isomorphism extends over \(k(X)\) to an element of \(U\) by Galois theory, and after the two identifications it fixes \(k(Y)\). The converse follows by restriction.

With \(A=\langle U,V\rangle\), every such span occurs on a path of the graph from \(U\) to \(aV\). For each edge take its translate of the original jointly minimal span. Intersect all vertex stabilizers on the path. On the fixed curve of this open intersection the resulting maps agree at shared vertices. This realizes a connected component of the alternating product, since its field is the compositum of the successive edge fields. One can use the original source instead by taking a component above this one. Normalizing the outer image gives exactly the desired span. Both monodromy groups have only primes in \(S\) since the intersection of the two outer stabilizers contains \(N\).

Noncompactness gives infinitely many double cosets since each double coset is compact. Only finitely many give cores by the uniform bound. Bounded degrees give finitely many joint images, and the two degrees are in a fixed ratio by Riemann–Hurwitz.

## A larger ambient group

For arbitrary compactly generated \(A\) containing \(U,V\), build a connected graph on \(A/(U\cap V)\) by joining the base vertex to its images by a compact symmetric generating set and translating those edges. There are finitely many neighbors since multiplying the generating set on both sides by the compact open stabilizer still gives a compact set. For the graph kernel \(N\), the ball argument bounds the primes in all finite images of \((U\cap V)/N\) by the valence. Passing up to \(U/N,V/N\) adds only primes dividing their finite indices over \((U\cap V)/N\). This single finite set works for all the double cosets.

For every compact \(K\) between \(U\) and \(A\), its normal core of \(U\) contains \(N\). The same atlas bound gives a uniform bound on \([K:U]\). The cores are then subgroups of bounded index in \(U\), so only finitely many occur. Each has compact normalizer since its fixed curve has finite automorphism group. Thus only finitely many \(K\) occur.

## Ascending chains

Consider a strictly increasing sequence of compact open subgroups \(K_n\). The first contains a geometric deck group \(U\) of some finite étale level \(X\) by the Krull topology. For each \(K_n\) take the open normal core \(N_n\) of \(U\) in \(K_n\). This gives an effective atlas from \(X\) to the quotient of the curve of \(M^{N_n}\) by \(K_n/N_n\), of degree \(d_n=[K_n:U]\to\infty\). In characteristic zero this contradicts Hurwitz.

In positive characteristic every sufficiently large atlas has [one wild value](local_actions/uniform_bounds_at_the_wild_fibre_of_large_orbifold_atlases.md). Fix a tower point above it at the first such stage. Its stabilizers in \(K_n\) are nested finite groups acting faithfully on the same formal disc. Indeed all the curve levels over \(X\) are étale, so the completions are identified. The stabilizer maps isomorphically to the inertia on \(M^{N_n}\) since \(N_n\) acts simply transitively on the lifts of the point there. The actions are faithful already on these finite levels.

The wild groups \(P_n\) are the kernels on the tangent line, hence also nested. The point remains wild. In the notation of the wild fibre bound,
\[
 |P_n|=\frac{d_n}{a_n T_n},\qquad
 \epsilon(P_n)=\frac{T_n}{m_n}|P_n|+1+\frac{2g_X-2}{a_n}.
\]
The three positive integers \(a_n,T_n,m_n\) are bounded. The [increasing union lemma](local_actions/bounded_mean_ramification_and_increasing_unions_of_wild_groups.md) forces stabilization of \(P_n\), contradicting the degree growth.

Every compact subgroup normalizes a compact open subgroup. Indeed its conjugates of \(U\) form a finite family by compactness, so take their intersection. The product is compact open, and ascending chains terminate.

For the intersection assertion, generate an open subgroup from the deck groups of the family. Its fixed field is the intersection. An open subgroup fixing a nonconstant element of \(M\) is compact. In fact \(M\) is algebraic over the rational field so obtained, and the automorphism group over that field is compact by the finite orbits of all field elements. Now start with one deck group and adjoin another whenever it enlarges the group generated so far. The procedure stops by stabilization or upon reaching a noncompact open subgroup, which already gives constant intersection.

## The two alternatives

Put all endpoints on one maximal étale field by extending the field identifications along spans. If \(G\) is noncompact it contains a noncompact compactly generated open subgroup. Otherwise start at \(U\) and repeatedly adjoin one element outside the previous compact open, contrary to stabilization. Adjoin the two compact deck groups of any requested pair. This still gives a noncompact compactly generated open subgroup. There are infinitely many double cosets and only finitely many with a core, on the finite prime set found above.

If \(G\) is compact, all the double coset sets are finite. Take the quotient orbifold of the curve of \(M^N\) by \(G/N\) for any open normal subgroup \(N\) contained in a geometric deck group. Shrinking \(N\) leaves the orbifold unchanged since the intervening covering is a torsor under the kernel. For each endpoint with deck group \(V\) shrink to \(N\subseteq V\). The quotient by \(V/N\) is the curve itself, giving the required atlas. Any finite étale map between class members lifts to an identification of their maximal étale fields. In \(M\) this changes the chosen embeddings by elements of \(G\), so the maps to the quotient are compatible up to isomorphism.
