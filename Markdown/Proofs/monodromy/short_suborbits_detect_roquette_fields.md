# Counting the sheets that preserve one field

Use the notation of the [pairwise-compositum proof](pairwise_composita_bound_intermediate_monodromy.md). On \(G/H\), the assignment \(gH\mapsto gK\) is well-defined and equivariant. Its fibres are the translates of \(S/H\). Apply that proof with \(J=H\) to put every short orbit in \(S/H\). If \(S=G\) the degree and intersection conclusions follow there. Otherwise in a primitive action \(S=H\), so the only short orbit is the diagonal. Summing over off-diagonal orbits gives the rank bound.

For an intermediate step use the same argument with \(J\) the larger stabilizer. A short off-diagonal orbit forces \(S=G\) when \(J\) is maximal. This gives the asserted lower bound.

In the atlas case \(K=L\). For any short orbit we have \(gL=L\), so \(F\,gF\subset L\), giving \(t\mid[L:F]=d\). With all orbits short the total field is Galois. Otherwise for a primitive step and non-Galois total field the rank is at most
\[
             1+10d(n-1)/Q<1+5k
\]
when \(dn=ka_Q\).

[Statement](../../Theorems/monodromy/short_suborbits_detect_roquette_fields.md)
