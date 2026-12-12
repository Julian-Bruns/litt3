# Proof by a primitive and the quotient by the special linear group

[Statement](../../../Theorems/quotient_geometry/tame_covers/one_branch_maps_with_two_local_coefficients_for_hermitian_covers.md). Use absolute Frobenius. Throughout, changes of level are connected finite étale and all existing data pull back unless changed explicitly.

## Lifting primitives with their zeros

First take the given \(\omega\). We want local regular primitives \(x_i\) vanishing to order \(q-1\) at the marks with differences that are \(q\)-th powers. Local primitives exist by removing polar and low terms that are \(p\)-th powers. Start with differences that are \(p\)-th powers.

Suppose the differences are \(p^j\)-th powers, \(1\le j<e\). Take an open cover with each mark in just one member, refining the chosen neighbourhoods if necessary. Modulo \(p\)-th powers the \(p^j\)-th roots of the differences define a cocycle in
\[
              B_1(-qD/p^{j+1}),\qquad B_1=F_*\mathcal O/\mathcal O .
\]
Indeed there are no marks on the overlaps. Killing this class lets us correct \(x_i\) by \(p^j\)-th powers of functions vanishing to order at least \(q/p^j\) at the marks. Such local representatives exist by the definition of the twist in \(F_*\mathcal O\). This preserves the initial vanishing and improves the differences by one step.

Write \(b_X=g_X-1\) on the current level. The bundle is [semistable of rank \(p-1\)](../../cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md#the-obstruction-at-one-step) and slope \(b_X-q\deg D/p^{j+1}\). For \(q\ne4\) the [strict quotient bound](../../../Theorems/jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md) applies, since
\[
            2(p-1)q/p^{j+1}<q-2 .
\]
Here \(q\ge p^2\) if there is any step. For \(q=4\) the bundle is \(\theta(-D)=\mathcal O\) in the frame from \(\sqrt\omega\). The cocycle class is \(I_\omega\). Indeed for a rational primitive \(f\) put \(h_i^2=f+x_i\). The local meromorphic functions \(\sqrt{dh_i/\omega}\) have as differences exactly the images of \(h_i+h_j\) in this frame, and their principal parts define \(I_\omega\). A stable class dies by an Artin–Schreier step. Conversely the desired \(J\) has \(I_\omega=0\) there by taking \(f=J,\ x_i=z^3\) formally at the marks. The nilpotent part injects under [étale pullback](../../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets).

Once the differences are \(q\)-th powers their roots give a cocycle in \(\mathcal O\). Its image in \(H^1(\mathcal O(D))\) dies after [positive line pullback](../../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Correcting by \(q\)-th powers now produces a single \(f\), regular away from \(D\), with \(df=\omega\) and
\[
                     f=z^{q-1}+g_P^q,\qquad
                     \operatorname{ord}_P g_P\ge-1 .
\]
Here take \(x_i=z^{q-1}\) in the completion.

## Providing the input and linking the poles

For \(q=3\) use [an exact form with simple zeros](../../../Theorems/cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md). For \(q=4\) use [vanishing of the secondary class](../../../Theorems/cartier_and_spin/vanishing_of_the_secondary_class_and_quartic_poles_in_characteristic_two.md). In the other cases with a Tango structure, take \(N\) with \(N^{q(q-2)/p}\) equal to the Tango line on some level. Use [affine coordinates](../../../Theorems/cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md) with \(dx_i\) the corresponding frame of \(K\). They give \(s\in H^0(N^q)\) with simple zeros and coefficients \(s_i=a_i^q+t_i^q x_i\) for a nonzero section \(t\) of \(N^{q-1}\). Then \(s^{q-2}\) is exact since locally its primitive is \(s_i^{q-1}/((q-1)t_i^q)\).

Take \(J=f+h^q\). Prescribe for \(h\) the polar part of
\[
                  \sum_{i=0}^{q-2}r^i z^{1-q+i}-g_P .
\]
Choose \(r\) freely except over one mark. At that mark use [exact prescription by one algebraic family](../../../Theorems/cartier_and_spin/exact_prescription_of_cohomology_classes_by_one_algebraic_family_of_principal_parts.md) on a further level to cancel the whole boundary. The coefficient of \(z^{-1}\) varies, as required. Thus \(h\) exists without other poles and \(J\) has the claimed expansion. The different follows by differentiating \(1/J\).

## The two coefficients

In the completion put \(\phi=\ell^{1/(q-1)}\sim z^{-1}\). Expansion gives
\[
        \phi=z^{-1}-r-U z^{q-2}+(-c+2rU)z^{q-1}+O(z^q).
\]
Indeed \((z^{-1}-r)^{q-1}\) supplies the indicated negative powers and constant \(r^{q-1}\). The two corrections in \(\phi\) give the constant and linear corrections in \(\ell\). Now \(T=\phi^q+O(z^{q^2-q-1})\) and
\[
                 T^{q+1}=\phi^{q(q+1)}-z^{q-1}\phi^{2q}+O(1).
\]
The linear coefficient in the unit expansion is \((q+1)/(q-1)=-1\) in the field. Higher terms are regular since \(2(q^2-1)\ge q(q+1)\).

Reduce modulo \(w^q-w\), replacing a \(q\)-th power by its root and dropping regular terms by Hensel. The first term reduces to \(\phi^{q+1}\). Its leading pole cancels with the second term, giving
\[
 T^{q+1}\equiv -U z^{-2}+(2rU-V)z^{-1},\qquad
 U^q T^2+V^q T\equiv U z^{-2}+(V-2rU)z^{-1}.
\]
This proves solubility. Over the completed \(T\)-line the degree is \(q\), since for \(\lambda\in\mathbf F_q^\times\) the degree-\(p\) characters have right sides \(\lambda(T^{q+1}+U^q T^2+V^q T)\) of leading pole order prime to \(p\). This is the entire completion by the pole order of \(T\).

For fixed \(T\) the character space determines the pair. Leading terms identify \(\lambda\). For odd \(p\) the two lower orders are distinct and prime to \(p\). For \(p=2\) the reduced simple coefficient is \(\lambda^{1/2}U^{q/2}+\lambda V^q\), and the two functions of \(\lambda\) are independent since \(q>2\). Replacing \(T\) by \(\zeta T\) for \(\zeta\in\mathbf F_q^\times\) and \(u\) by \(\zeta^2u\) leaves \(U\) fixed and replaces \(V\) by \(\zeta V\). These are all choices of tame generator of the stated form. The extension is normal over \(J\) exactly when all these conjugates agree.

For the alternative expansion at \(q=4\), take a parameter \(w\) by putting \(w^3=z^3+E z^6+O(z^8)\), using the entire remainder after removing the polar part, \(B\) and \(Cz^4\). Substituting \(z=w+E w^4+O(w^6)\) adds \(E^4\) to the constant from \(z^{-12}\), with no other changes through degree four. Thus \(r=a^{1/4},\ b=B^{1/4}+E,\ c=C^{1/4}\).

## A common model at infinity

Use the smooth plane model
\[
                H:\quad h k^q-k h^q=1
\]
of \(H_q\), with affine column \(v=(h,k)^{\mathsf t}\). Indeed by taking ratios one obtains \(y^q-y=x^{q+1}\) with \(y=k/h,\ x=1/h\). The group \(\mathrm{SL}_2(\mathbf F_q)\) acts on \(v\). Put \(J=\det(v,v^{[q^2]})\). The relation
\[
                 v^{[q^2]}=Jv^{[q]}-v
\]
follows by determinants. At any infinite point take a coordinate \(h\) or \(k\) with simple pole, say \(h\). Then \(J=w^{-q}+w\) with \(w=h^{1-q}\), and \(w=z^{q-1}\) in a parameter. Thus \(U=V=0\). There are \(q+1\) poles and the degree is \(q(q^2-1)\). This invariant is the quotient by the displayed group, free on the affine part since \(v,v^{[q]}\) are independent there.

Pullback from \(H\) proves necessity. Conversely when \(U=V=0\), every connected component of the normalized fibre product with \(H\) over \(J\) gives two finite étale projections, since the identical completed extensions at infinity are Galois. Compose with \(Y\to X\). The degree over \(Y\) divides the group order.

In characteristic two write \(h=v_1+v_2,\ k=\alpha v_1+\alpha^q v_2\) with \(\alpha\in\mathbf F_{q^2},\ \alpha^q+\alpha=1\). This gives \(v_1^{q+1}+v_2^{q+1}=1\). The cyclic group of order \(q+1\) scaling these coordinates inversely is free since its only possible fixed points are the coordinate vertices off the curve. Its quotient is \(S\) via \(x=v_1v_2,\ y=v_1^{q+1}\). Indeed these invariants give the stated equation and have extension degree at most \(q+1\). Here
\[
 J=x\big(y^{q-1}+(y+1)^{q-1}\big)
   =x^{-q}(y^q+y)=\sum_{i=0}^{e-1} x^{(q+1)2^i-q}.
\]
Thus \(S\) has one pole for \(J\) with the same completion as on \(H\), and the same proof uses a final step of degree at most \(q(q-1)\).
