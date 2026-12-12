# Proof using uniqueness on each pairwise étale compositum

Write \(K=k(R_Q)\), \(L=k(W)\), \(F=k(E)\), and let \(F_0=F^P\). Fix a separable closure \(\Omega\) of \(F_0\) containing these fields. Every \(\gamma\in \operatorname{Gal}(\Omega/F_0)\) preserves \(F\) since \(F/F_0\) is Galois. Both \(L\) and \(\gamma(L)\) are étale over \(F\). Their compositum is therefore finite étale over \(L\) and \(\gamma(L)\), of degree at most \(d\) over either. It contains two embedded Roquette fields \(K,\gamma(K)\), and has degree at most \(Dd\) over each. The [uniqueness bound for low-degree étale levels](../../../Theorems/quotient_geometry/low_degree_etale_levels_bound_the_number_of_roquette_fields.md) gives \(\gamma(K)=K\).

Thus the action on \(K\) has finite image in \(\operatorname{Aut}(R_Q)\). Its fixed field \(K\cap F_0\) is nonconstant because the action has finite image. Let \(N=\operatorname{Gal}(\Omega/KF_0)\) be the action kernel, and write \(P_N\) for its image in \(P\). The quotient \(P/P_N\) is a quotient of \(\operatorname{Gal}(\Omega/F_0)/N\), so its order divides \(|\operatorname{Aut}(R_Q)|\). On the other hand
\[
|P_N|=[KF:KF_0]\mid [L:K]=D.
\]
Multiplying the two divisibilities proves the result.

For an effective orbicurve, each conjugate generic extension \(\gamma(L)/F\) comes from an étale atlas pulled back by the automorphism of the orbicurve. Its pairwise compositum with \(L\) is the field of a connected component of the fibre product of the two atlases. Both projections from this component are still finite étale over schemes, so the same uniqueness and group argument applies.

For the intermediate step, take a connected component \(W'\) of \(W\times_{E_0}E\). It has a finite étale leg to \(R_Q\) through \(W\), of degree \(D'\le sD\) dividing \(sD\) by Galois base change. The leg to \(E\) is finite étale of degree at most \(d_0\). Under either uniqueness hypothesis with bound \(sDd_0\), the divisibility with \(P=\operatorname{Gal}(E/Y)\) would force \(\ell\mid D'\,|\operatorname{Aut}(R_Q)|\), a contradiction.
