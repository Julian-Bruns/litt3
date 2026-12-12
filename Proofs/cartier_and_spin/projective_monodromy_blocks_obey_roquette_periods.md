# Proof using Brauer characters and the unnormalized subgroup norm

## Multiplicity from inertia

Let \(M\) be the Dieudonné module of \(JZ[p]\), in the contravariant convention. Identify its underlying representation with \(H^1_{\mathrm{dR}}(Z)\), the reduction of the free degree-one crystalline cohomology. Use the inverse action if needed to make this a left \(G\)-representation.

For \(g\ne1\) of order prime to \(p\), the trace on rational crystalline cohomology in degree one is \(2-\#Z^g\). Indeed, at a fixed point a nontrivial automorphism of order prime to \(p\) acts faithfully on the tangent line, so the graph meets the diagonal transversely. Reduction of crystalline cohomology gives the same Brauer character because the eigenvalues on this element are the multiplicative lifts of the reduced eigenvalues. [Crystalline Lefschetz formula](https://www.numdam.org/item/AIF_1988__38_4_33_0/)

All fixed points of a nonidentity element are above branch points. The \(G\)-set over each such point is \(G/I_i\). At the identity, Riemann–Hurwitz with the lower ramification groups gives \(\dim M=2g(Z)\). Thus in the rationalized Grothendieck group of modular representations,
\[
[M]=2[1]+(2h-2+w)[kG]+\sum_i\bigl([kG]-[k[G/I_i]]\bigr).
\]
The two sides agree on all \(p\)-regular elements, which determines the composition multiplicities. [Brauer character independence](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Serre-Reps.pdf#page=154)

The simple matrix block makes the \(\rho\)-part semisimple. Its multiplicity in \(kG\) is \(d=\dim\rho\). Its multiplicity in \(k[G/I_i]\) is \(\dim\rho^{I_i}\), by the adjunction from the induced permutation module to \(\rho\). This proves the formula for \(m_\rho\). After scalar extension there are \(t\) constituents in the block, all with the same multiplicity by the formula. Thus a rank-one matrix idempotent over \(\mathbf F_{p^t}\) projects \(M\) onto a Dieudonné module \(L\) of dimension \(t m_\rho\). The matrix units identify the images of all the rank-one diagonal idempotents. Every matrix acts over \(\mathbf F_p[G]\) and therefore commutes with the Dieudonné operators.

## Splitting inside the quotient Jacobian

Let \(f:Z\to Z/H\). On the \(p\)-torsion of the Jacobians, pullback \(u=f^*\) and norm \(v=f_*\) satisfy \(uv=N_H=\sum_{\gamma\in H}\gamma\). Let \(N\) be the projection of \(N_H\) to the matrix block. Choose a matrix \(a\) in that block with \(NaN=N\) and \(aNa=a\). Such a matrix is an inverse from \(\operatorname{im}N\) to a chosen complement of \(\ker N\), extended by zero on a complement of \(\operatorname{im}N\). View it as zero in the other blocks.

The endomorphism \(vau\) is idempotent, since \(aN_Ha=a\). Pullback \(u\) identifies its image with the image of \(N\) on \(JZ[p]\). In fact \(u(vau)=N_Hau=Na u\) has image in \(\operatorname{im}N\), and \(u(vau)v\) on the chosen block equals \(NaN=N\). On the image of \(vau\), the inverse to \(u\) is \(va\). The image of \(N\) agrees with that of the matrix idempotent \(Na\).

The representation \(\rho\) of \(G\) is projective, as a column of a simple matrix direct factor. Its restriction to \(H\) is a summand of a free \(k[H]\)-module. On a free \(k[H]\)-module, the unnormalized norm has image equal to the invariants, so the same holds on \(\rho\). It follows that \(Na\) has matrix rank \(\dim\rho^H\) over the center. Conjugating \(Na\) to a diagonal idempotent in the block proves the asserted decomposition into copies of \(L\). This argument uses the norm identity without division by \(|H|\).

For a Roquette quotient, apply the [period theorem for its \(p\)-torsion](../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) to \(L\). If two quotients have distinct \(2\)-adic exponent valuations and both fixed subspaces are nonzero, the common \(L\) can have no indecomposable constituent. In the simultaneous-refinement application the two quotients are exactly the targets of the actual finite étale Galois legs, with \(H\) taken separately as either leg's deck group.

[Statement](../../Theorems/cartier_and_spin/projective_monodromy_blocks_obey_roquette_periods.md)
