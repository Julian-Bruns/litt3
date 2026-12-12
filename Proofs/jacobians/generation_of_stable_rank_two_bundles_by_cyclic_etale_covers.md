# Proof by generating from one component of the theta divisor

[Statement](../../Theorems/jacobians/generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md). Put \(b=g-1\) and \(J=\operatorname{Pic}^0 X\).

## The dimension estimates

Work over an algebraically closed field. Let \(G\) be stable of rank two and degree \(2b-h\) with \(h=0,1\). A section of a degree-zero twist gives a saturated subline \(A\subset G\) of degree \(0\le d\le b-1\), and an effective divisor of degree \(d\) determining the twist once \(A\) is given. The subbundle scheme has tangent dimension
\[
 h^0((\det G)A^{-2})=b-h-2d+h^0(M),\qquad M=K_X(\det G)^{-1}A^2.
\]
Indeed infinitesimal variations are maps from \(A\) to \(G/A\). If \(h^0(M)\le d\), adding \(d\) parameters gives the desired bound \(b-h\).

Otherwise \(\deg M=2d+h\) and Clifford gives \(h^0(M)=d+1\). The possible line classes \(M\) vary in dimension at most \(h\). To see this, on a smooth open of the reduced locus, sections lift in tangent directions by constancy of their number. Thus the tangent space annihilates the products of sections of \(M,K_X M^{-1}\) by the cup product test. Their span has dimension at least the sum of the two dimensions minus one, by taking sections with distinct orders at one point in each space and counting distinct sums. This gives codimension at least \(g-h\) in \(J\). The same dimension bound holds for the classes \(A\) since squaring is finite. Including the effective divisor gives at most \(h+d\) parameters, sufficient except when \(h=1,\ d=b-1\).

In that case there are only finitely many classes of such sublines. Otherwise take a curve of distinct classes. For two distinct ones \(A,A'\) their wedge gives \((\det G)A^{-1}(A')^{-1}\) effective of degree one. Fixing \(A'\) makes the closure of the curve a translate of the negative Abel curve. Varying \(A'\) forces that Abel curve to have positive-dimensional translation stabilizer, impossible since its genus is at least two.

For \(E\) of degree \(2b\) this gives a proper locus. It is the support of the determinant of cohomology divisor of class \(2\Theta\), where \(\Theta\) is the principal theta class. Indeed resolve the cohomology of the family by twisting by a large divisor and restricting to it, giving a square matrix. Its determinant class is additive in the bundle. A line of degree \(b\) gives the usual theta divisor, and changing the line by point divisors affects only algebraically trivial factors from the Poincaré line. A filtration by two lines gives the class claimed.

For each point \(P\) and each line in \(E_P\), the elementary modification imposing that fibre line is stable of degree \(2b-1\) since every subline has degree at most \(b-1\). Thus the twists whose sections all take values in that line, among twists admitting a section, lie in a locus of dimension at most \(g-2\). This proves the generation assertion for a dense subset of any component.

## Cyclic generation

Use the [primary component theorem](../../Theorems/jacobians/torsion/prescribing_primary_components_on_subvarieties_of_abelian_varieties.md). If a component \(Z\) generates \(J\) by differences, points of order avoiding any finite set are dense in \(Z\). Otherwise \(Z\) is a translate of an abelian subvariety of codimension one. If it contains a point \(t\) of order prime to \(S\), use \(t\) plus points in that subvariety of orders prime to \(S\) and to the order of \(t\). In the first case use \(t=0\).

Choose two twists with sections spanning at one point. They span generically, so only finitely many points remain. For each of these choose sections spanning its fibre, using the dimension estimates above. At every choice the orders of the points added to \(t\) may avoid the primes already used. Thus all twists lie in a single cyclic group of order prime to \(S\). Trivialize it by a connected cyclic étale cover. The sections generate the pullback everywhere. Conversely a section on an abelian cover of order prime to \(S\) has a nonzero character component, giving a twist of the required order.

## Exceptional divisors

Suppose all components are translates as above. Write one as a fibre of \(u:J\to E_0\) with connected smooth kernel and \(E_0\) elliptic. Composing with an Abel map gives \(f:X\to E_0\) of degree \(d\ge2\). Under Jacobian duality \(u=f_*\) and \(u^\vee=f^*\). Pulling the component back by \(f^*:E_0\to J\) gives degree \(d^2\) since \(f_*f^*=[d]\), while the pullback of the principal theta class has degree \(d\) by the same identity and duality. Effective divisors on an abelian variety are nef by translation. Since \(\Theta_E\) has class \(2\Theta\), we have \(d^2\le2d\). Thus \(d=2\), the component occurs once and no second fibre of this quotient occurs.

There are at least two such quotients since \(2\Theta\) is ample and \(g\ge2\). Two distinct degree-two maps so obtained give a birational map to their joint image, since coincident subfields would give the same kernel on \(J\). Castelnuovo–Severi gives \(g\le5\). Also Serre duality preserves \(\Theta_E\) under \(T\mapsto K_X(\det E)^{-1}T^{-1}\). It must preserve each of these fibres separately. If \(2\notin S\) and \(K_X(\det E)^{-1}\) has order prime to \(S\), the image point on each elliptic quotient has order prime to \(S\), since twice that point is the image of the translating line. It lifts to such a point of \(J\) by dropping the \(S\)-part of any lift.

Finally raise the genus above five by a cyclic étale cover of sufficiently large prime degree outside \(S\). Stability persists. A destabilizing line of strictly greater slope would be unique and descend. A unique equal-slope subline would likewise descend, and two distinct ones would split the bundle. But its endomorphisms are scalars by the character decomposition, since \(E\simeq E\otimes T\) for a character twist would force \(T^2=1\). Now use the one-step result upstairs.

## Exact forms

In characteristic three use \(E=B_1\) on the first twist. This is the [stable rank-two bundle of locally exact forms](../../Definitions/theta_cartier.md), with determinant \(K\) by the alternating pairing \((u,v)\mapsto C(u\,dv)\) on functions modulo cubes. Its theta divisor has a component generating by differences by Raynaud's result cited in [Yang, proof of Theorem 2.4](https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1844.pdf#page=6). Thus any finite set of excluded primes works. A general section after generation vanishes nowhere as a bundle section, by the two conditions at a varying point. Locally its primitive modulo cubes is \(a^3z+b^3z^2\) with \(a,b\) not both zero in the fibre, giving only simple zeros of the differential.

In characteristic two use \(E=F_*\theta\) with \(F\) absolute. It has degree \(2b\) by Riemann–Roch and is stable by adjunction since a subline \(A\) gives \(A^2\to\theta\) nonzero. Its theta locus is the inverse image by \([2]\) of the theta divisor of \(\theta\), by projection formula. Each component surjects onto that irreducible ample divisor by finiteness. None can be a translate of an abelian subvariety. A nowhere zero section of \(F_*\theta\) is a theta section with only simple zeros, and its square is the desired differential. Generation also gives generation of \(\theta=B_1\) by evaluation. In both cases the bundles commute with étale pullback, using the corresponding cover before the twist when needed.
