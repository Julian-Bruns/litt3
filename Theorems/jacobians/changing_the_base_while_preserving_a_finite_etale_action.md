# Changing the base while preserving a finite étale action

Let \(X/k\) be a smooth projective connected curve of genus at least two over an algebraically closed field of positive characteristic. Fix a connected étale Galois cover \(Z\to X\) of finite group \(D\) and finitely many intermediate curves \(T_i=Z/D_i\). All base changes below are connected finite étale \(X'\to X\) with \(Z'=Z\times_X X'\) **connected**. In particular every \(T_i'=T_i\times_X X'\) stays connected and the original permutation actions on its sheets are unchanged.

**Cohomology and interpolation upstairs.** Fix a rank bound \(r\). One such change suffices for all \(T_i\) and every bundle \(E\) of rank at most \(r\) on \(T_i\) satisfying the [sharp quotient bound](a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md)
\[
      \deg Q>(\operatorname{rk} Q-1)(g_{T_i}-1)
                     \qquad(0\ne Q\text{ a quotient bundle of }E).
\]
On \(T_i'\) the pullback of \(E\) is globally generated and the pullback map on \(H^1\) vanishes. For a finite subscheme \(L\subset T_i\), if \(E(-L)\) satisfies the bound, all prescribed jets on \(L\) lift simultaneously on every sheet of \(T_i'\). The degree of \(X'/X\) may be required to be divisible by any fixed integer. The base change need not be Galois.

**Prescribed finite actions upstairs.** Given finite group surjections \(B_i\twoheadrightarrow D_i\), one can simultaneously lift the natural maps \(\pi_1(T_i')\to D_i\) surjectively to \(B_i\). Moreover the representations on different sheets can have the full possible joint image. Label the sheets \(D/D_i\) using coset representatives. Inducing the given maps to \(D_i\) gives a homomorphism
\[
             D\longrightarrow\prod_i D_i\wr_{D/D_i}D .
\]
Then \(\pi_1(X')\) can be required to surject over \(D\) onto
\[
               D\times_{\prod_i D_i\wr_{D/D_i}D}
                          \prod_i B_i\wr_{D/D_i}D .
\]
One can therefore prescribe further finite data on the \(T_i\) by first enlarging \(Z\). This group assertion also holds in characteristic zero.

The two requirements may be combined, and the construction can be repeated after any base change of the indicated kind.

[Proof](../../Proofs/jacobians/changing_the_base_while_preserving_a_finite_etale_action.md) · [Line construction](finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md)
