# Proof by removing an ordinary subset of the branch points

[Statement](../../Theorems/quotient_geometry/ordinary_quotients_and_tame_pencils_from_hyperelliptic_exact_classes.md). An invariant rational exact class descends to the line. Indeed with the basis \(dx,x\,dx\) over cubes the projective ratio of the two coefficients is invariant, and one may take both coefficients downstairs up to scaling. Use a representative
\[
                    P(x)\,dx,\qquad P=A^3+x B^3
\]
with \(A,B\) coprime binary forms of some degree \(d\). The binary polynomial \(P\) of degree \(3d+1\) is squarefree since at a finite zero \(P'=B^3\ne0\), and the same holds in the reciprocal chart. Move infinity off its zeros and \(S\). The chart change preserves the description up to cubes.

Write \(Z\) for the zero set of \(P\), \(M=S\setminus Z,\ V=Z\setminus S\). Use sets also for their monic polynomials and scale \(P\) to be monic. On \(X\) we get \(R\) from the ramification points over \(M\) and both points above every member of \(V\). In particular \(r=|M|+2|V|\).

## Choosing the ordinary curve

Take a subset \(J\subset S\) of size \(2(l+2)\) containing \(M\) such that \(C:y^2=J\) is ordinary. For clarity the **exact criterion** for this choice, for \(l\ge-1,\ r>0\), is
\[
                        |M|-d(M)\le l+2,
\]
with \(d(\cdot)\) from the [ordinary partition theorem](../jacobians/ordinary_partitions_of_hyperelliptic_branch_points_in_characteristic_three.md#nearest-ordinary-partition). Indeed put \(k=l+2\). The evaluation rows for polynomials of degree at most \(3(k-1)+1\) supported in degrees zero and one modulo three have rank
\[
                  \min(k,d(W))+\min(k,|W|-d(W))
\]
on \(W\), by the kernel splitting there. They have full column rank on \(S\) since \(d(S)\ge\lceil(2b+3)/3\rceil\ge k\). The rows on \(M\) are independent exactly under the criterion, and one then extends them to a basis. This is precisely ordinariness of the chosen \(J\).

The stated hypothesis suffices because \(3(|M|-d(M))\le 2|M|+1\le 2r+1\le 3(l+2)\). The construction therefore also applies under the exact criterion alone.

## A primitive on the ordinary curve

Set \(I=S\setminus J\), so \(|I|=2(b-l)>0\) and \(P=I(J/M)V\). On \(C\) use the differential
\[
                 \beta=\frac{I}{MV^2}\frac{dx}{y}
                       =\frac{P\,dx}{(Vy)^3} .
\]
It is exact. Its zeros are simple, exactly above \(I\). It has double poles on the reduced divisor \(R_C\) of degree \(r\) given by one point over each member of \(M\) and both over each member of \(V\). At infinity the rational multiplier has degree \(|I|-r=l\), cancelling the order of \(dx/y\).

Use the simple polar parts of a local primitive at \(R_C\), with zero parts elsewhere. Their class in \(H^1(C,\mathcal O)\) is killed by a connected elementary abelian étale three-cover of degree at most \(3^{l+1}\). Indeed Frobenius is bijective, so express the class in a Frobenius-fixed basis and take the corresponding Artin–Schreier torsors. The pullback of a torsor to itself is trivial. The cover is ordinary by Deuring–Shafarevich. The lifted parts now come from a global \(t\). Its derivative differs from the prescribed \(\beta\) by a regular exact differential, necessarily zero by ordinariness. Thus the poles are simple and all ramification is simple. Each deck transformation adds a constant to \(t\), since the polar parts were pulled up. Divide out the kernel of this translation action and call the resulting cover \(U\to C\) of degree \(m\). Its genus is \(1+ml\).

This is the smallest connected étale cover realizing those principal parts. On any component of the fibre product with another such cover the functions differ by a constant. Since \(t\) generates the extension by faithful translation, that other cover factors through \(U\). More explicitly \(s\) is the dimension of the span of the coefficients of the cohomology class in a Frobenius-fixed basis, **over \(\mathbf F_3\)**. Indeed group the coefficients over a prime-field basis of their span. This writes the class as a combination of \(s\) independent fixed classes with prime-field independent coefficients. Their joint torsor is connected by independence. Any cover killing the combination must kill each of these classes, since the images are still fixed and linear relations among fixed vectors are defined over the prime field. The latter follows by putting a basis matrix for the relations into reduced echelon form and cubing. The Artin–Schreier sequence identifies vanishing of the fixed classes with splitting of their torsors.

For \(r=1\) the translation norm \(\prod_{a\in\Gamma}(t-a)\), with \(\Gamma\) the translation group, descends to \(C\) with sole pole of order \(m\) at a Weierstrass point. An odd pole order there is at least \(2l+3\), as seen by writing the hyperelliptic equation with this point above infinity.

The involution of \(C\) acts as minus one on \(H^1(C,\mathcal O)\), hence on all the Artin–Schreier characters. It lifts, acting by inversion on the cover group, also on the indicated quotient. A lift squares to a deck element fixed by inversion, hence to the identity. It takes \(t\) to \(-t\) up to an additive constant by anti-invariance of the polar parts. Translate \(t\) to remove that constant.

## The two maps

Form \(W\) by adjoining \(z^2=I\) on \(C\). The map to \(X\) uses \(zy\), giving the usual connected étale double from the split \(I,J\). Take \(Y=W\times_C U\). It is connected by coprimality. Its projection to \(W\) is étale. The deck translations and the simultaneous negation of \(z\) and lifted involution on \(U\) give the full group over \(X\). The map to \(U\) is branched exactly above \(I\), where \(t\) has simple ramification. This proves the index-four assertion. The formula for \(\beta\) shows both that \(dT\) has the prescribed class and that the simple pole divisor is pulled back from \(X\). Two doubles over \(U\) with this branch set have identical completed extensions at all points. A connected component of their normalized fibre product is étale over both. Composition gives the asserted common source.

The marked values are one translation orbit for each point of \(C\) above \(I\). In the [coincidence count](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#counting-coincidences-at-a-triple-different) take \(u\) constant, the cube root of the repeated value. Its new residual degree is \(2mr-3j\), as claimed.

## Conjugates on any such double

On \(Y\) the different of \(T\) is \(3D\). The coincidence test for a Tango class requires \(\Gamma(T,u^3)=3H\) for a nonempty reduced \(H\le D\). At each hit \(u\) must be unramified since \(T\) has index four and the contact has order three. Thus \(u\ne u\circ\sigma\). The conjugate has the same hit set, and \(\Gamma(u,u\circ\sigma)\ge D\). The divisor of the difference divided by three is
\[
               \Gamma(u,u\circ\sigma)-D+2(D-H).
\]
Its reducedness gives exactly the last test. All the ramification statements persist under the specified base change.

Finally any exact class on \(U\) with remainder the critical points of \(t\) would pull back to an invariant Tango class on \(Y\), just excluded. The [double test](../cartier_and_spin/the_cartier_quadratic_map_and_all_new_exact_classes_on_etale_doubles.md#tango-classes) now gives the last formulation, since the critical divisor has degree \(2g_U-2+2\deg t\).
