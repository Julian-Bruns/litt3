# Proof using pairwise fibre products and the primitive stabilizer bound

## Spans with two actual legs

Write \(L=k(W)\), \(K=k(R_Q)\) and \(E=k(Y)\) inside \(L\). Take a Galois closure \(\Omega\) of \(L/E\) with group \(G\) and put \(H=\operatorname{Gal}(\Omega/L)\). All coarse field operations below are generic over the effective orbicurve when that version is used.

The sheet \(gH\) has assigned field \(gK\). This is well-defined since \(H\) fixes \(L\), and equivariance gives the block system. The compositum \(LgL\) has degree \(t=[H:H\cap gHg^{-1}]\) over \(L\). Its smooth projective model is the component of \(W\times_Y W\) belonging to the two sheets. Its two projections are finite étale, so it has two actual étale legs to \(R_Q\), both of degree \(Dt\). The [Roquette recovery bound](../../../Theorems/quotient_geometry/low_degree_etale_levels_bound_the_number_of_roquette_fields.md) identifies their fields when \(Q>18Dt\) or \(Q\ge4(Dt)^2\). Thus \(gK=K\).

If \(G\) stabilizes \(K\), its image in \(\operatorname{Aut}(K)\) has fixed field \(K\cap E\), which is a function field of one variable. The kernel \(G_K\) fixes \(KE\), so \([G_K:H]=[L:KE]\) divides \(D\). Therefore \([G:H]\) divides \(D|\operatorname{Aut}(R_Q)|\). Under either of the stated hypotheses this single-block partition is impossible. Primitivity makes it the partition into singletons. Summing the off-diagonal subdegrees gives the rank bound.

## Intermediate steps

Work in a closure of \(k(R_Q)/k(\mathcal S)\). For two conjugate copies of \(k(R_Q)\), the two fields of \(\mathcal T\) below them generate a compositum of degree \(t\) over either \(\mathcal T\) field, where \(t\) is a subdegree for that step. The two Roquette fields generate a compositum of degree at most \(dt\) over either Roquette field. The latter is the field of a component of the fibre square of the total atlas, so both resulting maps to \(R_Q\) are étale. If \(Q>18dt\), recovery makes the two Roquette fields equal. The compositum of the two \(\mathcal T\) fields then lies in one \(k(R_Q)\), so \(t\mid d\). If all subdegrees satisfy the inequality, all conjugate copies of the Roquette field coincide, giving the Galois assertion.

In a primitive nonregular action no point stabilizer fixes an additional point. Indeed, additional fixed points would give nontrivial automorphisms of the transitive \(G\)-set, whose orbits are blocks. A transitive centralizer forces the original transitive group to act regularly. If a primitive step is regular, every subdegree is one and the total atlas is Galois for \(Q>18d\).

In the nonregular case, a short off-diagonal subdegree would have \(2\le t\le d\). By the theorem of Cameron, Praeger, Saxl and Seitz on Sims' conjecture, the point stabilizer then has order bounded in terms of \(d\). All subdegrees are bounded by this order, so all are short for sufficiently large \(Q\), contradicting the non-Galois hypothesis. When \(dN=ka_Q\), the rank is at most \(1+18d(N-1)/Q<1+9k\). [Sims' conjecture](https://citeseerx.ist.psu.edu/document?doi=d7050073e631c694738f87d32d8b224fe63610a9&repid=rep1&type=pdf)

[Statement](../../../Theorems/quotient_geometry/local_actions/short_suborbits_detect_roquette_fields.md)
