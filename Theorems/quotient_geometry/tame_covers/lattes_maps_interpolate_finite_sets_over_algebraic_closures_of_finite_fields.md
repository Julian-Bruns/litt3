# Lattès maps interpolate finite sets over algebraic closures of finite fields

Let \(k=\overline{\mathbf F}_p\). Let \(\pi:E\to\mathbf P^1\) be the quotient of an elliptic curve by a finite group of origin-preserving automorphisms. Write \(B\) for its branch set. Denote the map induced by multiplication by \(M\) on the line by \(L_M\).

Given distinct \(x_1,\ldots,x_n\) on the line and arbitrary \(y_1,\ldots,y_n\) outside \(B\), there are a single projectivity \(A\) and arbitrarily large positive integers \(M\), prime to \(p\) and any prescribed finite list of primes, with
\[
 L_M(Ax_i)=y_i,\qquad e_{x_i}(L_M\circ A)=1\quad\text{for all } i.
\]
In particular the targets may coincide. All branching of \(L_M\circ A\) is over \(B\). For a cyclic group of prime order \(\ell\) all indices are \(1,\ell\).

The same \(A\) can be used for all sufficiently large positive integers in one arithmetic progression. Both ordinary and supersingular \(E\) are allowed.

## First jets in characteristic two

Fix three values \(0,1,\infty\) and prescribe a weak quadratic extension at each, given in the respective coordinates \(x,x+1,1/x\) by an Artin–Schreier equation with a simple pole and nonzero coefficient.

Given distinct points \(x_i\) on the line, arbitrary values \(y_i\ne 0,\infty\) and arbitrary invertible maps of tangent lines at \(x_i\) to those at \(y_i\), there is a rational map realizing all these first jets. Its only possible branch values are the three specified ones. Every ramified sheet realizes the prescribed completed extension there. Its degree is an arbitrarily large odd square avoiding any prescribed finite set of primes.

## First jets in characteristic three

Use the three values \(0,1,\infty\), with Artin–Schreier classes
\[
 a_0/x^2+b_0/x,\qquad c/(x-1),\qquad a_\infty x^2+b_\infty x,\qquad a_0a_\infty c\ne0 .
\]
The same interpolation assertion holds for nonzero finite target values and arbitrary invertible first jets. In fact the maps used for interpolation branch only at zero and infinity. Their ramified sheets have exactly the indicated local cyclic cubic extensions.

[Proof for characteristic three](../../../Proofs/quotient_geometry/tame_covers/lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md#first-jets-in-characteristic-three)

This allows [simultaneous contraction of wild cubic and quadratic branch data](universality_is_closure_under_small_cyclic_quotients_of_one_tower.md) even though the coefficient of a simple pole matters in characteristics two and three.

[Proof of interpolation of values](../../../Proofs/quotient_geometry/tame_covers/lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md) · [Proof of interpolation of jets](../../../Proofs/quotient_geometry/tame_covers/lattes_maps_interpolate_finite_sets_over_algebraic_closures_of_finite_fields.md#first-jets-in-characteristic-two)
