# Proof by prescribing two coefficients at each double zero of a logarithmic form

[Statement](../../Theorems/involutions/matching_all_alternating_group_poles_for_a_family_of_ordinary_genus_three_curves_in_characteristic_two.md).

## The target

Over \(k(z)\) the three quadratic characters have Artin–Schreier representatives
\[
                       a(c z+c^2/z),\qquad c\in\mathbf F_4^\times.
\]
Indeed take \(cw+(cw)^2\) and reduce the double pole modulo Artin–Schreier differences. All three classes are nonzero by the simple pole at infinity, giving a connected four-group cover. At both zero and infinity it has full inertia and jump one. The different exponent is six at each, so the genus is three. Deuring–Shafarevich gives \(2\)-rank three as well.

The group of \(k(z)/k(J)\) is \(S_3\), acting by the cube roots of unity and inversion. It permutes the three characters faithfully. The full extension is therefore Galois of order 24 with normal four-group and faithful quotient action on it. This gives \(S_4\). Indeed conjugation by the four-group moves a subgroup of order three through four distinct subgroups, as no nonidentity element of the four-group centralizes it. On these four Sylow subgroups the kernel meets the four-group trivially and hence centralizes it, so is trivial.

At infinity choose \(T=z+O(1/z)\) with \(T^3=J\). The change from \(a z+a^2/z^2\) to \(aT\) is regular there, removable by Hensel's lemma. The local group is the four-group extended by the three-cycle, giving \(A_4\). At zero of \(J\), setting \(s=z^3\) gives \(s^2+Js+1=0\), so \(v=(s+1)/J\) has \(v^2+v=1/J\). All remaining steps are étale there.

## Three genus-two endpoints

Set \(s=z+1/z\) and take \(C_a\) given by \(r^4+r=as\) over the \(z\)-line. Over \(s\) it is the compositum of the quadratic Artin–Schreier classes
\[
                 a\mathbf F_4\,s+\mathbf F_2/s,
\]
since \(z/s\) has class \(1/s^2\), equivalent to \(1/s\). Independence follows at the two poles. Over \(z\) the character plane of \(C_a\) has pairs \((ab,ab)\), \(b\in\mathbf F_4\), while that of \(B_a\) has \((ab,ab^2)\). These planes meet in dimension one and have equal restrictions at both poles. Their compositum is therefore étale of degree two over both curves, with genus five.

For \(c\in\mathbf F_4^\times\) set \(t=cr+(cr)^2\), so \(t^2+t=acs\). Then \(y=cr+(z+1)/s\) satisfies \(y^2+y=t+1/s\), giving the stated genus-two equation. Its three simple poles give genus and two-rank two. The map has degree two since \(t\) has degree four on \(C_a\), and Hurwitz gives étaleness. Moreover the extension over \(s\) is Galois of degree four. For \(\omega^2+\omega=1\), the two generators \(t,y+\omega t\) have Artin–Schreier classes \(acs,\omega^2 acs+1/s\).

All these maps respect \(J=z^3+z^{-3}=s^3+s\). The common étale source gives the identical completions on every endpoint. For base change to a prescribed \(J\), the cubic for \(s\) has a root over an extension of degree one or three. Over that field take a component of the Galois degree-four pullback, giving total degree dividing twelve.

## Choosing the function

Write \(h=d\log x\) by the Cartier criterion, so \(\operatorname{div}x=2M\) for an integral divisor \(M\) of degree zero. Set
\[
                J=x f^2,\qquad f\in H^0(\mathcal O(M+6G)).
\]
We prescribe jets of the section \(f\). Locally write \(x=t^{2m}u\) with \(u\) a unit, and denote by \(s\) the coefficient of \(f\) in the divisor frame. Thus \(J=u s^2\) off \(G\), while \(J=t^{-12}u s^2\) on \(G\).

At \(P\in G\) normalize the parameter by \(h=(t^2+O(t^3))dt\). Prescribe the first two coefficients of \(s\) so that
\[
                    J=t^{-12}a^{-3}(1+t^3+O(t^4)).
\]
Indeed the coefficients of \(1,t^2\) in \(u s^2\) can be prescribed arbitrarily, and the others displayed follow from \(dJ/J=h\). Then \(aT=t^{-4}+t^{-1}+O(1)\) for one cube root \(T\) of \(J\), hence \(aT=u_1^4+u_1\) with \(u_1=t^{-1}+O(1)\). The degree twelve proves equality of the completed fields.

At \(H\) require \(s\) to vanish simply. At a prescribed extra zero choose its linear coefficient as well. Indeed \(J=A t^2+D t^3+\cdots\) there gives \(D/A=(h/dt)(P)\ne0\), and \(A\) is any desired nonzero scalar. The polar part of \(c/J\) is an Artin–Schreier difference for \(c\ne0\) precisely when \(c/A=(cD/A^2)^2\). This proves the class formula and prescription.

The linear conditions cost \(2\deg G+\deg H+2s\), strictly below the line degree \(6\deg G\), where \(s\) now counts the extra points. Use [positive-line interpolation](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) followed by [very ampleness](../sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) of the residual positive line. A general lift is simple at \(H\) and has only simple zeros elsewhere, by the two independent jet conditions for a multiple zero away from the prescribed set. This gives exactly the claimed divisor. At each zero the different exponent is \(2+\operatorname{ord}h\) by \(dJ=Jh\), proving the jumps. Elsewhere off the poles the same identity gives étaleness.

To arrange the hypotheses use the [zero estimates for fixed forms](zero_orders_of_cartier_fixed_differentials_on_large_etale_levels.md). On a prime cyclic level of degree \(\ell\), the higher zeros are of orders four or six and number \(O_X(\sqrt\ell)\), while \(\deg G=\ell(g_X-1)-O_X(\sqrt\ell)\). Further étale changes preserve the fractions.

## Comparing completions

At a point over zero with distinct quadratic fields the compositum has character jumps \(1,j,j\), with \(j=1\) allowed. By the conductor-discriminant formula its different exponent is \(2+2(j+1)\). Transitivity gives the stated jumps on the two projections. Equal Galois fields give only étale branches on both sides. The quadratic subfield used in the statement is the global one generated by \(v\) above. The remaining local extensions over \(Y(v)\) have degree one. In particular this first step is unramified exactly when the local zero conditions all hold, including exclusion of the higher jumps.

If the tests hold, the normalized product component is finite étale over \(Y\) and \(B_a\), of degree over \(Y\) dividing 24 by Galois base change. Conversely pull back \(J\) along the second leg of an actual common étale source to obtain all the required local fields.
