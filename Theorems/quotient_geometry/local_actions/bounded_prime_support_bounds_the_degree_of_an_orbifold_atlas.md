# Bounded prime support bounds the degree of an orbifold atlas

Fix a genus \(g\ge2\), the characteristic and a finite set of primes \(S\). Work over an algebraically closed field. Let \(X\to\mathcal X\) be any connected [effective orbifold atlas](../../../Definitions/orbifolds.md) with \(g_X=g\). Take its connected Galois closure \(D\to\mathcal X\), with
\[
  G=\operatorname{Aut}(D/\mathcal X),\qquad
  H=\operatorname{Aut}(D/X),\qquad d=[G:H].
\]
In particular \(H\) acts freely on \(D\), and its normal core in \(G\) is trivial.

**If every prime divisor of \(|H|\) belongs to \(S\), then \(d\) is effectively bounded in terms of \(g\), the characteristic and \(S\) alone.** No restriction on the primes of \(d\) is needed. In positive characteristic it even suffices to bound the orders of those nonabelian simple factors of \(G\) divisible by \(p\). For the latter assertion the proof does not use the classification of finite simple groups.

More generally, in positive characteristic the following hold with effective constants depending only on \(g,p\).

* For all sufficiently large \(d\), every quotient \(J\) of \(G\) with \(p\)-part of its order less than \(d/L\) has quotient curve \(D/\ker(G\to J)\) of genus zero. Either \(|J|\) is bounded or \(J\) has a normal elementary abelian \(p\)-subgroup of bounded index. In either case the image of \(H\) in \(J\) has bounded order.
* Choose a quotient of least order among those whose order has \(p\)-part at least \(d/L\). For sufficiently large \(d\) this quotient has a **unique** minimal normal subgroup. It is a power of a nonabelian simple group of order divisible by \(p\), and the simple group order tends to infinity with \(d\).

See [the consequence for every common étale cover](../one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md).

[Proof](../../../Proofs/quotient_geometry/local_actions/bounded_prime_support_bounds_the_degree_of_an_orbifold_atlas.md)
