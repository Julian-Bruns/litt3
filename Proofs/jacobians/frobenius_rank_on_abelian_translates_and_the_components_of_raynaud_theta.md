# Permuting sheets detects the rank of Frobenius

[Statement](../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md)

Absorb the translation in \(E\). Set \(a=\min(d,n(g-1))\). We will test rank \(a\) by summing permutations of \(a\) copies. On cohomology in degree one this alternates the factors. On a general geometric fibre the permutations move different sheets.

## A family over the dual abelian variety

Write \(A=B^\vee\). Using a base point, let \(u:D\to A\) be the Abel map followed by the quotient dual to the inclusion of \(B\). The quotient has smooth connected kernel. Thus \(u^*\) injects invariant differentials into \(H^0(D,\omega_D)\). The sum map
\[
 h:D^a\longrightarrow A,\qquad (x_1,\dots,x_a)\longmapsto\sum u(x_i)
\]
has rank \(a\) at a general tuple. Indeed evaluations at points span the dual of the space of pulled-back differentials, so \(a\le d\) general evaluations are independent. In particular \(h\) is generically finite separable onto its image. Write \(h':X^a\to A'\) for its inverse Frobenius twist, with \(\psi:A'\to A\) the relative \(q\)-Frobenius.

Put \(W=E^{\boxtimes a}\) and \(W'=(F^*E)^{\boxtimes a}\). Consider
\[
 T:Rh_*W\longrightarrow \psi_* Rh'_* W'
\]
given by Frobenius pullback followed by the sum of all permutations of the factors, with their canonical action on the external tensor product. There is no division by \(a!\).

Apply the ordinary covariant Fourier–Mukai transform with normalized Poincaré line on \(A\times B\). At \(L\in B\) the derived fibres of the two transforms are
\[
 R\Gamma(D,E\otimes L)^{\otimes a},\qquad
 R\Gamma(X,F^*(E\otimes L))^{\otimes a}.
\]
This follows from the projection formula, the product rule for degree-zero lines under addition, and Künneth. The fibre map is the tensor power of pullback followed by the permutation sum.

Both transforms are sheaves placed in degree \(a\), locally free off a finite set. Indeed each has perfect amplitude \([0,a]\). A degree-zero twist of a semistable degree-zero bundle has a section only when the inverse line occurs among its stable factors. The kernel of pullback on degree-zero lines is finite. Thus off finitely many points only degree \(a\) occurs. Locally at a remaining point use a free complex of length \(a\) over the regular local ring of dimension \(d\). Inductively the cokernel entering position \(i<a\) has projective dimension at most \(i\), hence depth at least \(d-i>0\). Its finite-length kernel at the next differential vanishes. This also shows that the final sheaf has no finite-length subsheaf if \(a<d\).

Suppose the indicated rank is less than \(a\) at the generic point. Permuting degree-one factors supplies the signs, so the transformed map vanishes generically. This holds also in characteristic two by pairing terms with repeated vectors. Its image is therefore of finite length. By [Mukai inversion, Theorem 2.2](https://doi.org/10.1017/S002776300001922X), if \(a=d\) the original map factors through a bundle \(U\) filtered by degree-zero lines. Indeed the inverse transform takes a skyscraper sheaf placed in degree \(d\) to such a line. If \(a<d\), the map is zero.

## What happens where sheets meet

Take degree zero and use adjunction to obtain
\[
 \psi^*h_*W\longrightarrow h'_*W'.
\]
On a general geometric fibre over the image of \(h'\), its image is the full invariant space on the ordered sheets. Indeed, first restrict to the open sets of the reduced images over which both sum maps are finite étale onto those images. The relative Frobenius square there is Cartesian. Thus before summation the adjoint map identifies the sheets and their coefficient spaces. The action of the symmetric group is free there after excluding the diagonals. A vector on one ordering gives by summation the invariant vector with that prescribed value and zero on other orbits. In particular the map is nonzero, settling \(a<d\).

Now \(a=d\). The map factors through \(\psi^*U\). Take a normal projective model \(P\) of the Galois closure of \(k(X^d)/k(A')\), carrying the Galois action and all the sheet maps \(s:P\to X^d\). For example take the normalization of the closure of the generic ordered list of sheets over \(A'\), with the Galois group permuting the entries. Write \(\pi:P\to A'\). Each pair \(s,t\) gives an evaluation map
\[
 \pi^*\psi^*U\longrightarrow s^*W'\oplus t^*W'.
\]

This map has constant rank. On every smooth projective test curve both bundles are semistable of degree zero, so the image is saturated. For the tensor products here, on a test curve of genus \(c\) each factor after any further Frobenius pullback embeds in a sum of copies of a fixed line of degree \(2c+1\), by global generation of its twisted dual. A positive-slope subbundle of the tensor product would have arbitrarily large slope after Frobenius pullback, contradicting those embeddings. A rank drop on \(P\) would persist on the normalization of an integral curve through a point of the drop meeting the open set of maximal rank, obtained by cutting with hypersurfaces.

Suppose two sheets meet at a point of \(P\). The two evaluations there agree, since both come from the same map \(h'^*\psi^*U\to W'\). If the sheets have different unordered tuples generically, the invariant vectors give arbitrary independent evaluations there, contradicting constant rank. Thus \(t=\sigma s\) for a permutation \(\sigma\). The image contains the graph of the factor permutation generically and therefore everywhere, since it is a subbundle. At the meeting point that graph lies in the diagonal. If \(n>1\), this forces \(\sigma=1\). A nontrivial permutation of equal tensor factors of dimension at least two moves a pure tensor.

Every divisorial inertia element over \(A'\) fixes a point of \(P\). Indeed it fixes the centre of the corresponding valuation and acts trivially on its residue field, hence fixes its closure pointwise. Thus all inertia fixes each unordered sheet, and for \(n>1\) even each ordered sheet. The normalization of \(A'\) in the corresponding intermediate field is étale by [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BJE). This étale factor is trivial. The map \(h'\) lifts to the normalization by normality, and restricting to one coordinate gives a surjection on fundamental groups by the Abel map and the quotient with connected kernel.

Consequently \(\operatorname{Sym}^d X\to A'\) is birational. Its rational inverse followed by the sum of the Abel maps to \(J_X\) extends to a morphism by [Weil’s extension theorem](https://www.jmilne.org/math/xnotes/AVs.pdf#page=4). Restricting to one varying point makes the Abel map factor through \(A'\), forcing \(g\le d\) by the universal property of \(J_X\). Hence \(d=g\), so \(a=d\) requires \(n>1\). But then the ordered map \(X^d\to A'\) would itself be birational, impossible since its degree is at least \(d!>1\).

## Consequences

For a filtration, off a finite set of twists the degree-one cohomology sequences before and after pullback are short exact. The rank on a filtered space is at least the sum on its graded pieces. For a line, the kernel of pullback at a general point of any positive-dimensional translate is \(H^0(D,\mathcal B_e\otimes L)\) by the defining sequence and the projection formula. The source has dimension \(g-1\). This gives the asserted dimension bound and excludes abelian components.
