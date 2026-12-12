# Proof by varying the primitive while lifting its square

[Statement](../../Theorems/cartier_and_spin/canonical_pencils_with_a_shared_double_fibre_and_matching_first_jets_in_characteristic_five.md). We use the [quintic construction](../quotient_geometry/tame_covers/monomial_quintic_poles_and_the_remaining_scalar_for_bolza.md#a-pencil-of-local-primitives), including its notation. All changes of level are connected finite étale. Write \(K=\theta^2\) and \(l=\deg L=\rho b\).

## Choosing a fifth power

Take \(w\in H^0(\theta L^{-5})\) with simple zeros \(J\) as there, and in the plane with factors \(L,L^3\) choose a section
\[
                   s=w(c^5+r d^5),\qquad dr=w^2
\]
in local frames. Require the projected section \(d\) of \(L^3\) to have divisor \(5V\) disjoint from \(J\). This is possible by first clearing degrees for a fifth root of \(L^3\), then taking a fifth power of a section of that root. Lift through the plane using [positive line pullback](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). Varying the lift by sections of \(L\) makes \(R=s/w\) nonvanishing along \(J+V\). Then \(R\) is a section of \(L^5\), with simple zeros away from \(J+V\) since \(dR=w^2 d^5\) in these frames. Put \(D=\operatorname{div}s\).

The rational function
\[
                             F_0=\frac{R^3}{3d^5}
\]
has differential \(s^2\) and pole divisor \(25V\). At \(D\setminus J\) it vanishes to order three. The [constant term construction](../quotient_geometry/tame_covers/monomial_quintic_poles_and_the_remaining_scalar_for_bolza.md#the-constant-terms) gives a primitive \(f=F_0+g^5\) with the required expansions at \(D\), including the requested leading coefficients. Here \(g\) has poles only on \(D+V\), of order one along \(D\) and polar divisor exactly \(5V\) over \(V\). At \(D\setminus J\) its constant terms vanish.

## One linear obstruction

Write \(a_P=A_P^5\). For \(y\) to have principal parts \(A_P^2 z^{-2}\) at \(D\) and no other poles the only obstruction is
\[
                         \sum_{P\in D}[A_P^2 z^{-2}]\in H^1(\mathcal O).
\]
We will kill this class by changing \(f\), keeping all its chosen data. Let \(S\subset D\setminus J\) be the further points with prescribed coefficients. Put
\[
                     T=L^6\theta^{-1}(-S),\qquad
                 \deg T=6l-b-|S|>3l/5=\deg V .
\]
For \(\xi\) a section of \(T\), use the inclusion into \(L^6\theta^{-1}\) and put \(G=(w^6/s)\xi^5\). Replace \(g\) by \(g+G\). By the constant term calculation, \(G\) has only simple poles allowed on \(D\), no constant terms there, is regular on \(S\), and vanishes on \(J\).

The change in the obstruction is linear in \(\xi^5\). The square term vanishes since \(G^2\) is a global function with exactly the indicated square principal parts. The mixed term is
\[
  2\sum_{P\in D}[\operatorname{pp}_P(gG)]
      =-2\sum_{P\in V}[\operatorname{pp}_P(gG)]
      =-2\,\xi^5\beta,\qquad
      \beta=\sum_{P\in V}[\operatorname{pp}_P(gw^6/s)]\in H^1(T^{-5}).
\]
At \(J\) the possible constant term of \(g\) causes no error since \(G\) vanishes there. The class \(\beta\) is nonzero. Its principal parts have exact polar divisor \(5V\), and \(T^{-5}(5V)\) has negative degree. Yet every section of \(T(-V)\) kills it after taking fifth powers. Such nonzero sections exist on a level. The [one-section theorem](../jacobians/one_section_for_extensions_by_frobenius_direct_images.md) now gives surjectivity of \(\xi\mapsto\xi^5\beta\) on the tower. Make the obstruction zero. On a further level vary by the generated \(T(-V)\) to avoid cancellation of poles on \(D\setminus(J+S)\), without changing the obstruction.

## Reading the pencils

Take the resulting \(y\) and put \(x=y^5-f^2\). The expansions give the claimed polar parts. The identities \(dx=-2f\,df\) and \(W(df,x\,df)=-2f(df)^3\) give the ramification, coincidence and canonical pencil assertions. Indeed \(x\,df\) and \(fx\,df\) are exact by the formula for \(x\), proving isotropy. At the poles multiply the expansions by \(3z^2dz\) to read the first jets.

The ratio of leading coefficients is \(-a_P^{-3/5}/2\). Equality of the cubes therefore gives \(y=cx+d_0\) by regularity of the difference. Conversely \(dy/dx\) can have poles only at simple ramification points of \(x\) off \(D\), and those poles have order at most one. A fifth power must be constant. Consequently \(y-cx\) is a fifth power with poles at most double and is constant too. Here \(c\ne0\) by the double poles.

For affine \(y\) the equation becomes \(f^2=c^5x^5-x+d_0^5\), an affine form of Bolza. The induced map is étale since the function \(x\) has degree \(2b\), giving degree \(b\) to the genus-two target, and is separating. Conversely take \(x=y\) the abscissa on Bolza, \(f\) the ordinate and pull back. The local expansions follow from the [quintic calculation](../quotient_geometry/tame_covers/monomial_quintic_poles_and_the_remaining_scalar_for_bolza.md#local-comparison).
