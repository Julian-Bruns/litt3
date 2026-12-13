# Eliminate the two middle terms of the de Rham complex

[Statement](../../Theorems/deformations/raynaud_cartier_semistability_simple_hasse_nondegeneracy_and_shimura_lift_growth.md). Let \(H\) be the de Rham bundle. In the horizontal conjugate sequence
\[
       0\longrightarrow F^*(E^{(1)})^\vee\longrightarrow H
                   \longrightarrow F^*E^{(1)}\longrightarrow0
\]
the outside terms have canonical connections. Push the de Rham complexes along \(F\). Under Cartier descent the connecting morphism is \(\theta^{(1)}\). Indeed in a [local splitting](conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md#the-splitting-formula) it is obtained by applying Cartier to \(\zeta_i F^*\theta^{(1)}\). Since it is invertible, the resulting sequence is
\[
 0\to(E^{(1)})^\vee\to F_*H\xrightarrow{\nabla}
 F_*(H\otimes\omega_X)\longrightarrow E^{(1)}\otimes\omega_{X^{(1)}}\to0 .
\]

The differential on \(F_*E\) projects isomorphically to \(F_*(E^\vee\otimes\omega_X)\) by Kodaira–Spencer. Cancel these two summands. The remaining differential has source \(F_*E^\vee\) and target \(F_*(E\otimes\omega_X)\), followed by \(C_B\). This proves the claimed presentation. Duality for the finite flat map \(F\) identifies the dual of its first arrow twisted by \(\omega_{X^{(1)}}\) with \(C_B\), giving the self-duality. Fibrewise injectivity of that arrow gives the local assertion since the Frobenius fibre has ring \(k[[t]]/(t^p)\).

By [Sun's direct image theorem](https://arxiv.org/abs/math/0611360), for semistable \(E\) the quotient presentation bounds the minimal slope below by \(\mu(F_*E^\vee)=(1-2/p)(g-1)\). Self-duality gives the upper bound. If \(K\) is unstable, its slopes strictly above the mean have total rank at most \((p-1)r/2\) by symmetry. Their total excess degree is a positive integer at most \((p-1)r(g-1)/p\). Finally the construction is étale local and additive on products, giving the two compatibility statements.
