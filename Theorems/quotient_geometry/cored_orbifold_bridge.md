# Common quotients and compact groups on the étale tower

Let \(X\) be a smooth projective connected curve of genus at least two over an algebraically closed field \(k\). Write \(K=k(X)\), and let \(M\) be the union of the function fields of all connected finite étale covers of \(X\) in a separable closure. Put
\[
  G=\operatorname{Aut}_k(M),\qquad U=\operatorname{Gal}(M/K)=\pi_1(X)
\]
with pointwise convergence on the discrete field. Call a subfield \(L=k(Y)\subset M\) an endpoint if \(M\) is also the maximal étale field of \(Y\). Its deck group \(V=\operatorname{Gal}(M/L)\) is compact open.

## Counting diagrams

[Normalized joint images](../../Definitions/correspondences.md) of common étale covers of \(X,Y\) correspond to double cosets \(U\backslash G/V\). For \(UaV\) take the curve of the compositum \(K\,aL\), with the indicated identifications of the endpoint fields. Its two degrees are
\[
             [U:U\cap aVa^{-1}],\qquad [aVa^{-1}:U\cap aVa^{-1}].
\]
A bound on either degree cuts out finitely many double cosets, hence a compact subset of \(G\).

## When is there a common quotient?

For **any nonempty family** of endpoint fields in \(M\), their intersection is nonconstant exactly when their deck groups generate a compact subgroup \(A\). In this case the curves map by finite étale maps to one [effective orbifold](../../Definitions/orbifolds.md) with that intersection as coarse field. For a finite family the maps can all be made Galois over the endpoints on one étale refinement of any supplied common source realizing these embeddings.

For the family \(sK\) with \(s\) in any subgroup \(P\le G\), the criterion is also equivalent to each of the following.

* \(P\) preserves the field of a finite Galois étale cover of \(X\).
* \(\langle U,P\rangle\) is compact.
* The degrees \([K\,aK:K]\) for \(a\in\langle U,P\rangle\) are bounded.

See the [dichotomy](one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) for finite detection of a constant intersection.

[Proof](../../Proofs/quotient_geometry/cored_orbifold_bridge.md)
