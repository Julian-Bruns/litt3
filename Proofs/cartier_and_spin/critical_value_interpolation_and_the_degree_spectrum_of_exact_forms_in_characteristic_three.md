# Proof by the two local coefficients of an exact differential

[Statement](../../Theorems/cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md). Locally an exact differential is \((a^3+b^3z)\,dz\) in a parameter \(z\). The two possible order residues are zero and one. Globally exact forms over the field of cubes have basis \(dt,t\,dt\). This gives the claimed parametrization, including the class \(u=\infty\).

## Contact and degree

At any point move both target values into the finite line by a constant projectivity on \(t,u^3\), using its cube root on \(u\). This changes the class by nothing, since the factor from the change in the difference and the derivative is a cube. For example inversion multiplies by \(1/(t^3 u^3)\) for nonzero finite functions. Inverting the pair \(t,\infty\) gives the class of \(dt\) as well. In finite coordinates the order of the representative is \(d_P+i_P\). The derivative of the local difference is \(dt\), proving \(i_P\le d_P+1\).

For simple ramification the contacts at prescribed points are exactly two when the values match, since the leading term of \(t-t(P)\) has order two. A miss gives order one for \(\alpha\). Elsewhere any contact is simple. Thus with all values matched, \(D_\alpha\) consists precisely of additional contacts, of number
\[
         mn+3\deg u-2m\deg R
                   =3\deg u-3mn-4b_Z
\]
by the class of the diagonal and Riemann–Hurwitz. In particular every Tango class matches all values and has equality, proving the bijection.

## Three times a reduced divisor

Here at an unmarked point a coincidence is simple. At a marked point with a coincidence the contact has order three or four. Indeed the derivative of the difference has order three, and any term of order one or two would contradict this. Therefore \(i_P=3(H_u)_P+(E_u)_P\) with \(E_u\) reduced, precisely the residue of \(d_P+i_P\). The diagonal degree gives the first count.

For distinct \(u,v\), in coordinates making all three values finite near the point, the logarithmic difference is
\[
   d\log\frac{t-u^3}{t-v^3}
        =\frac{(u-v)^3\,dt}{(t-u^3)(t-v^3)} .
\]
Changing coordinates alters the argument of the logarithmic derivative only by a cube. This gives divisor \(3D+3\Gamma(u,v)-\Gamma(t,u^3)-\Gamma(t,v^3)\). The [pair bijection](tango_pairs_and_five_term_relations_in_characteristic_three.md) proves the assertion about fixed forms. Substituting \(E_u=E_v\) yields the formula. Since the form is regular and \(E\) reduced, \(B\) is effective. Its support is exactly the set of multiple zeros.

In the trivial plane the saturated line of \(u\) is \(u^*\mathcal O(-1)\). Allowing the specified simple poles increases its degree by one at exactly the points of \(H_u\). This proves the bundle description. More precisely \(G=B_1 N^{-1}\) for the saturated line \(N\) of \(dt\). Take infinity outside the branch values. In the generic fibre send \((a,b)\) to the map \(dt\mapsto(a^3-b^3t)dt\). The integral constant vectors give bundle maps even at a pole since both \(dt\) and \(t\,dt\) have order with floor after division by three equal to \(-1\) there. At a marked point dividing a vector by a parameter is allowed exactly for the specified direction because the contact has order at least three. This gives an inclusion \(G\hookrightarrow B_1 N^{-1}\). The degrees agree since \(\deg N=\deg D-n\) and \(3\deg D=2b_Z+2n\).

## Varying the normalized degree

Saturate the line of the rational exact form in \(B_1\), the rank-two bundle of locally exact forms for absolute Frobenius. Locally this divides out the common order of the pair \(a,b\), so the line \(N\) has degree
\[
      \deg\lfloor\operatorname{div}(\alpha)/3\rfloor
           =(2b_Z-\deg D_\alpha)/3.
\]
Conversely every saturated subline gives one such class. This construction commutes with étale pullback. Refining any level with any common étale source proves invariance in both directions. Take \(\delta_X\) to be the infimum. The [strict middle subline bound](../quotient_geometry/tame_covers/exact_fourth_powers_and_uniform_break_four_on_every_tower_in_characteristic_three.md) gives \(\delta_X<1/2\).

Take a rational \(c>\delta_X\). Choose a level with a saturated subline \(N\) of normalized degree greater than \((2-c)/3\). After refinement let \(M\) be any line of degree \((2-c)b_Z/3\), arranging integrality by cyclic étale steps. Degrees prime to three are available by torsion lines. For powers of three first obtain positive three-rank by an ordinary Prym as in the [positive line theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md), then use cyclic cubics, retaining positive rank by Deuring–Shafarevich.

The plane \(B_1 M^{-1}\) has a filtration by two positive lines. The first is \(N M^{-1}\), and the second is positive by \(\det B_1=K_Z\) and \(\deg N\le2b_Z/3\). On a further étale level both become generated and the generators of the quotient lift by killing first cohomology of the first line. A general section of the generated plane has no zero by dimension and avoids any single forbidden line at each of finitely many points. For the induced saturated subline the condition \(P\in D_\alpha\) is just such a line, given by \(a(P)=0\). Avoid it on every lift of \(R\). The class thus gives the interpolation and realizes \(c\).

To arrange separability, one can also prescribe a first jet of the subline at a point away from \(R\). First increase the level so the degrees of both positive lines exceed two, then apply the same generation argument after subtracting twice that point, killing first cohomology of the twisted plane too by two successive covers. The restriction sequence lifts a chosen jet to all sheets, and variations still generate away from them. In the basis \(dt,t\,dt\) near an unramified point with finite \(t\), the projective line coordinate is precisely \(-u\) in the chart of nonzero second coefficient. Choose a jet with nonzero derivative. This proves the extra assertion.
