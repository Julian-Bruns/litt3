# Proof by taking two successive square roots

[Statement](../../Theorems/cartier_and_spin/a_secondary_class_of_exact_forms_and_the_cubic_coefficient_in_characteristic_two.md)

In characteristic two the coefficient of an exact differential in a separating parameter is a square. Thus \(dh_P/\omega\) is a square, also when the same construction is used on rational functions globally. The required local primitives exist by dropping all even powers from a Laurent expansion of \(f\). Changing the global primitive by \(h^2\) adds the two global functions \(h,\sqrt{dh/\omega}\) to the lists. Changing a local primitive adds a regular function \(u\) to \(h_P\). At \(D\) this \(u\) vanishes to order at least two, so \(du\) vanishes to order at least two as well. Neither boundary changes. Pullback and the two scaling laws follow directly.

## Reading the coefficient

Work first on the level carrying the map. At a pole take \(w_P=z^3\) for a parameter \(z\), possible by extracting a cube root. Write
\[
 f=z^3+(a/z+b+c z+O(z^2))^2,\qquad a\ne0 .
\]
The two lists have polar parts
\[
       a/z,\qquad a^{1/2}/z^2+c^{1/2}/z .
\]
In the local Artin–Schreier equation reduce even polar orders by replacing \(d z^{-2j}\) with \(d^{1/2}z^{-j}\). Orders five and three give
\[
 A^{1/2}a^5+A a^8=0,\qquad
 A^{1/2}a^4 c+B^{1/2}a^3=0 .
\]
Hence \(A=a^{-6}\) and \(c=B^{1/2}a^2\). In particular \(a^{1/4}=A^{1/8}a\) at every pole. The first term of the second list contributes \(F(A^{1/8}\xi_\omega)=0\), since \(F\xi_\omega=0\). The remaining term gives \(B^{1/4}\xi_\omega\), as claimed.

The [degree-zero criterion](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) gives injectivity on the nilpotent part. It gives the stated equality there on \(X\), since the projection commutes with pullback. A stable error could disappear on an étale cover, which is why the test downstairs uses the projection.

## The marked conclusion on the actual source

On the genus-two model \(dx\) has divisor twice the marked point, by the different exponent six. On a common source with the same reduced inverse image \(D\), the derivatives are proportional. Apply the coefficient computation directly there after scaling the functions to have the same derivative. The primitive class is nonzero, so the two cubic coefficients agree. Reversing the scaling gives the asserted equality of cubic differentials.

In the normalized parameters let \(a_P,b_P\) be the two leading square roots. The rational function \(h=\sqrt{x_1+x_2}\) has polar coefficients \(a_P+b_P\) in order one. The residue theorem for \(h x_i\omega\) gives
\[
   \sum_P(a_P+b_P)a_P^2=\sum_P(a_P+b_P)b_P^2=0.
\]
Put \(r_P=a_P/b_P\), with \(r_P^3=r_0^3\) constant, and \(n=\deg D\). Dividing by the common \(b_P^3\) gives \(\sum r_P=n,\ \sum r_P^2=n r_0^3\). Hence \(n(1+r_0^3)=0\). For different leading constants we have \(r_0^3\ne1\), so \(n\) is even and the sum of the ratios vanishes. The only binary relation among the three cube roots of unity is their sum, so all multiplicities are even.
