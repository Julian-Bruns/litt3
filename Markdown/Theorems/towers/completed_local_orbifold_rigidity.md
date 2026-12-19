# Recognizing an effective orbifold from completed fields

Let \(X_i\to B\) be a nonempty finite family of finite separating maps of smooth projective connected curves over an algebraically closed field. The following are equivalent.

1. The maps are the coarse maps of representable finite étale atlases of one smooth proper effective orbifold \(\mathcal S\) over \(B\).
2. At every \(b\in B\) the completed extensions at all points above \(b\) are Galois and isomorphic over the **same** completed field of \(B\).
3. The joint Galois closure over \(B\) is étale over every \(X_i\).
4. On every component of the normalized pullback of all the maps, every projection is étale. For a single map use its normalized self-product in this test.

For two maps, in particular, it suffices to check a single connected source when the generic tensor product is a field. In the one-map test both projections from **all** components are required. The orbifold is unique up to isomorphism over \(B\). Two effective orbifolds admitting such atlases agree over \(B\) exactly when their completed fields agree.

## Changing the coarse curve

Fix such a target \(\mathcal S\) and denote its completed field at \(b\) by \(L_b/K_b\). A finite separating map \(B'\to B\) underlies a representable finite étale cover of \(\mathcal S\) exactly when at every \(b'\mapsto b\) the completed field \(K_{b'}\) embeds into \(L_b\) over \(K_b\). The source orbifold over \(B'\) is then determined. Its completed fields must be \(L_b/K_{b'}\). This last test decides the question also for a prescribed source orbifold with a scheme atlas.

## Hermitian quotients

On a coarse line with two marks, one tame of given order and one with the [Hermitian filtration](hermitian_local_normality.md) and fixed complement order \(t\nmid p-1\), there is at most one such orbifold up to a change of coarse coordinate.

In characteristic five, for \((t,m)=(8,7),(24,21)\), with \(m\) the tame order, the orbifolds are respectively
\[
 [H/\operatorname{PSU}_3(5)]\longrightarrow [H/\operatorname{PGU}_3(5)],
 \qquad H:\ y^5+y=x^6 .
\]
The arrow is finite étale of degree three. Bolza is an atlas of degrees \(14000,42000\) respectively. Every curve atlas of either has an actual common finite étale cover with Bolza.

[Proof](../../Proofs/towers/completed_local_orbifold_rigidity.md)
