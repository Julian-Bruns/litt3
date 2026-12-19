# Uniform cohomology and jet separation on one étale cover

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Fix a rank bound \(r\) and a length \(n\ge1\). Consider **all** bundles \(E\) of rank at most \(r\) satisfying either of these conditions.

* Every nonzero quotient bundle \(Q\), including \(E\) itself, satisfies
  \[
                 \deg Q>(\operatorname{rk}Q-1)(g-1).
  \]
  For semistable \(E\) it suffices to check \(E\).
* \(E\) has a filtration whose factors satisfy the first condition. This includes filtrations by positive lines.

Each condition is preserved by finite Frobenius direct image, with the corresponding increase of rank. The first condition is also reflected by it.

There is one connected finite étale cover \(v:V\to X\) on which all these bundles have the following properties.

1. Pullback kills \(H^1(X,E)\). The direct limit of first cohomology on the whole étale tower is zero.
2. For **every** subscheme \(Z\subset V\) of length at most \(n\), the map \(H^0(V,v^*E)\to H^0(Z,v^*E|_Z)\) is surjective. Thus one may separate even different points above the same base point. In particular for \(n\ge2\) all positive lines become very ample.
3. Given a finite subscheme \(D\subset X\), if \(E(-D)\) satisfies either condition, prescribed data on \(D\) lift simultaneously on **every** sheet over \(D\).

**The same cover \(v\) can be taken Galois for all three conclusions**, with solvable group and abelianization of order prime to any fixed finite set of primes. Thus it can be disjoint from any prescribed finite étale Galois cover. The Galois property is arranged before separating jets, since old sections cannot distinguish new sheets.

If the positive filtrations exist only after a fixed preliminary étale cover, one can still take the final level Galois over \(X\), solvable over the preliminary Galois closure. The initial cover may itself prevent prime avoidance. At any finite set of points of the inverse limit one can therefore prescribe arbitrary finite jets on some level. The strict quotient bound is sharp even for stable bundles of rank \(p^a\), \(a\ge1\).

[Proof](../../Proofs/sections/a_sharp_slope_bound_for_killing_cohomology_and_interpolating_on_etale_levels.md)
