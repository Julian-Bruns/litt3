# Proof by a separable additive equation

[Statement](../../../Theorems/quotient_geometry/local_actions/invariant_principal_parts_and_elementary_abelian_subextensions.md)

The quotient of \((L/\mathcal O_L)^G\) by the image of \(K\) injects into \(H^1(G,\mathcal O_L)\). This group is finite dimensional over \(k\). Indeed it is finite over \(\mathcal O_K\) by the finite cochain complex in degrees zero through two, and becomes zero over \(K\) by additive Hilbert 90.

The Frobenius iterates of an invariant principal part therefore satisfy a nontrivial linear relation modulo \(K\). Factoring out the smallest Frobenius power gives
\[
           M(u^{p^a})=b+c,\qquad b\in K,\quad c\in\mathcal O_L,
\]
where \(M\in k[T]\) is additive with nonzero linear term. Hensel's lemma gives \(d\in\mathcal O_L\) with \(M(d)=c\). Now \(v=u^{p^a}-d\) has \(M(v)=b\), so \(\sigma v-v\) lies in the constant root group of \(M\). These differences define a homomorphism to a finite elementary abelian group, proving \(v\in E\). Conversely, the two conditions imply \((\sigma u-u)^{p^a}\) is integral for every \(\sigma\), as required.
