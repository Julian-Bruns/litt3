# Roquette Jacobians define irreducible unitary representations on an étale tower

Let \(k=\overline{\mathbf F}_p\) with \(p\) odd. Given two actual finite étale maps \(X\gets C\to Y\) of smooth projective connected hyperbolic curves, embed the two endpoint fields in the same maximal étale field \(M\). Put \(G=\operatorname{Aut}_k(M)\), write \(U_Z=\operatorname{Gal}(M/k(Z))\) for either endpoint, and take any open subgroup \(H\subset G\) containing both normalizers \(N_G(U_X)\) and \(N_G(U_Y)\).

For any simple abelian variety \(A/k\), the pullbacks of \(\operatorname{Hom}^0(A,JZ)\) along the finite étale levels carry a compatible positive definite form from the Jacobian polarizations, normalized by cover degree. In the complex Hilbert completion \(\mathcal V_A\), \(H\) acts unitarily. The \(U_Z\)-fixed space is precisely the complexification of \(\operatorname{Hom}^0(A,JZ)\). Every compact open subgroup of \(H\) has finite-dimensional fixed space.

Take \(A=E\) supersingular elliptic and use the right action of a copy of \(\mathbf C\) inside \(\operatorname{End}^0(E)\otimes_{\mathbf Q}\mathbf R\simeq\mathbf H\) for the complex structure. If \(Z=R_q\colon y^2=x^q-x\) with \(q=p^a\ge5\), the closed \(H\)-span \(\mathcal W_Z\) of \(\mathcal V_E^{U_Z}\) is complex irreducible. Its \(U_Z\)-fixed dimension is \(q-1\). Its kernel in \(H\) is the compact subgroup \(\bigcap_{h\in H}hU_Zh^{-1}\).

The unitary tower representation is a Hilbert direct sum of irreducibles. Each \(\mathcal W_Z\) occurs with multiplicity one.

For two Roquette endpoints, the irreducible subspaces either coincide or are orthogonal and inequivalent. Coincidence is equivalent to at least one nonzero mixed norm from a translate of one endpoint to the other, using the two projections from their field compositum. In the coincident case there is one irreducible representation with the two fixed dimensions and equal compact kernels for the two actions. In the orthogonal case every translated mixed norm vanishes. For **any two different** Roquette parameters both representations are infinite-dimensional. For Bolza and \(R_{125}\) the fixed dimensions are \(4\) and \(124\).

In fact, for any two Roquette curves and any single span with nonzero mixed norm \(T:JY\to JX\), changing only the endpoint automorphisms gives
\[
  \operatorname{span}_{\mathbf Q}
      \{\sigma^*T\tau^*:\sigma\in\operatorname{Aut}(X),\
                              \tau\in\operatorname{Aut}(Y)\}
       =\operatorname{Hom}^0(JY,JX).
\]
Thus one nonzero example spans the entire space on that same source. The [four Bolza fields on the positive double](../bolza/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md) give such examples.

[Proof](../../Proofs/towers/roquette_jacobians_define_irreducible_unitary_representations.md)
