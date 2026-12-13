# Proof by splitting the function field over fourth powers

[Statement](../../Theorems/cartier_and_spin/a_quadratic_map_on_pole_coefficients_for_ordinary_genus_two_curves_with_a_unit_mark.md). Write \(F_s=s^4+s\). A nonzero simple pole coefficient \(v\) satisfies \(v=v^4\) by differentiation. The kernel of the pole map is exactly the constants in \(\mathbf F_4\). For \(s,r\) as in the statement, summing the residues of \(h s r^2\) gives Hermitian self-orthogonality.

## Two line bundles

Work first on the level carrying \(x\), writing \(K_0\) for its function field. Since \(dF_s=F_s h\), the ratio \(F_s/x\) is a square. The decomposition follows from
\[
              K_0^2=K_0^4\oplus x^{-2} K_0^4
\]
since \(x\) separates. The two entries are linear over \(\mathbf F_4\). Replacing \(x\) by \(x l^4\) rescales them inversely, and inversion exchanges them. Hence their product descends through the [canonical double](normalizing_a_logarithmic_derivative_modulo_fourth_powers_on_the_marked_tower.md) and is independent of choices even on higher levels.

Locally remove \(z^{4n}\) from \(x\), absorbing \(z^n,z^{-n}\) into \(f,g\). With \(x\) now a unit set \(R=\sqrt{F_s/x}\). Then
\[
                      f^2=R+dR/h,\qquad g^2=x\,dR/h .
\]
Away from \(A\) these are regular. At a mark, the polar part of \(F_s\) is \(v(z^{-4}+z^{-1})\). The unit expansion of \(x\) therefore makes the polar part of \(R\) a multiple of \(z^{-2}\). Hence \(dR\) is regular there, giving the two pole bounds. This proves regularity of \(q\).

## Polarization

Write \(P_s=x f_s^4,\ Q_s=x^{-1}g_s^4\). For any function \(u\) we have
\[
                (\mathcal C(h u)/h)^2=u+du/h
\]
by the local derivative formula and fixedness of \(h\). Thus
\[
                  \mathcal C(h s r)/h=s^2r^2+\sqrt{F_s F_r}.
\]
In the square root, the two terms \(\sqrt{P_sP_r},\sqrt{Q_sQ_r}\) have derivative equal to themselves times \(h\). The two mixed terms are squares. Applying the formula again gives
\[
                   \mathcal C^2(h s r)/h=s r+f_s g_r+f_r g_s .
\]
This is the asserted polarization.

## Reconstruction on the stated source

Assume full support and work on a connected component of the canonical double. With \(F=F_s=t^2+t\) let \(T^2=P_s/F\), a square by logarithmic differentiation. Then
\[
                  T^2+T=(f_sg_s)^2/F.
\]
For \(B=b+c\) choose \(u^2+u=B\). The test gives
\[
                  (T+u)^2+(T+u)=b/t+c/(t+1).
\]
Thus \(y=T+u+s\) defines the required map on the double. Its degree to the \(t\)-line is twice the degree of the pulled-back \(A\) and it is separable since \(dt=F h\). The genus formula gives étaleness to \(X(1;b,c)\).

Conversely, for such a map the [explicit normalized function](normalizing_a_logarithmic_derivative_modulo_fourth_powers_on_the_marked_tower.md) is \(F(y+s+u)^2\). The other summand is \(F(y+s+u+1)^2\), with product \((\sqrt b+\sqrt B\,t)^4\). This gives the equation, and the explicit function shows that if the map and \(s\) are on \(Z\) then the double splits there. For any marked map, adjoining \(s^2+s=t\) suffices and its poles are precisely \(A\).

Finally if \(f g=\sqrt b\ne0\), the zero divisors of the two sections sum to \(2A\). At every mark full support forces one section nonzero, so the other has order two. Their equal degrees force equal halves. Conversely these divisor conditions give a pole of order four at every mark and no others in \(x f^4+x^{-1}g^4\). Local solvability at those poles makes every component of the additive extension étale, of degree dividing four. Differentiating recovers \(ds=(s^4+s)h\) with the required poles.
