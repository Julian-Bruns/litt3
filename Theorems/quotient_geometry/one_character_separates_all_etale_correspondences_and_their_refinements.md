# One character separates all étale correspondences and their refinements

Let \(X,Y\) be smooth projective connected hyperbolic curves over an algebraically closed field, and fix a prime \(\ell\) invertible in that field. Write \(\Pi_Z=\pi_1^{\rm et}(Z)\). Choose **one** continuous character
\[
   \chi:\Pi_Y\longrightarrow T_\ell J_Y\hookrightarrow E^\times
\]
using the maximal abelian pro-\(\ell\) quotient and an injective homomorphism into the units of a finite extension \(E/\mathbf Q_\ell\).

For every connected span \(D=(X\xleftarrow{f}C\xrightarrow{g}Y)\) with \(f\) finite étale and \(g\) nonconstant, put \(V_D=f_*g^*\chi\), the induced representation of \(\Pi_X\) of dimension \(\deg f\). The second map can be required to be étale throughout.

* \(V_D\) is absolutely irreducible exactly when \(D\) is [jointly minimal](../../Definitions/correspondences.md). Two jointly minimal spans give isomorphic representations exactly when they are isomorphic over both endpoints.
* On **every** connected finite étale base change \(X'\to X\), restriction of such an irreducible representation is multiplicity free. Its irreducible summands are the representations of the connected pullback components, of dimensions their degrees over \(X'\).
* For any two spans \(D_i\), the dimension of \(\operatorname{Hom}_{\Pi_X}(V_{D_1},V_{D_2})\) is the number of connected components of \(C_1\times_X C_2\) on which the maps to \(Y\) agree. Their incidence operators give a basis. For a jointly minimal span, \(W\mapsto f_*(g^*\chi\otimes W)\) is fully faithful on finite-image representations of \(\Pi_C\). Different jointly minimal spans give mutually orthogonal images.

## Recognizing the second étale map

For a fixed \(f\), one can start with a character of \(\Pi_C\) taking values in the chosen copy of \(T_\ell J_Y\). To be \(g^*\chi\) for an étale map it must come from an integral homomorphism \(u:J_C\to J_Y\) on Tate modules. There is at most one such \(u\). It must have
\[
    \operatorname{Tr}(u u^\dagger)=2g_Y\, b_C/b_Y,\qquad b_Z=g_Z-1 .
\]
For such a homomorphism it suffices to check a translate of the Abel map composite on [one fixed fibre with jets](../jacobians/a_fixed_fibre_test_for_etale_maps_into_an_abel_jacobi_curve.md), including the derivative test there. For a proposed \(u\) this recovers the map when it exists.

Thus [the least degree over \(X\)](least_genus_and_the_order_of_common_etale_covers.md) is the least dimension of an irreducible representation induced in this way with a successful test. Irreducibility by itself is insufficient. Neither the test nor restriction gives an upper bound on the dimension of the first solution.

For any finite list of spans a single finite-order character can replace \(\chi\) in the irreducibility, comparison and incidence assertions on that list. A fixed finite-order character cannot retain the distinction after arbitrary refinements.

[Proof](../../Proofs/quotient_geometry/one_character_separates_all_etale_correspondences_and_their_refinements.md)
