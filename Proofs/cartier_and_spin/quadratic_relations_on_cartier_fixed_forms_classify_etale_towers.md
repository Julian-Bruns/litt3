# Proof of quadratic relations on Cartier-fixed forms classify étale towers

## Tower reconstruction

Use the [cofinal levels](cartier_stable_quadrics_cut_out_cofinal_etale_levels.md#cofinal-covers) on either curve. For brevity call a level good if it has the three conclusions of that theorem.

### Ratios

Let \(T:U_X\to U_Y\) be a \(k\)-linear injection respecting quadrics. On a good \(D\) over \(X\), choose a single level \(E\) over \(Y\) containing \(T(U(D))\). Evaluate these images at the generic point of \(E\) using any nonzero rational differential as a frame. This gives a point of the quadrics of \(D\) over \(k(E)\), hence a rational map \(E\dashrightarrow D\) by the set-theoretic assertion after extending to an algebraic closure. The map is nonconstant since \(T\) preserves linear independence. It extends to a finite morphism of smooth projective curves. Its field embedding sends
\[
 \alpha/\beta\longmapsto T\alpha/T\beta\qquad(\alpha,\beta\in U(D),\ \beta\ne0).
\]
Such ratios generate \(k(D)\) by the embedding assertion. Therefore these embeddings are compatible under enlargement on either side. Cofinality gives a unique \(k\)-embedding \(\sigma:M_X\hookrightarrow M_Y\) acting as prescribed on ratios.

For an isomorphism of pairs the inverse gives the inverse field map. For any field isomorphism form \(k(Z)=\sigma k(X)\, k(Y)\) in \(M_Y\). Over either field this compositum lies in a finite étale level, hence the two maps of the smooth projective model \(Z\) are finite étale. Conversely a common étale source identifies the two maximal fields in a common separable closure by cofinality of étale refinements, identifying their differentials and all relations. Any field isomorphism acts in this way since the same compositum argument applies to arbitrary levels.

The ratio identity now makes an isomorphism \(T\) multiplication by a single rational function after the field identification. The function is constant. Indeed take a good level containing it. A pole contradicts regularity of the product with some form nonvanishing there, by basepoint freeness and unchanged orders under étale pullback. This proves the classification with \(k\)-linear maps.

### Keeping the fixed forms

Suppose \(T\) is extended from the indicated injection of fixed forms. The finite maps \(E\to D\) above are separable. Otherwise all ratios of images lie in \(k(E)^p\). For two independent fixed images \(\eta,\xi\), writing \(\eta=u^p\xi\) and applying Cartier gives \(\eta=u\xi\), impossible since \(u\) would be constant. The fixed spaces extend injectively by semilinear descent. In particular a separating variable stays separating in the target tower, giving separability of \(\sigma\).

On \(E\) write \(T\alpha=b\,\sigma^*\alpha\) for \(\alpha\in U(D)\), where \(\sigma^*\) denotes transport of differentials along the field embedding. The common rational multiplier \(b\) exists by the ratio identity. Since both maps commute with Cartier on \(U(D)\),
\[
 \mathcal C((b-b^p)\sigma^*\alpha)=0 .
\]
At a general point of \(E\) the finite map is étale, \(b\) is regular, and the pulled-back forms realize every length-\(p\) jet. Taking a form with jet \(t^{p-1}dt\) in a local parameter gives \(b-b^p=0\) at that point by the constant coefficient of Cartier. Thus \(b\in\mathbf F_p^\times\). The multiplier agrees across all good levels since they admit common good refinements. Conversely a separable field embedding transports regular fixed differentials to regular fixed differentials, using the finite maps on levels and the functoriality of Cartier. It preserves relations and is injective.

### Detecting surjectivity

Present the field embedding on the base by a finite separable \(E\to X\) for some étale \(E\to Y\). If \(E\to X\) is étale, the maximal étale field of the embedded \(X\) inside \(M_Y\) is \(M_Y\) itself. The image of \(M_X\) contains every such level since finite étale covers admit finite étale Galois closures and all their roots are included. Thus \(\sigma\) is onto.

Otherwise choose a ramification point \(P\) of \(E\to X\). Every image differential vanishes above \(P\). Indeed pass to a finite étale refinement of \(E\) containing the required embedded level of \(X\). The map to that level has the same local different as the map to \(X\), since both level changes are étale. Evaluation along any compatible sequence of points above \(P\) therefore annihilates the image. This functional on \(U_Y\) is nonzero by the good levels and kills every quadric by multiplication.

For arbitrarily large primes \(\ell\) the construction of the cofinal levels gives a cyclic degree-\(\ell\) stage above an intermediate level over \(E\). Over one lift of \(P\) to that intermediate level the evaluations on the \(\ell\) sheets have rank at least \(\ell-1\). All nontrivial characters are present with nonzero evaluations, and the character vectors are independent. Extend the sheets to compatible points in the tower. The resulting functionals still have rank at least \(\ell-1\) and annihilate the image. This gives infinite codimension over \(k\), equivalently over \(\mathbf F_p\) before scalar extension. Surjective maps plainly have no nonzero annihilator.

[Statement](../../Theorems/cartier_and_spin/quadratic_relations_on_cartier_fixed_forms_classify_etale_towers.md#tower-reconstruction)

## One finite system

Apply the finite-level ratio argument of the [classification theorem](#tower-reconstruction) to the injection on \(D\). Evaluation at the generic point of \(E\) gives a unique nonconstant map to \(D\). The fixed forms force separability and the length-\(p\) jet argument makes the multiplier a scalar in \(\mathbf F_p^\times\). Conversely separable pullback gives the indicated injection. Since \(U(D)\) generates \(\omega_D\), the common zero ideal on \(E\) is exactly the ideal of the image of the cotangent map inside \(\omega_E\), hence cuts out the different.

If the image has no common zero, composition with \(D\to X\) gives the first leg from \(E\), already equipped with the second leg \(E\to Y\). Conversely pull an actual common source back along \(D\to X\) and take one connected component as \(E\). The resulting two maps to \(D,Y\) are finite étale.

Finally a finite-dimensional image in \(V_Y\) lies on a single level. Any common zero gives an annihilator by compatible evaluation in the tower. In the other direction, a nonzero functional representing a point on \(U_Y\) is nonzero on some good level dominating the chosen level. There it is projective evaluation by the cofinal levels theorem. If it annihilates the image, that point descends to a common zero on the chosen level.

[Statement](../../Theorems/cartier_and_spin/quadratic_relations_on_cartier_fixed_forms_classify_etale_towers.md#one-finite-system)
