# Proof by equivariant étale cohomology on finite levels

[Statement](../../Theorems/towers/prime_power_groups_fix_one_point_on_etale_towers.md)

## The unique fixed point

First let \(P=C_\ell\). The \(P\)-stable finite levels \(Y\) are cofinal because one may join the finitely many translates of any level, and all projections from the join are finite étale. Start sufficiently high for \(P\) to act faithfully. In the direct limit over these levels the mod-\(\ell\) cohomology is zero in positive degree and \(\mathbf F_\ell\) in degree zero. In degree one a nonzero class dies on its cyclic étale cover. For \(\ell\ne\operatorname{char}k\), degree two also dies on a cyclic étale cover of degree \(\ell\), since top-degree pullback multiplies by the degree. There are such covers because the genus is at least two. For \(\ell=\operatorname{char}k\), degree two already vanishes by Artin–Schreier. The semilinear Frobenius minus the identity on \(H^1(Y,\mathcal O_Y)\) is surjective over an algebraically closed field, since it is an additive algebraic group map with invertible differential. Higher cohomology vanishes on the curve in either case.

The Cartan–Leray spectral sequence for \(Y\to[Y/P]\) and exactness of filtered colimits therefore give
\[
\varinjlim_Y H^n([Y/P],\mathbf F_\ell)=H^n(P,\mathbf F_\ell).
\]
Group cohomology for the finite \(P\) commutes with these colimits by the bar resolution. The right side has dimension one in every degree.

For \(n\ge3\), restriction to fixed points identifies \(H^n([Y/P],\mathbf F_\ell)\) with the direct sum of \(H^n(P,\mathbf F_\ell)\) over \(Y^P(k)\). To see this, on the coarse curve \(Y/P\) use the sheaf of group cohomology of the finite pushforward from \(Y\). At a geometric point of the coarse curve its stalk is the group cohomology of the permutation module of the fibre. This stalk computation uses proper base change for the finite map and the bar resolution. In positive degrees the stalk is zero on free fibres and \(H^n(P,\mathbf F_\ell)\) at each fixed point. Thus the positive-degree sheaves are skyscrapers and degree zero is constant. The Leray spectral sequence gives the claimed identification, including for wild \(P\). It is functorial by restriction to the fixed-point gerbes. The pullbacks among levels are therefore pullbacks of functions on the finite fixed-point sets.

The direct limit of these function spaces is the space of locally constant functions on the inverse limit of the fixed-point sets. A function vanishing on that inverse limit dies on a later finite set, and every locally constant function on the inverse limit factors through a finite stage. These facts follow by compactness of the inverse system of finite sets. The dimension-one calculation forces the inverse limit to be a singleton, proving the cyclic case.
Now each nonidentity element of a finite group \(G\) fixes just one point. Indeed it commutes with a power of prime order and so preserves its unique fixed point, and any other fixed point would be fixed by that power too. Count the pairs of a point and a nonidentity element fixing it, grouping by \(G\)-orbits of points with nontrivial stabilizer. For \(|G|>1\) this gives
\[
  1-\frac1{|G|}=\sum_{[x]}\left(1-\frac1{|G_x|}\right).
\]
Each summand is at least \(1/2\), forcing a single orbit with \(G_x=G\).

A normalizer preserves the unique fixed point. Any tower point stabilizer is closed and discrete because its intersection with the open deck group of a finite level is trivial. On the fibre over that level, the deck group acts freely and transitively. The same argument shows that these deck groups are torsion-free by the prime-order case.

The stabilizer acts faithfully on the completed local ring \(k[[t]]\). All completed local rings along the tower point agree by étaleness, and the expansion map \(M\hookrightarrow k((t))\) is injective. On a finite subgroup the derivative has cyclic image and its kernel has a finite filtration with factors in \((k,+)\), by successive coefficients of germs tangent to the identity. This proves the group structure assertions.

## Free compact actions

A compact subgroup \(D\) meets a closed discrete point stabilizer in a finite group. Thus torsion-freeness is equivalent to freeness on the tower by the fixed-point result. The \(D\)-stable levels are cofinal by taking the compositum of the orbit of a level, finite since its stabilizer is open. If one induced action is free, a tower point stabilizer in \(D\) lies in the corresponding deck group and is trivial.

Choose a \(D\)-stable level \(Y_0\). At every higher \(D\)-stable level the stabilizer of a point in the induced finite group injects into the induced group on \(Y_0\), since a deck automorphism of an étale map fixing a point is trivial. If there are nontrivial stabilizers arbitrarily high, consider pairs of an element of \(D\) and a tower point projecting to a fixed point of a nonidentity automorphism of \(Y_0\). Require the element to have nonidentity image on \(Y_0\) and to fix the point at a prescribed higher level. These are closed conditions in a compact space, namely \(D\) times the union of finitely many profinite fibres. The pairs just described give the finite intersection property. An element with nonidentity image would fix a tower point, contrary to freeness. Thus at some level and all higher \(D\)-stable levels the induced action is free. The finite quotients are étale and their invariant fields exhaust \(M^D\).

## Compact normal subgroups of clumpless systems

If \(D\triangleleft H\) contains torsion, the nonempty set of points fixed by its nonidentity torsion elements is \(H\)-invariant. Each such element acts nontrivially on \(Y_0\) since the deck group is torsion-free. Thus the set projects into the finite union of nonidentity fixed loci there, contrary to clumplessness. Finally the quotient by \(D\) is proper and injective on each closed discrete point stabilizer, giving the asserted embedding.
