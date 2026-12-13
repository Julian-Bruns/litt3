# Proof by the zero divisor of an adjoint map

[Statement](../../Theorems/jacobians/sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md)

The local Wronskian of the two entries is invertible by assumption. A change of frame for \(G\) has entries killed by differentiation on \(C\), since they are \(q\)-th powers. The Wronskian therefore gives an isomorphism \(F^*\det G\simeq L^2 K_C\). This proves the degree formula.

A nonzero \(M\to G\) gives a nonzero map \(F^*M\to L\). Indeed, locally factor the largest common power of a parameter out of the entries of \(M\to G\). This contributes a multiple of \(q\) to the zero multiplicity on \(C\). The primitive pair contributes zero or one, by independence on first jets. Thus the zero divisor has degree \(m\) and all multiplicities are zero or one modulo \(q\).

Taking this divisor defines a finite morphism
\[
                      I_t(G)\longrightarrow\operatorname{Sym}^m C .
\]
For families the universal map after pullback along \(F\) gives a relative effective divisor, since it is nonzero on each fibre. The map is proper. Given a zero divisor \(D\), the identity \(F^*M=L(-D)\) leaves finitely many \(M\) since pullback on degree-zero Picard varieties is an isogeny. For fixed \(M\) the induced linear map to \(H^0(L\otimes F^*M^{-1})\) is injective, so \(D\) determines the map up to scalar. Apply the [complete-family bound](complete_families_of_divisors_with_multiplicities_zero_or_one_modulo_q.md) and use \((2m-(q-2)b)/q=d-b-2t\).

## Expected dimension

For completeness, write \(e=d-b-2t\). Over \(\operatorname{Pic}^t\) compute the cohomology of \(G\otimes M^{-1}\) by a map of bundles \(A\to B\), using a sufficiently large auxiliary divisor and restriction to it. Then \(I_t(G)\) is the zero scheme on the projective bundle of lines in \(A\) of the universal section of \(B(1)\). Hence every component has dimension at least
\[
               g+\operatorname{rk} A-1-\operatorname{rk} B=e .
\]

If \(e\ge0\), nonemptiness follows as well. If the fibre maps \(A\to B\) were injective, \(B-A\) would be represented by a bundle of rank \(b-e\). Negative rank is impossible. Otherwise Grothendieck–Riemann–Roch in rational cohomology gives
\[
                  c(B-A)=\exp(2\Theta),
\]
where \(\Theta\) is the principal theta class. Indeed for a normalized Poincaré line on the degree-zero Jacobian, the pushforward of half the square of its mixed first Chern class is \(-\Theta\), and higher powers vanish by the curve degree. Tensor with a fixed bundle of rank two and degree \(d-2t\), then negate the cohomology class. This gives Chern character \(b-e+2\Theta\), proving the formula. Thus \(c_{b-e+1}\ne0\) since \(b-e+1\le g\), a contradiction.

In the stated range \(e\ge0\) and \(\lceil m/q\rceil\le e\). The zero scheme consequently has the expected codimension everywhere in a smooth ambient space and is a local complete intersection.

If \(e\ge g\) every line of degree \(t\) works by Riemann–Roch. For \(0\le e<g\), push the fundamental cycle of the zero scheme to \(\operatorname{Pic}^t\). The projective bundle formula applied to \(c_{\operatorname{rk} B}(B(1))\) gives \(c_{g-e}(B-A)\ne0\), so the image has dimension \(e\).

For \(B_1\) take \(q=3\) and the adjoint of the inclusion into \(F_* K_C\). The two entries locally are \(dz,z\,dz\), giving the required first jets. Here \(d=2b\) and \(L=K_C\).
