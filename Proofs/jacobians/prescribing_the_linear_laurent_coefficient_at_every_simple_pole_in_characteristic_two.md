# Proof by moving the pole divisor on a double cover

[Statement](../../Theorems/jacobians/prescribing_the_linear_laurent_coefficient_at_every_simple_pole_in_characteristic_two.md)

Use absolute Frobenius throughout. Write \(K=\theta^2\), \(b=g-1\), \(d=\deg L\) on the current curve. We will choose \(w\) by a determinant of degree \(b-d\). The double-zero locus in its linear system has degree \(b+d\).

## The bundles

For now suppose \(w\) has simple zeros and \(B^2=\theta L\). Taking the square root of the differential gives a surjection
\[
           F_*\mathcal O(D)\longrightarrow B^2,\qquad
           j\longmapsto w\sqrt{dj},
\]
with kernel \(\mathcal O\). Indeed at \(D\) differentiation allows a double pole and a square with at most a simple pole is regular. In a parameter the coefficients with odd exponents give the entire image. Push forward once more. On \(F_*B^2\) take the inverse image \(Q_w\) of \(\theta B(-D)\) under the quotient \(F_*B^2\to\theta B\) given by square root of the differential in square frames. Thus
\[
 \begin{split}
 0&\to B\to Q_w\to K B^{-1}\to0,\\
 0&\to F_*\mathcal O\to E_w\to Q_w\to0,\\
 0&\to\theta\to V_w:=E_w/\mathcal O\to Q_w\to0 .
 \end{split}
\]
The first extension is the pullback of \(F_* B^2\) along multiplication by \(w:K B^{-1}\to\theta B\). In particular its class is linear in \(w\). The first sequence makes sense for any nonzero \(w\) by this pullback description. We have \(\det Q_w=K\).

## Preparing the character

Take a connected étale double \(u:Y\to X\), with involution \(\tau\). On \(Y\) choose a character line \(T\) of large odd prime order \(\ell\) such that
\[
 H^0(Y,\theta T^{2^i})=0\quad(i\ge0),\qquad
                  T,\ T^{-1},\ \tau^*T,\ \tau^*T^{-1}
                       \ \text{are distinct}.
\]
Indeed a fixed proper divisor of a Jacobian of dimension \(h\) contains \(O(\ell^{2h-2})\) points of order dividing \(\ell\), by intersecting with \(h-1\) pullbacks under multiplication by \(\ell\) of general very ample divisors through zero. There are at most \(\ell-1\) powers to avoid. The two eigenspaces of \(\tau\) are proper on odd torsion by the norm and the genus formula. This proves existence. All four displayed characters are ordinary by duality for inverses and twisting \(0\to\mathcal O\to F_*\mathcal O\to\theta\to0\), which gives Frobenius isomorphisms on the indicated first cohomology groups.

## Making four sections

On \(Y\), omitting pullback symbols, \(H^0(B T^{\pm1})=0\) by effectivity of \(\theta B^{-1}\). Thus the boundary map
\[
             H^0(K B^{-1}T)\longrightarrow H^1(BT)
\]
for \(Q_w T\) is square of size \(b-d\), with \(b,d\) measured on \(X\). Its entries are linear in \(w\in H^0(X,L)\). Some \(w\) with simple zeros makes its determinant zero. In fact the divisor of sections having a multiple zero is irreducible of degree \(b+d\). To see this, the incidence of a marked double zero is a projective bundle over \(X\), generically with just one double zero and all others simple by length-four separation. The generic scheme fibre over its image has length two, since the section and its derivative generate the square of the maximal ideal at that zero. The incidence pushes forward to degree \(2d+2b\), by the first jet bundle of \(L\) with determinant \(K L^2\). Dividing by two gives the claim. A nonzero homogeneous determinant of smaller positive degree cannot vanish only there, and an identically zero determinant also works.

For this \(w\), \(Q_w T\) has a section. Duality, determinant \(K\), Euler characteristic zero and \(\tau\) give sections for all four characters. Each lifts to \(V_w\) twisted by that character since the twisted \(\theta\) has zero first cohomology. None can lift to the corresponding twist of \(E_w\) on \(Y\). Indeed for any of the four characters \(A\)
\[
              H^0(Y,E_w A)\ \subseteq\ H^0(Y,L A^4)=0
\]
by the projection formula and effectivity of \(\theta L^{-1}\).

## Turning a zero into a positive line

Take the connected abelian étale cover of \(Y\) trivializing the four characters, with deck group dual to the subgroup they generate. The four sections of \(V_w\) there have independent images in \(Q_w\) as global sections by character decomposition. No nonzero combination lifts to \(E_w\) there by the same decomposition. As \(V_w\) has rank three, a nonzero combination vanishes at a chosen point. Its saturation gives a positive line \(M\subset V_w\) with nonzero map to \(Q_w\).

In \(V_w/M\) the saturation of the image of \(\theta\) is positive, and the remaining line is a quotient of \(Q_w\), hence positive by its first sequence. In \(E_w\) the inverse image of \(M\) is a nonsplit extension of \(M\) by \(\mathcal O\), since a splitting would lift the combination. Every line quotient of this extension is positive, as a nonpositive one would split it.

The four original obstructions to lifting through \(\mathcal O\) belong to the Frobenius-stable part of \(H^1(\mathcal O)\) by ordinariness of the characters. Kill them by a connected étale Artin–Schreier step as in the [ordinary character lift](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md). The lifted combination in the rank-two extension has value in the constant subline at a point above the chosen zero. Subtract that constant section and saturate to get a positive line. The quotient is still positive since the extension stays nonsplit by [injectivity for negative lines](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). This proves the claimed filtration.

## Interpolation

The local condition is a single surjective fibre functional after taking the square root of \(d(w\sqrt{dj})\). Indeed the coefficient of \(z\) in \(j\) enters with a nonzero factor after taking fourth roots, independently of the polar coefficient. The kernel is \(E_w\), which agrees with its pullback construction on étale levels. Kill the boundary in its first cohomology and generate the kernel on a further level by the [positive line theorem](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) applied along the filtration. In the kernel the polar coefficient is locally free to vary, so general corrections avoid the finitely many excluded values on every sheet.

For the odd root take \(z\) by integrating \(w^{2m}\) locally and extracting a \((2m+1)\)-st root. Use a frame of \(L\) in which \(w\) has coefficient \(z\) and whose \(m\)-th power squares to \(dz\). In the resulting square frame of \(B^2=L^{m+1}\) the coefficient of \(w\sqrt{dj}\) is \(\sqrt a+\sqrt c\, z+O(z^2)\), as asserted.

For comparison, if \(w\) may be chosen upstairs, take \(L=U^4\) there. Use [level-four affine coordinates](../cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md) with \(A=B U^{-2}\) and \(w_i=s_i^4+t_i^4x_i\) as in that theorem. At a zero use \(z=w_i\). Then \(dz=t_i^4dx_i\), so the frame of \(L\) times \(\sqrt{dz}\) is a square frame of \(B^2\). The condition is again on \(c\), the order-two term of \(wj\) in the power frame of \(L\). The [separate jet bounds](../../Theorems/cartier_and_spin/prescribing_nonconstant_jets_in_power_frames_on_an_etale_level.md) give the filtration directly with \(n_0=0,\ n_1=1\).
