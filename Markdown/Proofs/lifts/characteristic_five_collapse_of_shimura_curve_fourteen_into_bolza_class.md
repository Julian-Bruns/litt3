# A double cover and two different supersingular divisors

[Statement](../../Theorems/lifts/characteristic_five_collapse_of_shimura_curve_fourteen_into_bolza_class.md). Eichler's formulas for discriminant \(14\) give orbifold Euler characteristic \(-(2-1)(7-1)/6=-1\), two points of order two and none of order three. The coarse genus is one. The involution \(w_7\) is free. Its fixed points would require an embedding of \(\mathbf Q(\sqrt{-7})\), which splits at the ramified prime two. Thus it exchanges the marks, and the quotient \(T\) has genus one with one order-two mark \(O\). These data have good reduction at five, where the free translation by nonzero two-torsion stays free.

By Jacquet–Langlands the coarse Jacobian is isogenous to \(J_0(14)\), as is the quotient Jacobian. The normalized form of level fourteen is \(\eta(z)\eta(2z)\eta(7z)\eta(14z)\) by the eta-product criterion and dimension one. Its fifth coefficient is zero, the coefficient of \(q^4\) in \((1-q)(1-q^2)^2(1-q^3)(1-q^4)^2\). Thus the reductions are supersingular. In characteristic five this gives \(j=0\), so use \(T:y^2=x^3+2\) with \(O\) at infinity.

## The common atlas

The three nonzero two-torsion points of \(T\) are equivalent by rotation. Thus its connected étale double can be written \(w^2=x-2\). Substituting \(Y=y/w\) gives the displayed \(E_{14}\). The [Bolza atlas](../partners/one_marked_elliptic_atlases_and_bolza.md) has \(x=u^4+u,\ y=(u^3-1)v\). Since
\[
         u^4+u-2=(u-1)^2(u^2+2u+3),
\]
the normalized pullback is the stated \(Z\) and its map has the given coordinates. The quadratic factor picks two of the six branch points of \(B\), so the double is étale and connected by the nonzero difference of these Weierstrass points. Its genus is three. A map from \(B\) itself to the discriminant-fourteen stack would have degree two by the canonical degrees. The two marks on the elliptic curve differ by nonzero two-torsion as they lie over \(O\) under an étale double, contradicting the [order-three branch difference](../partners/one_marked_elliptic_atlases_and_bolza.md#two-elliptic-classes-on-a-common-source). For discriminant six use the [degree-six atlas](../partners/bolza_is_the_residue_level_at_two_and_three_for_discriminant_six.md) of \(B\).

Finite étale covers of the smooth proper Witt models lift uniquely, first through nilpotent thickenings and then by formal existence. Thus the Witt lift of the quotient stack \(T\) first lifts its étale atlas \(B\), and the lift of \(Z\) is the pullback. The deck involution on \(Z/B\) covers \(w_7\), a prime-to-five isogeny on modular fibres. It preserves supersingularity.

## Separating the lifts

On a fine level the Morita Hodge line squares to the canonical bundle, and the Hasse zeros are simple by the [height-two calculation](nonexistence_of_etale_p_subgroups_unique_wk_lifting_at_rank_one_and_mixed_fiber_bounds.md#height-two). The reduced supersingular set on \(T\) therefore has weighted degree \(4(-\chi_{\rm orb}(T))/2=1\). Its single half-weight mark cannot occur. There is one unmarked point \(P\).

The independent involution \(w_2\) on \(T\) fixes \(O\) and preserves the supersingular set. It stays nontrivial at five by specialization on prime-to-five torsion. Hence it is inversion, so \(P=(x_0,0)\) is nonzero two-torsion. Among the roots of \(u^3=1\) just one gives \(2u=x_0\). Its two preimages have \(v^2=3\). The remaining two points in the étale Bolza fibre have \(v=0\), so they are Weierstrass points. In contrast the [discriminant-six supersingular set](../partners/displacing_one_exceptional_set_suffices_for_finite_point_avoidance.md#the-quaternionic-and-bolza-maps) on \(B\) consists of the two fibres \(u=0,\infty\), using the triangle atlas after scaling \(u\) and \(v\) to put the equation in the form \(w^2=s^6-1\). Neither fibre meets the four points just found.

The two reduced divisors stay distinct on every common refinement. If the marked lifts agreed, they would agree on a common fine refinement, where the [rank-two factorization](all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md) forces identical divisors. In characteristic zero the invariant quaternion algebra of the uniformizing group is a commensurability invariant.
