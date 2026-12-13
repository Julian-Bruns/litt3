# Recovering a fixed bundle from the missing section

[Statement](../../Theorems/tango/complete_curves_of_quartic_pencils_on_a_genus_two_curve.md).

For a degree-four line \(L\) on \(Y\), a pencil in its three sections is the kernel of a nonzero functional. By Serre duality this is an extension
\[
              0\longrightarrow\mathcal O_Y\longrightarrow B
                    \longrightarrow L K_Y^{-1}\longrightarrow0.
\]
A line of degree at least one in \(B\) must project to \(LK_Y^{-1}\) or \(LK_Y^{-1}(-y)\). The first would split the extension. The second lifts exactly when the functional is evaluation at \(y\). Thus basepoint freeness is precisely stability. Twisting the determinant to \(K_Y\) gives the construction in the statement.

For a stable \(H\) as there, every nonzero map from a degree-zero line is saturated. Two independent maps from the same line would have to be independent in every fibre, impossible by degree. Thus [the line-map scheme](../sections/dimensions_and_maximal_lines_for_vector_bundles_on_curves.md) is a curve and is isomorphic to the determinant divisor. Indeed the square presentation of cohomology used there has corank exactly one along its determinant, so an invertible minor solves uniquely for the kernel line, also scheme-theoretically. Its class is \(2\Theta\).

## Singularities

At \(N\) the tangent space is \(H^0(K_Y N^{-2})\) by the description of first-order changes of a saturated subline. Thus a singular point is exactly a two-torsion point on the divisor. Twist it to the origin and use the extension \(0\to\mathcal O_Y\to B\to K_Y\to0\) above. Its boundary \(d:H^0(K_Y)\to H^1(\mathcal O_Y)\) is an isomorphism by uniqueness of the subline map. Under Serre duality it is symmetric, since it pairs sections by their product against the extension class.

The quadratic term of the local determinant on \(H^1(\mathcal O_Y)\) is, up to scale, \(v\mapsto\langle v,d^{-1}v\rangle\). Indeed twist by a deformation of the trivial line with first-order class \(v\). To lift the unit section to first order the correction projected to \(K_Y\) must cancel \(v\) under \(d\). At second order the obstruction in \(H^1(B)=H^1(K_Y)\) is its cup product with \(v\), since all terms multiplying the original section vanish after projecting to \(K_Y\). This computes the scalar equation left after eliminating the invertible minor, as the first-order lift is unique up to scaling. The form is nondegenerate in odd characteristic, so the singularity is a node. Inversion preserves each of the two branches because its derivative is minus the identity.

## Constancy along a complete curve

On \(D\times Y\) let \(\mathcal L\) be the universal line normalized at a point of \(Y\), \(V\) its direct image on \(D\), \(E\subset V\) the pencil, and \(Q=V/E\). Put \(\xi=\deg_D\Theta\) via the map to \(\operatorname{Pic}^4Y\). The Poincaré formula gives \(\int c_1(\mathcal L)^2=-2\xi\). Riemann–Roch gives \(\deg V=-\xi\). The surjective evaluation \(E\to\mathcal L\) on the product yields
\[
  0=\int c_2(E^\vee\otimes\mathcal L)=-2\xi-4\deg E.
\]
Hence \(\deg Q=\deg E=-\xi/2\).

The map \(V\to Q\) gives a family of the extensions above with first term \(Q\) pulled from \(D\) and last term \(\mathcal L K_Y^{-1}\). This follows by relative duality, with no fibrewise homomorphisms from the last term to the first. Its middle bundle \(\mathcal B\) has
\[
        \int(4c_2-c_1^2)(\mathcal B)=4\deg Q+2\xi=0.
\]
Pass to a connected étale cover of \(D\) choosing the square root to fix the fibre determinants, using multiplication by two on \(J_Y\). The discriminant stays zero under twisting. For the normalized family \(\mathcal H\) its determinant is \(K_Y\) times a line from the covering curve of degree \(\beta\). Thus \(\int c_1^2=4\beta\) and \(\int c_2=\beta\).

For each fixed degree-zero \(N\) on \(Y\), the determinant section testing \(H^0(\mathcal H_d N^{-1})\ne0\) on this covering curve has degree zero by Riemann–Roch. Indeed \(\int\operatorname{ch}_2=\beta\) cancels \((1-g_Y)\beta\) in the relative Riemann–Roch formula. It vanishes identically or nowhere. Thus all fibres have the same set of sublines.

Here this set determines the stable bundle directly. Choose two distinct sublines \(N_1,N_2\) of one fibre with nontrivial product. Their wedge is the unique section up to scalar of \(K_Y/(N_1N_2)\). Choose a third subline \(N_3\) avoiding coincidence with the first at either zero of that wedge and with each \(N_iN_3\) nontrivial. Such a choice exists since evaluation at any point is nonconstant on every component. Its degree is independent of the point by the universal line, and constancy everywhere would make the sublines identical. Thus the three sublines generate and the three wedges, unique up to scalars, have no common zero. This holds on every fibre. The kernel in \(\bigoplus N_i\) is given by the three signed wedges, so rescaling the three summands identifies all the quotients.

## The parameter curve

The normalized family now consists of a fixed stable bundle \(H\) with varying subline. This also holds locally in families, since the maps from \(H\) to each fibre form one line by simplicity and cohomology and base change. The maps of sublines to pencils from \(\Theta_H\) have finite fibres, since the underlying degree-four line recovers the subline up to two-torsion. They are generically separable on each reduced component, by multiplication by two on the Jacobian. The extension description identifies equal pencils exactly by twists preserving \(H\). Generically on a component these are precisely the ones preserving it, and they act freely by translation. This proves the quotient assertion.

Finally \(\xi k_0=4a\) by multiplication by two. The component has positive theta degree \(a\le 2\Theta^2=4\), and its normalization has genus at least one since an abelian variety has no rational curves. Adjunction and the Hodge index theorem give \(g_Z-1\le Z_{\rm im}^2/2\le a^2/4\).

## The hyperbolic case and its involution

For any component the subline evaluation on its normalization has degree \(a\). Indeed write \(\mathcal N\) for the universal subline and \(h\) for this degree. The vanishing of the top Chern class of \(H\otimes\mathcal N^{-1}\) gives \(2h-2a=0\) by the same Poincaré formula. Degree one is impossible. In degree two a normalization of genus at least two would have a unique hyperelliptic pencil, contradicting variation of the evaluation lines in its Picard variety. They vary because the mixed class has square \(-2a\). The determinant divisor is reduced by the tangent calculation. If reducible, it must therefore consist of two smooth elliptic translates of theta degree two, meeting in four nodes by adjunction. The four intersection points are a coset of the two-torsion of either elliptic curve, since all are two-torsion in the surface. Translating by this subgroup fixes both components and hence the bundle by reconstruction, giving \(k_0=4\). An integral divisor cannot normalize to an elliptic curve, as the image of an elliptic curve in an abelian variety is a smooth elliptic translate. Thus in the integral case \(a=4\), \(g_Z=5-s\) with \(s\le3\) nodes, and \(k_0\) is a power of two dividing \(g_Z-1\le4\).

The hyperelliptic involution of \(Y\) pulls \(H\) back to an isomorphic bundle, since it inverts the subline set, which is symmetric by Serre duality, and the set determines \(H\). Thus inversion on the normalization pulls the pencils back by this involution. A fixed parameter lies over a two-torsion subline \(N\). This is a node. This is impossible for \(g_Z=5\) since the integral divisor has arithmetic genus five. At a fixed parameter the pencil lies in \(H^0(K_Y^2)\), on which the hyperelliptic involution acts by a scalar.

## Even fibres

Write a candidate even fibre as the square of a section of \(K_Y N^{-1}M\), with \(M^2=\mathcal O_Y\). For \(N\ne M\) this space has dimension one. Its generator squares into the pencil exactly when it lifts to \(H\otimes M\). In fact the connecting map to \(H^1(NM)\) is tested by pairing with this same generator, which evaluates the functional of the pencil on its square. Thus \(M\) must be a node, and the generator is the wedge of the sublines \(N,M\) of \(H\).

At \(N=M\) the condition is the nondegenerate binary quadratic from the node calculation, now on \(H^0(K_Y)\) via the boundary isomorphism. Its two roots are precisely the two limits of the wedge direction along the branches. Indeed the derivative of the moving subline on each branch is a nonzero element of \(H^0(K_Y)\), giving the first term of the wedge. The two tangents are distinct and the squares remain in the pencil. Directions for distinct nodes cannot agree since the half-divisor recovers \(M\).

Use the actual universal subline \(\mathcal N\subset H\) on the product. Its restriction at a fixed point of \(Y\) has degree \(-a\) on \(Z\). In the pencil written with \(K_Y^2\mathcal N^{-2}\) the wedge square vanishes exactly twice at each branch above \(M\). There are \(a/2\) such branches. Saturating therefore gives degree \(a\), or \(-a\) after removing the degree-\(2a\) twist to normalize. The other line factor has the same degree, proving semistability after any finite pullback. Disjoint sections give the asserted splitting and projective trivialization.

For \(s=4\), the four nodes are a coset of the two-torsion of either elliptic component after translation. Their product in \(J_Y\) is trivial. On the target line of each pencil take the double branched at these four directions. Its pullback to \(Y\) splits. Indeed the sum of the four half-divisors has line bundle \((K_YN^{-1})^4\) by that product, the pullback of \(\mathcal O(2)\). Thus \(Y\) maps by degree two to the elliptic double. There are finitely many involutions of \(Y\) and invariance under any given one is closed on the parameter curve. Hence a single elliptic double works throughout. In the fibres with a fifth even direction, Riemann–Hurwitz gives exactly ten units of ramification, already used up by the five fibres. All have two points.

## Three nodes

At a node the pencil is a line in the space of binary quadratics on the hyperelliptic line, since it is in \(H^0(K_Y^2)\). Every other node gives a quadratic cutting out a pair of distinct Weierstrass values, by the pair description of nontrivial two-torsion. Two such pairs cannot overlap since the pencil is basepoint free. For three nodes the three pairwise differences thus give a partition of the six values. Write \(Q_i\) for the quadratic of the pair opposite node \(i\). At node \(i\) the pencil is spanned by the other two quadratics. They cannot span \(Q_i\) as well, since then the product of the three nodes would give a fourth node by the square test.

Use the discriminant pairing on binary quadratics, normalized so the three \(Q_i\) have norm one. Write \(u,v,w\) for their pairings in order \(12,13,23\). No square \(u^2,v^2,w^2\) equals one, since the corresponding pairs have disjoint roots. In the pencil at node one the two squares of linear forms give the two directions with a canonical half-divisor. Either direction is a quadruple fibre if its linear form vanishes at a Weierstrass value. This must be in pair one, by basepoint freeness. Equivalently that square is orthogonal to \(Q_1\).

Thus at least one such quadruple occurs at node one exactly when
\[
                     u^2+v^2-2uvw=0 ,
\]
by testing \(vQ_2-uQ_3\) for zero discriminant, and both occur when \(u=v=0\). Each direction is the extra direction on one of the two branches. With at least three extra quadruples, either one node has two and another at least one, or all three have one. In the latter case the three equations force \(u^2=v^2=w^2=uvw\), necessarily zero. The former also forces all pairings zero. Up to coordinates the three quadratics are then
\[
                         XZ,\quad X^2-Z^2,\quad X^2+Z^2 .
\]
This gives the curve in the statement. In the pencil at each node the two squares are harmonic relative to the two pair quadratics, directly in these coordinates. Their roles as section and extra direction switch between the two branches.

## Counting quadruple fibres on a section

The half-divisor can be \(2y\) only where
\[
              N=M K_Y(-2y).
\]
The map \(y\mapsto M K_Y(-2y)\) has theta degree eight and meets \(M\) at the six Weierstrass points. It does not map into any component of the determinant divisor. Indeed its image generates the Jacobian by differences and the map is generically one-to-one, since two different equivalent doubled points would be hyperelliptic fibres. For an elliptic component this leaves at most two further intersections. At \(M\) itself no quadruple occurs in the five-direction case.

In the three-node configuration with six extra quadruples, the intersection with the integral divisor has degree sixteen. The two branches at \(M\) contribute at least twelve in total from the six Weierstrass points. Each branch is tangent to the displayed map at its own Weierstrass point. Indeed its tangent in \(H^1(\mathcal O_Y)\) annihilates the corresponding canonical differential by the quadratic equation at the node, so is evaluation at its zero. This also gives the tangent of the doubled Abel map. At tangency the contact is at least three. Inversion preserves both smooth branches being compared and acts as minus one on tangent space. In odd local coordinates for inversion the graphs are odd, so their contact is odd. This uses all sixteen intersections.

## The cost

Apply the [maximal-step theorem](curves_of_pencils_and_their_first_unstable_frobenius_pullback.md). Pull back to \(Z\), where the \(n\)-th step is still maximal by étaleness. A node would give semistability of this pullback by the even-fibre calculation. Thus there are no nodes and \(g_Z=5\).

Let \(d\) be the degree of \(C\to D^{(-n)}\), so \(g_C-1=4d/k_0\). The dual of the bundle carrying the sublines, up to a line twist, is the pullback of \(E\) by degree \(p^{n-e}d\). The universal evaluation line on \(D\) at any one parameter has degree zero by normalization. Thus the twisting line has degree \(-t\). Comparing degrees gives
\[
          -2(g_C-1)=-8p^{n-e}d/k_0-2t.
\]
The adjoint zeros have degree \((p^e-1)(g_C-1)-p^et\) by first jets, giving the stated cost.
