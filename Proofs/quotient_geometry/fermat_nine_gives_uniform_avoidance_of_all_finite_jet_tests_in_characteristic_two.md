# Proof by changing the projective coordinate on the supersingular elliptic curve

[Statement](../../Theorems/quotient_geometry/fermat_nine_gives_uniform_avoidance_of_all_finite_jet_tests_in_characteristic_two.md). Take \(\omega^2+\omega+1=0\), put \(x=X^9\) and define
\[
             w=\frac{(x+\omega)^3}{x^2+x},\qquad
             z=\frac{(x+\omega)(x+\omega^2)}{X^6Y^6}.
\]
These satisfy the elliptic equation. The \(w\)-map has degree \(3\cdot81\) with uniform indices \(3,3,9\) at zero, one and infinity by the [four cubic fibres calculation](tame_covers/an_etale_triple_of_fermat_nine_covers_the_ordinary_genus_two_klein_partner.md). The elliptic projection to \(w\) has all three indices three, giving the asserted degree and ramification of \(\pi:F_9\to E\).

## Two rational points and one path

For each \((z,w)\) with \(z\in\mathbf F_4^\times,\ w\in\{\omega,\omega^2\}\) there is a lift rational over \(\mathbf F_{64}\). Indeed
\[
                   w=x+\omega^2+1/(x^2+x),
\]
and the two cubic equations \(x^3+x^2+1=0,\ x^3+x+1=0\) give the needed \(x\)'s in \(\mathbf F_8\). The two ninth roots exist in \(\mathbf F_{64}\) since the ninth powers there include \(\mathbf F_8\). Varying \(X\) by ninth roots of unity realizes all three values of \(z\).

Use the automorphism
\[
              \alpha:(z,w)\longmapsto(z+1,w+z+\omega).
\]
Choose lifts \(P,Q\) as above over a point with \(z=\omega\) and its image by \(\alpha\). The normalized relation \(\pi(Q)=\alpha\pi(P)\) gives an étale span by tame uniqueness at the unique branch value. Use the component through this pair. Its path germ \(f:P\to Q\) is defined over \(\mathbf F_{64}\) by the local isomorphisms there.

## The third coefficient

Use the [third-order chain rule](../cartier_and_spin/a_shared_wild_fibre_forces_a_projective_structure_and_classifies_ordinary_genus_two_spans_off_coefficient_one.md) for \(S\), the square root of the quadratic differential of a parameter change. The chart \(w\) belongs to the fourth-power projective orbit of \(X\). Indeed \(x=X^8 X\), and \(w\) is projectively equivalent to the cube of a projectivity of \(x\), since \((x+\omega)^3/(x+\omega^2)^3=w/(w+1)\). Cubing is inversion times a fourth power.

All projective unitary automorphisms preserve this orbit. The Fermat equation makes \(Y\) linear in \(1,X\) over eighth powers, so ratios of linear forms are fractional linear over fourth powers. At the chosen points \(w\) is a parameter up to a constant. On the elliptic curve the equation gives \(D_z^1 w=z^2,\ D_z^2 w=z+z^4,\ D_z^3 w=1\), so
\[
                       S(w,z)=z^2\,dz,\qquad S(\alpha^*w,w)=dz .
\]
In the centred \(w\)-parameters the path germ therefore has nonzero \(S\) at its centre.

At each of \(P,Q\) choose unitary rotations of the same multiplier \(d\ne1\). Also at \(P\) one has tangent automorphisms with every quadratic coefficient in \(\mathbf F_{64}\). To check these assertions, move the rational point to infinity on \(y^8+y=x^9\) by a unitary projectivity. A rational isotropic vector extends to a hyperbolic pair by choosing a vector pairing to one and cancelling its norm by a trace, and the remaining line can be normalized by the norm. In the parameter \(x/y\) the scalings \((x,y)\mapsto(c x,c^9 y)\) give all multipliers, and
\[
                (x,y)\mapsto(x+r,y+r^8x+s),
           \qquad r\in\mathbf F_{64},\quad s^8+s=r^9
\]
give quadratic coefficients \(r^8\). A rational change of parameter simply rescales the set of tangent quadratic coefficients.

Conjugate the rotation at \(Q\) back by \(f\), and compose with the inverse rotation at \(P\). This is a tangent return with nonzero \(S\) at its centre. Indeed the rotations have zero correction and conjugation contributes the correction of \(f\) times \(1+d\), up to a nonzero change of frame. Compose with a tangent automorphism at \(P\) cancelling the quadratic coefficient. It leaves the nonzero correction unchanged, so the resulting germ has break two. A tangent automorphism with nonzero quadratic coefficient supplies break one. Apply the [two-break criterion](two_initial_breaks_force_dense_jet_orbits_in_characteristic_two.md).
