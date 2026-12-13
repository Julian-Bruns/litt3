# Intersections of the two Lagrangian subbundles

[Statement](../../Theorems/deformations/hodge_bundle_semistability_and_crystalline_degeneration_for_arakelov_tight_families.md). The isomorphism \(\theta\) gives the slope symmetries. For the last Harder–Narasimhan quotient \(Q\) of \(E\), the bundle \(M=F^*Q^\vee\) lies horizontally in the conjugate subbundle \(F^*E^\vee\subset H\) of the de Rham bundle. Let \(s,t\) be the ranks of its intersection with \(E\) and its image in \(E^\vee\). Kodaira–Spencer embeds the intersection into the image tensored with \(\omega_X\), so \(s\le t\). Thus
\[
     -(s+t)pd=\deg M\le s(2b-d)-td\le(s+t)(b-d).
\]
This gives the first bound. Under generic ordinarity \(s=0\), giving \(d\ge0\).

## The local condition

Write \(C=F^*E^\vee\), so \(B\) is projection from \(E\) to \(H/C\). At \(x\), put \(K=E_x\cap C_x\). The first derivative from kernel to cokernel is
\[
                K\longrightarrow H_x/(C_x+E_x)\otimes\omega_{X,x}
                          \simeq K^\vee\otimes\omega_{X,x}.
\]
It is \(\theta_x|_K\) since \(C\) is horizontal and the two subspaces are Lagrangian. In local Smith bases this map is invertible exactly when every positive exponent is one.

Under that condition \(\dim(W_x\cap K)\le\dim K/2\) by isotropy. The inverse of \(B|_W\) is the corresponding diagonal block of \(B^{-1}\) in adapted frames, hence has at most simple poles. Therefore
\[
    (p-1)\deg W=\sum_x\dim(W_x\cap K)
      \le \tfrac12\sum_x\dim K=\tfrac12(p-1)rb.
\]
In rank two a destabilizing line \(W\) is isotropic by degree. If \(2b-d>pd\), it maps trivially to \(F^*(E/W)\), contradicting the bound.

## The endpoint in rank two

If \(d=0\), the maximal line \(W\) has degree \(2b\) and again \(B(W)\subset F^*W\). The induced line map on \(Q=E/W\) is an isomorphism by degree. Thus \(F^*Q^\vee\subset C\) projects isomorphically to \(Q^\vee\subset E^\vee\), so \(W\oplus F^*Q^\vee\subset H\) is a Lagrangian subbundle. It is horizontal. Indeed the derivative of \(W\) pairs to zero with \(W\) by isotropy for \(\theta\), and with \(F^*Q^\vee\) by horizontality and orthogonality. Its quotient \(W\) embeds horizontally in \(H/C=F^*E\). By Cartier descent \(W\) is a Frobenius pullback, so \(p\mid2b\).

Finally, twist \(E\) by an inverse theta characteristic. The resulting orthogonal plane has two isotropic directions, ordered on a finite étale cover of degree at most two. It splits there as a line and its dual. If semistable, both have degree zero and all Frobenius pullbacks are semistable. This descends to \(X\).
