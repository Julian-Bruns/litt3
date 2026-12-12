# Wronskians of a line and its perpendicular

By the [Lagrangian description](lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md) the Wronskian identifies
\[
                  G=\bigwedge^2_0 B\otimes\theta^{-1}=F_*\theta
\]
with its isotropic equation \(C(s^2)=0\). Use the [two flags](../jacobians/a_section_with_split_symplectic_quotient_on_an_etale_level.md#the-two-flags). A line \(P\subset B\) corresponds to the totally isotropic plane \(U_P=(P\wedge P^\perp)\theta^{-1}\). Evaluation \(F^*U_P\to\theta\) is surjective precisely when the local generators of \(P\) have orders at most one as ordinary differentials. Indeed at leading order zero or one, the first two coefficients of a second form can be varied freely subject to orthogonality, by adjusting a higher coefficient. Thus their Wronskian can be a unit. At larger leading orders all these Wronskians vanish.

## Two successive Wronskians

For rational \(\beta,\gamma\) perpendicular to \(\omega\) we have
\[
       W(W(\omega,\beta),W(\omega,\gamma))
                         =-\omega^2\langle\beta,\gamma\rangle^5 .
\]
Take a separating primitive \(z\) with \(\omega=dz\). Modulo fifth-power multiples of \(\omega\), write \(\beta=(B_1z+B_2z^2)dz\) and likewise \(\gamma\) with coefficients \(C_i\), all over fifth powers. Indeed exactness removes exponent four, orthogonality exponent three. The two sides have coefficient \(2(B_1 C_2-B_2 C_1)\), since the pairing to the fifth power has coefficient \((B_1 C_2-B_2 C_1)/2\).

Now \(U_{\mathcal O\omega}=Q_\omega\theta^{-1}\). A constant basis of this trivial plane evaluates to \(a,b\) as in the statement, by the identity and the nondegenerate pairing on the quotient. Twisting the inner Wronskians down by \(\theta\) on the direct image divides their ordinary values by a fifth-power frame, giving the asserted identity in \(K^2\).

Conversely, the basepoint-free sections \(a,b\) are independent in every fibre of \(F_*\theta\). In fact their ratio has different order zero or two by the Wronskian, hence index one or three. Their products give isotropy. Thus the plane recovers a line \(P\subset B\) with \(P^2=\mathcal O\). Trivialize it if necessary by the associated étale double. On this level its generator has square proportional to \(W(a,b)\). If that square already comes from \(\omega\) on \(X\), the generator is proportional to the pullback of \(\omega\), giving \(P=\mathcal O\omega\) by descent. This proves both the converse and uniqueness. For a generating exact conic with generating output, the [conic calculation](the_cartier_pairing_on_an_exact_rational_normal_curve_recognizes_roquette_covers.md) supplies the same index condition. The recovered generator has simple zeros by evaluation and the Wronskian.

## The marked section and the output

Take the basis with \(W(a,b)=\omega^2\). The distinguished section of \(Q_\omega\) is \([f\omega]\) for a local primitive \(f\). Its image under the Wronskian with \(\omega\) is \(\omega^3\), giving the two coordinates \(r,v\) in the statement. In particular they generate \(\theta\). With \(x=b/a\) we get
\[
          dx=\omega^2/a^2,\qquad
          a^2/dx=(ar/\omega)^5+x(av/\omega)^5 .
\]
The conic calculation gives exactly \(V\) and the displayed second pencil.

For the Frobenius transform use the [local lifts](testing_a_bolza_differential_in_a_lagrangian_plane.md) \(t=[f^2\omega]/2\) of the quotient section \(\omega\), with the quotient identification scaled accordingly. Their differences are those of the primitive extension. The new marked section has direction \(t^{[5]}-f[r,v]^{[5]}\). It lies in the kernel of evaluation by \(a,b\), since \(W(\omega,f^2\omega/2)=f\omega^3\). After normalization it thus has coordinates proportional to \((-b,a)\), since both pairs generate the same line.

The [quadratic comparison](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) now uses only constant quadratics, also on every connected étale refinement. Their evaluations on the first marked section identify their space with \(V\). On the second section the comparison is the displayed semilinear map up to a nonzero scalar, harmless for stable subspaces. On a subspace carried into itself the map is bijective, and Lang's theorem supplies a fixed basis. Conversely the span of fixed vectors is such a subspace. This proves the dimension rule. The return and map assertions follow from the same comparison or the conic criterion.

## Making the quotient split

Put \(b_X=g-1\). Under the strict residual hypothesis use the [exact-square construction](the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) on a level with a line \(L\) of small positive degree \(l\) such that \(5l<(1-\delta_X)b_X\) there. Such a degree can be arranged first by increasing the level. It gives \(s\in H^0(\theta L^{-5})\) with simple zeros and \(C(s^2)=0\) in the indicated frames. This is a saturated isotropic line \(L\subset G\).

The corresponding Lagrangian \(E\subset B\) has determinant \(\theta L\) and successive lines \(L^2,\theta L^{-1}\) by the simple-zero formula. Thus \(EL^{-1}\) has a positive filtration, since \(b_X>5l\). Use the [split quotient construction](../jacobians/a_section_with_split_symplectic_quotient_on_an_etale_level.md) with the map \(F^*B\to J^1K\) taking the first two ordinary coefficients. It is defined by the first jets of local exact forms since changes of coefficients are fifth powers. On \(E\) the ranks are two generically and at least one everywhere by the order table. Consequently the resulting \(\omega\) has only simple zeros and the quotient splits. The ramification and coincidence formulas follow also from \(W(a,b)=\omega^2\) and the cubic identity.

Finally on \(R_{5^n}:y^2=x^{5^n}-x\) the exact form \(dx/y=-2\,dy\) has divisor \((5^n-3)[\infty]\). Its residual divisor is just \([\infty]\), giving strict inequality for \(n\ge2\).
