# Proof by correcting a differential with prescribed residues

[Statement](../../Theorems/cartier_and_spin/the_secondary_class_and_a_quadratic_test_for_one_triple_fibre_on_the_supersingular_elliptic_curve.md). A map as stated has \(\operatorname{div}(dz)=2D\) on the source by the different formula, since \(dz\) on \(E\) generates its canonical line. Thus \(f=z\) has poles \(6D\). In \(k((t))\) write \(f=t^3+h^2\) and reduce Artin–Schreier classes by replacing \(c t^{-2m}\) by \(\sqrt c\, t^{-m}\). Regular series have zero class, and the remaining odd polar terms are unique by the leading order of an Artin–Schreier difference. Here
\[
                   f^3\equiv h^3+t^3 h^4
\]
since \(t^6h^2\) is regular. If \(h\) starts with \(u t^{-3}+a t^{-2}+A t^{-1}+b+B t\), the term of order nine has coefficient \(u^3+u^4\), so vanishing forces \(u=1\). The term of order seven then forces \(A=a^2\), and order five gives \(B=a^4\). With these substitutions the coefficients at orders six and three are \(b+a^3,d+b^2\). This proves the cubic formula and leaves only the indicated two possible orders.

## The linear problem before the quadratic test

Take any rational primitive \(f_0\) of \(\omega\). Write \(h_P^2=f_0+w_P\) using \(w_P=t^3\) at the marks and local regular primitives elsewhere. Set \(\eta_P=h_P\omega\). The identity
\[
        \mathcal C(g\omega)=\sqrt{dg/\omega}\,\omega
\]
follows by writing \(g\) in the basis \(1,f_0\) over squares. Thus the boundary of \((1+\mathcal C)\eta_P/\omega\), with parentheses meaning that \(1+\mathcal C\) acts before division, is \(I_\omega+\xi_\omega\).

The required expansion says precisely that \(\eta_P\) for the chosen primitive is regular off \(D\), has simple poles with residue one along \(D\), and \((1+\mathcal C)\eta_P/\omega\) is everywhere regular. Indeed at a mark
\[
       h_P+\sqrt{dh_P/\omega}
        =(a+\sqrt A)t^{-2}+(A+\sqrt B)t^{-1}+O(1)
\]
when \(u=1\). Summing residues of the local \(\eta_P\) gives \(\langle\xi_\omega,\omega\rangle\), proving necessity.

Conversely, by the first equality take a rational function \(G\) with the prescribed principal parts of \((1+\mathcal C)\eta_P/\omega\). By the second equality the lists \(\eta_P+\mathbf1_{P\in D}\,dt/t\) have total residue zero. Hence they are the principal parts of a single rational differential \(\eta\), by Serre duality. Now
\[
                       (1+\mathcal C)\eta+G\omega
\]
is regular, since \(dt/t\) is fixed. Correct \(\eta\) by a regular differential to make this expression zero. Indeed \(1+\mathcal C\) is surjective on regular forms, by the nilpotent decomposition and a fixed basis on the bijective part. Replacing \(f_0\) by \(f_0+(\eta/\omega)^2\) gives exactly the required local conditions.

For two solutions the difference is \(g^2\), with \(g\omega\) regular and \((1+\mathcal C)(g\omega)\) a regular multiple of \(\omega\). Since \(\mathcal C\omega=0\), subtracting this multiple from \(g\omega\) gives a fixed regular differential. Conversely all stated variations work. On the tower the [degree-zero pullback criterion](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) kills exactly the stable factor of the first obstruction. A further connected étale cover of even degree makes both sides of the residue equality zero. Such a level exists by first obtaining positive two-rank by an ordinary Prym and then taking an étale double.

## The last step

Reduction of principal parts is additive over \(\mathbf F_2\), so the polarization follows by expansion. A constant shift by \(c\) changes the class by \((\sqrt c+c^2)f\). Its reduced cubic coefficient is \(c^{1/4}+c\) since the leading coefficient of \(f\) is one. This proves the constant assertion and the bound.

If all local classes vanish, take any connected component of the normalized double \(w^2+w=f^3\). It is étale everywhere, splitting at each mark. The map to \(E\) has local index three there by the pole order of \(z\), and is étale elsewhere by \(df=\omega\). The converse started the proof. The [elliptic characterization](../quotient_geometry/tame_covers/an_etale_triple_of_fermat_nine_covers_the_ordinary_genus_two_klein_partner.md) applies to this actual source. For a vanishing secondary class the first obstruction cannot disappear since \(\xi_\omega\) is nonzero and killed by Frobenius.
