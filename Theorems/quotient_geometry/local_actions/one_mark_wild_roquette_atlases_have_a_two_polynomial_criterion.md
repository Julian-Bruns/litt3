# A two-polynomial criterion for one-mark wild Roquette atlases

Let \(Q=5^n\ge25\), set \(G=x^Q-x,\ X=x^{Q/5},\ r=(Q-5)/10\), and \(a=(Q-3)/2\). Use the coarse coordinate \(t=v^2+v^{-10}\) of the [one-mark wild orbicurve](one_mark_wild_roquette_cores_reduce_to_the_genus_four_a5_atlas.md).

Every representable finite étale atlas \(R_Q\to\mathcal D\) in that signature sends the hyperelliptic involution to \(t\mapsto-t\) on the coarse curve. In particular its coarse map sends every Weierstrass point to zero.

Such an atlas exists if and only if there are polynomials \(A,B\) with \(\deg A\le r,\ \deg B=r\) such that \(L=A^5+xB^5\) is coprime to \(B G\) and the following two tests hold. Let \(E\) be the unique representative of degree less than \(a\) with \(G E\equiv2\bmod L\), and put \(Z=(GE-2)/L\). The tests are
\[
\begin{aligned}
&\deg\big((A-XB)L^2+2X^2(2L'+LE)\big)\le 2a-r-1,\\
& B^3 Z+2(A+XB)^4\equiv0 \pmod L.
\end{aligned}
\]
The coarse map is reconstructed by setting \(H_0=2L'/L^2+E/L\) and
\[
f=y\big(-2A^5+(2x^Q+x)B^5+G^2 H_0^5\big).
\]
In particular there are no additional local existence conditions at the poles after these tests.

[Proof using polar parts and the constant term of the local primitive](../../../Proofs/quotient_geometry/local_actions/one_mark_wild_roquette_atlases_have_a_two_polynomial_criterion.md)
