# Proof by a plane of local primitives

[Statement](../../Theorems/quotient_geometry/symmetric_pencils_with_prescribed_poles_and_smallest_wild_different_on_etale_levels.md). Use absolute Frobenius \(F\). Pick a rational primitive \(t\) of \(\alpha\). Inside \(F_*\mathcal O_X(D)\) take the saturated rank-two subsheaf \(E\) with rational sections
\[
                        r=u^p+w^p t .
\]
These are exactly the rational functions with \(dr/\alpha\) a \(p\)-th power, allowing zero. Taking \(w\) gives an extension
\[
 0\longrightarrow\mathcal O_X\longrightarrow E\longrightarrow
                 \mathcal O_X((\operatorname{div}\alpha+D+S)/p)
                  \longrightarrow0 .
\]
Indeed write \(m=\operatorname{ord}_P\alpha\). Outside \(S\), regularity requires \(p\operatorname{ord}_P w+m\ge0\). At a pole it requires \(p\operatorname{ord}_P w+m\ge-\lambda_P-1\). These are sufficient since every excessive polar term in \(w^pt\) must then have order divisible by \(p\), so can be cancelled by \(u^p\). The constant term bundle is \(\mathcal O_X\) since the allowed pole orders are less than \(p\). This description commutes with étale pullback.

## Interpolation on the last level

The quotient line has degree \(a\). Every line subbundle of \(E\) has degree at most \(\deg D/p<a\) by adjunction into \(\mathcal O_X(D)\). Thus every line quotient is positive.

Apply [ordinary lifting](../jacobians/lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) to obtain a filtration by positive lines after one finite étale change, uniformly in the inputs. In characteristic three use the [ordinary Prym character](../jacobians/an_ordinary_prym_character_without_a_maximal_subline_hypothesis_in_characteristic_three.md). Otherwise take any nontrivial character of a cyclic cover with ordinary Prym. Riemann–Roch supplies a twisted section since \(a>b\). Existence of the ordinary character used above follows from [Raynaud's theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes).

On one further level make this plane separate all subschemes of a prescribed length by [uniform very ampleness](../jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md). Take length at least four, with an extra allowance to encode any prescribed jets in local frames. We can first enlarge the degree to have \(\deg v^*D\ge p+3\), applying very ampleness last.

## The map

At each point outside the pole set use a parameter \(z\) in which the completed plane consists of
\[
                 r=c(z)^p+d(z)^p z,\qquad c,d\in k[[z]] .
\]
Indeed divide \(t\) by a power of a parameter with exponent \(m\), which is a multiple of \(p\). The derivative of the result is a unit, so after removing the polar and constant terms that are \(p\)-th powers it is a parameter. At the poles, a unit coefficient in the quotient line is precisely the exact pole-order condition by differentiation.

Take a general section of the plane, with any stated prescriptions. At unspecified poles full pole order is open and available pointwise, so holds simultaneously. A finite ramification point requires \(d(0)=0\). The additional failure of \(d'(0)\ne0\) or of \(c'(0)\ne0\) costs another condition. The length-two interpolation and variation of the point in dimension one exclude both failures. Thus the expansion after the constant starts with nonzero terms of orders \(p,p+1\), giving index and different \(p\). At a pair of distinct points, ramification of both and equality of their values cost three conditions by interpolation. Such pairs vary in dimension two. The argument with one point prescribed costs two conditions at one moving point. This proves the simultaneous distinctness. These conditions use ordinary coefficients of the plane sections before taking \(p\)-th powers. Riemann–Hurwitz gives the stated count.

## Monodromy

Inertia at a finite branch value fixes all but \(p\) letters. Its wild subgroup has order \(p\) by the order of the symmetric group on those letters. Normality puts inertia in the affine group. Write \(c\mid p-1\) for the order of the tame quotient and \(j\ge1\) for the lower jump. By transitivity of differents through the degree-\(p\) sheet and the ramification group formula,
\[
                  cp+c-1=cp-1+j(p-1) .
\]
Hence \(c=p-1,\ j=1\).

A nontrivial block system is impossible. Each finite wild \(p\)-cycle fixes all blocks setwise since moving \(p\) blocks of size at least two would move too many letters. The whole inertia then fixes the blocks because its support is that same orbit. The induced cover of the line would be tame with possible branching only at infinity, impossible by Riemann–Hurwitz. Thus the group is primitive. [Jordan's theorem](https://arxiv.org/abs/1209.5169) gives the alternating group since the cycle fixes at least three letters. For odd \(p\) the affine group contains an odd \((p-1)\)-cycle, and for \(p=2\) there is a transposition. This proves full symmetry.

## The sharp test in characteristic three

First take only simple poles at \(R\), allowing the empty set. Let \(N\subset B_1\) be the saturated line of the exact class \(\alpha\), of degree \((2b-\deg R)/3\). Then
\[
                   E_R=B_1 N^{-1}.
\]
Indeed multiplication by \(\alpha\) identifies the generic plane of functions \(r=u^3+w^3t\) with all exact differentials, since \(dt,t\,dt\) are a basis over cubes. For the lattice at \(P\), divide \(\alpha\) by a cube to have order zero or one there. The product is regular precisely when \(r\) has at most the allowed pole. This is the claimed identification, including the convention of scalar multiplication by cubes.

If \(c>\delta_X\), take one étale level with a saturated line in \(B_1\) of normalized degree strictly greater than \(\deg N\). Tensoring by \(N^{-1}\) gives a positive subline of \(E_R\), where pullbacks are understood. For any admissible \(D\) one has \(D=R+2J\) with \(J\) reduced and disjoint from \(R\). Thus \(E_R\subset E_D\) and saturation still gives a positive line, with positive quotient by the adjunction bound. One preliminary level suffices for all \(c>\delta_X\) on this base, since one can choose the improving line for the smallest eligible \(\deg R\), independently of the class. The uniform interpolation proof now applies.

Conversely the constants give a nowhere vanishing section of \(E_R\). A nonconstant section on any level would be generically independent from it, since their ratio in the dependent case would be a global regular function in the bundle coordinates. Their determinant is a nonzero section of a positive line. At a zero, subtract a constant multiple of the first section from the second to get a nonzero section with a zero. Saturating it strictly improves the normalized degree of \(N\), impossible for \(c=\delta_X\).

Finally take a map \(t\) with different divisible by three, and move \(a\) to infinity. The orders of \(dt\) off that fibre are multiples of three. At a pole the order is the different exponent minus \(2e_P\), hence has residue \(e_P\) modulo three. Only zero and one are possible. Thus the residual degree is exactly
\[
                \deg t-3\sum_{P\mapsto a}\lfloor e_P/3\rfloor .
\]
This proves the bound. There must be a branch value, and every ramified index is at least three. Choosing such a value proves strictness. Two fully divisible fibres give the distinct Tango classes of \(dt\) and \(d(1/t)\) after moving them to infinity and zero. Conversely, given a Tango class \(df\), add a cube to \(f\) with strictly larger polar orders at every pole and no new poles, possible by Riemann–Roch. Now the polar fibre has all indices divisible by three, and so is the different. Given a pair, its [logarithmic difference](../cartier_and_spin/tango_pairs_and_five_term_relations_in_characteristic_three.md) is \(dt/t\) with triple divisor. Regularity makes all indices over zero and infinity divisible by three. Then \(dt\) and the different also have triple divisors.

Every rational above \(\delta_X\) occurs for an exact class on a level by the [spectrum theorem](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md). Apply the simple pole prescription there. This produces the stated symmetric maps and completes the equality.
