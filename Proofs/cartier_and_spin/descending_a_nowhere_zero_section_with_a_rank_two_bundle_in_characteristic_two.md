# Proof by specializing horizontal lines to the given section

[Statement](../../Theorems/cartier_and_spin/descending_a_nowhere_zero_section_with_a_rank_two_bundle_in_characteristic_two.md). Set \(b=g-1\). We first arrange \(h^0(V)\equiv b\bmod2\). If needed, pass to a cover with positive two-rank by the [ordinary Prym construction](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes), then to a connected étale double \(v\). Now \(b\) is even and the new \(h^0\) is even as well. Indeed \(v_*\mathcal O\) is an extension of \(\mathcal O\) by itself. After tensoring with \(V\) the boundary on sections is alternating by Serre duality, since it pairs the extension class with the wedge of two sections. Its rank is even. Rename the curve and bundle.

## A pencil of descents

Fix a nowhere zero \(s\) of \(V\) and put \(E=V\theta^{-1}\), of trivial determinant. Use the [projective descent construction](projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md). It gives a projective connection \(\nabla_0\) represented in determinant-one frames by matrices with zero diagonal and locally exact off-diagonal entries. Vary it by adding \(t A_s\), \(t\in k\). In a frame of \(E\) and a frame of \(\theta\) squaring to \(dz\), with \(s=(a,c)\) in these frames, take
\[
             A_s=\begin{pmatrix}0&a^2\\c^2&0\end{pmatrix}dz .
\]
Modulo scalars this is intrinsic by the transformation rule for trace-zero matrices. Its entries are locally exact. Thus each \(\nabla_t\) gives
\[
       E\simeq F^*R_t\otimes(\det R_t)^{-1},\qquad
       \deg R_t\equiv h^0(V)\pmod2 ,
\]
and is the canonical horizontal projective structure in this description. Use also the induced projective connection on \(V\).

By the [rank-two subline bound](../jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md), or directly Mukai–Sakai, \(R_t\) has a saturated line \(B_t\) of degree at least \((\deg R_t-g)/2\). The corresponding horizontal subline of \(V\) has degree
\[
                   2\deg B_t+b-\deg R_t\ \ge -1 .
\]
It is even, hence nonnegative.

## Specializing the line

There are only finitely many possible nonnegative degrees \(d\), bounded by the maximum slope of \(V\). Parameterize pairs of a degree-\(d\) line \(N\) and a nonzero map \(v:N\to V\) up to scalar, allowing zeros. This is projective over \(\operatorname{Pic}^d X\). One can twist by a large divisor to form a projective bundle of sections and impose vanishing along that divisor. Horizontality at \(t\) is the closed equation
\[
            v\wedge\nabla_0 v+t\,v\wedge A_s v=0 ,
\]
computed on local generators of \(N\). The derivative of a change of generator contributes zero to the wedge. Homogenize over the projective parameter line.

At infinity the equation says \((v\wedge s)^2=0\) in local frames. Thus \(v\) factors through the original copy of \(\mathcal O\) in \(V\). Since \(d\ge0\), necessarily \(d=0\), \(N=\mathcal O\) and \(v\) is \(s\) up to scalar. The projective incidence has a component dominating the parameter line, by existence at every finite \(t\). Take the normalization of a projective integral curve on it still dominating the line, for instance by closing a closed point of the generic fibre. This curve passes over infinity through the specified subline. On an open neighbourhood the maps are nowhere zero by properness of \(X\).

## Odd torsion and the section

On this parameter curve the morphism to the Jacobian given by \(N\) passes through zero. Thus the [primary component criterion](../../Theorems/jacobians/torsion/prescribing_primary_components_on_subvarieties_of_abelian_varieties.md) gives a dense set of parameters with \(N\) of odd order avoiding any further prescribed finite set of primes. This also covers a constant morphism.

Choose such a finite parameter with a saturated line \(N\). A horizontal line in \(V\) has the form \(F^*B\otimes(\det R_t)^{-1}\otimes\theta\) for a subline \(B\subset R_t\), by descent of a horizontal projective coordinate. Explicitly the ratio in a pulled-back frame has zero differential and is a square, and the rational line downstairs extends by saturation. Trivialize \(N\) on its connected odd cyclic cover. Writing \(D=\det R_t\) and suppressing étale pullbacks, we have \(B^2D^{-1}\theta=\mathcal O\). Therefore \(W=R_t B^{-1}\) has a nowhere zero section, determinant \(\theta\), and \(F^*W=V\), as required.
