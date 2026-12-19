# Two Hecke spans separated by a translation

Use the [Hecke spans directly on Bolza](bolza_is_the_residue_level_at_two_and_three_for_discriminant_six.md), written \(B\xleftarrow{a_i}H_i\xrightarrow{b_i}B\) for primes \(\ell_i\). Their monodromies are simple, the two projections jointly generate the field, and their unique matched sets are the four points \(S\) over \(x^2=2\). In the middle use one copy of \(B\) with maps \(v_1=1,\ v_2=\sigma\), where \(\sigma\) translates \(x\) by two. Thus \(v_1^{-1}S\) and \(v_2^{-1}S\) are disjoint.

For Bolza alone take two copies of \(H_7\). The full product defined by \(b_2=\sigma b_1\) is connected by [disjointness from the translate](bolza_is_the_residue_level_at_two_and_three_for_discriminant_six.md#disjointness-from-a-translate). Both outer maps have degree \(8^2=64\). In the argument below take identity bridges and \(D=B\) for this example. Distinct primes will only be used to accommodate arbitrary bridges and forbidden sets.

## Prescribed endpoints and finite sets

Fix connected étale bridges \(X_i\leftarrow A_i\to B\). Take distinct primes \(\ell_i>7\) congruent to two or three modulo five, missing both closure orders of the maps \(A_j\to B\), with neither prime dividing the order of the other Hecke group.

If finite rectangles are to be avoided, transport the forbidden sets through the bridges to finite sets \(P_i\) on \(B\). First choose \(\ell_2\) so that no edge joins \(P_2\) to \(\sigma S\). Next choose \(\ell_1\) so that no edge joins \(P_1\setminus S\) to the finite set \(\sigma^{-1} b_2(a_2^{-1}P_2)\). This excludes every forbidden pair, since a point of \(S\) stays in \(S\) on the first step.

Both choices can be arbitrarily large by the [ordinary avoidance proof](displacing_one_exceptional_set_suffices_for_finite_point_avoidance.md#avoidance-on-the-ordinary-locus). For the second choose \(\ell_1>\ell_2+1\) and impose \(\ell_1\equiv-u^2\) modulo the least common multiple of \(\ell_2\) and the imaginary quadratic discriminants occurring at this step. Choose a unit \(u\) with \(u^2\not\equiv\pm1\bmod\ell_2\). This preserves inertness even if \(\ell_2\) divides a discriminant, and ensures \(\ell_2\nmid\ell_1^2-1\). The modulus is prime to five, so Dirichlet applies.

## The connected source

Put \(M_i=A_i\times_{B,a_i}H_i\), connected by the Hecke result. Map it to the middle \(B\) by \(v_i^{-1} b_i\). Let \(L_i\) be the Galois closure of this map. Its order misses \(\ell_{3-i}\), since the normal closure of a tower uses only primes of the two normal closures, by taking conjugates. Let \(D\to B\) have field \(L_1\cap L_2\). This Galois cover misses both primes. Let \(V_i\) be the component of \(M_i\times_B D\) in \(L_i\) given by the chosen embeddings. Then
\[
                        W=V_1\times_D V_2
\]
is connected by linear disjointness over the intersection. Its maps to \(X_i\) through \(A_i\) are finite étale. Prime-to-five closure orders persist by the same tower rule and base change.

Each \(V_i\) surjects onto both \(A_i\times_B H_i\) and \(H_i\times_{b_i,B,v_i}D\), since both are connected. Thus a matched pair on \(A_i\leftarrow V_i\to D\) projects to a matched pair on \(H_i\). Indeed every edge at a marked point on either side occurs over that very point. In particular any nonempty match on \(D\) is supported over \(v_i^{-1}S\). This also proves corelessness of each one-sided span, since a common function would give infinitely many disjoint matched fibres.

A matched pair on the outer endpoints pulls back to one on the \(A_i\). Over any point of \(D\) all pairs of points in the two fibres occur on \(W\). Their common membership indicator would thus give a single nonempty matched set on \(D\) supported over both disjoint sets, impossible.

Fix a geometric generic point of \(X_1\) and one lift to \(V_1\). All \(\ell_2+1\) edges above its image on the middle side occur on \(V_2\), with distinct opposite points on \(B\) by joint minimality. Thus at least \((\ell_2+1)/\deg(A_2/X_2)\) different points of \(X_2\) occur. This bounds the normalized degree over \(X_1\) below, and conversely. The joint normalization is étale over both endpoints by multiplicativity of local indices. Any match there would pull back to \(W\).

## Projective connections

For a nonzero quadratic \(H=h(dt)^2\) in characteristic five, \(r_H=h''/h\) gives a [projective connection](../../Definitions/projective_connections.md). Differentiating the coordinate change twice gives the Schwarzian correction. It commutes with étale pullback and is unchanged by constant rescaling. Put
\[
 F=x^5-x,\qquad H=(x^2-2)(dx)^2/F.
\]
Its zero divisor is \(S\), so its two Hecke pullbacks are proportional. On either one-sided span we thus have a common connection \(r_H\) and, after scaling, a common quadratic. Subtract the former from any matched connection and divide by the latter. The resulting common function is constant by corelessness. On \(D\) every possible connection therefore comes from \(r_H+kH\) via the map through \(v_i\).

If outer connections agreed on \(W\), their pullbacks to \(V_i\) would come from one connection on \(D\). Indeed subtract a connection from \(D\) and divide by a nonzero quadratic from \(D\), then use \(k(V_1)\cap k(V_2)=k(D)\). By injectivity of separable pullback the line \(r_H+kH\) on \(B\) would meet its translate.

Put \(h=(x^2-2)/F\). Using \(F'=-1\) and \(x^4+1=(x^2-2)(x^2+2)\) gives
\[
 h''/h=2/F^2+(2x^3+4x)/F .
\]
In this coordinate a point of \(\mathcal L\) has numerator \(2x^3+4x+c(x^2-2)\) after removing \(2/F^2\) and multiplying by \(F\). Translation by \(m\in\mathbf F_5^\times\) preserves \(F\) and has zero Schwarzian. Equality with a translated point with coefficient \(e\) requires, from the quadratic and linear coefficients, \(c=m+e,\ e=-m/2\). The constant coefficient then gives \(m^2=1\). Our shift \(m=2\) violates this identity. The two affine lines are disjoint. This excludes all common rational projective connections on the constructed spans and their joint normalizations. It also excludes compatible affine connections that induce a projective connection.

## A finite list

Apply the two-endpoint assertion to the source already constructed and the next endpoint. Forbid the union of the earlier inverse images on the source. Any match or common connection for a new pair would pull back to one for this step, and earlier exclusions persist by surjectivity. For the new degree bounds take the bound at this step larger than the requested bound times every earlier leg degree, since passing from the old source to an old endpoint identifies at most that many points of a generic fibre.
