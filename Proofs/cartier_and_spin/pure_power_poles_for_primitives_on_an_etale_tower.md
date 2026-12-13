# Proof by lifting a principal-parts class under Frobenius

[Statement](../../Theorems/cartier_and_spin/pure_power_poles_for_primitives_on_an_etale_tower.md)

The polar part of a rational primitive \(f_0\) is a \(p\)-th power since \(df_0\) is regular. Changing the primitive adds a rational \(p\)-th power, so the boundary \(\xi_\omega\) is well defined. It is killed by \(F\). If it vanishes, subtracting a rational \(p\)-th power leaves a global regular function, so \(\omega=0\). This construction commutes with étale pullback.

On any one level a list \(Q^p\) is exactly the polar part of a primitive of \(\omega\) if and only if \([Q]=\xi_\omega\). Indeed the difference of the two lists of \(p\)-th roots must come from a single rational function, which is exactly the boundary condition. For \(Q=P^{p^{a-1}}\), the [degree-zero pullback criterion](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md) gives the fixed-pole assertion. A class killed on an étale level is precisely one in the stable factor. Since \(F\xi_\omega=0\), after any successful exponent the nilpotent projection on the left vanishes for all larger exponents. Scaling the data does not affect that vanishing.

## Prescribed approximation and jets

Write \(D_i=F_*^i\mathcal O/\mathcal O\), with \(D_0=0\). We use the uniform step in the [extension proof](../jacobians/frobenius_descent_of_filtered_bundles_and_the_exact_threshold_for_extensions.md#the-obstruction-and-its-uniform-vanishing). For \(p^i\deg A<\lambda_X\), pullback kills \(H^1(D_i(-A))\) for an effective divisor \(A\). One can also globally generate that bundle. Indeed in the proof with a positive line filtration, generate the line factors and lift their sections by the same uniform annihilation steps. In the relative version using the elementary bound, the factors are \(F_*^j(B_1(-p^j A))\), \(j<i\). To generate such a factor one needs sections on thickenings of length \(p^j\) in the inner bundle. Increase the initial degree until the strict quotient bound persists with this extra length at any point. Interpolation gives all values on every sheet of a uniform further level. This proves both versions.

The desired regular class modulo \(q\)-th powers is a section of \(D_a(-D)\). Its restriction over \(Z\) is fixed by the jets. For a prescribed differential use
\[
        0\to D_{a-1}(-D)\to D_a(-D)
                 \xrightarrow{d} F_*^{a-1} B_1(-D)\to0,
\]
where \(B_1\) denotes the locally exact differentials with their Frobenius module structure. Exactness follows in a parameter by separating powers divisible by \(p\). The vanishing on \(qD\) places \(\omega\) in the last bundle. The obstruction to lifting with the chosen restriction is in \(H^1(D_{a-1}(-D-Z))\), killed on a uniform level under the first bound. This includes \(D=Z=0\), the original free-pole assertion.

For a free differential kill \(H^1(D_a(-D-Z))\) to lift the prescribed restrictions. Generate the same bundle on the new level. At each point off \(Z\) we can vary the coefficient of order \(q\,\mathrm{mult}(D)+1\) of a local representative independently of the fixed jets. A general choice makes this coefficient nonzero simultaneously at the finitely many points above \(D\), or at one auxiliary point if \(D=0\).

Finally choose regular local representatives of the lifted class and add the \(q\)-th powers of local representatives of \(P\). The desired \(f\) differs from these locally by \(q\)-th powers of sections of \(\mathcal O(R)\). The prescribed jets at \(qZ\) give compatible values of these corrections modulo \(Z\) before powering. The differences to be glued, after taking roots, form an obstruction in \(H^1(\mathcal O(R-Z))\). This is killed by the [positive-line theorem](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md), also [in the relative version](../../Theorems/jacobians/changing_the_base_while_preserving_a_finite_etale_action.md). Generate this same positive line and vary by a general section raised to the \(q\)-th power to ensure the leading-coefficient avoidance without disturbing the other data.

## The two further assertions

For \(q=p\) no Frobenius lifting is needed. If \(\mathcal O(R)=K_X\), pullback on \(H^1(K_X)\) is dual to trace on constants, zero for every étale cover of degree divisible by \(p\). Such connected covers exist by the [ordinary Prym argument](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#one-cover-generating-all-positive-lines). The canonical line upstairs is globally generated. If \(R\) strictly contains a canonical divisor, \(H^1(\mathcal O(R))=0\) already. The pullback has degree at least twice the upstairs genus as soon as the covering degree is at least two, hence is globally generated as well.

Finally take a [nonzero exact form with zeros of order \(r\)](../../Theorems/cartier_and_spin/cartier_and_frobenius_are_surjective_on_the_etale_tower.md) on an initial level. Use \(P=0\) and the reduced zero divisor for \(R\). The formula \(D_f=\operatorname{div}(df)+2(f)_\infty\) gives the assertion about the different. Only the changes of level are asserted to be étale.
