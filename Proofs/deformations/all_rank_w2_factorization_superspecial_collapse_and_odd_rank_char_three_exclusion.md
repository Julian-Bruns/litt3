# A slope comparison and one map into a plane

[Statement](../../Theorems/deformations/all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md). Use the [splitting formula](conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md#the-splitting-formula) with the global Hodge lift, so \(\alpha_{ij}=0\). Under \(E=L\otimes U\) the conjugate subbundle and quotient are \(F^*L^{\mp1}\otimes F^*U\). Both the transition \(h_{ij}F^*\theta\) and connection term \(\zeta_i F^*\theta\) are the corresponding rank-two terms tensored with the identity on \(F^*U\). This gives \(V\), including its symplectic form and extension class. In local coordinates with Frobenius lifting \(t\mapsto t^p\), the off-diagonal connection coefficient in horizontal frames is \(t^{p-1}\), using the identification \(L^2=\omega_X\). Taking \(p\) derivatives gives \((p-1)!=-1\) in that entry and zero elsewhere. The kernel of the \(p\)-curvature is \(F^*L^{-1}\).

## A single slope inequality

Set \(b=g-1\) and \(a_n=\mu_{\max}(F^{n*}U)\ge0\). Choose the maximal slope piece \(W\) of \(F^{(n+1)*}U\), of rank \(s\). Inside \(F^{n*}H\) the bundle \(F^{n*}V\otimes W\) has degree \(2s a_{n+1}\). Its intersection with \(F^{n*}E\) has rank \(t\). If the family is generically ordinary then \(t\le s\), since the conjugate half \(F^{(n+1)*}L^{-1}\otimes W\) projects generically injectively to \(F^{n*}E^\vee\). Bound the intersection and image by the maximal slopes on the two sides of the Hodge sequence. Self-duality of \(U\) gives
\[
 2s a_{n+1}\le t(a_n+p^n b)+(2s-t)(a_n-p^n b)\le 2s a_n .
\]
But \(a_{n+1}\ge p a_n\) by pullback. Thus all \(a_n=0\) in the generically ordinary case.

Even without ordinarity take \(n=0\) and use the pullback of the maximal slope piece of \(U\) for \(W\). This time \(V\otimes W\) is horizontal. Kodaira–Spencer therefore sends its intersection with \(E\) injectively into its image in \(E^\vee\) tensored with \(\omega_X\), giving \(t\le 2s-t\). The same inequality with \(p a_0\) in place of \(a_1\) gives \(a_0=0\).

## The maximal line

We now have strong semistability under either hypothesis. The inclusion \(E\hookrightarrow V\otimes F^*U\) gives a nonzero map
\[
                      E\otimes (F^*U)^\vee\longrightarrow V .
\]
Its source is semistable of slope \(b>0\) by the tensor theorem for strongly semistable bundles. Its image has rank one since \(\deg V=0\). The saturation \(M\) has degree at least \(b\). It cannot be horizontal, as the only invariant line for the \(p\)-curvature is the negative kernel. Its second fundamental form \(M\to M^{-1}\otimes\omega_X\) therefore forces equality of degrees and is an isomorphism. Uniqueness follows from negativity of \(V/M\). The original inclusion now identifies \(E=M\otimes F^*U\) by ranks and degrees. Comparing the second fundamental forms with their pairings gives the stated isometry.

Projecting \(M\) to \(F^*L\) gives the Hasse factor \(h\). It is nonzero by degree. Where \(M\) meets the horizontal kernel its derivative is the invertible second fundamental form, proving simplicity and generic ordinarity. Changing \(L\) by a two-torsion line twists \(V\) and \(M\) by its Frobenius pullback, leaving the zeros unchanged.

## Finite frames

Taking determinants gives \(\eta^r=1\) since \((\det U)^2=1\). Trivialize \(\eta\) by a unit section on a cover of degree at most two. There \(\Phi\) is a Frobenius periodicity. The frames fixed by this periodicity form a finite étale \(\mathrm{GL}_r(\mathbf F_p)\)-torsor by Lang's theorem. The form in such a frame is a constant matrix \(q\) over \(\mathbf F_p\).

Take a connected Galois closure over \(X\). Deck transformations act on a chosen frame by constant matrices since the curve is proper. They preserve \(q\) and the periodicity up to the sign on the unit section, giving \(A^{(p)}=\pm A\). Divide out the kernel of this action. The frame and the unit section both descend, since the identity matrix has positive sign. This proves the claimed bound and splitting. Finally every iterated Frobenius pullback of \(U\) is a line twist of \(U\), giving strong stability when \(E\) is stable.
