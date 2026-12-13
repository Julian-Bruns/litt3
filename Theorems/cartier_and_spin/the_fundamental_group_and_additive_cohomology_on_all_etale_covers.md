# The fundamental group determines additive coherent cohomology on all étale covers

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Put \(\Pi=\pi_1(X)\), \(b=g-1\), and \(R=\operatorname{LC}(\Pi,k)\) with left translation. Work with discrete \(k\)-representations with continuous action. For finite-dimensional \(V\), let \(E_V\) be the bundle descended from the constant bundle on a finite étale trivializing cover.

**Reconstruction.** The group with the coefficient field determines, up to simultaneous isomorphism, the functors
\[
 V\longmapsto H^i(X,E_V),\qquad V\longmapsto H^i(X,\omega_X\otimes E_V)
\]
with Serre duality. In particular it determines coherent cohomology of the structure sheaf and of regular differentials on **all** finite étale covers with pullbacks, traces and deck actions. The description includes the Frobenius-stable and nilpotent summands on each cover and Frobenius on the stable part. It gives neither a formula for the nilpotent operator nor multiplication of differentials.

**One presentation for the tower.** In the category above there is an injective object \(N\), unique up to isomorphism, satisfying
\[
 (R/k)\oplus N\simeq R^g .
\]
Here \(k\) denotes the constants. The least \(m\) for which \(R/k\) embeds in \(R^m\) is \(g\). With one choice of \(N\),
\[
 H^0(X,E_V)=V^\Pi,\qquad
 H^1(X,E_V)\simeq H^1_{\rm cont}(\Pi,V)\oplus (N\otimes V)^\Pi .
\]
Geometrically \(N=\varinjlim H^1(Y,\mathcal O_Y)\) under pullback on the pointed étale tower. For each open \(H\le\Pi\) corresponding to \(Y\), \(N^H\) is the nilpotent summand of \(H^1(Y,\mathcal O_Y)\). Restriction to \(H\) gives the same construction for \(Y\). If \(H\) is normal, \(N^H\) is projective over \(k[\Pi/H]\).

**Constraint on the group.** The defect
\[
 d_\Pi(V)=b\dim V+\dim V^\Pi-\dim H^1_{\rm cont}(\Pi,V)
         =\dim(N\otimes V)^\Pi
\]
is nonnegative, additive in short exact sequences and preserved by induction from open subgroups, using their own genus. Moreover
\[
 d_\Pi(V)=0\quad\Longleftrightarrow\quad d_\Pi(V^\vee)=0 .
\]
For a cover the permutation module gives \(g_Y-\gamma_Y\), with \(\gamma_Y\) its \(p\)-rank. For two actual finite étale maps \(Z\to X,\ Z\to X'\), the two descriptions restrict to the same data on \(\pi_1(Z)\). No converse to this implication is asserted.

[Proof](../../Proofs/cartier_and_spin/the_fundamental_group_and_additive_cohomology_on_all_etale_covers.md)
