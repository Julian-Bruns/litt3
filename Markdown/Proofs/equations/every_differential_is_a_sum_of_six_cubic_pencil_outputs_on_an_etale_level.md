# Proof by lifting one linear coefficient

[Statement](../../Theorems/equations/every_differential_is_a_sum_of_six_cubic_pencil_outputs_on_an_etale_level.md). Work on first twists, writing \(K\) for the canonical line there, \(b=g-1\) and \(E\) for the bundle of locally exact differentials. For orthogonal sections put
\[
 L_a(v)=T(a,v;a)
\]
viewed on the twist. This means that a fifth power of a differential is read as the scalar twist of the differential, using \(F^*K=\omega^5\). By the [cubic calculation](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md), this is linear in \(v\) and homogeneous quadratic in \(a\) over the structure sheaf of the twist.

As in the [construction of the pencils](etale_levels_carry_isotropic_pencils_with_prescribed_jets_in_characteristic_five.md#constructing-the-pair), choose on an étale level a line subbundle \(A\subset E\) of degree \(0<d<b/4\). Arrange that its local generator \(a\) has at worst simple zeros as a differential. Indeed the twisted bundle used for the inclusion is generated on a suitable level, and vanishing of the first two coefficients at a point costs two conditions. Scale \(b,d\) under further étale pullbacks.

There is an exact sequence
\[
 0\longrightarrow N\longrightarrow A^\perp
 \xrightarrow{\,L_a\,} K A^{-2}\longrightarrow0,\qquad
 0\longrightarrow A\longrightarrow N\longrightarrow A^2\longrightarrow0 .
\]
For surjectivity, if \(a\) is a unit, the degree-two coefficient of \(v\) is free under orthogonality and has nonzero multiplier in \(L_a(v)\). At a simple zero the constant coefficient of \(v\) is free and has multiplier \(-(a')^2\). The kernel contains \(A\), and \(\det A^\perp=KA\) by the alternating pairing, giving the second sequence.

## Two summands before removing base points

Choose generating sections \(s_1,s_2\) of \(A\) on a further étale level by [positive-line generation](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) and general choice. Write the scalar twist of \(\eta\) as
\[
 s_1^2 u_1+s_2^2 u_2,\qquad u_i\in H^0(K A^{-2}).
\]
This is possible on a further level since the kernel of the indicated surjection from two copies of \(K A^{-2}\) to \(K\) is the positive line \(K A^{-4}\), whose first cohomology dies on pullback. Likewise lift \(u_i\) to \(v_i\in H^0(A^\perp)\), since \(N\) is an extension of positive lines. Thus \(\eta^5\) is the sum of \(L_{s_i a}(v_i)\) in the stated convention.

We can make both \(v_i\) nowhere zero as sections of \(E\), with only simple zeros as differentials. Indeed we can vary the \(u_i\) by \((s_2^2 t,-s_1^2 t)\) with \(t\) ranging in a generating space of \(K A^{-4}\). Lift a basis of the variations and also generate \(N\) on a common further level. Then each \(v_i\) ranges over its full fibre of \(A^\perp\) away from the zeros of the other \(s_j\). At general points vanishing of the first two coefficients costs two conditions by the pairing formula. At the finitely many exceptional points, including zeros of \(a\), the variations still include the line \(A\) and so vanishing of both coefficients can be avoided. The simultaneous conclusion follows by dimension.

## Three evaluations for each quadratic

Fix \(i\), put \(v=v_i\), \(x=s_i a\). Since \(A\subset v^\perp\), the [second orthogonal complement argument](etale_levels_carry_isotropic_pencils_with_prescribed_jets_in_characteristic_five.md#constructing-the-pair) gives global generation of \(v^\perp\) on an étale level. A general section \(y\) there gives a pair \((y,v)\) as in the statement. Translation in the section space shows that \(y,x+y,x-y\) can all be taken to do so. Use
\[
 L_x(v)=\tfrac12 L_{x+y}(v)+\tfrac12 L_{x-y}(v)-L_y(v).
\]
Absorb each nonzero scalar in the second input. This proves the six-term assertion.

Finally proceed by induction on \(m\). Decompose a basis of \(E_0(X)\) in this way on a common level. By induction applied to that level, all exact inputs belong to \(E_{m-1}\) after further pullback. The original forms also belong to \(E_{m-1}\) there, so their decompositions put them in \(E_m\). Pullbacks preserve the filtration and the pairing, and a basis suffices by semilinearity.
