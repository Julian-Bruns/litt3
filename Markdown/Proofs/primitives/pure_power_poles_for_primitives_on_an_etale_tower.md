# Proof by lifting a principal-parts class under Frobenius

[Statement](../../Theorems/primitives/pure_power_poles_for_primitives_on_an_etale_tower.md)

The polar part of a rational primitive \(f_0\) is a \(p\)-th power since \(df_0\) is regular. Changing the primitive adds a rational \(p\)-th power, so the boundary \(\xi_\omega\) is well defined. It is killed by \(F\). If it vanishes, subtracting a rational \(p\)-th power leaves a global regular function, so \(\omega=0\). This construction commutes with étale pullback.

On any one level a list \(Q^p\) is exactly the polar part of a primitive of \(\omega\) if and only if \([Q]=\xi_\omega\). Indeed the difference of the two lists of \(p\)-th roots must come from a single rational function, which is exactly the boundary condition. For \(Q=P^{p^{a-1}}\), the [degree-zero pullback criterion](../../Theorems/sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) gives the fixed-pole assertion. A class killed on an étale level is precisely one in the stable factor. Since \(F\xi_\omega=0\), after any successful exponent the nilpotent projection on the left vanishes for all larger exponents. Scaling the data does not affect that vanishing.

## Prescribed approximation and jets

Write \(D_i=F_*^i\mathcal O/\mathcal O\), with \(D_0=0\). When \(p^i\deg A<\lambda_X\), the bundle \(D_i(-A)\) for an effective divisor \(A\) admits a positive line filtration uniformly in \(A\). Use the [uniform step of the extension proof](../sections/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md#the-obstruction-and-its-uniform-vanishing). We can both generate this bundle and kill pullback on its first cohomology, also in the relative version.

Use one bundle of allowable changes. Put \(i=a-1\) if the derivative is fixed and \(i=a\) otherwise. With scalar multiplication through \(q\)-th powers take the sheaf of rational functions locally of the form
\[
          v^q+w^{p^{a-i}},\qquad v\in\mathcal O(R-Z),\quad
                     w\in\mathcal O(-p^i(D+Z)).
\]
Call it \(E\). It fits into
\[
        0\longrightarrow\mathcal O(R-Z)\xrightarrow{q\text{-power}} E
                       \longrightarrow D_i(-D-Z)\longrightarrow0.
\]
Indeed the overlap of the two summands consists of \(q\)-th powers from \(\mathcal O(-D-Z)\).

The permitted functions, before imposing nonvanishing conditions, form a torsor under \(E\). At poles subtract the fixed polar part \(P^q\). At \(D\) the remaining function must agree with a \(q\)-th power through the specified order. At \(Z\) differences vanish on \(qZ\). When fixing the derivative these differences are \(p\)-th powers, giving exactly the indicated second summand. Local existence follows by taking a primitive and adjusting it by \(p\)-th powers. Indeed a regular derivative vanishing on \(qD\) leaves only \(p\)-divisible exponents through that order, and the same observation applies to jet discrepancies at \(Z\). In the free case one just lifts the prescribed coefficients.

The line in the sequence has positive degree. The quotient is zero or has the uniform positive flag above, so \(E\) itself has a positive flag on a fixed auxiliary cover. Use [uniform interpolation while preserving actions](../sections/changing_the_base_while_preserving_a_finite_etale_action.md#trace-and-independent-jets) to kill its \(H^1\) pullback and generate jets of length \(n+1\) there. This solves the torsor. At the extra points \(E|_W\) gives exactly the allowable changes modulo \(qW\). After fixing them, the extra unit of length still lets us vary any one fibre outside \(W\).

At a point of \(R\) this varies the leading coefficient of \(v\). In the free case at a point of \(D\) it also varies the coefficient of order \(q\,\mathrm{mult}(D)+1\). Avoiding finitely many proper affine hyperplanes gives all the required nonvanishings, using one auxiliary point if \(D=0\). This includes \(D=Z=0\), the original free-pole assertion.

## The two further assertions

For \(q=p\) no Frobenius lifting is needed. If \(\mathcal O(R)=K_X\), pullback on \(H^1(K_X)\) is dual to trace on constants, zero for every étale cover of degree divisible by \(p\). Such connected covers exist by the [ordinary Prym argument](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#one-cover-generating-all-positive-lines). The canonical line upstairs is globally generated. If \(R\) strictly contains a canonical divisor, \(H^1(\mathcal O(R))=0\) already. The pullback has degree at least twice the upstairs genus as soon as the covering degree is at least two, hence is globally generated as well.

Finally take a [nonzero exact form with zeros of order \(r\)](../../Theorems/sections/cartier_and_frobenius_are_surjective_on_the_etale_tower.md) on an initial level. Use \(P=0\) and the reduced zero divisor for \(R\). The formula \(D_f=\operatorname{div}(df)+2(f)_\infty\) gives the assertion about the different. Only the changes of level are asserted to be étale.
