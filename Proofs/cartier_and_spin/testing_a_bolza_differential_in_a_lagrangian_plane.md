# Two restriction maps from a plane of locally exact forms

## The quotient by one section

Use the [reciprocal construction](../../Theorems/cartier_and_spin/reciprocal_local_primitives_recognize_roquette_and_hermitian_covers.md) at \(q=5,d=2\). Choose its local primitives \(f_i\) with \(f_j-f_i=b_{ij}^5\), vanishing at the marks. The class \(s\) is independent of these choices. Both \(f_i\omega\) and \(f_i^2\omega\) are exact and perpendicular to \(\omega\) by integrating powers through the fourth. In the quotient their pairing is \(\omega/2\), by \(C(f_i^4\,df_i)=df_i\).

Away from the marks this gives a basis. At a mark write \(f_i=z^2\) in a parameter. Then \(\omega,f_i\omega,f_i^2\omega\) are \(2z\,dz,2z^3\,dz,2z^5\,dz\). Thus \(s\) remains nonzero, and \([f_i^2\omega]\) vanishes simply in the bundle on the twist. Taking the latter as local lift of \(\omega\) under twice the pairing with \(s\) gives differences \(2b_{ij}s\). This identifies the extension up to scalar. Strong semistability for a passing input bounds every subline of \(Q_\omega\), in particular \(E/\mathcal O\omega=\det E\).

Lines in \(Q_\omega\) lift to Lagrangians containing \(\omega\). Twist by a sufficiently positive line and take a general section. It has no zero by global generation and rank two. At each mark avoid the line represented by \(z^3\,dz\), so the plane contains an order-zero form there. Away from the marks it already contains one. The [Wronskian order table](../../Theorems/cartier_and_spin/lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md) gives only orders zero and one.

## The rational primitive

For any such plane, the [isotropic cubic identity](../../Theorems/cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md) gives the indicated fifth power \(M^5\) by completing \(\omega\) to a local basis. Equivalently
\[
                   d(a^2r)=2a M^5\,dz
\]
in a parameter \(z\). The left coefficient \(a^2 r\) uses a fifth-power frame, giving the stated transformation law. The Wronskian cannot vanish at a simple zero of \(\omega\) since there the plane must contain an order-zero form. At a zero of either \(a\) or \(r\), the formula for \(M\) is a unit. Thus
\[
                       f=\frac{\omega^2 w}{2M^5},\qquad df=\omega
\]
has double zeros at the marks, simple zeros at \(W\) and pole divisor \(5G\). Also \((r^2/a)'=-rM^5/a^2\), so the coefficients of \(w^2/\omega\) on \(5G\) have a unique fifth root on \(G\).

With normalized input a solution has \(J=f+\ell^5\) for a rational \(\ell\). By the reciprocal construction \(\ell-1/f\) vanishes at the marks, and it has poles bounded by \(W+G\) elsewhere. Write it uniquely as
\[
                             \ell-1/f=\frac{\omega N}{w M}.
\]
Regularity of \(\ell\) on \(W\) is precisely the first row. On \(G\), \(1/f\) is regular and the other terms of \(J\) combine as
\[
       f+\left(\frac{\omega N}{wM}\right)^5
              =\frac{\omega^2(w^6+2\omega^3N^5)}{2M^5w^5}.
\]
Regularity is precisely the second row. Conversely these two conditions give \(J\) with the required reciprocal data, so the construction works in both directions. Scaling \(\omega\) by \(c^5\) with the same plane scales the two right sides by \(c^{-9},c^{-3}\). Together with scaling \(N\) this accounts for both constants. The kernel of restriction at \(W\) is \(H^0(\mathcal A^{-1})\).

## The plane on a Roquette level

Write \(\xi=dx/y\), so \(K=\mathcal O(5r+1)\) with affine frame \(\xi\). The two given generators are exact and isotropic, either by [hyperelliptic pairing](../../Theorems/cartier_and_spin/pairing_of_regular_exact_differentials.md) or by writing \(dx=-2y\,dy\) and \(x=x^q-y^2\). They give a saturated plane since their adapted orders are \(0,1\) at nonbranch points and \(0,2\) at finite branch points. At infinity divide both by \(x^{5r}\) and the orders are \(2,0\). This gives the stated splitting. On the base, the [description of all regular exact forms](../../Theorems/quotient_geometry/power_morphisms_roquette_hodge_spectrum_above_half_and_wronskian_degree_ceiling.md) puts every input in this plane.

In affine frames \(w=y\xi^3\), and \(M=(A+x^s B)\xi\) with the determinant frame suppressed. Indeed \(w=(dx)^3/y^2\), and the coefficient of \(M^5\) in this parameter is
\[
        \frac{(x^q-x)B^5+A^5+x B^5}{y^5}.
\]
The Wronskian divisor is the reduced inverse branch set. With \(L=A^5+xB^5\) one has \(M^5=L+(x^q-x)B^5\) in affine coefficients, so \(L=M^5\) on that set, also in the leading frames at infinity. On \(5G\) the coefficient of \(w^2/\omega\) is \((x^q-x)/L=-1/B^5\). Substitution gives both rows.
