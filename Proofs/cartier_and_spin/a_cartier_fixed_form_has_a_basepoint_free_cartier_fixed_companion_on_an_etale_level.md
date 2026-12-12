# Proof by separating the evaluations on different sheets

[Statement](../../Theorems/cartier_and_spin/a_cartier_fixed_form_has_a_basepoint_free_cartier_fixed_companion_on_an_etale_level.md). Write \(\gamma\) for the \(p\)-rank. Choose a cyclic étale \(\pi:D'\to D\) of sufficiently large prime degree \(\ell\ne p\) with ordinary Prym by [Raynaud's theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). Thus
\[
 \gamma(D')-\gamma(D)=(\ell-1)(g(D)-1).
\]
Continue to denote \(\pi^*h\) by \(h\). Use the [translation space and residue pairing](residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md) on \(D'\). This is an \(\mathbf F_p\)-space \(A=A(D',h)\) whose elements are represented by forms \(w\) as in the statement, modulo \(\mathbf F_p h\). The principal parts of \(w/h\) at the zeros of \(h\) are well-defined on \(D'\).

## The span of the principal parts

For a curve \(T\) here write \(M(T)\) for the direct sum over zeros of \(h\) of the spaces of principal parts up to the vanishing orders of \(h\). The map
\[
 k\otimes_{\mathbf F_p} A\longrightarrow M(D')
\]
is injective. Indeed the perfect residue pairing on \(A\) is the restriction of a \(k\)-bilinear form on these principal parts, so a prime-field basis has nonsingular Gram matrix even over \(k\).

The map is equivariant for the cyclic group. The invariant subspace of \(A\) is \(A(D,h)\) by the definition using invariants of the union of fixed forms modulo \(\mathbf F_p h\). By the dimension formula for the residue pairing, the dimension contributed by the nontrivial characters is \(2(\gamma(D')-\gamma(D))\). This is exactly the corresponding dimension of \(M(D')\), as each coefficient at a zero downstairs gives a regular representation. Thus the image contains **all arrays of principal parts whose sum over each fibre is zero**. Here and below use parameters pulled up from \(D\).

## Nonvanishing over the prime field

Let \(P\) run through the zeros on \(D\), and number the lifts by \(1\le j\le\ell\). Write \(v_{Pj}\) for the linear function on \(k\otimes A\) giving the value of \(w\) in the chosen frame. This is a nonzero multiple of the leading principal-part coefficient, with the same multiplier throughout a fibre. For any specified scalars \(c_{Pj}\) consider
\[
 L=\prod_{P,j}(v_{Pj}-c_{Pj}).
\]
A polynomial in prime-field basis coordinates whose top homogeneous part survives modulo the ideal of the \(p\)-th powers of the variables cannot vanish on the entire prime-field grid. Indeed reduction by \(X_i^p-X_i\) preserves those top monomials with exponents below \(p\), and reduced polynomials are determined by the grid. The homogeneous ideal used for this test is invariant under all \(k\)-linear coordinate changes and pulls back into the corresponding ideal under linear substitutions.

For \(p>2\) restrict the top product to the zero-sum arrays above, taking only leading coefficients. In each fibre we get
\[
 -\left(\prod_{j<\ell} v_{Pj}\right)\sum_{j<\ell}v_{Pj}
\]
in independent variables. The factors for different \(P\) use disjoint variables. The product survives since all exponents are at most two.

For \(p=2\), write \(h=(a z^m+\cdots)\,dz\) at \(P\). The local fixed-form identity \(H'=H^2\) for the coefficient of \(h\) shows \(m\ge2\) even and the term of degree \(m+1\) vanishes. The first two principal-part coefficients of \(w/h\) on the prime-field grid are
\[
 v_{Pj}/a,\qquad v_{Pj}^2/a .
\]
Replace \(v_{P\ell}-c_{P\ell}\) in each fibre by the linear function given by \(a\) times the second coefficient, minus \(c_{P\ell}^2\). The zero set on the grid is unchanged. The new leading linear factors are independent over \(k\). Indeed on zero-sum arrays one may freely prescribe the first coefficients on the first \(\ell-1\) sheets and the second coefficient on the last. Thus the new top product survives modulo squares. This gives the desired \(w\) also in characteristic two.

## The three fibres

If necessary first pass to an étale cover with positive \(p\)-rank by the same ordinary Prym theorem. In characteristic two take \(x=w/h\) for the basepoint-free pair. By the [local calculation](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md) we have \(dx=x(x+1)h\). The map is nonconstant since the pencil generates a positive line, and the identity proves separability. Off the three fibres \(dx\) is a unit. At zeros of \(x\) or \(x+1\), \(h\) is a unit, so the different exponent is the order of that zero, which is even by Cartier fixedness. At poles interchange \(w,h\). The pole divisor is exactly the zero divisor of \(h\), giving the degree.
