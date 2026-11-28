# Rank-one Frobenius reduction for simple-pole sums

Use the quadratic-additive data \(P,F,A=N/P\) from the [simple-pole Euler calculation](simple_pole_quadratic_additive_sums_have_resultant_signs.md). Lift the coprime polynomials to the \(5\)-adic integers, keeping the simple poles and the polynomial part \(-Z+c\). Put \(b=PF\), \(M=P^2F\), and \(\pi^4=-5\). The overconvergent connection
\[
 \nabla=d+\pi\,dA+\tfrac12\,db/b
\]
on the complement of \(PF=0\) and infinity has a cohomology basis \(Z^i dZ/M\) for \(0\le i<\deg M\). Frobenius on this basis gives the spectrum of the corresponding quadratic-additive Euler polynomial, with the additive character determined by the choice of \(\pi\).

With rational forms expressed over the monic lifted pole polynomials, reducing a differential whose poles have order at most \(H\) loses at most \(1+\lceil\log_5(2H+1)\rceil\) digits of absolute \(5\)-adic valuation. The Frobenius series has explicit rational summands whose valuation grows linearly in their indices and whose pole orders also grow linearly. Thus the formula and this bound certify finite matrix truncations using only the two ground-field pole polynomials.

[Proof and prototype](../../Proofs/jacobians/rank_one_frobenius_reduction_for_simple_pole_sums.md).
