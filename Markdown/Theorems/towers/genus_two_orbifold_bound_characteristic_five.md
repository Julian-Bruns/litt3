# A sharp orbifold bound for genus two and coprime genus defects

Over an algebraically closed field of characteristic five let \(\mathcal S\) be a smooth proper connected effective orbifold curve. Suppose that a positive integer \(n\) satisfies
\[
 n\deg\omega_{\mathcal S}=2,\qquad e\mid n\quad\text{for every inertia order }e.
\]
Then **\(n\le42000\)** and every nonidentity wild inertia element has lower break at most six. Both bounds are attained.

For a representable finite étale atlas of genus two, \(n\) is its degree. More generally, suppose \(X_i\to\mathcal S\) are such atlases with \(a_i=g(X_i)-1>0\) and \(\gcd_i a_i=1\). Their degrees are \(n a_i\) for a single integer \(n\) satisfying these conditions. No genus-two atlas is required.

For rational coarse curve and tame inertia, there are twenty-four numerical signatures. Listing the marked orders with the degree \(n\), they are
\[
\begin{gathered}
(2;2,2,2,2,2,2),\ (3;3,3,3,3),\ (4;2,2,2,2,2),\ (4;2,2,4,4),\\
(6;2,2,2,6),\ (6;2,2,3,3),\ (8;2,2,2,4),\ (12;2,2,2,3),\\[2pt]
(6;3,6,6),\ (8;2,8,8),\ (8;4,4,4),\ (9;3,3,9),\\
(12;2,4,12),\ (12;2,6,6),\ (12;3,3,6),\ (12;3,4,4),\\
(16;2,4,8),\ (18;2,3,18),\ (24;2,3,12),\ (24;2,4,6),\\
(24;3,3,4),\ (36;2,3,9),\ (48;2,3,8),\ (84;2,3,7).
\end{gathered}
\]

Wild inertia forces rational coarse curve with exactly one wild point and at most one other marked point. Write \(e\) for the wild inertia order, \(b\) for the lower break when the wild subgroup is \(C_5\), and \(m\) for the tame inertia at the second point, putting \(m=1\) when there is none.

| Wild subgroup and breaks | Inertia and atlas degree |
|---|---|
| \(C_5,\ b=1\) | \((e,m;n)=(5,2;20),(10,4;40),(20,7;280),(20,8;80)\) |
| \(C_5,\ b=2\) | \((e,m;n)=(5,1;5),(10,2;10),(20,3;120),(20,4;20),(40,6;240),(40,8;40)\) |
| \(C_5,\ b=3\) | \((e,m;n)=(10,1;20),(20,2;40),(30,3;60),(60,6;120)\) |
| Wild group of order \(125\), with \(I_2=\cdots=I_6\) of order five | \((e,m;n)=(1000,7;14000),(3000,21;42000)\) |

These lists give necessary numerical signatures.

For every fixed smooth projective hyperbolic curve \(T/k\), only finitely many genus-two isomorphism classes occur in a cored common cover with \(T\). For any fixed \(X\) as above and any fixed \(h\ge2\), only finitely many genus-\(h\) isomorphism classes occur in such a common cover with \(X\). These conclusions include all \(5\)-ranks and arbitrary one-leg monodromy. Coreless common covers are the remaining case.

## One weight detects a core

In characteristic five, given two actual finite étale maps on one connected smooth projective source with hyperbolic endpoints of coprime genus defects, the common cover has a core if and only if the shared canonical tensors of weight \(21000\) have dimension at least two. In that case their ratios generate the full common field. This includes every common cover with one endpoint of genus two.

[Proof](../../Proofs/towers/genus_two_orbifold_bound_characteristic_five.md).
