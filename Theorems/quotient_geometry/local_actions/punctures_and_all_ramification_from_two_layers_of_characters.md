# Punctures and all ramification from two layers of characters

Let \(U\) be a smooth connected affine curve over an algebraically closed field \(k\) of characteristic \(p>0\). Put \(\Pi=\pi_1(U)\) and fix one prime \(\ell\ne p\). Write \(d_\ell(H)=\dim_{\mathbf F_\ell}\operatorname{Hom}_{\rm cont}(H,\mathbf F_\ell)\).

For a nonzero continuous character \(\chi:\Pi\to\mathbf F_p\) put
\[
  w_U(\chi)=\frac{d_\ell(\ker\chi)-1-p(d_\ell(\Pi)-1)}{p-1},
          \qquad w_U(0)=0 .
\]
Then \(w_U\) is the sum of the local Swan conductors. In particular it uses only cyclic order-\(p\) covers and the order-\(\ell\) characters on them.

## The boundary in one quotient

Quotient the \(\mathbf F_p\)-character space by its weight-zero subspace. Call a positive-weight class indecomposable if it is not a sum of two positive-weight classes with weights adding to its weight.

* The punctures are the equivalence classes of indecomposables, with \(a\sim b\) if \(w_U(a+b)<w_U(a)+w_U(b)\). The classes belonging to one puncture, together with zero, form its full local Artin–Schreier character space. The quotient is their direct sum.
* This recovers the genus of the smooth completion \(X\), its \(p\)-rank and all individual Swan conductors. The weight-zero space is \(H^1(X,\mathbf F_p)\).

These data already follow from one characteristic quotient of \(\Pi\) which is an extension of an elementary abelian pro-\(p\) group by an elementary abelian pro-\(\ell\) group.

## All finite étale covers of the open curve

Use the recipe on every open subgroup. For every connected finite étale \(V\to U\) it recovers the map of boundaries, every ramification index and every different exponent on completion. In a Galois cover it recovers each inertia subgroup and its entire lower and upper filtrations. For any one Galois cover it suffices to retain the indicated characteristic quotient of its kernel inside \(\Pi\), together with the extension by the given Galois group.

In particular one recovers the conjugacy classes of the filtered absolute Galois groups at the punctures inside \(\Pi\), and the quotient \(\Pi\to\pi_1(X)\). An open subgroup gives an étale cover on completion precisely when its boundary size is the index times the original boundary size. This criterion applies on every level, including when both completions have small genus.

For context, recovery of the topological type and tame quotient from the full group is classical. See [Tamagawa, introduction](https://library.slmath.org/books/Book41/files/tamagawa.pdf#page=1). Here we give the character formulas, the local filtrations and the quotient needed for each finite comparison.

[Proof](../../../Proofs/quotient_geometry/local_actions/punctures_and_all_ramification_from_two_layers_of_characters.md)
