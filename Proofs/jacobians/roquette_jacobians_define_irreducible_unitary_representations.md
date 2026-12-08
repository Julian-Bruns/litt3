# Proof by normalized polarizations and the affine group

## The Hilbert space of a tower

Fix an endpoint \(X\) for degree normalization. Both endpoint fields have maximal étale field \(M\), since the given source is finite étale over both. Any finite join in \(M\) of translates of either field is finite étale over each field in the join. For a finite level \(Z\) of the tower, set \(m_Z=(g(Z)-1)/(g(X)-1)\). A finite étale map \(f:Z'\to Z\) in the tower satisfies \(m_{Z'}=\deg(f)m_Z\). Isomorphic levels have the same \(m_Z\).

Choose a polarization of \(A\) and the canonical polarizations of the Jacobians. For \(a,b\in\operatorname{Hom}^0(A,JZ)\), use the real scalar product

\[
 (a,b)_Z = m_Z^{-1}\operatorname{Tr}(a^\dagger b),
\]

where \(\dagger\) is the polarized adjoint and the trace may be taken on the rational endomorphism algebra. Positivity is Rosati positivity. Pullback and norm are adjoint and \(f_*f^*=[\deg f]\). Thus pullback is an isometry for the displayed products. Take the real scalar extension of the direct limit and complete, then complexify. In the elliptic supersingular case one can instead use quaternionic scalars. The positive definite quaternion-valued pairing is \(m_Z^{-1}a^\dagger b\), and its projection from \(\mathbf H\) to the chosen \(\mathbf C\) defines the complex inner product for right multiplication by that copy of \(\mathbf C\).

An element of \(G\) takes a level to an isomorphic level, with the canonical polarization carried along. It defines an isometry on the direct limit and hence a unitary action on the completion. Vectors in the uncompleted space are fixed by open subgroups, which proves strong continuity by density. The action commutes with the right scalar action of \(\operatorname{End}^0(A)\).

For any finite étale level \(Z\), a vector in the direct limit can be evaluated at a higher level \(D\) that is Galois over \(Z\). Averaging over \(U_Z\) on this vector is the finite deck average. The relation \(f^* f_*=\sum_{\sigma\in\operatorname{Gal}(D/Z)}\sigma^*\) shows that the average lands in the space from \(JZ\). This space is finite-dimensional and closed. Since compact averaging is a bounded projection, its image on the full completion is the same space. If \(V\) is any compact open subgroup of \(H\), then \(V\cap U_X\) is open in \(U_X\) and corresponds to a finite étale level. The \(V\)-fixed space is contained in the finite-dimensional fixed space for \(V\cap U_X\).

In any nonzero closed \(H\)-invariant subspace, a nonzero vector is fixed by some compact open \(U\), by density and orthogonal projection from the smooth vectors. Generate a closed subspace from its \(U\)-fixed space. Every nonzero closed invariant subspace of the generated space has nonzero \(U\)-fixed space, since orthogonal projection commutes with \(H\) and cannot kill all the generating fixed vectors. Choose one minimizing the positive dimension of that fixed space. An orthogonal splitting into two nonzero invariant subspaces would give a smaller positive dimension, so this subspace is irreducible. A maximal orthogonal sum of irreducibles exhausts the representation, by applying the same argument to its orthogonal complement.

## Irreducibility and the kernel

The Jacobian of \(R_q\) is supersingular and isogenous over \(k\) to \(E^{(q-1)/2}\). Over \(\mathbf F_{q^2}\) the nonzero values of \(x^q-x\) satisfy \(u^q=-u\), so their quadratic characters are all \((-1)^{(q+1)/2}\). Counting points gives \(q^2+1+q(q-1)\) in the square case and \(q+1\) in the nonsquare case. Equality in the Weil bound forces every Frobenius eigenvalue over that field to be \(-q\) or \(+q\), respectively. The supersingular isogeny classification gives the stated power of \(E\). In the complex structure just defined the fixed space has dimension \(q-1\).

The translation group \((\mathbf F_q,+)\) has quotient of genus zero since its fixed field on \(R_q\) is \(k(y)\). Its invariants on the fixed space vanish by the norm and averaging identity, applied in the rational isogeny category. The automorphisms \(x\mapsto\lambda x, y\mapsto\sqrt\lambda\,y\) for \(\lambda\in\mathbf F_q^\times\) permute the nontrivial translation characters simply transitively. Each of the \(q-1\) nontrivial characters therefore occurs once, and any nonzero subspace invariant under translations and scalings contains all the character lines. These automorphisms act through the normalizer of \(U_Z\), since every automorphism of the finite curve lifts to the maximal étale field.

Let \(S\) be a closed invariant subspace of \(\mathcal W_Z\). Its orthogonal projector commutes with \(H\), so its restriction to \(\mathcal V_E^{U_Z}\) gives a projection commuting with the affine action. This restriction is zero or the identity by the preceding character calculation. The \(H\)-span of the fixed space is dense in \(\mathcal W_Z\), giving irreducibility.

The pointwise stabilizer of \(\mathcal V_E^{U_Z}\) in \(H\) is \(U_Z\). In fact a pointwise stabilizer element \(h\) makes the pulled-back Jacobians of \(Z\) and \(hZ\) coincide on a common higher level, since the maps from \(E\) generate the whole isotypic Jacobian. The [embedded Jacobian criterion](field_intersection_and_the_relative_prym.md) gives \(h(k(Z))=k(Z)\). Its induced automorphism on \(JZ\) is the identity by the same generation. A hyperbolic curve automorphism that acts trivially on the Jacobian is trivial. Indeed rational norm identifies the Jacobian of its cyclic quotient with the invariant part, so a nontrivial such automorphism would give a quotient of the same genus, against Hurwitz. The converse follows from deck invariance. Applying this stabilizer calculation to every translate gives the kernel formula.

Any additional copy of \(\mathcal W_Z\) would give one in its orthogonal complement, by orthogonal projection. It would have a nonzero \(U_Z\)-fixed vector there, even though all \(U_Z\)-fixed vectors of the tower lie in \(\mathcal W_Z\). Thus \(\mathcal W_Z\) has multiplicity one and an orthogonal endpoint space cannot be equivalent to it.

## The two endpoints

The orthogonal projector onto \(\mathcal W_Y\) carries the entire \(U_X\)-fixed space into \(\mathcal W_Y\cap\mathcal V_E^{U_X}\subset\mathcal W_Y\cap\mathcal W_X\). If it is nonzero there, irreducibility gives equality of the two spaces. If it is zero there, it is zero on the generating translates and the spaces are orthogonal. On the finite compositum level of \(k(X)\) and \(h(k(Y))\), the polarized pairing between the two spaces is, up to \(m_Z^{-1}\), the pairing with the mixed norm \(f_*g^*\) for the two actual projections \(f,g\). The isotypic Jacobians are generated by the maps from \(E\), so vanishing for all pairs of such vectors is equivalent to vanishing of the mixed norm itself.

For \(B,R_{125}\), a pointed order-\(31\) subgroup at infinity on \(R_{125}\) lifts into \(N_G(U_{R_{125}})\). The [pointed transfer and inertia bound](../../Theorems/quotient_geometry/local_actions/pointed_finite_actions_on_common_covers.md) prove that it generates a noncompact subgroup together with \(U_B\). Thus \(H\) is noncompact. A finite-dimensional \(\mathcal W_Z\) would be fixed pointwise by some open subgroup of \(U_Z\). Indeed fixed subspaces for a decreasing countable neighborhood basis in \(U_Z\) increase and their union is dense, by compact averaging on the dense smooth subspace. In finite dimension they eventually fill the space. The kernel would therefore be compact open and normal in \(H\). Such a subgroup \(N\subset U_Z\) gives a finite étale level \(M^N\) of genus at least two, with \(H/N\) faithfully acting on it. Its automorphism group is finite, making \(H\) compact. This contradiction proves the assertion for both irreducible spaces.

## The positive span

Use the [explicit positive span](../../Theorems/quotient_geometry/etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md). Write \(G=x^5-x\), \(y^2=G\), \(w^2=x^{25}-x\), and \(z=w/y\). On \(V_{25}\) the Bolza canonical pullbacks are

\[
 (z-bG)\,dx/y,\qquad (xz-bx^5G)\,dx/y,
 \qquad b^4=-1.
\]

The involution of the quadratic étale leg to \(R_{25}\) fixes \(x,w\) and negates \(y,z\). Tracing the two pullbacks gives \(2z^2\,dx/w\) and \(2xz^2\,dx/w\). Both are regular on \(R_{25}\), and their ratio \(x\) makes them independent over \(k\). On cotangent spaces this trace is the pullback of the mixed norm \(JR_{25}\xrightarrow{f^*} JV_{25}\xrightarrow{h_*} JB\), so that norm has surjective differential. The source is the field compositum of the endpoints because the \(R_{25}\) leg is quadratic and the Bolza field cannot be contained in \(k(R_{25})\). Such a containment would give a degree-eleven map \(R_{25}\to B\) and force both Bolza differentials to be invariant under the involution of \(V_{25}/R_{25}\), contrary to their nonzero odd parts. The dichotomy therefore gives coincidence already at the identity translate.
