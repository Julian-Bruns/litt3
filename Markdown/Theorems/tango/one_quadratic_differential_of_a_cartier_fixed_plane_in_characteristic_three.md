# One quadratic differential tests every genus-two target in characteristic three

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
* Among the four lines of \(V\), there are altogether **more than \(4g_X-4\)** simple zeros passing the following test. For a generator \(a\) of the line and any complementary \(b\in V\), require \(\operatorname{res}(b^2/a)\in\mathbf F_3\). In particular two complete lines and just one more passing zero suffice.
* There is an étale map to the ordinary genus-two curve
\[
        H:\quad z^2=(t^2+1)(t^4+1),\qquad
        \text{equivalently }\ t^3-t=x-1/x,
\]
pulling \(dt/z,t\,dt/z\) back to \(h,w\). In particular all four lines then pass at every zero.

Thus \(Y\) shares a finite étale cover with \(H\) precisely when some connected finite étale level over \(Y\) admits a generating plane with \(J=0\). [Generating planes exist on every tower](../involutions/a_cartier_fixed_form_has_a_basepoint_free_cartier_fixed_companion_on_an_etale_level.md). Vanishing remains a condition.

## Arbitrary genus-two targets

Take **any** smooth genus-two model \(Z:z^2=F(t)\) with squarefree binary sextic \(F=\sum_{i=0}^6 f_i t^i\), allowing a simple branch at infinity. Now use any ordered pair \(h,w\) generating \(K\) and matching the two Cartier columns of \(dt/z,t\,dt/z\):
\[
 (\mathcal C h)^3=f_2 h^3+f_5 w^3,\qquad
 (\mathcal C w)^3=f_1 h^3+f_4 w^3.
\]
Write \(F(h,w)=\sum f_i h^{6-i}w^i\) and define
\[
  D_F=\mathcal C_2(h^2w^2)-f_0^{1/3}h^2-f_3^{1/3}hw-f_6^{1/3}w^2 .
\]
Then \(W^2=F(h,w)+D_F^3\). Vanishing of \(D_F\) is equivalent to an étale map to \(Z\) pulling back its ordered basis to \(h,w\).

With an ordinary target choose a Cartier-fixed basis. The equation then takes the form
\[
 z^2=(t^2+1)(t^4+1)+(A+Bt+Ct^2)^3 .
\]
Here \(D_F=J(V)-Q(h,w)\) with \(Q=Ah^2+Bhw+Cw^2\). Testing the local residue condition just at the two lines \(h,w\) is equivalent to \(J=Bhw\) for some \(B\). For that form of \(Q\), squarefreeness amounts to \(B\ne\pm1\).

## Combining tests at different points

Put \(t=w/h\). At each finite value \(c\) one may count either kind of agreement.

* Over a root \(c\) of \(F\), count a ramified point.
* Elsewhere count a simple point if
  \[
               F(c)\operatorname{res}_P\!\left(\frac{h^2}{w-ch}\right)^2=1 .
  \]

At infinity exchange \(h,w\) and reverse the sextic. The combined count over **any** collection of fibres forces the map as soon as it exceeds \(4g_X-4\). On a hyperelliptic source, count every passing Weierstrass point twice. For \(J=0\) as the desired test, even one ramified point above \(\mathbf F_9\setminus\mathbf F_3\) suffices once the two residue lines \(h,w\) pass.

## A score with a gap

For **any** \(Z\) above let \(\Sigma_F\) be the six projective roots of \(F\). For a generating ordered pair matching its Cartier columns put
\[
 R_F(h,w)=\frac{\#\{P:t=w/h\text{ ramifies at }P,\quad t(P)\in\Sigma_F\}}
                {6(g_X-1)} .
\]
This is the [Cartier moment score](cartier_moments_and_a_ramification_gap_for_tame_cyclic_targets.md) counting distinct multiple zeros on six lines in the pencil, divided by the total different degree. In Cartier-fixed coordinates use \(R_Q\) for the corresponding \(R_F\). For \(Q=0\) the fraction is basis independent.

* Either \(R_F\le2/3\), or \(D_F=0\) and \(R_F=1\).
* Every counted point has index two. This includes the case of only partial agreement.
* The supremum \(\rho_F(X)\) of \(R_F\) on all connected finite étale levels is a common-cover invariant, with empty supremum zero. It exceeds \(2/3\) precisely in the class of \(Z\), where a single pair attains one. The score is unchanged by a change of hyperelliptic coordinates on \(Z\).

Thus the common-cover problem in characteristic three is equivalent to \(\rho_0(X)>2/3\) for every \(X\). The target for zero is also in the [Fermat quartic class](../actions/fermat_quartic_and_quintic_in_characteristic_three_with_dense_jet_orbits.md). The [single-form invariant](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) instead has maximum \(2/3\).

[Proof](../../Proofs/tango/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md)
