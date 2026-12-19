# Finitely many or infinitely many common covers?

Let the curves be smooth, projective, connected and of genus at least two over an algebraically closed field, in any characteristic. Two curves are in the same **class** if they share a finite étale cover.

Count diagrams \(X\leftarrow C\to Y\) with both maps finite étale by their images in \(X\times Y\). This removes repetitions from further covers of \(C\). Equivalently, take \(C\) to be the normalization of the image and count up to isomorphism over \(X,Y\). A diagram has a **core** if a nonconstant function on \(C\) is the pullback of a function from both endpoints.

## The whole common-cover class

Exactly one alternative holds.

1. **Finite.** Each pair in the class has finitely many images, all with a core. One [orbifold](../../Definitions/orbifolds.md) receives étale maps from every curve in the class, compatible with every finite étale map in the class.
2. **Infinite.** Every pair has infinitely many images without a core. Both degrees tend to infinity. For each pair one finite set of primes suffices for the orders of the monodromy groups of both legs of all these diagrams.

This includes pairs \(X=Y\) and allows arbitrary finite étale changes of either endpoint. In the infinite case take any finite list of endpoints, with repetitions. **One connected source** can map finite étale to them all so that every pair has no core and both degrees of its normalized image exceed any prescribed bound. One finite set of monodromy primes for all the maps suffices independently of that bound.

## What one diagram implies

**One diagram without a core gives infinitely many distinct images without a core.** Take components of alternating fibre products of that diagram and its transpose, keeping the outer endpoints. No new monodromy primes are needed. This answers the projective case over algebraically closed fields of [Krishnamoorthy’s Question 3.21](https://arxiv.org/pdf/1704.00335#page=8).

For a fixed finite set of primes \(S\), the images **with** a core and both monodromy orders supported on \(S\) have effectively bounded degrees in terms of \(g_X,g_Y\), the characteristic and \(S\). In particular one can test for a core on any given diagram. If the atlas bounds in the proof are \(D_X,D_Y\), it suffices to look for a common nonconstant function of degrees at most \((1+\min(g_X,g_Y))D_X\) and \((1+\min(g_X,g_Y))D_Y\) on the endpoints, respectively. The bound gives no test for existence of a first common cover.

## The group statement

On the [maximal étale field](cored_orbifold_bridge.md) \(M\), let \(U,V\) be the deck groups of two endpoints and \(G=\operatorname{Aut}_k(M)\). The finite alternative is equivalent to compactness of \(G\).

* In any compactly generated open subgroup \(A\) containing \(U,V\), only finitely many double cosets \(UaV\) give a core. There are only finitely many compact groups between \(U\) and \(A\).
* Every increasing sequence of compact open subgroups of \(G\) stabilizes. Every compact subgroup lies in a maximal compact open subgroup.
* Any nonempty family of endpoint fields in \(M\) has a finite subfamily with the same intersection, even if the intersection is constant.

[Proof](../../Proofs/towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md)
