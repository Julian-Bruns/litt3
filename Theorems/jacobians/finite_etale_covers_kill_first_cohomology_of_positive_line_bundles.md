# Finite étale covers kill first cohomology of positive lines

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\).

**One cover for all positive lines.** There is a connected finite étale cover on which the pullback of **every** line bundle of positive degree is globally generated and the pullback maps on their first cohomology groups are all zero. For any finite set of primes \(S\) the cover can be taken Galois with solvable group of derived length at most six and abelianization of order prime to \(S\). In particular it can be disjoint from any prescribed finite étale Galois cover. This applies also to the simultaneous interpolation above a subscheme of the base.

**Economical covers for effective lines.** There is a connected finite étale cover \(v:V\to X\) such that simultaneously for every nonzero effective divisor \(D\) on \(X\),
\[
 H^1(X,\mathcal O_X(D))\longrightarrow H^1(V,\mathcal O_V(v^*D))
 \quad\text{is zero}.
\]
One can take a cyclic étale cover of sufficiently large prime degree \(\ell\ne p\), followed by an abelian étale \(p\)-cover of exponent at most the least \(p^n>2g-1\).

Over \(\overline{\mathbf F}_p\), one cyclic étale cover of order avoiding any prescribed finite list of primes globally generates **any given finite set of positive lines**. The generating twisted sections downstairs can have reduced, pairwise disjoint zero divisors avoiding a given finite set of points.

**Consequences over the original field.** For \(L\) of positive degree,
\[
 \varinjlim_{u:U\to X\ \mathrm{finite\ étale}} H^1(U,u^*L)=0
\]
over the pointed tower. Every extension of one line by another of **strictly larger** degree splits on some finite étale level.

Equivalently an affine-line torsor with positive translation line has a section on such a level. For lines of negative degree no nonzero first cohomology class can be killed. The same injectivity holds in degree zero unless the line is torsion of order prime to \(p\). In that exception, trivialize it by its cyclic cover. The classes killed are exactly those landing in the Frobenius-stable part \(\bigcap_n F^n H^1(\mathcal O)\) there.

**Interpolation.** Let \(L\) have positive degree and \(Z\subset X\) be a finite subscheme of length strictly less than \(\deg L\). On the uniform cover all prescribed values of \(L\) on \(Z\) extend to global sections upstairs, with the prescribed jets pulled back on **every sheet**. Thus at finitely many specified points of the inverse limit of the étale tower, arbitrary finite jets may be prescribed for a section at some level.

All cohomology maps here are pullbacks. Vanishing of the maps does not require vanishing of the target groups.

[Proof](../../Proofs/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md)
