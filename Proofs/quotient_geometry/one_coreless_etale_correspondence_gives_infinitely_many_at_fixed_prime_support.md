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

Finally put all endpoints of a finite chain of spans on one maximal étale field, extending the field identifications along the chain. Adjoining their compact deck groups to any compactly generated open subgroup preserves compact generation. The existence of one noncompact such subgroup now gives the assertion for every pair. In the compact alternative apply the fixed-field argument to the group generated by any finite list of deck groups.
