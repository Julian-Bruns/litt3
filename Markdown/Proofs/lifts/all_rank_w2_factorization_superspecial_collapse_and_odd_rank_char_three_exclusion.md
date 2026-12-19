# A slope comparison and one map into a plane

[Statement](../../Theorems/lifts/all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md). Use the [splitting formula](conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md#the-splitting-formula) with the global Hodge lift, so \(\alpha_{ij}=0\). Under \(E=L\otimes U\) the conjugate subbundle and quotient are \(F^*L^{\mp1}\otimes F^*U\). Both the transition \(h_{ij}F^*\theta\) and connection term \(\zeta_i F^*\theta\) are the corresponding rank-two terms tensored with the identity on \(F^*U\). This gives \(V\), including its symplectic form and extension class. In local coordinates with Frobenius lifting \(t\mapsto t^p\), the off-diagonal connection coefficient in horizontal frames is \(t^{p-1}\), using the identification \(L^2=\omega_X\). Taking \(p\) derivatives gives \((p-1)!=-1\) in that entry and zero elsewhere. The kernel of the \(p\)-curvature is \(F^*L^{-1}\).

## A single slope inequality

Put \(b=g-1,\ a=\mu_{\max}(U)\ge0\). For the maximal slope piece \(U_0\subset U\) of rank \(s\), the subbundle \(V\otimes F^*U_0\) is horizontal of degree \(2spa\). Write \(t\) for the rank of its intersection with \(E\). Kodaira–Spencer sends that intersection injectively into the image in \(E^\vee\) tensored with \(\omega_X\), so \(t\le2s-t\). Bounding the two degrees by maximal slopes and using self-duality of \(U\) gives
\[
             2spa\le t(a+b)+(2s-t)(a-b)\le2sa .
\]
Thus \(a=0\), proving semistability. Apply [étale descent and uniqueness](conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md#etale-descent), also when starting with a lift on a cover, since semistability descends.

## The maximal line

Suppose \(V\) has a positive maximal line \(M\), of degree \(c\). The Hodge sequence gives \(\mu_{\max}(H)=b\), hence \(\mu_{\max}(F^*U)\le b-c\) by considering \(M\otimes F^*U\). Thus the projection of \(E\) into \(M^{-1}\otimes F^*U\) vanishes by slopes. Saturation and rank give \(E=M\otimes F^*U\), so \(c=b\). Its second fundamental form is induced by that of \(M\), which is therefore invertible. Comparing the pairings gives the stated isometry \(\Phi\). Iterating \(\Phi\) proves strong semistability.

Projecting \(M\) to \(F^*L\) gives the Hasse factor \(h\). It is nonzero by degree. Where \(M\) meets the horizontal kernel its derivative is the invertible second fundamental form, proving simplicity and generic ordinarity. Changing \(L\) by a two-torsion line twists \(V\) and \(M\) by its Frobenius pullback, leaving the zeros unchanged.

## The alternative

Suppose \(V\) is semistable. Let \(W\) be the positive part of the Harder–Narasimhan filtration of \(F^*U\). The quotient by \(W\) has maximal slope at most zero. After étale pullback \(V\) has a [line flag](../../Theorems/sections/line_flags_with_bounded_degrees_on_finite_etale_covers.md) with both normalized degrees less than \(b\). Thus every map from \(E\) to \(V\otimes(F^*U/W)\) vanishes by slopes. We obtain
\[
                       E\subset V\otimes W .
\]
Self-duality gives \(2\operatorname{rk} W\le r\), so this is equality of saturated bundles. The slope of \(W\) is \(b\) and \(W\) is semistable, since a higher-slope subbundle would contradict semistability of \(E\) after tensoring it by \(V\). The negative quotient is its dual by orthogonality. Projecting the \(V\)-factor to \(F^*L\) gives the constant Hasse rank \(r/2\).

The canonical connection preserves the symmetric form on \(F^*U\). Differentiating its restriction, zero on \(W\), makes the second fundamental form of \(W\) alternating under \(F^*U/W=W^\vee\). Tensoring this map with \(V\) gives Kodaira–Spencer, so the alternating form is perfect. Hence \(\operatorname{rk}W\) is even. This proves the alternative without claiming that it occurs.

## Finite frames

Taking determinants gives \(\eta^r=1\) since \((\det U)^2=1\). Trivialize \(\eta\) by a unit section on a cover of degree at most two. There \(\Phi\) is a Frobenius periodicity. The frames fixed by this periodicity form a finite étale \(\mathrm{GL}_r(\mathbf F_p)\)-torsor by Lang's theorem. The form in such a frame is a constant matrix \(q\) over \(\mathbf F_p\).

Take a connected Galois closure over \(X\). Deck transformations act on a chosen frame by constant matrices since the curve is proper. They preserve \(q\) and the periodicity up to the sign on the unit section, giving \(A^{(p)}=\pm A\). Divide out the kernel of this action. The frame and the unit section both descend, since the identity matrix has positive sign. This proves the claimed bound and splitting. Finally every iterated Frobenius pullback of \(U\) is a line twist of \(U\), giving strong stability when \(E\) is stable.
