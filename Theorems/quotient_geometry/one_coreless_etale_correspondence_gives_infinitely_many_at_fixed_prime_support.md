# One coreless étale correspondence gives infinitely many at fixed prime support

Let \(X,Y\) be smooth projective connected curves of genus at least two over an algebraically closed field of any characteristic. Work with actual finite étale maps \(X\leftarrow Z\to Y\) and count [jointly minimal spans](../../Definitions/correspondences.md) up to isomorphism over the two endpoints. Joint normalization removes only the repetitions from refining the source. A core means a nonconstant common subfield inside \(k(Z)\).

**If there is one span without a core, there are infinitely many jointly minimal ones without a core.** They can be taken from components of alternating products of the given span and its transpose, retaining the two endpoints and normalizing the outer images. Both degrees tend to infinity. This answers the smooth projective, algebraically closed field case of [Krishnamoorthy's Question 3.21](https://arxiv.org/pdf/1704.00335#page=8).

## A uniform separation

Fix any finite set \(S\) of primes. Retain all spans whose two geometric monodromy groups have orders supported on \(S\).

* There are only finitely many jointly minimal spans with a core in this collection. Their two degrees are effectively bounded in terms of just \(g_X,g_Y\), the characteristic and \(S\).
* If there is a span without a core in this collection, the infinitely many above stay in the same collection. Thus the set of joint images is either finite and entirely cored, or infinite with only finitely many cored members.

In particular, for two **given** finite étale maps one can decide whether they have a core by bounding the alternating Galois closures. The bound depends on the monodromy of the input. This does not decide existence of a first common cover.

## The whole common-cover class

On a common maximal étale field \(M\), let \(U,V\) be the geometric deck groups of \(X,Y\). In any compactly generated open subgroup \(A\subseteq\operatorname{Aut}_k(M)\) containing them, only finitely many double cosets \(UaV\) give a core, and \(U\) has only finitely many compact overgroups inside \(A\).

**Every increasing sequence of compact open subgroups of \(G=\operatorname{Aut}_k(M)\) stabilizes**, with no prime restriction. Every compact subgroup is contained in a maximal compact open subgroup. For any nonempty family of endpoint fields embedded on this tower, some finite subfamily already has their full intersection. This includes the case where the intersection consists of constants.

Thus there are exactly two alternatives for the entire common-cover class.

* \(G\) is compact. One effective orbifold admits atlases from **every** curve in the class, compatible with every finite étale map between them. For each pair there are only finitely many joint images, all with a core.
* \(G\) is noncompact. **Every pair** admits infinitely many jointly minimal spans without a core, on one fixed finite set of monodromy primes for that pair.

In particular infinitely many joint images between any one pair already imply the second alternative. Arbitrary finite étale changes of either endpoint are allowed throughout.

[Proof](../../Proofs/quotient_geometry/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md)
