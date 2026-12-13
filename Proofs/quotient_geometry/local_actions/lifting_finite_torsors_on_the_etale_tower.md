# Lifting the component group first

[Statement](../../../Theorems/quotient_geometry/local_actions/lifting_finite_torsors_on_the_etale_tower.md)

We use [Esnault–Hô Hai–Sun, Theorems 2.9 and 3.5](https://page.mi.fu-berlin.de/esnault/preprints/helene/83nori070514c.pdf#page=13). Representations of \(\Lambda_X\) are the local finite bundles on pointed étale levels with morphisms after refinement. Restricting to levels above any one cover is cofinal, giving invariance. A finite quotient descends to one such level. Indeed its coordinate algebra factors through the connected part of some finite quotient of \(P_X\). Kill that quotient's component group on a connected étale level. The connected image stays full by invariance, giving the desired quotient there. Over a perfect field the reduced subgroup of each finite group scheme splits the component map, functorially. Taking limits gives \(P_X=\Lambda_X\rtimes\Pi_X\).

## Keeping the prescribed étale information

Put \(J=\ker(H\to G)\). We have
\[
        H/J^\circ=G\times_{\pi_0G}\pi_0H
\]
since the component map on \(J\) has image \(\ker(\pi_0H\to\pi_0G)\), as is also seen on \(k\)-points. Let \(D_0\) be the joint image of \(\Pi_X\) in \(\pi_0G\) and the additional finite étale quotient to be preserved. By [étale lifting](every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md), on an open subgroup we obtain \(D_0\times_{\pi_0G}\pi_0H\) surjectively over \(D_0\). Pair this with the restriction to \(G\). The image in \(H/J^\circ\) is full since it contains the connected part, supplied by \(\Lambda_X\), and projects onto the component group. Keep the whole new finite étale image in all subsequent steps. Thus we need only connected kernels. Replacing \(H\to G\) by \(D\times_G H\to D\) gives the fibre product assertion.

## A solvable connected kernel

In the solvable case induct on the length of the kernel, first lifting to the quotient of \(H\) by a minimal nontrivial normal subgroup scheme \(A\) inside the kernel. We can now write \(A=\ker(H\to G)\). It is connected and abelian by solvability and minimality. It has height one since the kernel of Frobenius is characteristic and nontrivial. Thus
\[
                    A\simeq\alpha_p^r\quad\text{or}\quad\mu_p^r .
\]
Indeed the image of Verschiebung is characteristic. If surjective it is an isomorphism and the dual is étale. Otherwise both Frobenius and Verschiebung vanish, giving the vector group kernel by the height-one classification.

Write \(Z\) for the current curve and \(T\) for its saturated \(G\)-torsor. Conjugation on \(A\) factors through \(G\). For \(A_T=T\times^G A\), existence of an \(H\)-lift with an identification of its induced torsor with \(T\) is obstructed by a class in \(H^2_{\rm fl}(Z,A_T)\). If one exists, the isomorphism classes with this identification form a torsor under \(H^1_{\rm fl}(Z,A_T)\). Indeed the stack of lifts is a gerbe locally equivalent to \(BA\), with automorphism sheaf twisted by exactly this action. See [Otabe, Lemma 4.31 and Remark 4.32](https://arxiv.org/pdf/1903.00726). There is a unique compatible pointing since \(A\) is connected. Pointed automorphisms of \(T\) are trivial by the fibre functor, so the identification introduces no ambiguity for pointed lifts.

Throughout, preserve the joint image in the component group and the given finite étale quotient. This preserves saturation of \(T\). If a lift is not saturated, its image maps onto \(G\) and intersects \(A\) in a proper \(G\)-invariant subgroup, necessarily trivial. The image therefore defines a section of \(H\to G\). In particular if a section exists, every nonsaturated lift on any permitted refinement is pulled back from the current level. Taking one such section as origin, it suffices to find a class outside the pullback of \(H^1_{\rm fl}(Z,A_T)\). If no section exists, any lift is already saturated.

## The two cohomology calculations

For \(A=\alpha_p^r\) its automorphisms are linear, by the primitive elements of its truncated polynomial algebra. The twist is the kernel of relative Frobenius of the vector bundle \(E\) associated to that representation. With the convention of absolute Frobenius \(F\) on \(Z\), its flat cohomology in degrees one and two is
\[
 H^i_{\rm fl}(Z,A_T)\simeq H^{i-1}(Z,B_1\otimes E)
 \quad(i=1,2),\qquad B_1=F_*\mathcal O_Z/\mathcal O_Z ,
\]
up to the scalar twist. In fact the flat resolution by the two vector groups gives the complex \(E\to F_*F^*E\) for cohomology. It is injective with the indicated cokernel. A Frobenius power of \(E\) is étale trivializable since the connected monodromy is finite, so \(F^*E\) is semistable of degree zero. The [Cartier lifting theorem with coefficients](../../../Theorems/cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md) kills the obstruction on a permitted level and makes the space of choices arbitrarily large there or on a further level. Use disjointness from the Galois cover of the joint étale image. The original space has finite dimension.

For \(A=\mu_p^r\), its dual twists to a simple étale \(\mathbf F_p\)-local system \(M\), since the automorphism group is constant and a proper submodule would give an invariant proper quotient of \(A\). We have
\[
 H^i_{\rm fl}(Z,A_T)=H^{2-i}_{\rm et}(Z,M)^\vee\qquad (i=1,2)
\]
as finite groups by [Artin–Milne, Corollary 4.9](https://www.jmilne.org/math/articles/1976c.pdf#page=14). In this use of flat duality the étale side has finite constant cohomology sheaves by proper base change, so the derived dual is ordinary finite group duality in reversed degrees. Hence the obstruction vanishes unless \(M\) is trivial of rank one. In that case \(H^2_{\rm fl}(Z,\mu_p)=\operatorname{Pic}(Z)/p=\mathbf Z/p\) by Kummer and vanishing of the Brauer group. A permitted level of degree divisible by \(p\) kills it. To get one, adjoin an independent étale \(C_p\) to the joint finite étale image on a further level and then take its kernel.

Finally let \(D_1\) be the étale image being kept, including the action on \(M\). On some permitted level one obtains the full group \(M^a\rtimes D_1\) over \(D_1\) for any \(a\), again by étale lifting. The coordinate cocycles give \(a\) independent classes of \(H^1_{\rm et}(-,M)\) by restriction to the kernel over \(D_1\). This gives arbitrarily many choices as required.

## Working over a common base

Use [base changes preserving a finite action](../../jacobians/changing_the_base_while_preserving_a_finite_etale_action.md) throughout. At each step enlarge \(Z\) to include all current finite étale quotients being preserved, including their Galois closures over the current base. Write \(D_i\) for the group of the enlarged cover over the relevant intermediate curve. For the [component lift](every_kernel_preserves_all_finite_lifting_problems_on_the_etale_tower.md#simultaneous-lifts-on-intermediate-curves) take \(B_i=D_i\times_{\pi_0G}\pi_0H\) there. For the additive kernel, the two uses of the Cartier lifting theorem are uniform generation and killing cohomology under the sharp quotient bound, both available by the base change result. To get arbitrarily many independent sections, first increase degree so the same bound holds after imposing values at as many points as required. For the multiplicative kernel use degree divisibility on the base, and take \(B_i=M^a\rtimes D_i\) for the cocycles. Carrying these steps out successively preserves the saturation of previous lifts by the connected-kernel argument.

## The special linear factors

For one indicated factor \(A=S_n^I\), use \(H\to G\) for the corresponding step of the series. Let \(L=\mathrm{SL}_n^I\rtimes\mathfrak S_I\) and \(\bar L=\mathrm{PGL}_n^I\rtimes\mathfrak S_I\). Using the prescribed homomorphism, form
\[
                    \widetilde H=H\times_{\bar L}L .
\]
This is finite and surjects onto \(H\). The subgroup \(N=\mathrm{SL}_n[1]^I\) embeds by \(z\mapsto(\bar z,z)\) as a normal subgroup. Indeed conjugation by \(H\) on \(A\) is the action through \(\bar L\), by the restriction hypothesis. The kernel of \(\widetilde H/N\to G\) is a quotient of \(\mu_n^I\), since \(N\) surjects onto \(A\). First lift to \(\widetilde H/N\) by the solvable case, allowing its extra étale part. Then
\[
               \widetilde H=(\widetilde H/N)
                                \times_{L^{(p)},\,F_L} L .
\]
The natural map is an isomorphism by comparison of the kernels over \(\widetilde H/N\). The [special linear lifting theorem](lifting_finite_actions_through_frobenius_of_special_linear_groups.md) gives a saturated lift through this step. Project it to \(H\). This whole argument works in the prescribed Galois diagram. For a series, lift one factor at a time starting at the top quotient. In a fibre product the same series works, with the action homomorphisms composed with the projection.

## When the action is automatic

Use the height-one correspondence between finite group schemes killed by Frobenius and restricted Lie algebras. The Lie algebra of \(S_n\) is \(\mathfrak s=\mathfrak{sl}_n/\{\text{scalar matrices in }\mathfrak{sl}_n\}\). We record the details in the stated automatic range \(p\nmid n\) or \(n\ge5\).

On the traceless diagonal modulo scalars the off-diagonal weights \(h_i-h_j\) are nonzero and distinct except for reversal in characteristic two. Indeed their coefficient vectors are compared modulo the constant vector. For \(n\ge5\) a spare coordinate forces that constant to be zero, and otherwise \(p\nmid n\) does the same by summing. The algebra is simple. An ideal containing a nonscalar diagonal yields a matrix unit by bracketing. An ideal with an off-diagonal part yields a weight vector by diagonal projections. In the reversal case bracket with a unit involving a third index to isolate one unit. Bracketing with matrix units now gives all off-diagonal units and diagonal differences.

Every derivation is induced by \(\mathfrak{pgl}_n\). On commuting diagonal elements the derivation rule makes each off-diagonal component of the derivation proportional to its weight. Subtract an inner matrix derivation to obtain one preserving the diagonal. Applying the rule to \([h,E_{ij}]\) shows that it kills the diagonal and preserves each weight space. For reversed pairs the relation \(E_{ij}=[E_{ik},E_{kj}]\) with \(k\) distinct shows that no reversed component occurs. Thus \(E_{ij}\) goes to \(a_{ij}E_{ij}\), with \(a_{ij}+a_{ji}=0\) and \(a_{ik}+a_{kj}=a_{ij}\) for distinct indices. These are diagonal matrix derivations. In rank two the first relation alone suffices.

Conjugation identifies \(\mathrm{PGL}_n\) with the identity component of the automorphism scheme of \(S_n\). Its kernel has zero Lie algebra and trivial geometric points, since even commuting with the matrix units modulo scalars forces a scalar. For geometric points one can also use ranks, since two conjugate rank-one nilpotents differing by a scalar must coincide. The tangent space of the automorphism scheme is bounded by the derivations just computed, so the closed image has full dimension and the scheme is smooth at the identity. For products the derivations preserve each simple summand by perfectness, and geometric automorphisms permute the simple ideals. Thus a connected acting group lands in the product of the projective linear groups.

In rank two and odd characteristic every geometric automorphism preserves the nondegenerate Killing form and the volume form \((u,v,w)\mapsto\operatorname{Kill}([u,v],w)\). It lies in the connected group \(\mathrm{SO}_3\) already filled by the adjoint \(\mathrm{PGL}_2\) by dimension. This gives the full permutation and inner action even for disconnected groups. In characteristic two \(\mathfrak{sl}_2\) is solvable with central derived algebra, so the first kernel and all its successive Frobenius extensions are solvable.

## Connected quotients

Realize \(B\) on a level and apply the result to \(A\to B\). Restricting to \(\Lambda_X\) preserves the surjection since \(A\) is connected. Over a fixed algebraic closure of a finite field there are countably many levels and only countably many finite group schemes, torsors and maps on them up to isomorphism, by finite presentation over a countable field. The stated class of finite connected groups is closed under quotients and subdirect products. For quotients take the images of a normal series. For a subdirect product of two groups, first project to one of them, then filter the kernel by intersection with the normal series of the other. These are normal steps for the whole subdirect product. Subgroups normal in a product of the listed simple groups are products of factors, by the description of ideals in the height-one Lie algebra. The solvable steps pass to subgroups and quotients as well.

The resulting inverse limits admit countable cofinal lists of finite quotients. Start with the prescribed common quotient. Refine alternately by the next quotient on either list, using the joint image on that side. The kernel in this step has the required series, so the other side can realize the same refinement surjectively over the previous quotient. Passing to inverse limits gives the asserted isomorphism.
