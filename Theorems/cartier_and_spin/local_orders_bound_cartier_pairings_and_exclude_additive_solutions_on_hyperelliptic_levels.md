# Local orders bound Cartier pairings and exclude additive solutions on hyperelliptic levels

Work over an algebraically closed field of characteristic \(p=2b+1\ge5\). On a smooth projective connected curve \(Z\), write \(K=k(Z)\), \(F=K^p\). For any [space of primitive powers](primitive_powers_and_projective_changes_of_parameter_for_cartier_spaces.md)
\[
                 P_f=\langle df,f\,df,\ldots,f^{b-1}df\rangle_F
\]
with \(f\) separating, put \(s_z(f)=1+\operatorname{ord}_z df\bmod p\) and \(I=\{1,\ldots,b\}\subset\mathbf F_p\). At every point the cross rank for the [Cartier pairing](pairing_of_regular_exact_differentials.md) satisfies
\[
 b-\dim_F(P_f\cap P_g)\ \ge\ b-|s_z(f)I\cap s_z(g)I|.
\]
If the two labels differ and belong to \(\{1,-2,-1/2\}\), the rank is at least \(\lfloor b/2\rfloor\).

## The three labels

The following spaces all have this form, using rational spans of regular exact differentials.

* On an étale level over the hyperelliptic double of \(x=\phi(x)^p\), \(\deg\phi\) odd and positive, use the pullback of its regular Cartier kernel. The label is \(-2\) at its Weierstrass points, \(1\) elsewhere.
* For **any nonzero** [additive solution](two_additive_solutions_recognize_roquette_and_hermitian_covers.md) \(u\in T_w\) for \(R_q\), \(d=2\), use the \(b\) differentials \(u^i\omega\), \(0\le i<b\). At the marks \(D\) where \(u\) has no pole the label is \(-1/2\). For nonzero discriminant the label is \(-2\) over the Weierstrass points of the induced map to \(R_q\). Everywhere else the label is \(1\).

Consequently two étale legs to doubles of the first type with different inverse Weierstrass sets have cross rank at least \(\lfloor(p-1)/4\rfloor\). Different branch counts force this condition by Hurwitz.

On **any** connected finite étale level over the first double with \(p\deg\phi\ne q\), a nonzero additive solution for \(R_q\) forces at least this same cross rank with the pulled-back kernel. In particular every \(T_w\) is zero on every such level with identically zero regular pairing. This includes **all hyperelliptic étale levels over \(R_{125}\) testing for Bolza**, without a degree restriction.

[Proof](../../Proofs/cartier_and_spin/local_orders_bound_cartier_pairings_and_exclude_additive_solutions_on_hyperelliptic_levels.md)
