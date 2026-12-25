# The two coincidence divisors

Write \(\pi:W\to X\), \(h:W\to C\), and \(\sigma\) for the deck involution of \(\pi\). By the [prime-degree mixed-norm bound](../towers/hom_disjoint_correspondence_gonality.md#prime-degree-over-a-hyperelliptic-endpoint), \(C\) has genus two. The moving fibre divisors of degree two on \(C\) therefore form its hyperelliptic pencil. Conversely this equivariance gives zero mixed norm. Riemann–Hurwitz gives \(d=2g(X)-2\equiv2\pmod4\).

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
for a constant \(\eta\in JC[2]\). At a point over a branch value in \(S\), the differential of \(\pi_T\) vanishes and \(\pi_S\) is étale. Thus \(A_S\) has nonzero derivative at each Weierstrass point of \(Y_S\), with direction the Abel tangent of the corresponding point on \(C\). Likewise for \(T\).

## Contact order and divisibility

The evaluations defining \(b_U\) are distinct since otherwise \(h\) would factor through the ramified map \(\pi_U\). Their normalized ordering is \(W\). Apply the [moving-pair formula](abelian_contact_and_different_of_ordered_genus_two_pairs.md). The Abel sum \([2]A_U\) has theta degree \(4\ell_U\) and contact \(M_U\) with zero since multiplication by two is étale. Thus \(4\ell_U=d+M_U\). Each Weierstrass point contributes one to \(M_U\) by the derivative calculation.

Pulled to \(W\), the zero contact of \([2]A_S\) is the coincidence divisor of \(h,h\tau_S\), since \(h\tau_T=\iota_C h\tau_S\) and the Abel map embeds \(C\). For \(T\) use \(h,h\tau_T\). Their sum cuts out equality of the hyperelliptic coordinates of \(h,h\tau_S\), of degree \(4d\). This gives \(2M_S+2M_T=4d\) and hence the sum formula for the theta degrees.

If the image of \(\alpha_U\) were elliptic, contact with \(JC[2]\) on it would be the reduced divisor of its four points of order dividing two. Thus \(4\mid M_U\), contradicting \(d\equiv2\pmod4\). The nonzero derivatives exclude zero image, so both images are surfaces. Now \(g(Y_U)=|U|/2-1\ge2\).

## The Roquette atlas

For the given six-mark orbicurve \(\mathcal S\), its degree-two scheme atlas \(C\) is the double of the coarse line branched at the six marks. The fibre product \(W=R_Q\times_{\mathcal S}C\) is finite étale over both endpoints, with degree two over \(R_Q\). If it were disconnected, either component would give a finite étale map \(R_Q\to C\) of degree \((Q-3)/2\), which is prime to five. Pushforward and pullback would split \(JC[5]\) off \(JR_Q[5]\). The nonzero summands of the latter have indecomposable dimensions divisible by \(2^{1+v_2(j)}\), which is at least eight, whereas \(JC[5]\) has Dieudonné dimension four. This uses the [Roquette period theorem](roquette_p_torsion_periods_separate_tame_common_quotients.md). Thus \(W\) is connected. Its involution over \(R_Q\) induces the hyperelliptic involution on \(C\), so the calculation applies with \(d=Q-3\) and \(g(R_Q)=(Q-1)/2\) even. The two pullbacks for a cored common cover use the same \(C\).
