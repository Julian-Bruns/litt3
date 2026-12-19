# Proof by taking symmetric products of an affine Čech cover

[Statement](../../Theorems/sections/cohomology_of_symmetric_products_with_vector_bundle_coefficients.md)

## Local structure

Near any cycle and base point, trivialize \(B\) on a neighborhood of its finite support. Such a frame exists over the semilocal ring, then spreads out. For a trivial bundle the invariant sheaf splits over \(a_1+\cdots+a_m=c\) into the direct images of the structure sheaves under addition
\[
                 \prod_i X^{(a_i)}\longrightarrow X^{(c)}
\]
with \(S\) understood. Indeed the tensor basis is permuted, and specifying an invariant on an orbit amounts to specifying a function fixed by the stabilizer. The addition maps are finite flat of the indicated multinomial degrees by smoothness and equal dimension. This proves local freeness and the rank. The argument works on open sets and for disjoint unions as well.

## A cosimplicial computation

Choose \(c+1\) affine opens of \(X\) obtained by omitting disjoint nonempty finite sets. Every cycle belongs to the symmetric product of one of these opens. Take the Čech nerve \(U_\bullet\) of their disjoint union over \(X\), so each \(U_i\) is affine. Use the augmented complex of direct images from \(U_i^{(c)}\times S\) of the invariant sheaves for the pulled-back bundle. The face maps induce restriction on these sheaves. The complex resolves \(B^{(c)}\). Over the symmetric product of any chosen open, insertion of its index gives an extra degeneracy on the Čech nerve, still an extra degeneracy after taking symmetric products, hence a contraction of the augmented complex.

The maps to \(X^{(c)}\times S\) and to \(S\) are affine, as can be checked over affine opens of \(S\) using separatedness. Write \(V^i\) for the direct image to \(S\) of \(B\) on \(U_i\times S\). The resulting complex computing \(Rq_{c*}B^{(c)}\) is the normalized cochain complex of
\[
                              \Gamma^c(V^\bullet).
\]
Indeed on an affine base the sections on the product are the relative tensor power of the sections, with permutation invariants exactly the divided power. No exactness of permutation invariants is needed.

## Changing the presentation

The [cosimplicial Dold–Kan equivalence](https://stacks.math.columbia.edu/tag/019H) identifies the normalized complex for \(V^\bullet\) with a presentation of \(Rq_*B\). We may replace this complex by \(D\to C\) before taking levelwise divided powers and normalizing again. Here are details of that step.

Locally on the base the terms \(V^i\) are projective modules, possibly of infinite rank, since each \(U_i\) is affine over the field. The normalized terms are direct summands. Truncate in degree one by taking the kernel there. The exact tail splits locally by dimension shifting over a regular affine ring of finite global dimension. In fact for each cycle module its positive Ext groups shift to arbitrarily high degrees along the tail. Thus the truncation map is locally a homotopy equivalence of complexes of projectives.

Two isomorphic two-term presentations by locally projective modules have a common such refinement. Take quasi-isomorphisms from a common complex \(Z\) and truncate it to degrees zero and one, quotienting in degree zero and taking the kernel in degree one. For the maps \(u,v\) to \(D\to C\) and \(D'\to C'\) use
\[
 N=(D\oplus D'\oplus Z^1)/
              \{(u^0x,v^0x,-dx):x\in Z^0\}.
\]
It maps to \(C\) by the differential on \(D\) plus \(u^1\), with kernel \(D'\), and onto \(C'\) with kernel \(D\), by the two cohomology isomorphisms. Hence \(D\oplus D'\to N\) maps to both presentations with locally split contractible kernels. This proves the claimed replacement. Indeed [homotopies pass in both directions](https://stacks.math.columbia.edu/tag/01A0) under Dold–Kan, and applying a functor levelwise preserves cosimplicial homotopies.

## The differential and the transform

For the finite two-term presentation, dualize to the simplicial module for \(C^\vee\to D^\vee\) and take the ordinary symmetric algebra levelwise. Its normalized chains are the bar complex of \(\operatorname{Sym} C^\vee\) with coefficients in \(\operatorname{Sym} D^\vee\) via the given map. Replace the bar resolution of the augmentation by the Koszul resolution, using the alternating sum into tensors on its exterior generators. Both are free resolutions locally and the map induces the identity on the augmentation. Taking internal degree \(c\) and dualizing back gives exactly the displayed complex. At a point one may split off the acyclic part of the presentation first.

Finally use the family \(B\) twisted by the Poincaré line via \(f\). The tensor product of its twisting lines descends via \(\sigma_c\) by multiplicativity of the normalized kernel. The formula just proved identifies the derived exterior power with \(\Phi_{\widehat P}(R\sigma_{c*} B^{(c)})[c]\). [Inversion](https://doi.org/10.1017/S002776300001922X) gives the result.

Off the negative of the sum image the derived fibres are zero. Otherwise, if the sum map dominates, on a dense open it is flat with fibres of dimension \(c-h\). By base change the hypercohomology under a twist there is the cohomology on that fibre shifted by \([c-h]\), so positive degrees vanish.
