# The stabilizer of the Roquette field

[Statement](../../Theorems/monodromy/pairwise_composita_bound_intermediate_monodromy.md). Write \(K=k(R_Q),\ L=k(W),\ F=k(T),\ E=k(Y)\). In the Galois closure \(\Omega\) of \(L/E\) write \(G,J,H\) for the groups fixing \(E,F,L\), respectively. Let \(S\le G\) be the setwise stabilizer of \(K\), so \(H\subseteq S\).

## From a suborbit to a field equality

For \(g\in G\) the subdegree of \(gJ\) at \(J\) is
\[
              t=[J:J\cap gJg^{-1}]=[F\,gF:F].
\]
The field \(L\,gL\) has degree at most \(dt\) over \(L\), first adjoining \(gF\) and then \(gL\). Its smooth projective model is the component of \(W\times_Y W\) for the two sheets. Both projections are finite étale of equal degree, also for representable atlases since the generic inertia is trivial. The two maps to the Roquette curve therefore have degree at most \(Ddt\). If \(t\) is short, [field recovery](low_degree_etale_levels_bound_the_number_of_roquette_fields.md) gives \(gK=K\).

In particular a single short off-diagonal orbit puts \(J\) and an element outside \(J\) in \(S\), since one is then short too. Primitivity makes \(J\) maximal, so \(S=G\). If every orbit is short this is immediate.

## Degrees

Once \(S=G\), the image on \(K\) has fixed field \(K\cap E\), which is nonconstant since the image is finite. For the kernel \(N\) one has \(\Omega^N=KE\), whence
\[
                 dn=[G:N][L:KE].
\]
The first factor divides \(|\operatorname{Aut}(R_Q)|\), the second divides \(D\). In characteristic five this automorphism order is \(2Q(Q^2-1)\), coprime to \((Q-3)/2\). For a scheme target use \(dn(g(Y)-1)=D(Q-3)/2\). For a Galois intermediate step \(J\) is normal and for any intermediate step its image is the stabilizer of order \(s\), proving the two applications.
