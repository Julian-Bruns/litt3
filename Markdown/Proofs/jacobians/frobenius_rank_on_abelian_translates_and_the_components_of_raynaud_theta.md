# Permuting sheets detects the rank of Frobenius

[Statement](../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md)

Absorb the translation into the bundles. Write \(M,N,\phi\) for the input data, taking \(M=E,N=F^*E,\phi=1\) in the numerically flat assertion. Set \(a\) to the claimed bound in each case. We can assume \(a>0\). We will test rank \(a\) by summing permutations of \(a\) copies. On cohomology in degree one this alternates the factors. On a general geometric fibre the permutations move different sheets.

## A family over the dual abelian variety

Write \(A=B^\vee\). Using a base point, let \(u:D\to A\) be the Abel map followed by the quotient dual to the inclusion of \(B\). The quotient has smooth connected kernel. Thus \(u^*\) injects invariant differentials into \(H^0(D,\omega_D)\). The sum map
\[
 h:D^a\longrightarrow A,\qquad (x_1,\dots,x_a)\longmapsto\sum u(x_i)
\]
has rank \(a\) at a general tuple. Indeed evaluations at points span the dual of the space of pulled-back differentials, so \(a\le d\) general evaluations are independent. In particular \(h\) is generically finite separable onto its image. Write \(h':X^a\to A'\) for its inverse Frobenius twist, with \(\psi:A'\to A\) the relative \(q\)-Frobenius.

Put \(W=M^{\boxtimes a}\) and \(W'=N^{\boxtimes a}\). Consider
\[
 T:Rh_*W\longrightarrow \psi_* Rh'_* W'
\]
given by Frobenius pullback, \(\phi^{\boxtimes a}\), then the sum of all permutations of the factors, with their canonical action on the external tensor product. There is no division by \(a!\).

Apply the ordinary covariant Fourier–Mukai transform with normalized Poincaré line on \(A\times B\). At \(L\in B\) the derived fibres of the two transforms are
\[
 R\Gamma(D,M\otimes L)^{\otimes a},\qquad
 R\Gamma(X,N\otimes F^*L)^{\otimes a}.
\]
This follows from the projection formula, the product rule for degree-zero lines under addition, and Künneth. The fibre map is the tensor power of the indicated cohomology map followed by the permutation sum.

Both transforms have perfect amplitude \([0,a]\). Outside the exceptional locus for the target it has cohomology only in degree \(a\), locally free there. In the numerically flat assertion the exceptional locus is finite since the inverse of a twist giving a section must be a stable factor and pullback on degree-zero lines is finite. Thus in both assertions \(c\ge a\).

In fact the target transform is a sheaf in degree \(a\) everywhere. In a free complex of length \(a\), assume exactness before position \(i<a\). The cokernel entering position \(i\) has projective dimension at most \(i\), hence depth at least \(c-i>0\) at every point of the exceptional locus, by regularity. Its kernel at the next differential is supported there, so must vanish by considering an associated point. For \(a<c\) this also shows that the final sheaf has no nonzero subsheaf supported on the exceptional locus.

Suppose the indicated rank is less than \(a\) at the generic point. Permuting degree-one factors supplies the signs, so the transformed map vanishes generically. This holds also in characteristic two by pairing terms with repeated vectors. Since the source has no cohomology above degree \(a\), the map into the target sheaf in degree \(a\) factors through degree-\(a\) cohomology. Its image is supported on the exceptional locus. For \(a<c\) it vanishes, whence \(T=0\) by [Mukai inversion, Theorem 2.2](https://doi.org/10.1017/S002776300001922X). The remaining possibility is \(a=c=d\) with numerically flat target. Here the image is of finite length. Inverting the transform shows that \(T\) factors through a bundle \(U\) filtered by degree-zero lines, since the inverse transform takes a skyscraper sheaf placed in degree \(d\) to such a line.

## What happens where sheets meet

Take degree zero and use adjunction to obtain
\[
 \psi^*h_*W\longrightarrow h'_*W'.
\]
On a general geometric fibre over the image of \(h'\), its image is the invariant space on the ordered sheets with coefficients in the external product of the images of \(\phi\). Indeed, first restrict to the open sets of the reduced images over which both sum maps are finite étale onto those images. The relative Frobenius square there is Cartesian. Thus before summation pullback identifies the sheets and then we apply \(\phi\) in each factor. The action of the symmetric group is free there after excluding the diagonals. A vector on one ordering gives by summation the invariant vector with that prescribed value and zero on other orbits. These coefficient spaces are nonzero since each coordinate is general. This excludes \(a<c\) and proves the assertion for arbitrary coefficients.

## Descent on the ordered product

Suppose \(a=c=d\) and \(N\) is numerically flat. The factorization through \(U\) gives an evaluation
\[
           h'^*\psi^* U\longrightarrow W'=N^{\boxtimes d}.
\]
It is permutation invariant, with the canonical permutation of coefficient factors understood. Indeed the inclusion of the image sheaf on the transform side is invariant by construction, and inversion and adjunction respect the action.

We show that its kernel comes from \(A'\). We use two observations.

* Pullback by \(h'\) preserves \(H^0\) and injects on \(H^1\) for bundles filtered by degree-zero lines. For the trivial line, injection on \(H^1\) follows by restriction to a single varying coordinate, since the dual inclusion of abelian varieties is a closed immersion. A nontrivial degree-zero line is acyclic on \(A'\) and remains nontrivial on that coordinate. The long exact sequences give the assertion by induction.
* The evaluation and its restrictions to the pulled-back filtration have constant rank. On every smooth projective test curve both bundles are semistable of degree zero, so the image is saturated. Indeed on a test curve of genus \(c'\), every factor after every Frobenius pullback embeds in a sum of copies of a fixed line of degree \(2c'+1\), by global generation of its twisted dual. A positive-slope subbundle of the tensor product would have unbounded slope under Frobenius, contradicting these embeddings. A rank drop is detected on the normalization of a curve through the drop meeting the open set of maximal rank, obtained by cutting with hypersurfaces.

At the first filtration step with a kernel, that kernel projects isomorphically to the new line, by constant rank and injectivity at the preceding step. The resulting splitting descends by the \(H^0\) observation applied after twisting by the inverse line. Divide out this line on the base and repeat. Thus the evaluation factors through a pulled-back quotient with a fibrewise injective last map.

Consequently on a general fibre the values of an image vector on **one ordering determine all the others**. But the permutation sum permits a nonzero value on any one unordered tuple and zero on all others. Hence \(\operatorname{Sym}^d X\to A'\) is birational by generic separability. Its rational inverse followed by Abel summation to \(J_X\) extends by [Weil’s extension theorem](https://www.jmilne.org/math/xnotes/AVs.pdf#page=4). Restriction to one varying coordinate makes the Abel map factor through \(A'\), so \(g\le d\). This already proves the bound for \(d<g\).

Finally if \(d=g\ge2\), let \(I\subset N\) be the saturation of the image of \(\phi\). The evaluation image contains \(I^{\boxtimes d}\) generically by the sheet calculation, hence everywhere since it is a subbundle. On the diagonal this image is fixed pointwise by every permutation. A transposition moves a pure tensor if \(\operatorname{rk} I\ge2\), giving the last contradiction. In the original assertion \(a=d=g\) requires \(n\ge2\), so this covers every case.

## Consequences

For a filtration, off a finite set of twists the degree-one cohomology sequences before and after pullback are short exact. The rank on a filtered space is at least the sum on its graded pieces. For a line, the kernel of pullback at a general point of any positive-dimensional translate is \(H^0(D,\mathcal B_e\otimes L)\) by the defining sequence and the projection formula. The source has dimension \(g-1\). This gives the asserted dimension bound and excludes abelian components.
