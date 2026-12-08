# Residual Frobenius sieves supersingular factors in étale characters

Let \(X/\mathbf F_q\) be smooth projective geometrically connected of genus \(g\ge2\), and let \(\ell\nmid q\) be prime. Write \(P_X(T)\) for the characteristic polynomial of geometric Frobenius on \(H^1(X)\). Let \(\chi\) be a nontrivial geometric étale character of \(\ell\)-power order. Consider the stable decomposition of the \(\ell\)-primary character group by the distinct irreducible factors of \(P_X\bmod\ell\). Let \(I\) be the factors on whose summands \(\chi\) has nonzero projection, and let \(r_0\) be the least common multiple of the multiplicative orders of roots of the factors in \(I\).

Form the residual polynomial
\[
Q_I(T)=\frac{P_{X/\mathbf F_{q^{r_0}}}(T)}{(T-1)(T-q^{r_0})}\quad\bmod\ell .
\]
The division is in \(\mathbf F_\ell[T]\).
If the \(\chi\)-summand on an étale cover has a geometric supersingular contribution, then some root \(b\) of \(Q_I\) satisfies
\[
\varphi\!\left(\operatorname{ord}(b^2/q^{r_0})\right)\le 2g-2 .
\]
Orders here are in \(\overline{\mathbf F}_\ell^\times\). The number of roots of \(Q_I\) meeting this condition, counted with multiplicity, bounds the supersingular dimension of the eigenspace in \(H^1\). This test depends on the Frobenius polynomial and the set of occupied summands. It is uniform in the order of the character.

More generally, for a character with a fixed prime-to-\(\ell\) part of order \(m\), replace \(Q_I\) by the residual Frobenius polynomial of that part after extension to a field where the full character is arithmetic. Replace the numerical condition on \(b\) by
\[
\varphi(\operatorname{lcm}(m,\operatorname{ord}(b^2/q^r)))/\varphi(m)\le 2g-2 ,
\]
where \(q^r\) is the size of that field.

For \(X:y^2=x^5+x^3+2x+2\) over \(\mathbf F_5\), every connected geometric cyclic \(13\)-power étale first leg whose isomorphism class over \(X\) is preserved by \(\mathbf F_5\)-Frobenius has no supersingular factors. Its source admits no separating map to \(B:y^2=x^5-x\). The conclusion concerns arbitrary \(13\)-exponent and places no field-of-definition condition on the second map.

[Proof](../../../Proofs/jacobians/isogeny_sieves/residual_frobenius_sieves_supersingular_etale_characters.md)
