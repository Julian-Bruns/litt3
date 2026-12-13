# Uniform cohomology and jet separation on one étale cover

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Fix a rank bound \(r\) and a length \(n\ge1\). Consider **all** bundles \(E\) of rank at most \(r\) satisfying either of these conditions.

* Every nonzero quotient bundle \(Q\), including \(E\) itself, satisfies
  \[
                 \deg Q>(\operatorname{rk}Q-1)(g-1).
  \]
  For semistable \(E\) it suffices to check \(E\).
* \(E\) has a filtration with positive line bundle factors.

There is one connected finite étale cover \(v:V\to X\) on which all these bundles have the following properties.

1. Pullback kills \(H^1(X,E)\). The direct limit of first cohomology on the whole étale tower is zero.
2. For **every** subscheme \(Z\subset V\) of length at most \(n\), the map \(H^0(V,v^*E)\to H^0(Z,v^*E|_Z)\) is surjective. Thus one may separate even different points above the same base point. In particular for \(n\ge2\) all positive lines become very ample.
3. Given a finite subscheme \(D\subset X\), if \(E(-D)\) satisfies either condition, prescribed data on \(D\) lift simultaneously on **every** sheet over \(D\).

The Galois closure may be taken solvable with abelianization of order prime to any fixed finite set of primes, so it can avoid any prescribed Galois cover. For (1), (3) and global generation one may take \(v\) itself Galois. Taking a further cover need not preserve separation of new sheets by old sections.

For a bundle filtered by positive lines only after a preliminary étale cover, apply the result there. At any finite set of points of the inverse limit one can therefore prescribe arbitrary finite jets on some level. The strict quotient bound is sharp even for stable bundles of rank \(p^a\), \(a\ge1\).

[Proof](../../Proofs/jacobians/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md)
