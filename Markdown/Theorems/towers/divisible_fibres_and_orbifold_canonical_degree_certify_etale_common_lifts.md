# Divisible fibres and the orbifold canonical degree certify étale common lifts

Give two smooth connected projective curves \(C,T\) over an algebraically closed field positive integral weights \(n_P,m_t\), equal to one off finite sets and prime to the characteristic. Write \(K_{C,n}=K_C+\sum_P(1-1/n_P)P\) and similarly \(K_{T,m}\). For a finite separating \(h:C\to T\), write \(e_P\) for its index and \(w_P=\delta_P-e_P+1\) for its wild different excess. Suppose the marked fibres satisfy \(m_{h(P)}\mid e_P n_P\). Then the difference of orbifold canonical degrees is
\[
 \deg K_{C,n}-(\deg h)\deg K_{T,m}
 =\sum_P\left(w_P+\frac{e_P n_P/m_{h(P)}-1}{n_P}\right)\ge0 .
\]
Equality holds exactly when \(h\) is tame and \(e_P n_P=m_{h(P)}\) everywhere. A mismatch at \(P\) costs at least \(1/n_P\), in addition to its wild excess. When \(C\) has trivial weights this says divisible fibres and a single degree equality force all indices and exclude all extra ramification.

Suppose actual finite separating covers \(A\to C,\ B\to T\) have the given uniform tame indices. On every component of the normalized pullback \(A\times_T B\), put \(n=n_P,\ e=e_P,\ m=m_{h(P)},\ d=\gcd(en,m)\) at a point over \(P\). Even **without** divisibility, the indices towards \(A,B\) are respectively \(m/d,en/d\). The first projection is tame, and the different exponent of the second is
\[
                       (m/d)n w_P+en/d-1.
\]
Thus divisibility alone makes the first projection étale. For the prescribed \(h\), equality under divisibility yields **two finite étale maps from every connected component** of the normalized pullback \(A\times_T B\), to \(A\) and to \(B\). Conversely any simultaneous étale lift compatible with \(h\) forces the exact index equality and tameness. With \(C\) allowed to range over finite étale covers of an endpoint \(Y\) and all \(n_P=1\), this is an equivalent pencil or map criterion for a common étale cover of \(Y\) and \(B\).

[Proof](../../Proofs/towers/divisible_fibres_and_orbifold_canonical_degree_certify_etale_common_lifts.md).
