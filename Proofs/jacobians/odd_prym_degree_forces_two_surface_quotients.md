# Proof by the symmetric square of the genus-two target

Write \(\pi:W\to X\), \(h:W\to C\), and \(\sigma\) for the deck involution of \(\pi\). Riemann–Hurwitz gives \(d=2g(X)-2\), so \(d\equiv2\pmod4\).

## The two maps to the target Jacobian

Choose a coordinate on the hyperelliptic line in which all branch points are finite. The classes in \(JX[2]\) are the even subsets of the Weierstrass points modulo complementation. The class for \(S\) gives the function fields
\[
k(X)=k(x)(\sqrt{G_SG_T}),\qquad
k(W)=k(x)(\sqrt{G_S},\sqrt{G_T}),
\]
where \(G_U=\prod_{s\in U}(x-s)\). Write \(\tau_S,\tau_T\) for the involutions negating the respective roots, so \(\sigma=\tau_S\tau_T\). Let \(\pi_S:W\to Y_S\) and \(\pi_T:W\to Y_T\) be the quotient maps by \(\tau_T\) and \(\tau_S\).

Fix a Weierstrass point \(c_0\in C\) and write \(j_C(P)=[P-c_0]\). For \(s\in Y_S\), the effective divisor \(h_*\pi_S^*s\) defines a morphism \(b_S:Y_S\to C^{(2)}\). Its Abel image is \([h_*\pi_S^*s-2c_0]\). At a Weierstrass point of \(Y_S\), the involution \(\tau_S\) fixes each point over \(s\), so the two points in \(\pi_S^*s\) are exchanged by \(\sigma\). Their images on \(C\) form a hyperelliptic fibre. The Abel image is therefore zero at every Weierstrass point of \(Y_S\).

The homomorphism \(h_*\pi_S^*:JY_S\to JC\) thus kills the Weierstrass differences, which generate \(JY_S[2]\). It is uniquely \(2\alpha_S\) for a homomorphism \(\alpha_S:JY_S\to JC\). Using any Weierstrass base point for the Abel–Jacobi map of \(Y_S\), let \(A_S:Y_S\to JC\) be the induced map. The Abel image of \(b_S\) is \([2]\circ A_S\), and \(A_S\) is odd for the hyperelliptic involution of \(Y_S\). Interchanging \(S,T\) gives \(b_T,\alpha_T,A_T\).

The identities for pushforward and pullback on double quotients give
\[
4(\alpha_S\alpha_S^\vee+\alpha_T\alpha_T^\vee)
=h_*(2+\tau_S^*+\tau_T^*)h^*
=2h_*h^*=2d\operatorname{id}_{JC}.
\]
Here \(\sigma^*h^*=-h^*\) gives the cancellation. Adding the corresponding Abel images on \(W\) pointwise also gives
\[
j_C\circ h=A_S\circ\pi_S+A_T\circ\pi_T+\eta
\]
for a constant \(\eta\in JC[2]\). At a point over a branch value in \(S\), the differential of \(\pi_T\) vanishes and \(\pi_S\) is étale. The differential of \(j_C\circ h\) is nonzero, so \(A_S\) has nonzero differential at every Weierstrass point of \(Y_S\). In particular \(A_S\) is nonconstant. The same holds for \(T\).

## Contact order and divisibility

The two evaluations defining \(b_U\) are distinct. Otherwise \(h\) factors through \(\pi_U\), which ramifies at the complementary nonempty subset. Their normalized ordering is therefore \(W\to Y_U\). Apply the [symmetric-square degree formula](../quotient_geometry/abelian_contact_and_different_of_ordered_genus_two_pairs.md) to \(b_U\). The evaluation degree is the pulled-back theta degree minus the pulled-back exceptional degree for the blow-up \(C^{(2)}\to JC\). The composite \([2]\circ A_U\) is nonconstant and its theta degree is \(4\ell_U\). The exceptional degree measures contact with zero, hence equals \(M_U\) since \([2]\) is étale. Each Weierstrass point contributes one by the differential calculation. This proves \(d=4\ell_U-M_U\) and \(M_U\ge |U|\).

The theta class is symmetric and has degree two on \(C\). Apply the theorem of the square to the sum and difference of \(A_S\circ\pi_S\) and \(A_T\circ\pi_T\), using the oddness of \(A_T\) and the maps \(h,h\circ\tau_T\). Translation by \(\eta\) preserves the numerical class. The degree on the two maps to \(\Theta\) sums to \(4d\), while the degrees on the two components occur with total \(4(\ell_S+\ell_T)\).

If \(\alpha_U\) had one-dimensional image, it would be an elliptic curve \(E_U\subset JC\). The nonconstant \(A_U\) would have some degree \(e\) onto \(E_U\). Contact with \(JC[2]\) would then have total degree \(4e\), since the ideal pulls back on \(E_U\) to the reduced divisor \(E_U[2]\). The formula \(d=4\ell_U-M_U\) would force \(4\mid d\). Since \(d\equiv2\pmod4\), both homomorphisms have image of dimension two.

## The Roquette atlas

For the given six-mark orbicurve \(\mathcal S\), its degree-two scheme atlas \(C\) is the double of the coarse line branched at the six marks. The fibre product \(W=R_Q\times_{\mathcal S}C\) is finite étale over both endpoints, with degree two over \(R_Q\). If it were disconnected, either component would give a finite étale map \(R_Q\to C\) of degree \((Q-3)/2\), which is prime to five. Pushforward and pullback would split \(JC[5]\) off \(JR_Q[5]\). The nonzero summands of the latter have indecomposable dimensions divisible by \(2^{1+v_2(j)}\), which is at least eight, whereas \(JC[5]\) has Dieudonné dimension four. This uses the [Roquette period theorem](../cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md). Thus \(W\) is connected. Its involution over \(R_Q\) induces the hyperelliptic involution on \(C\), so the calculation applies with \(d=Q-3\) and \(g(R_Q)=(Q-1)/2\) even. The two pullbacks for a cored span use the same \(C\).
