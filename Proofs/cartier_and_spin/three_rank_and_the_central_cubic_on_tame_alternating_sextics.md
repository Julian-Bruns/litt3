# Three-rank and the central cubic on tame alternating sextics

[Statement](../../Theorems/cartier_and_spin/three_rank_and_the_central_cubic_on_tame_alternating_sextics.md) · [Additive functions and the restriction sequence](permutation_factors_bound_p_rank_on_etale_spans.md)

## Two modular extensions

Let \(P\) be the permutation module on six letters over \(\mathbf F_3\), and \(U\) its augmentation kernel modulo constants. For \(A_5\) use the transitive action on the six Sylow five-subgroups. For \(A_6\) the stabilizer in either action is \(A_5\). Indeed the index-six coset action embeds the simple group as the even permutations. An \(A_5\) on the original letters either fixes a point or is transitive, in which case its stabilizers of order ten are the normalizers of Sylow five-subgroups.

The four-dimensional \(U\) is absolutely simple. A five-cycle has all four primitive fifth roots as eigenvalues, so there is no trivial constituent. A two-dimensional simple would be faithful with determinant one by simplicity and perfection, impossible since \(\mathrm{SL}_2\) has just one nonidentity involution. Both six-letter actions of \(A_6\) give the same \(U\) by Brauer characters. On elements of orders prime to three the cycle types are determined by the orders. Likewise for \(A_5\) the augmentation summand on five letters is \(U\).

For \(A_5\), \(H^1(G,U)\) has dimension one by Shapiro on five letters, since \(A_4^{\rm ab}=C_3\). For \(A_6\) put \(D=P/\mathbf 1\). The two sequences
\[
  0\to U\to D\to\mathbf 1\to0,\qquad
  0\to\mathbf 1\to P\to D\to0
\]
give \(\dim H^1(G,U)=1+\dim H^2(G,\mathbf F_3)\). Indeed \(D^G=0\) since any vector moving by constants gives a homomorphism to \(\mathbf F_3\). Also \(H^i(G,P)=H^i(A_5,\mathbf F_3)=0\) for \(i=1,2\). For degree two use restriction to a Sylow three-subgroup, injective by transfer. For \(A_5\) the Sylow is cyclic of order three with inversion in its normalizer. An invariant central extension by \(\mathbf F_3\) has zero cube map and is split. For \(A_6\) the Sylow is \(C_3^2\), again with simultaneous inversion in its normalizer. The cube map of a central extension is linear since commutators are central of exponent dividing three. Thus the cube map again vanishes on invariant classes, leaving at most one dimension for the alternating commutator form. Vanishing of both maps splits the extension.

The first short exact sequence gives **two independent** classes for \(A_6\), using its two actions. A single three-cycle acts as two triples in the other action, since a transitive \(A_5\) has point stabilizers of order ten. In the action with a fixed letter the extension splits over this element. In the other it does not. A vector moving by a constant has entries in arithmetic progression on each triple, hence coordinate sum zero. It cannot lift one. Interchanging actions proves independence. Thus \(\dim H^2(A_6,\mathbf F_3)=1\) and \(\dim H^1(A_6,U)=2\).

## The central extension on the curves

Apply the restriction sequence to the trivial module for \(A_6\). It gives the displayed dimension and, by the same sequence for each \(A_5\) stabilizer, descent of every invariant character to each six-letter quotient. A nonzero invariant character defines a connected étale cubic over \(C\), Galois over \(X\) with central kernel since the character itself is fixed. A splitting gives a projection to the kernel and hence a cyclic cubic over \(X\). It is étale because inertia has order prime to three. So the extension is nonsplit for a character outside the pullbacks. On either descended cubic the central subgroup acts faithfully and the quotient action on blocks is faithful, giving the same composite monodromy. Over the line the only possible nontrivial tame inertia orders are two, four and five. The wreath statement applies when inertia fixes a letter, excluding order four.

## The ranks

The additive function \(b\) gives \(b(U)=s\) from \([P]=2[\mathbf 1]+[U]\), proving the bounds on \(s\) and the formula on five letters. To compute the regular module use the following Brauer characters, omitting order four and \(T\) for \(A_5\). Here \(T\) is the augmentation summand on the ten unordered partitions into triples.

| order | 1 | 2 | 4 | 5 |
|---|---:|---:|---:|---:|
| \(U\) | 4 | 0 | −2 | −1 |
| \(\wedge^2 U\) | 6 | −2 | 2 | 1 |
| \(T\) | 9 | 1 | 1 | −1 |

The first and last rows count fixed objects after removing constants, with two trivial factors removed in the first. The middle row follows by taking pair products of eigenvalues. By [Brauer character independence](https://www.cambridge.org/core/books/abs/course-in-finite-group-representation-theory/brauer-characters/336B89EC77F6639C324BACA822A3B119) the regular classes are therefore
\[
 \begin{array}{ll}
 A_5:&6[\mathbf1]+9[U]+3[\wedge^2 U],\\
 A_6:&27[\mathbf1]+36[U]+18[\wedge^2 U]+9[T].
 \end{array}
\]
Equality after scalar extension suffices since distinct simples over a finite field have disjoint sets of geometric constituents. Neither final module has trivial composition factors. On a Klein four-group \(U\) is regular, so its exterior square has no invariants and restriction is semisimple. On the ten partitions a Sylow three-subgroup fixes one partition and is regular on the other nine. Its invariant line in \(T\) is the sum of those nine, whose translates span \(T\) by double transitivity on the partitions. Every nonzero submodule contains that line by the \(p\)-group fixed vector property. Thus \(T\) is simple. Applying \(b\) gives the claimed bounds.
