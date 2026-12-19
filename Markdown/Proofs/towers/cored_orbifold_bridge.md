# Proof by Galois theory on the tower

[Statement](../../Theorems/towers/cored_orbifold_bridge.md)

## Counting diagrams

A finite étale cover has the same maximal étale field as its base, by composition and pullback. Thus any common source identifies the maximal fields of its two endpoints. The deck groups are compact by Galois theory and open because each curve field is finitely generated. In particular their intersection is open of finite index in both. Its fixed field is the compositum, giving both étale maps and the index formulas.

Varying the identification of the second maximal field amounts to acting by \(a\in G\). Two resulting diagrams are isomorphic over \(X,Y\) exactly on a double coset. Indeed an isomorphism over \(X\) extends to an element of \(U\), and after matching the two embeddings of \(L\) the remaining freedom is \(V\).

A bound on one degree bounds both by Riemann–Hurwitz. A fixed endpoint has at most \((d!)^{2g}\) connected étale covers of degree \(d\), by the permutation action of its [at most \(2g\) fundamental group generators](https://stacks.math.columbia.edu/tag/0C0P). Choose one cover of each endpoint and identify their sources. There are only finitely many identifications since the common genus is at least two. Each double coset is compact.

For \(a\in A\) the orbit of \(aU\) under \(U\) has size at most \([A:U]\). Hence only the indicated self-images can occur. Starting at \(U\), each time we adjoin a new element the index over \(U\) at least doubles. Only its double coset matters for the subgroup generated. Pad the list with the identity to obtain the count.

## Common quotients

The intersection is \(M^A\). If it contains a nonconstant \(t\), every element of \(M\) has finite orbit over \(k(t)\), since \(M/k(t)\) is algebraic. Its automorphism group is closed in the product of the permutation groups of these finite orbits, hence compact. The open subgroup \(A\) is closed, hence compact too.

Conversely, in compact \(A\) choose an open normal subgroup \(N\) inside one endpoint deck group. Its fixed field defines a finite étale curve cover \(W\) of that endpoint. The finite group \(A/N\) acts faithfully on \(W\), so
\[
            \mathcal S=[W/(A/N)]\quad\text{has coarse field }M^A
\]
of transcendence degree one. Shrinking \(N\) leaves this quotient unchanged since the new cover of \(W\) is a torsor under the intervening kernel. For each endpoint shrink inside its deck group. The corresponding subgroup of \(A/N\) acts freely on \(W\), with quotient the endpoint, giving the asserted atlas. For finitely many endpoints shrink simultaneously, also inside the deck group of the supplied source. This gives the Galois refinement.

## Characters of the full core

Every connected finite étale cover of \(\mathcal S=[W/(A/N)]\) pulls back to finite étale covers of \(W\). Thus \(M\) is the maximal étale field also for this stack and its fundamental group is \(A\). Equivalently, the levels for smaller open normal subgroups of \(A\) are cofinal by taking the normal core of a subgroup of \(N\). Characters of \(A\) inject into pairs of characters of the two generating deck groups. They agree on the source group, proving the upper bound on their dimension.

Restriction of these characters to inertia has kernel \(H^1(B)\), since a torsor unramified on the coarse curve descends there. It is onto the direct sum of the local character spaces. Indeed a local character gives an Artin–Schreier class of the completed coarse field split on the atlas disc. Represent all the prescribed classes by principal parts \(b\), since regular terms are Artin–Schreier differences. Add \((F-1)c\) for other principal parts \(c\) to make the class of \(b\) in \(H^1(B,\mathcal O_B)\) zero. This is possible since principal parts surject onto that space and \(F-1\) is surjective there, being an additive map with invertible differential. A rational function with these corrected parts gives a torsor étale on the orbifold, since it splits on every completed atlas disc. This proves the dimension formula on the left.

## Stabilizers of curve fields

The normalizer of any compact open subgroup \(A\) is compact open. Indeed \(A\cap U\) has finite index in both groups. It is topologically finitely generated as an open subgroup of \(U\), hence so is \(A\). Intersecting all open subgroups of \(A\) of index at most \([A:A\cap U]\) gives a characteristic open subgroup inside \(U\), since there are only finitely many. Its fixed field is a finite étale level of \(X\). The normalizer preserves this level, whose stabilizer is compact by its compact deck kernel and finite image in the automorphism group of a hyperbolic curve. The normalizer is closed and contains \(A\).

The pointwise stabilizer of a finitely generated nonconstant field is open by finite generation and compact by algebraicity as above. Its normalizer contains the setwise stabilizer, giving the assertion since the latter is open. Conversely a compact subgroup has finite orbit on \(K\) since \(U\) is open. The compositum of that orbit is a preserved curve field.

## Translates

For the translates \(sK\), \(P\) normalizes \(A=\langle sUs^{-1}:s\in P\rangle\). If \(A\) is compact, the characteristic subgroup above gives a \(P\)-stable Galois level. Conversely the stabilizer of such a level is compact and contains \(\langle U,P\rangle\), which in turn contains \(A\). The bounded-degree equivalence follows from the first part since double cosets are open and \(\langle U,P\rangle\) is closed.
