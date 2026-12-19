# Isogenies and Witt lifts for a maximal Kodaira–Spencer map

Let \(G\) be a \(p\)-divisible group over a smooth connected curve \(X\) over an algebraically closed field \(k\) of characteristic \(p>0\). Write \(E=\omega_G\). Assume that the canonical Kodaira–Spencer map
\[
             E\longrightarrow\operatorname{Lie}(G^\vee)\otimes\omega_X
\]
is an isomorphism. The results apply in particular to the \(p\)-divisible group of an abelian scheme.

* There is no nonzero finite étale subgroup, even after finite étale base change. On any such cover there is no nonzero section of \(G[p^n]\).
* On projective \(X\) the Hodge slope is \(g_X-1\). If \(\mu_{\min}(E)>0\), there is no nonzero finite multiplicative subgroup either.

## How much of a homomorphism does the étale part see?

Let \(G,H\) both satisfy the hypothesis and be generically ordinary. Use their geometric generic fibres in the target of
\[
 \operatorname{Hom}_X(G,H)/p
   \ \lhook\joinrel\longrightarrow\
 \operatorname{Hom}_{\mathbf F_p}(G[p]^{\rm et},H[p]^{\rm et}).
\]
This map is injective, also with abelian schemes as the source of the Hom calculation. The same holds for the multiplicative part, and for either part with \(p^n\) and \(\mathbf Z/p^n\) in place of \(p\) and \(\mathbf F_p\). Modulo \(p\) one may instead use the contravariant map of Hodge bundles. In the last case the map stays injective after extending scalars from \(\mathbf F_p\) to \(k\). In particular
\[
 \operatorname{rank}_{\mathbf Z_p}\operatorname{End}_X(G)
         \le h^0(X,\operatorname{End} E)
\]
when \(X\) is projective, and the same bound holds for the integral endomorphisms of an abelian scheme with group \(G\). A stable Hodge bundle forces scalar endomorphisms. More generally, over projective \(X\) with both Hodge bundles stable, **every nonzero homomorphism of the two groups is a power of \(p\) times an isomorphism**. This requires neither a polarization nor a height bound.

## Height two

Now take \(X\) projective of genus \(g\ge2\) and \(G\) principally quasi-polarized of height two and dimension one, with \(p>2\).

* The Hodge line \(L\) satisfies \(L^2\simeq\omega_X\). The Hasse invariant in \(L^{p-1}\) has \((p-1)(g-1)\) simple zeros. In particular \(G\) is generically ordinary.
* Between any two such groups a nonzero homomorphism is a power of \(p\) times an isomorphism of the underlying groups.
* The marked pair \((X,G)\) has a unique lift over \(W(k)\), including the principal quasi-polarization. Every automorphism of \(X\) preserving the isogeny class of \(G\) lifts uniquely to this curve lift.

[Proof](../../Proofs/lifts/nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md)
