# Translation invariants bound the Frobenius blocks before Roquette refinement

Let \(W\to Y\) be a connected finite étale torsor under a finite group \(H\), and let \(W\to R\) be an \(H\)-equivariant finite étale map of smooth projective connected curves over an algebraically closed field of characteristic \(p\). Write \(N\) for the Frobenius-nilpotent summand of coherent first cohomology. There is a natural Frobenius-equivariant injection
\[
                      (N_R)^H\hookrightarrow N_Y .
\]
More generally, for a finite-dimensional \(\mathbf F_p[H]\)-module \(M\), the space \((N_R\otimes_{\mathbf F_p} M)^H\) injects into the nilpotent part of \(H^1(Y,E_M)\), where \(E_M\) is the flat vector bundle descended from the constant bundle on \(W\) with diagonal action. This holds also for wild group order. It retains constraints on the original level when the second map first appears after refinement.

In the [additive atlas criterion](../quotient_geometry/finite_phase_residue_criterion_for_roquette_covers.md) let \(q=p^a\ge5\) be odd and \(d=p^r\) the degree of the connected abscissa torsor. Then
\[
             r\le\gamma(Y)\le g(Y)-\left((q/d-1)/2+r\right).
\]
The parenthesized expression is the exact dimension of the required invariant source module. For \(R_{125}\), the first three ranks of Frobenius on that module are as follows; its third power is zero.

| Additive degree | Dimension | Rank of \(F\) | Rank of \(F^2\) |
|---:|---:|---:|---:|
| 1 | 62 | 36 | 18 |
| 5 | 13 | 7 | 2 |
| 25 | 4 | 2 | 1 |
| 125 | 3 | 2 | 1 |

When the marked level maps étale to Bolza in degree prime to five, its five-rank defect must be at least **62, 14, 5, 5**, respectively. Thus defect at most four excludes the marked criterion in every prime-to-five Bolza degree even allowing additive degree 125.

The invariant module also has an intrinsic description in every odd characteristic. Put \(S=R_q/H\) and take the simple polar class \(e=[\sqrt{x}]\) at Roquette infinity with compatible sign. The pullback of \(H^1(S,\mathcal O_S)\) and the chain \(e,Fe,\ldots,F^{r-1}e\) together span the invariants. Modulo the pullback these are one nilpotent block of length \(r\). For \(d<q\), \(F^re\) is the pullback of the simple polar class at infinity on \(S\); thus the actual extension records how the long chain meets the lower curve. For \(d=q\) the entire invariant module is one block of length \(a\).

In particular an additive degree-five witness needs at least two independent length-three chains downstairs. Every intermediate of the [Bolza Singer towers with square-zero nilpotent Frobenius](../cartier_and_spin/augmentation_bounds_nilpotent_cartier_in_etale_covers.md) and every [prime-to-five abelian Bolza level](isogeny_sieves/bolza_raynaud_theta_and_roquette_normal_sylow_exclusion.md) fails the 125 marked residue criterion even allowing its full additive refinement. These conclusions concern the level on which the ordinate exists. The unrestricted existence question is open.

[Proof and exact rank calculation](../../Proofs/jacobians/translation_invariants_bound_roquette_atlases_before_refinement.md)
