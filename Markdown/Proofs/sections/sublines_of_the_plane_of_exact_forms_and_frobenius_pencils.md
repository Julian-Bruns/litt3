# Proof by the zero divisor of an adjoint map

[Statement](../../Theorems/sections/sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md)

## Bounding the largest line

An inclusion \(G\hookrightarrow F_*L\) sends every nonzero \(M\to G\) to a nonzero \(F^*M\to L\) by adjunction. Its divisor has degree \(m\). The construction works in families since the section is nonzero on each fibre. The map to the symmetric power is proper. For a given divisor \(D\), the equality \(F^*M=L(-D)\) leaves finitely many \(M\) since Frobenius pullback on degree-zero Picard varieties is an isogeny. For fixed \(M\) the section determines the original map up to scalar.

Thus \(T\le\ell/q\) with \(\epsilon=0\) at equality. Otherwise use \(\epsilon\le1\). Apply the [rank-two dimension formula](dimensions_and_maximal_lines_for_vector_bundles_on_curves.md), observing \(d-b-T-\epsilon\le T\) by \(e_T\le\epsilon\).

In the first-jet case the Wronskian gives an isomorphism \(F^*\det G\simeq L^2 K_C\), since the transition entries from \(G\) are killed by differentiation. Factoring out the common zero of a line map contributes a multiple of \(q\) to the adjoint order. The primitive pair contributes zero or one by first-jet independence. Substituting for \(\ell\) proves the range, using integrality of \(t\). If \(t=\ell/q\) and \(I_t\ne\varnothing\), the maximal lines are isolated with \(d-2T=2b/q\). The subline bound \(T=d/2-b/q\) gives stability, so the weighted inequality applies.

## Prescribing the remainder

For \(B_{1,C}\) use the local entries \(dz,z\,dz\) over cubes. Its determinant is \(K_{C^{(3)}}\) by the perfect alternating pairing \((df,dg)\mapsto\mathcal C(f\,dg)\). Impose vanishing at \(R\) by taking
\[
 E_R=\ker\big(B_{1,C}\to F_*(K_C|_R)\big)
                   \subset F_*(K_C(-R)).
\]
This removes one dimension per point, so \(\det E_R=K_{C^{(3)}}(-R^{(3)})\), of degree \(3t\).

An exact form of divisor \(3D+R\) gives a map \(M=\mathcal O(D^{(3)})\to E_R\) by sending the canonical rational section to the form. Locally one divides by cubes, preserving exactness. Conversely the adjoint of any line map in degree \(t\) is an isomorphism \(F^*M\simeq K_C(-R)\). Evaluating a rational frame gives an exact class with precisely this remainder. These constructions are inverse and \(M^3=\det E_R\), by twisting the adjoint isomorphism.

Hence if any such line exists then \(T=t\), \(\epsilon=0\), and each \(M\) determines just one class. For \(t<0\), two distinct saturated lines would wedge to a nonzero map of degree \(2t\) into degree \(3t<2t\). Otherwise use \(d-2T=t\) and \((\det E_R)M^{-2}=M\) in the weighted bound. A regular representative exists exactly for effective \(D\) up to linear equivalence.

For the fraction, write a nonzero regular Cartier-fixed form as \(h=dx/x\). Regularity forces every order of \(x\) to be divisible by three. If the orders of \(h\) are also multiples of three, \(h/x=-d(1/x)\) and \(xh=dx\) give two distinct classes with \(R=0\). Their ratio recovers \(x^2\) modulo cubes, hence \(x\) modulo cubes and thus \(h\). Count ordered distinct pairs using \(t=2b/3\), then divide by \(3^f-1\). For ordinary curves \(f=b+1\) and \(2^{4/3}<3\).
