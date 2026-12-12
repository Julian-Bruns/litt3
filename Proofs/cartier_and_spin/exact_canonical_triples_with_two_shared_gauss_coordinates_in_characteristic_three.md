# Proof by two applications of Cartier with the same positive filtration

[Statement](../../Theorems/cartier_and_spin/exact_canonical_triples_with_two_shared_gauss_coordinates_in_characteristic_three.md). The Wronskian is a cubic differential. Locally an exact form has coefficient \(x^3+y^3 z\), so the Wronskian of two such forms is a cube. The bracket is therefore intrinsic.

## Removing the quadratic coefficient everywhere

Use [exact fourth powers on every tower](../quotient_geometry/tame_covers/exact_fourth_powers_and_uniform_break_four_on_every_tower_in_characteristic_three.md) to choose \(\omega=df\) with divisor \(4D\) and \((f)_\infty=3D\). Keep \(D\) reduced and pull it back throughout. We can and do require that \(B_1(-D)\) has a filtration by two positive lines, as in that proof. We use absolute Frobenius. There is an exact sequence
\[
 0\to B_1(-D)\to F_*(K(-3D))
               \xrightarrow{\mathcal C} K(-D)\to0
\]
with \(\mathcal C\) Cartier on forms. Thus on a further étale level every section of \(K(-D)\) from the current level can be written \(\mathcal C(h\omega)\) with \(h\in H^0(\mathcal O(D))\). Indeed \(\omega\) identifies \(\mathcal O(D)\) with \(K(-3D)\), and pullback kills the first cohomology obstruction in the kernel by the [positive line theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) applied twice. The same argument makes the kernel generated.

At each \(P\in D\), use the [normalized local expansion](../quotient_geometry/tame_covers/one_branch_maps_of_break_four_or_two_from_exact_powers.md#local-calculation)
\[
            f=A z^{-3}+B+C z^3+z^5+D_2 z^6+\cdots,\qquad
            \omega=5z^4 dz .
\]
The value of \(\mathcal C(h\omega)\) in the fibre of \(K(-D)\) is determined bijectively by the coefficient \(h_1\) of \(z\) in \(h\), since it extracts \((5h_1)^{1/3}z\,dz\). Any desired values there extend to a global section on a further level because \(K(-2D)\) is positive. Lift through Cartier as above and replace \(f\) by \(f+h^3\). This permits prescribing \(C\) arbitrarily, in particular making it zero at every pole. Variations in the generated kernel let us avoid cancellation of \(A\) everywhere, since \(z^{-1}\omega\) is locally Cartier killed. The local calculation now gives precisely the asserted form of the Artin–Schreier equations. Translation by a constant \(c\) varies the reduced linear term of \(a_P(f+c)^4\) by \(a_P c^3+(a_P c)^{1/3}\), a surjective function. Scaling handles \(a_P\).

## Lifting the last two exact forms

Take \(\eta=f\omega\). We seek
\[
              \psi=w\omega,\qquad \xi=(w^3-f^4)\omega .
\]
At each pole prescribe the terms of \(w\) of degrees \(-4,-3,-2\) to be
\[
                        A^{4/3},\quad A B^{1/3},\quad 0 .
\]
They exactly cancel all terms of \(f^4\) of order below \(-4\) after cubing. Such \(w\) with no other poles exists after étale pullback, as the correction line \(\mathcal O(D)\) is positive. Both forms are regular and nonzero at every pole since \(f^4\) has coefficient \(A^3\) at order \(-4\). Also \(\mathcal C(w\omega)\) vanishes along \(D\) by the zero at order \(-2\). Use the same Cartier lift a second time, subtracting from \(w\) a function with poles bounded by \(D\) to make \(\psi\) exact. The prescribed coefficients persist. The forms \(\eta,\xi\) are exact by the primitives \(f^2/2\) and \(w^3f-f^5/5\), respectively.

For \(a,b\) rational, the bracket of \(a\omega,b\omega\) when both are exact is \((a\,db/df-b\,da/df)^{1/3}\omega\). This gives the three identities. The first triple has no base point by the construction, and its Wronskians have no common zero by the second triple. Both maps are immersive off \(D\) since \(df\) is a unit. At \(D\), \(\eta\) has simple zeros and \(\xi,\psi\) are units, proving immersion there too. Independence follows from the distinct orders \(4,1,0\) at those points.

## Recognizing the target

For any triple with the stated brackets and divisor conditions, write \(u=\xi/\omega,\ w=\psi/\omega\). The equations imply
\[
             df=\omega,\qquad du/df=-f^3,\qquad w^3=u+f^4 .
\]
If \(\psi\) lies in the first plane then \(w=a+b f+c u\) with \(c\ne0\), by the pole orders. Thus \(w^3-c^{-1}w=f^4-c^{-1}(a+b f)\). Scale \(w\) to get an Artin–Schreier equation, then translate and scale \(f\) as above, absorbing any constant as well. This gives a separable map to the Fermat quartic. Its degree is \(\deg f/3=\deg D\), which by \(\operatorname{div}\omega=4D\) gives equality in Riemann–Hurwitz, hence étaleness. Conversely pull back \(df,f\,df,u\,df,u\,df\) along an étale map to \(u^3-u=f^4\). The same calculations give all assertions with \(\psi=\xi\).
