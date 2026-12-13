# Proof by exchanging the source and the parameter

[Statement](../../Theorems/jacobians/curves_of_pencils_and_their_first_unstable_frobenius_pullback.md)

## A maximal step forces étaleness

For rank two, let \(V\) be semistable but \(F^*V\) unstable, with maximal line \(N\) and quotient line \(L\). The second fundamental map for the canonical connection
\[
                        N\to L\otimes K
\]
is nonzero. Otherwise \(N\) descends under Frobenius, contradicting semistability. Indeed in a pulled-back frame the ratio defining the line would have derivative zero and hence be a \(p\)-th power. Thus the slope difference is at most \(2g-2\), with equality exactly for an isomorphism. In local frames this is just first-jet independence of the quotient entries.

Consequently any first-jet pencil \(F^{e*}G\to L\) on a hyperbolic curve gives a maximal step at \(e\). Its kernel has degree \(\deg L+2g-2\). No earlier pullback can be unstable since a destabilizing line would remain the unique maximal line at the last step, horizontal for the connection.

Suppose the projective bundle of \(G\) on \(C^{(e)}\) is pulled back from a rank-two bundle \(E\) on a curve \(D\) by a nonconstant map. Factor the map as a separable map of degree \(d\) to \(D^{(-a)}\) followed by \(a\)-fold relative Frobenius. After untwisting, write the separable part as \(u:C\to D^{(-e-a)}\). Semistability is preserved and reflected by separable pullback. This follows by taking a Galois closure and descending a unique destabilizing line at the generic point, then saturating. For unstable rank two the slope difference multiplies by the degree.

Taking \(n=e+a\), the \((n-1)\)-st pullback of \(E\) must therefore be semistable and the \(n\)-th unstable. Here one can use relative pullbacks from \(D\) to its successive inverse twists, equivalently absolute pullbacks followed by field twists. If the last difference is \(\Delta\), then
\[
            2g_C-2=d\Delta\ \le\ d(2g_D-2)\ \le\ 2g_C-2 .
\]
Thus \(g_D\ge2\), the step is maximal and \(u\) is étale.

## From sublines to pencils and back

Let \(\mathcal M\subset G\) be the family on \(C^{(e)}\times Z\). Dualizing gives a surjection \(G^\vee\to\mathcal M^{-1}\). At each point of \(C^{(e)}\) the two sections on \(Z\) are independent since evaluation has positive degree. This defines a morphism to the space of basepoint-free pencils of degree \(h\). This space can be constructed over \(\operatorname{Pic}^h Z\) using a Poincaré line with a sufficiently positive auxiliary divisor, the relative Grassmannian of two sections, the closed vanishing conditions on the auxiliary divisor and the open generation condition. The underlying lines vary by the [degree argument](a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md#small-evaluation-degree), so the image is a complete curve.

The pullback of its tautological two-space is \(G^\vee\) up to a line twist from \(C^{(e)}\). Thus the previous argument applies, since duals have the same projective bundle in rank two.

Conversely, pull \(E^\vee\) back to \(D^{(e-n)}\) by \(n-e\) steps. The last unstable quotient gives the required first-jet pencil on \(D^{(-n)}\). The universal evaluation on the product with \(Z\) dualizes to a family of saturated sublines, nonconstant since each pencil has positive degree. The construction persists under étale pullback.

For \(p=3,\ e=1\), uniqueness up to twist is [Zhao, Theorem 3.11](https://arxiv.org/pdf/1408.5117#page=14). Here is a direct identification. Twist \(G\) to make the final quotient \(K_C\), possible since \(2\deg L=3\deg G-2(g_C-1)\) and Frobenius pullback on Jacobians is surjective. Then \(G\subset F_* K_C\) is a subbundle by first jets, with quotient a line \(U\) of degree \(2g_C-2\). The perfect pairing by Cartier with \(F_*\mathcal O_C\) identifies the quotient with an inclusion \(K_{C^{(1)}}U^{-1}\to F_*\mathcal O_C\). Its adjoint is an isomorphism by degree zero. Thus up to twist this is the unit inclusion, and the original kernel is the exact-forms plane up to twist. The quotient map on \(F^*G\) is determined by the unique maximal line.

## Evaluation degree three

Two inequivalent pencils of degree three give a birational image of bidegree \((3,3)\), since the common factor degree divides three. Hence \(g_Z\le4\). In genus four the image would be smooth and the canonical embedding would be its Segre embedding by adjunction. A general fibre of every such pencil spans a line by Riemann–Roch and Clifford. The line lies on the smooth quadric since it meets it in length at least three. Thus the pencils come from the two rulings, contradicting variation.

In genus two every degree-three line has two sections and the ones with a base point form the ample theta translate \(K_Z+Z\). The complement contains no complete curve. In genus three every moving degree-three line is \(K_Z(-P)\) with two sections by Riemann–Roch. On a hyperelliptic curve this has a base point. Otherwise the canonical model is a smooth plane quartic, and these are all projections from points of the quartic. Their parameter space is \(Z\) itself, also scheme-theoretically on the reduced locus, since the residual degree-one divisor is recovered by the Abel embedding. This identifies \(D,E\).

Write \(f:C^{(e)}\to Z\) for the resulting map of degree \(l=p^{n-e}d\). On the product the inverse universal line is
\[
              \mathcal M^{-1}=K_Z(-\Gamma_f)\otimes U
\]
with \(U\) pulled from \(C^{(e)}\). Direct image to \(C^{(e)}\) gives \(G^\vee=f^*E\otimes U\), hence \(-\deg G=-4l+2\deg U\). Restriction to one parameter gives \(-t=-l+\deg U\). It follows that
\[
        \deg G-2t=2l,\qquad
        r=\deg L-p^e t=p^e l-(g_C-1),\qquad g_C-1=2d.
\]
This gives the cost.

In characteristic three with \(e=1\), positivity of \(t=(g_C-1)-l\) is exactly \(n=1\). Then \(c=1\) and the [single-remainder descent](a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md#the-plane-of-exact-forms-in-characteristic-three) and [rank theorem](../cartier_and_spin/a_moving_single_remainder_and_the_last_nonzero_cartier_power.md) force the Fermat quartic. Conversely on that quartic, the canonical line sections with coefficients \(z\) on the same quartic are exact and cut out \(3(z^{1/3})+(z^3)\). At the generic parameter the common zero of the two entries of the line map on the **first twist** has coordinates \(z\). Saturating gives a rational map from the parameter quartic to \(I_1(B_1)\), extending by properness. Every point of this scheme is saturated since the remainder degree is one. The zero curve is the graph of \(z\mapsto z^3\), so \(h=3\). Pullback through an étale map preserves \(h\).

Finally [Trivedi, Corollary 5.4 and Theorem 5.9 (Monsky)](https://arxiv.org/pdf/math/0402245#page=11) give for \(Z_\lambda\) both expressions for its Hilbert–Kunz multiplicity
\[
               3+\frac{\Delta^2}{16\cdot 3^{2s}}
                   =3+\frac1{3^{2n}} .
\]
Here \(s\) is the first unstable step of the canonical evaluation kernel and \(\Delta\) is two or four, with the strongly semistable case giving just three. Thus \(s=n,\ \Delta=4\), and \(Z_\lambda^{(-n)}\simeq Z_\lambda\) by the field of definition. The converse construction applies.
