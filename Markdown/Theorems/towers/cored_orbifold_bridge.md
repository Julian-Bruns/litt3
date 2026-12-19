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

In particular, write \(N_X(B)\) for the number of normalized self-images of degree at most \(B\) on either leg. There are at most
\[
                   N_X(B)^{\lfloor\log_2 B\rfloor}
\]
subgroups \(A\supset U\) with \([A:U]\le B\). Each is generated over \(U\) by at most \(\lfloor\log_2 B\rfloor\) elements. This gives a [count of partners](bounded_atlas_partner_finiteness.md) without enumerating Galois closures.

## When is there a common quotient?

For **any nonempty family** of endpoint fields in \(M\), their intersection is nonconstant exactly when their deck groups generate a compact subgroup \(A\). In this case the curves map by finite étale maps to one [effective orbifold](../../Definitions/orbifolds.md) with that intersection as coarse field. For a finite family the maps can all be made Galois over the endpoints on one étale refinement of any supplied common source realizing these embeddings.

## Characters of the full core

For a cored span \(X\xleftarrow{f}C\xrightarrow{h}Y\) in characteristic \(p>0\), let \(\mathcal S\) be the orbifold for the **full field intersection**, \(B\) its coarse curve, \(I_z\) the inertia at a mark, and \(\gamma\) the \(p\)-rank. With \(H^1=H^1_{\mathrm{\acute{e}t}}(-,\mathbf F_p)\),
\[
 \gamma_B+\sum_z\dim_{\mathbf F_p}\operatorname{Hom}(I_z,\mathbf F_p)
 \ \le\ \dim\ker\left(H^1(X)\oplus H^1(Y)
                    \xrightarrow{f^*-h^*} H^1(C)\right)
 \ \le\ \gamma_X+\gamma_Y .
\]
In particular when both endpoints have \(p\)-rank zero, no full inertia group has a cyclic quotient of order \(p\). This restriction need not apply to a smaller common subfield.

## Stabilizers of curve fields

The **setwise stabilizer of any finitely generated nonconstant \(k\)-subfield** of \(M\) is compact open. The field need not be an endpoint or even separating. Equivalently, a subgroup of \(G\) has compact closure if and only if it preserves such a field.

## Translates

For the family \(sK\) with \(s\) in any subgroup \(P\le G\), the criterion is also equivalent to each of the following.

* \(P\) preserves the field of a finite Galois étale cover of \(X\).
* \(\langle U,P\rangle\) is compact.
* The degrees \([K\,aK:K]\) for \(a\in\langle U,P\rangle\) are bounded.

See the [dichotomy](one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) for finite detection of a constant intersection.

[Proof](../../Proofs/towers/cored_orbifold_bridge.md)
