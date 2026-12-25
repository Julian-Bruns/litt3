# Finite composition-closed images give an effective orbifold

Let \(C\) be a smooth projective connected curve over an algebraically closed field of arbitrary characteristic. From any collection of common self-covers, form all paths using the common covers, their reverses and the identity. Take each connected path component separately. The following are equivalent.

* The set \(\mathcal F\) of distinct reduced joint images in \(C\times C\) is finite.
* Some nonconstant rational function on \(C\) has equal pullbacks on the two legs of every generating span.
* Infinitely many points have orbit size bounded by one common constant.
* Some point \(P\) has both finite orbit and finite group \(G_P\) of return germs on its completed disc.

In this case the disjoint union \(R\) of the normalizations \(R_\Gamma\) for \(\Gamma\in\mathcal F\) is a canonical finite étale groupoid. Its quotient \(\mathcal S=[C/R]\) is a smooth proper connected effective Deligne–Mumford curve. The atlas \(C\to\mathcal S\) is representable finite étale, \(C\times_{\mathcal S}C=R\), and at **every** \(P\)
\[
 \deg(C/\mathcal S)=\sum_\Gamma \deg(R_\Gamma/C)
                 =|\operatorname{Orb}(P)|\,|G_P|.
\]
Effectivity means faithfulness on the completed disc, allowing wild inertia with trivial tangent action.

If another effective finite étale atlas \(C\to\mathcal T\) has self-relation a subunion of \(R\), it admits a unique compatible factorization through \(\mathcal T\to\mathcal S\) up to unique 2-isomorphism, with this last map representable finite étale. The groupoid construction also works on a finite disjoint union of curves, with connected quotient exactly when the relation connects the components. A quotient with a connected hyperbolic curve atlas has finite geometric automorphism group.

[Proof](../../Proofs/towers/finite_correspondence_groupoid.md).
