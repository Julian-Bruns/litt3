# Quadratic relations on Cartier-fixed forms classify étale towers

## Tower reconstruction

Let \(X,Y\) be smooth projective connected curves of genus at least two over an algebraically closed field \(k\) of characteristic \(p>0\). For the [unions over finite étale levels](../../Definitions/cartier_quadrics.md) the following are equivalent.

* There is a smooth projective connected \(Z\) with finite étale maps to \(X,Y\).
* There is a \(k\)-isomorphism \(M_X\to M_Y\) of maximal étale fields.
* There is a \(k\)-linear isomorphism \(U_X\to U_Y\) identifying the quadratic relation spaces \(Q_X,Q_Y\).

Every such linear isomorphism is the action on differentials of a unique field isomorphism, times a scalar in \(k^\times\). Thus the classification needs neither the distinguished \(\mathbf F_p\)-spaces nor any specified decomposition into levels.

With the fixed forms remembered one also has the following assertions about injections.

1. The injective \(\mathbf F_p\)-linear maps \(V_X\to V_Y\) whose scalar extensions respect the quadrics are precisely the maps on differentials from separable \(k\)-embeddings \(M_X\hookrightarrow M_Y\), times scalars in \(\mathbf F_p^\times\). Both parameters are unique.
2. Such an injection is surjective or has infinite codimension. It is surjective exactly when its image is annihilated by **no** point of the quadrics on \(U_Y\) over \(k\).

The pair \((U_X,Q_X)\) can still be infinite. The equivalence does not assert that all pairs are isomorphic.

[Proof](../../Proofs/cartier_and_spin/quadratic_relations_on_cartier_fixed_forms_classify_etale_towers.md#tower-reconstruction)

## One finite system

Let \(X,Y\) be smooth projective connected curves of genus at least two over an algebraically closed field of characteristic \(p>0\). Fix **one** étale \(D\to X\) as in the [cofinal levels theorem](cartier_stable_quadrics_cut_out_cofinal_etale_levels.md#cofinal-covers). Use the [Cartier-fixed spaces and relations](../../Definitions/cartier_quadrics.md).

A common finite étale source for \(X,Y\) exists exactly when some finite étale level \(E\to Y\) admits an \(\mathbf F_p\)-linear injection
\[
 V(D)\longrightarrow V(E)
\]
respecting the quadrics after scalar extension, with no common zero of the image forms on \(E\).

In fact, for **any** smooth projective connected \(E\), injections respecting the quadrics, modulo \(\mathbf F_p^\times\), are in bijection with finite separable maps \(E\to D\). The common zero divisor, taken with minimum multiplicities, is precisely the different. Equivalently one can test for an injection into \(V_Y\) whose image is annihilated by no \(k\)-point of the quadrics on \(U_Y\).

The source system of equations is fixed once \(D\) is chosen. The level over \(Y\) is unrestricted.

[Proof](../../Proofs/cartier_and_spin/quadratic_relations_on_cartier_fixed_forms_classify_etale_towers.md#one-finite-system)
