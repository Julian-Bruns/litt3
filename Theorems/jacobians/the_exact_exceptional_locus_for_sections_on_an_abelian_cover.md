# The exact exceptional locus for sections on an abelian cover

Use the [abelian cover test](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md), with \(B\) of rank \(m\), \(n=-\chi(B)\), \(L=M^m\), \(r=h^0(P,L)\) and \(S=j^*L\) on the connected finite étale cover \(u:Y\to X\). Assume \(1\le n\le h=\dim P\) and that the scheme of line maps \(I\) is empty or has the expected dimension \(h-n-1\).

Write \(c=n-1\), \(\sigma_c:X^{(c)}\to\widehat P\) for the sum of the \(f\)-values, and \(E=\Phi_{\widehat P}(f_*B)[1]\). For \(z\in P\) put
\[
 y_z=(\det E)(t_{-z}^*L)^{-1}\in\widehat P,\qquad
 N(z)=h^0(Y,u^*(B\otimes f^*z)\otimes S).
\]
Thus \(y_z\) varies by \(m\lambda\) up to translation and sign.

* \(N(z)>r^2(h-n)\) **exactly** when \(y_z\in \sigma_c(X^{(c)})\).
* At **every finite fibre**, including the empty fibre,
  \[
               N(z)=r^2(h-n)+r m^c\,\operatorname{length}\sigma_c^{-1}(y_z).
  \]
  On the whole image the excess is at least \(r m^c\) times the generic degree onto the image.

For \(P=J_X\) the sum map is the Abel map up to sign and translation. At a class with just one effective divisor of degree \(c\), the length is one even if the divisor has repeated points. In particular for \(n=g\) and **no degree-zero line mapping to \(B\)**, the exceptional set is the inverse image of a theta translate under multiplication by \(m\). Over the smooth part of theta the number of sections on \(Y\) is exactly \(m^{2g-1}\).

## An ordinary character in genus two

For \(g=m=2\) in odd characteristic embed \(X\) as \(\Theta\) in \(J_X\) by subtracting a theta characteristic \(\kappa\). Take
\[
 Y=[2]^{-1}(\Theta),\qquad
 T=\mathcal O_{J_X}(2\Theta)|_Y\otimes u^*\kappa^{-1}.
\]
It has order two. For every line \(A\) of degree one, \(h^0(Y,u^*A\otimes T)=4\). For every stable plane \(G\) of determinant \(\omega_X\), \(h^0(Y,u^*G\otimes T)=8h^0(\kappa)\). In characteristic three a noneffective \(\kappa\) therefore gives an étale double of \(Y\) with ordinary Prym, in any \(3\)-rank.

[Proof](../../Proofs/jacobians/the_exact_exceptional_locus_for_sections_on_an_abelian_cover.md)
