# Proof by the contacts on the central section

[Statement](../../Theorems/cartier_and_spin/quadratic_sections_with_six_tango_classes_from_etale_doubles_in_characteristic_three.md). Restriction in degree \((2,2)\) is an isomorphism since \(H\) has bidegree \((3,3)\) and \(\mathcal O_Q(-1,-1)\) has no cohomology. Also \(K_H=\mathcal O_H(1,1)\) by adjunction. For a nontrivial \(\eta\) as in the statement Riemann–Roch gives \(h^0(K_H\otimes\eta)=3\). At the ten excluded points \(R\) is nonzero, so only finitely many nonzero scalings can fail avoidance.

## Local test

Off \(R=0\) the derivative in the fibre coordinate is nonzero. Locally the surface over a smooth base chart has coordinates \(x,R\) mapping to \(x,R^3\), because the coefficient \(G-L^3\) has nonzero differential off the ten points. The curve is therefore smooth and immersed in \(Q\) there.

At \(R=0\) use these same local frames. Write
\[
                 R^2=T(x,0)+R^3 U(x,R^3).
\]
If \(T|_H\) is identically zero then \(T=0\), giving a doubled section. Otherwise replacing \(R\) formally by \(R\sqrt{1-R U}\) reduces the equation to a square equal to \(T(x,0)\). An odd zero gives a ramified branch over \(x\), hence no immersion in \(Q\). At order \(2j\) the two branches have the stated contact and are both immersed. An even divisor gives the required \(s\), possibly with \(\eta=0\), by taking half that divisor and subtracting a canonical class.

## Components

For \(\eta=0\) the section \(s\) extends in bidegree \((1,1)\) by the restriction sequence. Then \(T\) is its square, so the equation factors. Conversely let \(\eta\ne0\). The local description gives a reduced curve with immersed branches. Each component maps birationally to its image in \(Q\) because the projection is purely inseparable and the immersion gives separability. Each image is invariant under the equal-sign derivation by \(dG=0\) on the surface in local frames. No ruling is invariant, as seen directly from the two components of the derivation including the charts at infinity.

By [cofactor interpolation](all_generating_relations_of_length_six_by_curves_on_two_quadrics.md#avoiding-the-ten-points) each image has both bidegrees positive multiples of three. Their sum is \((6,6)\) by pushforward. A splitting would therefore give two \((3,3)\) images. Each lift is a linear section \(E=L_i\) by the cubic-root formula. Their product must give the quadratic equation up to scalar, since the two divisors agree on the normal projective surface. Comparing coefficients of \(1,E,E^2\) forces \(T\) to be the square of a linear section, contrary to the half divisor. This proves integrality.

The quadric test now gives the genus and the six classes. Any hyperplane relation would put the image in bidegree at most \((3,3)\), impossible.
