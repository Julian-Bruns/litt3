# Proof by changing one point of an evaluation divisor

[Statement](../../Theorems/jacobians/rank_two_interpolation_and_the_tango_locus_inside_raynaud_theta.md). The lower bounds are dimension counts. On a line each point imposes at most one condition, as in the necessity argument of [Atanasov, Proposition 3.14](https://dash.harvard.edu/server/api/core/bitstreams/852a6439-356c-4592-9880-d8a6578ec126/content#page=21).

For a general tuple of \(t\) points write \(V_t\) for the surviving sections, viewed in \(V\). If at every stage the next general point removes two dimensions whenever at least two remain, the formula follows. Otherwise let \(t\) be the first stage where it removes only one while at least two remain. Then \(\dim V_t=n-2t\), and these sections span a single saturated line \(L\) at the generic point of \(X\).

This line is independent of the general tuple. Two general \(t\)-tuples differing at one position have a common nonzero surviving section, since their union imposes only one additional condition on \(V_t\). Thus they give the same saturated line. Change one entry at a time between two independent general tuples. All the intermediate tuples and unions may be taken general simultaneously. For \(t=0\) the assertion is immediate.

A general point removes one dimension from any nonzero series on a fixed line. Consequently from stage \(t\) on the answer is \(\max(0,c_L-d)\), with \(c_L=\dim(V\cap H^0(L))\). This proves the formula. Apply it to \(E=G A\) and all its sections. By Serre duality and \(\det G=K_X\),
\[
   h^0(GT)=h^0(G A(-D)),\qquad h^0(G A)=2m+h^0(G A^{-1}).
\]

## The extremal line

For \(G=B_1\) the alternating pairing by Cartier gives \(\det G=K_X\). Every line \(N\subset G\) satisfies \(N^3\hookrightarrow K_X\) by adjunction for the inclusion of exact forms into \(F_*K_X\). Equality in degree means that a rational generator gives an exact differential with divisor three times that of the generator, and conversely such a differential gives the subline. This also follows from the [local residual degree calculation](../cartier_and_spin/critical_value_interpolation_and_the_degree_spectrum_of_exact_forms_in_characteristic_three.md#varying-the-normalized-degree).

Suppose \(m\ge 2b/3\). Then \(h^0(G A^{-1})>0\) precisely for the asserted extremal sublines. If \(h^0(N A)>m\), Riemann–Roch and \(\deg N\le 2b/3<b\) force \(N A\) to be special. Clifford gives
\[
                 2m\le 2(h^0(N A)-1)\le \deg N+m\le 2m.
\]
Thus \(m=\deg N=2b/3\) and there is Clifford equality in degree strictly between zero and \(2b\). Hence \(X\) is hyperelliptic and \(N A=H^m\) for the double pencil \(H\). Its involution \(\iota\) gives \(\iota^*N=H^m N^{-1}=A\), as is seen on divisors. Functoriality gives \(\iota^*G=G\), so again \(A\subset G\). This proves the equivalences.

With strict degree inequality apply the result to each translated \(A\). Avoid also the finitely many twists where the line or its cube is trivial. The sequence
\(0\to T\to F_*T^3\to B_1T\to0\)
gives the cohomology claim. For prime avoidance apply [prescription of primary components](torsion/prescribing_primary_components_on_subvarieties_of_abelian_varieties.md) on the nonempty open of \(W_m A^{-1}\). Differences generate the Jacobian since one point of \(D\) can vary freely.
