# Proof by taking an equivariant curve in a product

[Statement](../../Theorems/jacobians/galois_jacobian_summands_in_hyperelliptic_etale_tails.md). First realize the two assertions on an auxiliary curve for any finite group \(H\). Give
\[
      P=(A^m\times C^m)^H\times\mathbf P(k[H]^{\oplus 3})
\]
the regular permutation action on the factors and the indicated linear action on the last space. The nonfree locus has codimension at least two by counting eigenspaces in three copies of the regular representation.

Intersect \(P/H\) with general hypersurfaces of sufficiently high degree down to a curve. This avoids the nonfree locus and is smooth by Bertini on the free quotient. Its inverse image \(D\) in \(P\) is a smooth connected curve with free \(H\)-action. Indeed it is an ample complete intersection, connected by the Koszul resolution and Serre vanishing applied by duality to the negative twists.

The pullback \(H^0(P,\Omega^1_P)\to H^0(D,\omega_D)\) is injective. Restriction to \(\Omega^1_P|_D\) is injective by the same Koszul argument with coefficients in \(\Omega^1_P\), and the conormal bundle is a sum of negative lines. This gives the required copies from \(C\), compatibly with Cartier by functoriality. It also makes \(JD\to (A^m)^H\) surjective, since the dual of its tangent map is injective. Split up to isogeny and average the splitting over \(H\).

## Transferring the action

Over \(X_0\) the degree bound \(c\) can be taken to be the original one times \(\deg(X_0/X)\), by taking a component after base change. Use \(H=G^n\) with \(2^n>c\). Choose \(U\to X_0\) finite étale with a separating map \(U\to D/H\) of degree at most \(c\). A connected component \(V'\) of the pullback of \(D\) is Galois over \(U\) with group \(H'\le H\) of index at most \(c\). Some projection \(H'\to G\) is onto, since otherwise the product of its coordinate images has index at least \(2^n\).

Put \(V=V'/K\) for the kernel \(K\) of this projection. Pullback to \(V'\) is injective on differentials by separability and on Jacobians up to isogeny by the norm. Restrict to one regular \(H'\)-orbit of the copies and take \(K\)-invariants. They are regular \(G\)-copies on \(V\), by étale descent of differentials and the norm projector for Jacobians. The latter uses rational coefficients only. A given \(G\)-action embeds in the regular power by \(a\mapsto(g^{-1}a)_g\), and the augmentation summand for a prime cyclic group lies in the Prym.
