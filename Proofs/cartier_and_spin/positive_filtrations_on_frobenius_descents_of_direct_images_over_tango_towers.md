# Proof using powers of an affine coordinate

[Statement](../../Theorems/cartier_and_spin/positive_filtrations_on_frobenius_descents_of_direct_images_over_tango_towers.md). Use [affine coordinates of level \(Q\)](affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md) and arrange the indicated roots. Write \(\mathcal P\subset F_*^{e+a}\mathcal O\) for the plane locally spanned by \(1,x_i\), with \(x_i\) an étale parameter and \(\mathcal P/\mathcal O=A\). Put
\[
                        W=U\otimes\operatorname{Sym}^{r-1}\mathcal P .
\]
Multiplication and the projection formula identify this locally with the span of the first \(r\) powers \(1,x_i,\ldots,x_i^{r-1}\) in a \(Q\)-power frame of \(N\). On every fibre these are independent in the truncated algebra of length \(Q\), by translating \(x_i\) to vanish at the point. They give a basis at length \(r\), which proves the Frobenius pullback isomorphism. The degree filtration in the coordinate gives the indicated line factors and starts with \(U\). For the trivial line the first term pulls back to the constant subline.

Use the [positive line theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) along the positive filtration. At each stage make the new line generated and kill the obstructions to lifting a basis of its sections through the earlier terms. Then \(r+1\) general sections generate since failure at any given point costs codimension two. Pulling back the evaluation sequence gives the assertion about relations.

For \(r=2,\ N=\theta\), the required Tango line is \(\theta\) and \(A^{Q/2}=U^Q=\theta\). A general section of the generated plane is nowhere zero since its vanishing costs codimension two at a fixed point. This persists under pullback. Vanishing in the fibre of \(F_*\theta\) means order at least two in \(\theta\), so the zeros are simple. If \(a\ge1\), the section and plane descend one step with determinant downstairs \(U^{4\cdot2^{a-1}}=\theta\). This gives the stated consequence by the intrinsic criterion for the secondary class.
