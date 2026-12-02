# Augmentation bounds for nilpotent Cartier in étale covers

Let \(T\to X\) be a connected finite étale Galois cover of smooth projective connected curves over an algebraically closed field \(k\) of characteristic \(p>0\). Suppose its group is \(P\rtimes Q\) with \(P\) a normal \(p\)-Sylow, and put \(W=T/P\). Write \(N_V\) for the Frobenius-nilpotent summand of \(H^1(V,\mathcal O_V)\), \(A=k[P]\), and \(I\) for the augmentation ideal of \(A\). Let \(L\) be the least integer with \(I^L=0\).

Then \(N_T\) is free over \(A\) of rank \(\dim_k N_W\), with a \(Q\)-equivariant identification \(N_T/IN_T=N_W\). If \(F^s N_W=0\), let \(\rho\) be the smallest positive \(i<L\) for which
\[
\operatorname{Hom}_Q\!\left(N_W^{(s)},(I^i/I^{i+1})\otimes_kN_W\right)\ne0,
\]
or \(L\) if there is none. Here the twist on the source linearizes \(p^s\)-semilinear maps and \(Q\) acts by conjugation on the graded ideal. Then
\[
F^{sj}N_T\subseteq I^{j\rho}N_T,\qquad
\operatorname{rank}(F^{sj}|N_T)\le\dim_k N_W\cdot\dim_k I^{j\rho}
\quad (j\ge1).
\]
In particular this bounds the rank of the corresponding power on the nilpotent Cartier summand of every second endpoint of an étale span with source \(T\), or with any intermediate source \(T/H\) over \(X\).

## Bolza covers with a Singer cycle

In characteristic five, take \(X=B:y^2=x^5-x\) and suppose \(Q\) is abelian. Assume the character line bundles of \(W/B\) meet Bolza's Raynaud theta divisor only at zero. If \(P\cong(\mathbf Z/5)^n\) and the image of \(Q\) on \(P\) contains an element of order \(5^n-1\) acting irreducibly, then \(F^2 N_T=0\) and \(\operatorname{rank}(F|N_T)\le2\). Thus every intermediate \(T/H\) is excluded as the Bolza source of a common finite étale span to \(R_{5^r}:y^2=x^{5^r}-x\) for \(r\ge2\), with no condition on the Roquette monodromy.

Such covers \(T\to B\) exist with \(Q\) cyclic of order \(61(5^n-1)\) for \(n=3\) and for all sufficiently large prime \(n\). In particular the exclusions apply in unbounded degree, with unbounded wild rank and with the degree over Bolza divisible by \(61\).

[Proof](../../Proofs/cartier_and_spin/augmentation_bounds_nilpotent_cartier_in_etale_covers.md)
