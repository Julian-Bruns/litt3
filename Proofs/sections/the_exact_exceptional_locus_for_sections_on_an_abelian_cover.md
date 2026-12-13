# Proof by taking the fibre of a sum map

[Statement](../../Theorems/sections/the_exact_exceptional_locus_for_sections_on_an_abelian_cover.md)

## Reading the excess

Use the [Koszul comparison](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md#the-comparison-with-line-maps). The Koszul complex there is exact or resolves \(\mathcal O_I(1)\), so its twisted hypercohomology in degrees \(-2,-1\) vanishes. The comparison triangle gives, for every \(z\),
\[
 \frac{N(z)-r^2(h-n)}{r}
       = h^1(X,B\otimes f^*z\otimes f^*R)
       = \dim\mathbf H^0(P,(\mathbf L\!\bigwedge^c E)\otimes y_z^{-1}).
\]
Here \(R\) is the Raynaud bundle of the cover. The first equality is Riemann–Roch. By [cohomology of symmetric products](cohomology_of_symmetric_products_with_vector_bundle_coefficients.md#the-transform-for-a-family-of-twists), the last group is degree zero of the derived fibre at \(y_z\) of
\[
                        R\sigma_{c*} B^{(c)}[c-h].
\]

Suppose the fibre is finite. The map is finite near this fibre by properness. At each point upstairs, pull back \(h\) regular parameters at \(y_z\). The required group is Koszul homology in degree \(h-c\) on the resulting functions with coefficients in a free module of rank \(m^c\). In the regular local ring of dimension \(c\) take \(c\) general linear combinations of the functions forming a system of parameters, and complete the combinations to an invertible matrix. This is possible by successively avoiding the minimal primes of positive dimension since the common zero is isolated. The \(c\) parameters form a regular sequence. Modulo them the top remaining Koszul homology is the annihilator of the remaining functions. Its length is the length of the quotient by these functions by duality in the Artin Gorenstein complete intersection. This gives the formula including nonreduced fibres.

The map is generically finite onto its image. Successive sums of the image curve grow by one in dimension until they fill \(\widehat P\), since the differences generate \(\widehat P\). Use the origin at \(c=0\). The general fibre length is therefore the degree onto the image. Since \(z\mapsto y_z\) is a translated étale isogeny, the general-fibre lower bound extends to its whole inverse image of the sum by semicontinuity. For the full Jacobian the fibres are complete linear systems. A unique member gives a reduced point, and on the smooth part of theta the linear system has just one member by the determinant presentation of theta.

## The genus-two application

Here \(M=\mathcal O(\Theta)\). The restriction of \(M\) to \(X\) is \(\omega_X\) by adjunction, so \(T^2=\mathcal O\). If \(T\) were trivial, \(S\) would admit a pullback linearization under \(J_X[2]\). Translation lifts on \(M^2\) have commutators given by the nontrivial Weil pairing. Restriction preserves these scalars and any other lifts on the connected projective \(Y\) differ only by scalars. Thus the lifts cannot commute.

Write \(i:X\hookrightarrow J_X\) for the embedding, and identify the Jacobian with its dual by the polarization. For \(B=\mathcal O_X\) one has \(\Phi(i_*B)[1]=\mathcal I_0(\Theta)\). Indeed transform the sequence cutting out \(\Theta\). The map from \(\Phi(M^{-1})[2]=M\) to \(\Phi(\mathcal O_J)[2]=k(0)\) is nonzero by equivalence. For \(B=A\kappa^{-1}\) the answer is a translate, since a degree-zero line extends to the Jacobian. By the [transform calculation](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md#the-transform), the required dimension divided by four is the first cohomology dimension of a point ideal twisted by a negative principal polarization, which is one.

For \(B=G\kappa^{-1}\), stability gives no degree-zero subline. Its class in \(K_0(X)\) is \(2[\mathcal O_X]\) by rank and determinant. Thus \(\det E=M^2\) by the preceding calculation and \(y_0=0\). The fibre of \(\sigma_1=i\) there is one point if \(\kappa\) is effective, empty otherwise. This proves the claimed eight or zero.

In characteristic three take \(G=F_*\mathcal O_X/\mathcal O_X\) for absolute Frobenius. Its determinant is \(\omega_X\), since \((s,t)\mapsto C(s\,dt)\) is alternating and pairs the local basis \(z,z^2\) to \(2\,dz\) in a parameter \(z\). Any subline \(U\) maps to \(F_*\omega_X\), so \(3\deg U\le2\), giving stability. This bundle commutes with étale pullback. With \(\kappa\) noneffective the vanishing says Frobenius on \(H^1(Y,T)\) is injective, hence bijective, since \(T^3=T\). This is the ordinary Prym assertion.
