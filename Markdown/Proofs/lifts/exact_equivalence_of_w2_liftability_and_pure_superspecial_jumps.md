# A scalar obstruction at each pole

[Statement](../../Theorems/lifts/exact_equivalence_of_w2_liftability_and_pure_superspecial_jumps.md). The [rank-two factorization](all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md) gives \(1\Rightarrow2\).

## From whole-fibre vanishing to a scalar form

Suppose \(B_x=0\) at each nonordinary point. The map cannot vanish identically, since then the Hodge bundle would be horizontal, contradicting Kodaira–Spencer. Thus it is generically invertible. There the Hodge and conjugate subbundles coincide on the fibre. Since the conjugate subbundle is horizontal, the derivative of \(B\) at \(x\) identifies with \(\theta_x\) in the induced frames. It is invertible. Consequently
\[
           E\simeq F^*E(-D),\qquad \deg D=(p-1)(g-1),
\]
and every elementary divisor exponent at \(D\) is one.

Choose \(P\) with \(P^{p-1}\simeq\mathcal O(D)\) by divisibility on the Jacobian. Then \(E\otimes P^{-1}\) is Frobenius periodic. Its fixed frames give a finite étale trivialization by Lang's theorem. In particular \(E\) is strongly semistable. On a connected such cover \(E=P^{\oplus r}\), using pullback notation. The isomorphism \(\theta\) forces \(P^2=\omega\), since a nonzero entry relates lines of equal degree. Normalize its constant matrix to the identity. In these coordinates \(B=h_0 A\), with \(h_0\) cutting out the pulled-back divisor and \(A\) a constant invertible matrix. By the [matrix identity](matrix_cartier_hasse_identity_for_polarized_abelian_schemes.md),
\[
                 I=C(h_0^{-2})\,A^{-t}A^{-1}.
\]
Thus \((F^*\theta)^{-1}K\) is scalar already on \(X\), say \(sI\), where \(K=(B^{-1})^\vee\theta B^{-1}\). The scalar descends entrywise, even when \(p\mid r\). Its divisor as a meromorphic section of \(\omega_X^{1-p}\) is \(-2D\). Therefore \(\eta=\mathcal O(D)\otimes\omega_X^{-(p-1)/2}\) is two-torsion and \(s=h^{-2}\) after scaling. The equation \(C(s)=1\) gives the stated equation after clearing \(h^p\).

## From a scalar form to a lift

Assume 3. Locally at a zero of \(h\), multiplication of the identity by \(B^\vee\) shows that \(B^{-1}\) has poles of order at most two. The determinant gives \(\operatorname{ord}(\det B)=r\) there and zero elsewhere. Compare the ordinary splitting \(s_{\rm ord}\) with a regular local crystalline splitting \(s_i\) as in the matrix proof. Their difference has the same pole order as \(B^{-1}\) and
\[
    d(s_{\rm ord}-s_i)=(h^{-2}-\zeta_i) F^*\theta
\]
in horizontal frames. A double pole on the left before differentiation would produce a triple pole since \(p\ne2\). Thus the poles are simple. This proves 2 by the determinant, and in particular strong semistability by the preceding argument.

Project the difference to \(F^*N\), where \(N=\operatorname{Sym}^2E^\vee/\theta(T_X)\). Its derivative is zero and it has at most simple poles. Horizontal coefficients are \(p\)-th powers, so the projection is regular. These projections split the projected conjugate extension in the sense that their differences give its cocycle up to sign. The [obstruction formula](conjugate_extension_class_detects_w2_liftability_of_arakelov_tight_families.md) now gives existence and uniqueness.

## Comparing lifts

A common base lift gives the same divisor by the rank-two factorization. Conversely, if the divisors agree, the product family satisfies 2. A lift of the product yields lifts of the factors over the same base. Indeed the two projectors preserve the lifted Hodge bundle since the obstruction maps \(E\to E^\vee\) vanish by semistability and opposite slopes, as in the [homomorphism proof](w2_subquotient_lifting_and_all_rank_collapse_of_w2_liftable_a1_families.md). The lifted summands are Lagrangian in their respective crystals. Uniqueness finishes the comparison.

In height two the orthogonal factor is a two-torsion line. Conversely a flat isomorphism up to such a twist preserves the positive maximal Hodge line and the kernel of \(p\)-curvature, so it preserves their coincidence divisor.
