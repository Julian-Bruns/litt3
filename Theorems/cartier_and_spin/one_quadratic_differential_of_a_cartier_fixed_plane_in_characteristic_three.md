# One quadratic differential of a Cartier-fixed plane in characteristic three

Work over an algebraically closed field of characteristic three. On a smooth connected projective hyperbolic curve \(X\) let \(V=\langle h,w\rangle_{\mathbf F_3}\) be a plane of regular Cartier-fixed forms. For the canonical line \(K\) use Cartier twisted by \(K\), denoted \(\mathcal C_2: H^0(K^4)\to H^0(K^2)\). Define
\[
 J(V)=\mathcal C_2(h^2 w^2)-h^2-w^2 .
\]
This is independent of the basis. With \(W=h\,dw-w\,dh\) the cubic Wronskian, one has
\[
 W^2=J(V)^3+(h^2+w^2)(h^4+w^4).
\]

Assume the pencil has no base point. The following are equivalent.

* \(J(V)=0\).
* The [ramification fraction](#a-score-with-a-gap) for the six points of \(\mathbf F_9\setminus\mathbf F_3\) exceeds \(2/3\).
* For **three of the four lines** in \(V\), take a generator \(a\) and any complementary \(b\in V\). At each zero of \(a\) require a simple zero and \(\operatorname{res}(b^2/a)\in\mathbf F_3\).
* There is an étale map to the ordinary genus-two curve
\[
        H:\quad z^2=(t^2+1)(t^4+1),\qquad
        \text{equivalently }\ t^3-t=x-1/x,
\]
pulling \(dt/z,t\,dt/z\) back to \(h,w\). In particular the fourth line passes too.

Thus \(Y\) shares a finite étale cover with \(H\) precisely when some connected finite étale level over \(Y\) admits a generating plane with \(J=0\). [Generating planes exist on every tower](a_cartier_fixed_form_has_a_basepoint_free_cartier_fixed_companion_on_an_etale_level.md). Vanishing remains a condition.

## Other ordinary targets

More generally, for such a pencil, \(J\in\langle h^2,hw,w^2\rangle_k\) with \(J=Ah^2+Bhw+Cw^2\) gives the equation
\[
 z^2=(t^2+1)(t^4+1)+(A+Bt+Ct^2)^3 .
\]
Whenever the binary sextic is squarefree the map is étale. Every étale map to an ordinary genus-two curve arises this way for a suitable basis. Testing the local condition just at the two lines \(h,w\) is equivalent to \(J=Bhw\), in which case squarefreeness amounts to \(B\ne\pm1\).

## A score with a gap

For any quadratic \(Q(h,w)=Ah^2+Bhw+Cw^2\) giving a squarefree sextic above, let \(\Sigma_Q\) be its six projective roots. In particular \(\Sigma_0=\mathbf F_9\setminus\mathbf F_3\). For a generating ordered pair put
\[
 R_Q(h,w)=\frac{\#\{P:t=w/h\text{ ramifies at }P,\quad t(P)\in\Sigma_Q\}}
                {6(g_X-1)} .
\]
This counts distinct multiple zeros on six lines in the pencil, divided by the total different degree. For \(Q=0\) the fraction is basis independent.

* Either \(R_Q\le2/3\), or \(J(V)=Q(h,w)\) and \(R_Q=1\).
* In the first case every counted point has index two or a multiple of three. If \(s\) have index two and \(m\) is the sum of the other counted indices, then \(s+m/3\le4(g_X-1)\) and \(2s+m\le9(g_X-1)\).
* The supremum \(\rho_Q(X)\) of \(R_Q\) on all connected finite étale levels is a common-cover invariant. It exceeds \(2/3\) precisely in the class of the indicated genus-two target, where a single plane attains one.

Thus the common-cover problem in characteristic three is equivalent to \(\rho_0(X)>2/3\) for every \(X\). The target for zero is also in the [Fermat quartic class](../quotient_geometry/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md). The [single-form invariant](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) instead has maximum \(2/3\).

[Proof](../../Proofs/cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md)
