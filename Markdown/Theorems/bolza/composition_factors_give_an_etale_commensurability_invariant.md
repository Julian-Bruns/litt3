# Composition factors give an étale commensurability invariant

Let \(\mathcal F\) be the free abelian group on isomorphism classes of finite simple groups, including the cyclic groups of prime order. Write \(j(H)\) for the sum of the composition factors of a finite group \(H\), with multiplicity.

For a connected finite étale map \(f:Z\to X\) of smooth projective connected curves over an algebraically closed field, let \(H\) be its geometric monodromy group and \(H_z\) a sheet stabilizer. Define
\[
 c(f)=j(H)-j(H_z),\qquad
 \delta(X\xleftarrow{f}Z\xrightarrow{h}Y)=c(h)-c(f).
\]
These signed vectors are computed on the actual covers. They satisfy the following properties.

* The vector \(c\) adds in towers. The vector \(\delta\) is unchanged by source refinement or joint normalization, changes sign on reversal, and adds on **every connected component** of a composition.
* The vectors of all common self-covers of \(X\) form a subgroup \(\Lambda(X)\subset\mathcal F\). Two curves with a common cover have equal subgroups. The vectors between fixed such endpoints form one coset of this subgroup.
* For hyperbolic \(X\), this subgroup is the image of a continuous homomorphism from the automorphism group of the maximal étale field to discrete \(\mathcal F\). Every compact subgroup (and every element generating a precompact subgroup) is killed; in particular, if \(\operatorname{Aut}_k(M)\) is compact, then \(\Lambda(X)=0\). A common self-cover whose two maps agree after composition with the **same** nonconstant map out of \(X\) has zero vector.
* The homomorphism \([S]\mapsto |S|\) to multiplicative positive rationals sends a common cover vector to \(\deg(h)/\deg(f)\), hence kills \(\Lambda(X)\) for hyperbolic \(X\). The signed vector can still be nonzero, even for two copies of the same curve.

For a general cored common cover the two maps from the endpoints to the common quotient can differ. The vector then equals the difference of the two subgroup classes inside a common finite Galois group, as detailed in the proof.

[Proof](../../Proofs/bolza/composition_factors_give_an_etale_commensurability_invariant.md)
