# Proof by a Brill–Noether estimate and the Abel–Prym map

[Statement](../../Theorems/jacobians/a_prym_character_for_the_middle_line_subbundle_bound_in_rank_two.md). Denote the genus by \(b+1\) with \(b=4s\).

## Bounding the subline locus

Saturate the image of \(L\to G\) to a line \(N\) of degree \(s+r\), \(0\le r\le s\). The choice \(L=N(-E)\) costs at most \(r\) parameters. For fixed \(r\) it suffices to bound the dimension of the possible \(N\) in the Picard variety by \(2s-r\).

The tangent space to the scheme of saturated sublines at this inclusion has dimension
\[
   h^0((\det G)N^{-2})=2s-2r+h^0(K_C N^2(\det G)^{-1}).
\]
This follows by writing first-order deformations locally as graphs in \(G/N\) and applying Riemann–Roch. The bound follows wherever the last summand is at most \(r\). Otherwise the line in that summand lies in \(W^r_{2s+2r}(C)\). For \(r=0\) use the effective divisor bound. For \(r\ge1\), \(3r\le 2s+2r\le4s\) and the [special-series estimate](a_dimension_bound_for_special_series_away_from_low_genus_double_quotients.md) gives dimension at most \(2s-r\). The squaring map on the Picard variety is finite, as required.

## The character

Take the Prym \(P\) of the étale double with source \(C\), and write \(h=\dim P=2s\). Use a symmetric principal theta line \(H\) on \(P\). By [Mumford's Prym polarization theorem](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1974a--PrymVar-I-NC.pdf#page=8), the Jacobian polarization restricted to \(P\) is twice this polarization. Compose the Abel map with the dual of the inclusion under these polarizations to get \(f:C\to P\). Thus \(f^*\widehat P=P\subset J_C\) and \(\deg f^*H=2h\). For the degree, the Abel class is \(\Theta_C^{b}/b!\) for the Jacobian theta class. Intersecting with the pullback of \(H\) gives the linear coefficient of the normalized top intersection of \(\Theta_C+t f_*^*H\), where \(f_*:J_C\to P\) is the induced homomorphism. On the isogeny product of \(P\) with its orthogonal complement the ratio to the constant term is \((1+2t)^h\), since \(f_*\) restricts to multiplication by two on \(P\) and vanishes on the complement.

Pull back \([4]\) on \(P\) by \(f\), obtaining \(u:D\to C\) and \(j:D\to P\). This is connected since \(f^*:\widehat P\to J_C\) is injective, so no nontrivial character of \(P[4]\) pulls back trivially. Choose \(L_0^4=f^*H\) of degree \(s\), and put \(T=j^*H^4\otimes u^*L_0^{-1}\). Thus \(T^4=\mathcal O\).

Use the [multiplication-cover calculation](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) on \(P\) with \(R=\Phi_P(H^{-4})[h]\). It gives
\[
  h^0(D,u^*E\otimes j^*H^4)=4^h h^0(C,E\otimes f^*R)
\]
by the same character decomposition. Every \(f^*R\otimes f^*\xi\), \(\xi\in\widehat P\), has a section by translating a nonzero section on \(P\) and using semicontinuity. For \(\deg A\ge3s+1\), \(A L_0^{-1}\) is effective up to such a twist. Indeed the Abel image generates \(J_C/P\), of dimension \(2s+1\), and \(2s+1\) copies sum onto this quotient. Successive sums increase dimension until the whole quotient is reached, since otherwise the differences of the curve stabilize a proper sum. This proves the line assertion.

## Testing the plane

For general \(\alpha\in J_C\) put \(B=G L_0^{-1}\otimes\alpha\). By the subline estimate every \(B\otimes f^*\xi\) has zero sections. Indeed the excluded locus has dimension at most \(2s+\dim P=4s<\dim J_C\). Thus
\[
      \mathcal F=\Phi_P(f_* B)[1]
\]
is a bundle of rank \(2s=h\), with determinant \(H^4\) up to a degree-zero twist. For the determinant restrict the Jacobian transform to \(\widehat P\) by derived base change. Its determinant class is twice the Jacobian theta class by the [rank and determinant computation](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md#excluding-sections). Here \(f_* B\) denotes sheaf pushforward along the finite map \(f\).

As in that computation, vanishing of \(H^0(C,B\otimes f^*R\otimes f^*\xi)\) for general \(\xi\) follows by duality from acyclicity of \(\bigwedge^{h-1}\mathcal F\) under general degree-zero twist. The [support bound](polynomial_functors_preserve_the_sum_bound_on_fourier_mukai_support.md) applies since the transform of \(\mathcal F\) is supported on \(-f(C)\). Absorbing \(f^*\xi\) into \(\alpha\) proves generic vanishing.

In characteristic three for \(G=B_1\) this vanishing holds also for \(T^{-1}\) by Serre duality, \(B_1^\vee K_C=B_1\) and Euler characteristic zero. Choose \(\alpha\) of large prime order such that all powers \(\alpha^{3^i}\) avoid both exceptional loci by [torsion counting](torsion/a_dense_locally_cyclic_subgroup_avoiding_a_proper_closed_set.md). Since \(T^3=T^{-1}\), this proves ordinariness by the [Frobenius orbit argument](an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md). The line assertion absorbs every degree-zero twist from \(C\).

## Producing the curves

Given \(X\) of genus \(g\ge2\), take its connected Jacobian multiplication cover \(C\to X\) for \(2\ell\), with \(\ell\) an odd prime invertible in the field. The genus of \(C\) is \(1+(2\ell)^{2g}(g-1)\). Any involution in the deck group is fixed-point-free. An involution with quotient genus below \(s\) would be unique by Castelnuovo–Severi, since two different doubles of genera \(j,j'<s\) would give genus at most \(2j+2j'+1\). It would therefore commute with the deck group and descend to \(X\). It cannot be a deck transformation, whose quotient would have genus \(2s+1\).

Its descent acts trivially on \(J_X[\ell]\), by the character decomposition of this full abelian cover. But for a nontrivial involution the invariant \(\ell\)-torsion is pulled back from the quotient, by summing the two translates and dividing by two. That quotient has genus strictly below \(g\), a contradiction.
