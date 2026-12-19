# Proof by the Wronskian and two isotropic flags

[Statement](../../Theorems/equations/lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md). On a parameter disc use the basis \(e_i=z^i dz,\ 0\le i\le3\) of the exact forms over fifth powers. For the bivector with coefficients \(u_{ij}\) put
\[
 (a,b_1,c,d_1,e,f)=(u_{01},u_{02},u_{03},u_{12},u_{13},u_{23}).
\]
Use the scalar structure of the twist. The pairing gives \(c+3d_1\). On its kernel \(c=2d_1\), and the Wronskian has coordinates
\[
                 (a,2b_1,2d_1,2e,f)
\]
in \(z^i(dz)^3,\ 0\le i\le4\). Indeed \(W(e_i,e_j)=(j-i)z^{i+j-1}(dz)^3\), and differentiation kills fifth powers. The coefficient selected by Cartier in the square is \(2(af-b_1e+cd_1)\). This proves the isomorphism and identifies the quadratic equation with the Plücker equation. A section as stated defines a subline of the exterior square precisely when it has nonzero image in every fibre, exactly the order bound. Fibrewise decomposability then recovers the subbundle by the Grassmannian.

In a fibre the two leading orders \(i<j\) lie in \(\{0,1,2,3\}\). Pairing excludes \(i+j=3\) and the Wronskian has order \(i+j-1\), giving the middle column. If \(a_0,b_0\) generate the plane and \(r=W(a_0,b_0)\) in local coefficients, then
\[
 a_0(r b_0'-2r'b_0)-b_0(r a_0'-2r'a_0)=r^2 .
\]
The parenthesized terms are fifth powers by [isotropy](../partners/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md). Hence the map \(D^2K^{-1}\to B\) defined by the square lands in \(E\). Dividing out its common zeros on the twist subtracts multiples of five from the ordinary vanishing orders, proving the last column and the sequence by determinants. In the simple untwisted case the same fifth-power identities put \(E\) in the plane of the Cartier test, and saturation gives equality.

## Prescribing the determinant

Nonnegativity of \(\deg(K^3 D^{-5})\) gives \(d\le6b/5\). For the other bound use the [isotropic line theorem](../primitives/squares_killed_by_twisted_cartier_via_isotropic_line_subbundles.md) on \(F_*\theta\simeq (F_*K^3)\theta^{-1}\), where \(\theta^2=K\). A saturated isotropic line of nonnegative degree gives a plane with \(d\ge b\).

Apply the [residual degree theorem](../primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md) to the line \(N=D\theta^{-1}\) in \(F_*\theta\). Its degree is \(d-b\), so every specified \(P\) meets the strict bound there. The maximal isotropic bundle produced in that proof has rank two here, and the interpolation assertion gives independent values because \((p-3)/2=1\). The general section in the theorem has simple zeros, hence gives a saturated line \(P\subset F_*\theta\). The first part now gives determinant \(\theta P\). In general the order formula there identifies
\[
                 \frac d b=\frac65-\frac{\deg R_\alpha}{5b}
\]
for the exact class \(\alpha\) of the line. This proves the spectrum and Tango assertions, including attainment. The exact-differential assertions follow from the same theorem, then the one-branch construction uses a regular exact square with only double zeros.
