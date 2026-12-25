# Proof by scalar normalization and translation

[Statement](../../Theorems/actions/clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md). Write \(s_\lambda(z)=\lambda z\). A family is invariant if its two pullbacks agree under transport. Orbit closures are invariant since the two lifted projections are étale, hence open. We will first keep the scheme structures of the stabilizers, including possible infinitesimal kernels.

## Reduction to a subgroup

Assume only density of every point orbit in \(B\). For any right torsor \(P\to B\) under an affine group scheme \(G\) of finite type over \(k\), with equivariant transport, each reduced orbit closure \(Z\) is smooth over \(k\) and a torsor over \(B\) under a closed subgroup scheme of \(G\).

Indeed choose a minimal nonempty invariant reduced closed \(Z\) by noetherianity. Its projection is onto. The image is constructible and contains a dense orbit, hence contains a nonempty open set meeting every orbit. Every orbit in \(Z\) is dense by minimality. Right translates of \(Z\) are again minimal and cover \(P(k)\), proving the claim about all closures once we treat \(Z\).

The singular locus of \(Z\) and the nonflat locus of \(Z\to B\) are invariant closed sets by étaleness. Both are proper by reducedness over a perfect field and generic flatness, respectively. Thus both are empty, and \(Z\to B\) is faithfully flat of finite presentation.

Consider
\[
 W=\{(e,g)\in Z\times G:eg\in Z\}\simeq Z\times_B Z.
\]
The scheme fibres \(H_e\subset G\) over closed points \(e\) agree along each orbit. Indeed the étale pullbacks of \(Z\) are reduced and agree on points, so transport identifies even the scheme fibres of \(Z\to B\). Density gives \(Z\times H_e\subset W\), by expanding local equations in a \(k\)-basis of \(k[H_e]\). Thus \(H_e\subset H_{e'}\) for any two closed points. Interchanging them gives a common fibre \(H\).

Since \(Z\times H\) is flat over \(Z\), its ideal in \(W\) still injects into the structure sheaf on each fibre. It vanishes on all closed fibres, so Nakayama gives \(W=Z\times H\). This is the torsor identity. It makes \(H\) a subgroup scheme since for \(g,h\in H\) over any test ring, \(eg,eh\in Z\) and applying the identity at \(eg\) gives \(g^{-1}h\in H\).

## The first-order hypothesis

Density on \(P_1=T_B^\times\) implies density on \(B\). A compatible trivialization of \(\omega^{\otimes r}\), \(r>0\), would give a nonconstant invariant function on \(P_1\) by evaluation. Conversely, if point orbits are dense and a tangent orbit fails to be dense, the preceding argument gives a proper subgroup scheme \(H_1\subset\mathbf G_m\). Some power \(r>0\) kills this finite group scheme. Take a power killing its points and then a power of \(p\) killing the nilpotent error. The \(r\)-th tensor power of the tautological tangent vector on \(Z_1\) descends to a compatible trivialization of \(T_B^{\otimes r}\). This proves the equivalence.

Henceforth assume tangent-orbit density. There are no nonzero compatible rational tensors of nonzero weight. Their poles and zeros would be proper invariant closed subsets, so they would trivialize their lines.

## Coordinates on the group and the reduction

Start with the successive orbit closures of any formal frame. We have \(Z_1=P_1\). The image of \(Z_n\to Z_{n-1}\) is constructible, dense and invariant. It contains a nonempty open set meeting every orbit, so is onto. Taking differences in a fibre gives \(H_n\to H_{n-1}\) surjective on points.

Assume inductively that \(H_{n-1}\) is smooth and contains the scalars and that \(Z_{n-1}\) is Zariski locally trivial. Put \(m=n-1\) and \(u_c=z+cz^n\). Since \(g^{-1}u_cg=u_{g'(0)^m c}\), the kernel \(N\subset\mathbf G_a\) is stable under every scaling. Either \(N=\mathbf G_a\) or \(N=\alpha_E\) defined by \(c^E=0\) with \(E=p^r\), allowing \(E=1\). Indeed a proper scaling-stable subgroup has ideal \((c^E)\), and the subgroup law forces every interior binomial coefficient of \(E\) to vanish modulo \(p\).

Write \(\widetilde H,\widetilde Z\) for the full inverse images of \(H_{n-1},Z_{n-1}\) in order \(n\). They are smooth, and \(\widetilde Z\) is locally a trivial \(\widetilde H\)-torsor since local sections lift in an étale coordinate. In the full-kernel case we have \(H_n=\widetilde H,\ Z_n=\widetilde Z\) by reducedness and equality on points.

Otherwise the unique lifts of scalars on points commute. Choose \(\lambda^m\ne1\). Conjugating by a suitable \(u_c\) removes the top term of the lift of \(s_\lambda\) since \(\lambda^n-\lambda\ne0\). All other scalar lifts are now linear by commutation. This change fixes all lower orders, so the changes give one formal substitution. The scalars belong to \(H_n\) scheme-theoretically by their reducedness.

The map \(H_n\to H_{n-1}\) is faithfully flat by generic flatness over the smooth target and translation by lifts of closed points. The same holds for \(Z_n\to Z_{n-1}\), since base change by \(Z_n\to B\) trivializes the two torsors compatibly.

### Excluding infinitesimal kernels

Faithfully flat locally write \(g=h u_c\) in \(\widetilde H\) and \(e=w u_d\) in \(\widetilde Z\), with \(h\in H_n,\ w\in Z_n\). The ambiguities in \(c,d\) are exactly \(\alpha_E\). Thus \(\psi(g)=c^E,\ \Phi(e)=d^E\) descend to functions cutting out \(H_n,Z_n\) as schemes. For \(a=g'(0)\), the identity \(w u_d g=w h u_{a^m d+c}\) gives
\[
 \psi(g_0g)=a^{mE}\psi(g_0)+\psi(g),\qquad
 \Phi(eg)=a^{mE}\Phi(e)+\psi(g).
\]

Suppose \(E>1\). Since \(d(a^{mE})=0\), the first identity makes \(d\psi\) left invariant. Also \(\psi(s_\lambda^{-1}g s_\lambda)=\lambda^{mE}\psi(g)\). The coefficient differentials spanning the cotangent space of \(\widetilde H\) at the identity have weights \(0,\ldots,m\). Thus \(d\psi=0\) there and hence everywhere.

For a local section \(e\) of \(\widetilde Z\) put \(\Phi_e=\Phi\circ e\). In product coordinates \(e(x)g\) we now have \(d\Phi=a^{mE}d\Phi_e\). Since \(\Phi(eu_t)=\Phi(e)+t^E\), the zero scheme is a hypersurface. It is smooth over \(k\) by the reduction argument and meets every fibre. The Jacobian criterion forces \(d\Phi_e\) to vanish nowhere.

Changing the section to \(eg(x)\) multiplies \(d\Phi_e\) by \(a^{mE}\) and its tangent frame \(v_e\) by \(a\). Hence
\[
 (v_e^\vee)^{\otimes mE}\otimes d\Phi_e
\]
is a nowhere vanishing section of \(\omega^{\otimes(mE+1)}\). Transport preserves \(\Phi\) by its definition and carries tangent frames to tangent frames. The section is therefore compatible, a contradiction.

Thus \(E=1\). The faithfully flat projection with trivial kernel is an isomorphism, and so is \(Z_n\to Z_{n-1}\) by trivializing the torsors. In a free degree one adds an arbitrary top coefficient. This proves smoothness, local triviality and the asserted coordinates on \(H_n\) by induction.

## Canonical quotient

Write a frame locally as \(eg\) with \(e\in Z_n\). Normalize \(g\) by **left** multiplication by \(h\in H_n\) so that \(hg\) has multiplier one and all free higher coefficients zero. This determines \(h\) uniquely and regularly. At each free degree \(j\) the coefficient of \(h\circ g\) is \(h_jg_1^j\) plus terms involving only lower coefficients of \(h\). Thus \(hg=\sigma_r=z+\sum_{j\in \mathcal J_n}r_jz^j\). The inverse to the displayed product map in the statement is \((eh^{-1},r)\), independent of the local choice of \(e\). Truncation just forgets higher coordinates.

Conjugation \(s_\lambda^{-1}\sigma_r s_\lambda\) multiplies \(r_j\) by \(\lambda^{j-1}\). Every orbit in \(Z_n\) is dense, so the closures are precisely the fibres over \(r\). All weights are positive, making \(r=0\) the unique scalar-stable fibre. This proves canonicity, also for \(H_n\) by the torsor identity. Every invariant regular function is pulled back from its restriction to \(\{e_0\}\times\mathbf A^{\mathcal J_n}\) for any \(e_0\in Z_n(k)\), by equality on closed points and reducedness.

The same factorization holds for invariant rational maps to separated varieties. The graph closure is invariant, since étale pullback commutes with closure and the two pullbacks agree generically. If the map takes value \(y\) at a point of a fibre over \(r\), the graph closure therefore contains that entire fibre times \(\{y\}\). Over the domain it is the graph by separatedness, so the value is constant wherever defined on that fibre. Restricting to \(\{e_0\}\times\mathbf A^{\mathcal J_n}\) for a choice meeting the domain gives the rational factorization.

A compatible reduction to a closed \(J\) containing the scalars contains one such fibre and hence the zero fibre by scaling \(r\) to zero. This gives \(H_n\subset J\) by taking differences on \(Z_n\). Conversely extending \(Z_n\) to \(J\) gives a compatible reduction, necessarily the only one by the torsor identity.

Under a finite étale surjection of the vertices, the frame spaces are the pullbacks of the old ones. With all components retained, every path lifts starting at any prescribed point. Moreover the last step can end at any lift of its endpoint. Every nonempty path can be prolonged by a step and its reverse, so even returning to the starting point allows an arbitrary lift. Thus the orbit upstairs is the full inverse image of the orbit downstairs. Its closure is the pullback since the projection is open and étale. The scalar-stable closures and their groups therefore pull back unchanged.

## Moving centres

Work over \(k[b]/(b^{s+1})\) and suppose \((z+b)^{\ell+1}=0\bmod z^{i+1}\). Put \(S_b e=e(z+b)\). On \(Z_\ell\) each coefficient \([b^r]R_j(S_b e)\), \(j\in \mathcal J_i\), is regular and invariant since shifts commute with étale transport. It is constant by orbit density. The identity \(S_b(e s_\lambda)=(S_{\lambda b}e)s_\lambda\) gives it weight \(j-1+r>0\), so it vanishes. The \(R_j\) cut out \(Z_i\) as a scheme. This proves the assertion in families since a nilpotent of exact order \(s+1\) generates a copy of this truncated algebra.

Comparing the shift of \(ef\) by \(b\) with the shift of \(e\) by \(f(b)\) gives
\[
 f(z+b)-f(b)\bmod z^{i+1}\ \in H_i \qquad(f\in H_\ell).
\]
Here the second shift is defined too, as \(f(b)\) is a multiple of \(b\). In particular one may use \(\ell\ge i+s\), or \(\ell=i=s=q-1\) since \((z+b)^q=z^q+b^q\).

### Algebra frames and descent

Write \(F=F^a\). Over \(B^{(a)}\) a frame of order \(q-1\) identifies the Frobenius fibre with the disc of length \(q\). In an étale coordinate this amounts to sending \(x\) with \(x^q=t\) to \(x_0+a_1z+\cdots\) with \(x_0^q=t\) and \(a_1\) a unit. Conversely any algebra frame gives such a jet centred at \(z=0\). This works over arbitrary test rings by the [cartesian Frobenius square for étale maps](https://stacks.math.columbia.edu/tag/0EBS).

For two frames in \(Z_{q-1}\) over the same twisted point, the second centre in the first frame is a unique \(b\) with \(b^q=0\). Translating the first frame to this centre preserves the reduction. The centred torsor identity now gives a unique \(f\in H_{q-1}\), so the difference is \(b+f(z)\). These substitutions preserve the reduction and are exactly the differences of its frames. They form a closed subgroup by the factorization of the disc automorphism scheme as \(\alpha_q\times G_{q-1}\) as schemes. Faithful flatness over the twist proves the torsor assertion.

A compatible subbundle of an associated bundle gives an invariant map from the reducing torsor to a Grassmannian, constant by orbit density. Its value is stable under the whole group scheme by the torsor identity. Conversely a stable subspace descends by [faithfully flat descent](https://stacks.math.columbia.edu/tag/023R). Taking graphs gives the assertion on morphisms. On the twisted base the total space with transport is unchanged since relative Frobenius identifies point orbits.

## Roots and the first derivative coefficient

The algebra frames trivialize \(F_*(\omega^{\otimes d})\) with fibre
\[
 V_{q,d}=k[z]/(z^q)\,(dz)^d,\qquad
 g^*(u(z)(dz)^d)=u(g(z))g'(z)^d(dz)^d,
\]
since \(\Omega^1_{B/B^{(a)}}=\omega\) and \(d(z^q)=0\). Every nonzero \(K_q\)-stable subspace contains \((dz)^d\). Indeed the monomials have distinct scalar weights \(d+j\), so it contains a monomial of some degree \(j\). Translate by the universal \(b\) with \(b^q=0\) and take the coefficient of \(b^j\).

The smallest nonzero stable space is consequently generated by the orbit of this constant monomial. Translations fix it, and every substitution is a translation after a centred substitution. The centred group is smooth, so its points suffice. This gives exactly the derivative span in the statement, graded by monomials by scaling. The same proof works with rational derivative exponents of denominator prime to \(p\), up to a scalar choice of root.

Thus there is at most one compatible line subbundle. Its evaluation after Frobenius pullback is an isomorphism. Conversely the adjoint of a root embeds it as a subbundle, since a local generator evaluates to a unit times \((dz)^d\). Translations fix the constant monomial and \(H_{q-1}\) is smooth. Therefore a root exists precisely when
\[
 f'(z)^d=f'(0)^d\bmod z^q \qquad(f\in H_{q-1}(k)).
\]
The common image identifies any two roots uniquely, respecting the comparisons by faithful flatness. Since \(k\) is perfect, twisting is an equivalence and \((F^a)^*(M^{(a)})\simeq M^{\otimes q}\) including the comparisons. Taking \(d=0\) proves the assertion on torsion.

If all derivatives are constant the criterion gives all levels. Otherwise let \(D\) be the first positive exponent. For \(f\in H_\infty\) with \(c_m=[z^m]f'\ne0,\ m>0\), choose \(q>m+1\). Every point of \(H_{q-1}\) lifts to \(H_\infty\), so the derivative coefficients of degrees \(1,\ldots,D-1\) vanish identically on this smooth group. Applying this to the recentred substitution over \(k[b]/(b^q)\) gives
\[
 0=[z^j b^{m-j}]f'(z+b)=c_m\binom mj\qquad (0<j<D).
\]
Writing \(m=p^r v\) with \(p\nmid v\), the identity \((1+t)^m=(1+t^{p^r})^v\) gives \(p^r\ge D\). First take \(m=D\) to see that \(D\) is a power of \(p\). Then \(D\mid m\) for every occurring \(m\).

For \(d=1\) the criterion gives exactly \(q\le D\), since the coefficient of \(z^{q-1}\) in a derivative vanishes automatically. Hence \(D=p^h\). For \(d\ne0\) the part of \(d\) prime to \(p\) preserves the first nonconstant degree, even for negative powers, and every \(p\)-th power multiplies it by \(p\). The threshold is therefore \(Dp^{v_p(d)}\).

### Affine connections

A root at level one gives a compatible connection on \(\omega\) by differentiating coefficients in pulled-back frames, since transition functions have zero differential. Dualize to \(T_B\). Conversely the poles of a compatible rational affine connection would be a proper invariant closed set. Its Christoffel symbol in a frame \(x=e(z)\) satisfies
\[
 \Gamma(e)=e'(0)\Gamma_x(e(0))+e''(0)/e'(0),\qquad
 \Gamma(e\circ(az+bz^2))=a\Gamma(e)+2b/a .
\]
On \(Z_2\) it is constant by transport and zero by scaling. For odd \(p\) this forces \(b=0\) in \(H_2\), hence \(h>0\). For \(p=2\) all derivative exponents are even, giving \(h\ge1\) unconditionally. Two compatible connections differ by an invariant one-form, necessarily zero.

## Free degrees

If \(n\) is free, recentre \(z+z^n\) to order \(i\) with \(b^{n-i+1}=0\). The result is \(z+\binom ni b^{n-i}z^i\). A nonzero correction forces a nontrivial scheme kernel at \(i\), hence a free degree. Likewise the commutator of lifts with first nonlinear terms \(z^i,z^j\) has coefficient \(\pm(i-j)\) in degree \(i+j-1\) and vanishes in all earlier nonlinear degrees. This gives the second rule.

Suppose \(1<D<\infty\). Choose \(f\) witnessing \(D\). Recentre by \(b\) with \(b^2=0\) and compose on the left by \(f^{-1}\), using a sufficiently long truncation. The result is
\[
 z+b(1-f'(0)/f'(z)).
\]
Its first correction has degree \(D\), so \(D\) is free.

For any finite \(D\) consider the multiplier-one subgroup \(U\subset H_{D+1}\). The chain rule and the minimality of \(D\) make \(c(f)=[z^D]f'\) a nonzero additive homomorphism on \(U\), of scalar conjugation weight \(D\). Write \(c=P^{p^s}\) with \(s\) maximal in the polynomial ring in the free coefficients. Then \(P\) is additive by reducedness of \(U\times U\). Its differential is nonzero by perfection of \(k\) and maximality of \(s\), hence nonzero at the identity by translation. Its weight \(p^{h-s}\) must occur in the cotangent space, so \(i=p^{h-s}+1\) is free. Whenever \(p\nmid i\) this gives \(i-1\ge D\) by differentiation, hence \(i=D+1\).

For odd \(p\) this proves the dimension criterion, since dimension jumps are exactly the free degrees and any free \(n\) prime to \(p\) gives derivative exponent \(n-1\). This last observation also handles \(D=\infty\).

### The possible exception in characteristic two

The only remaining possibility is \(p=2,\ i=2\). Weight one forces \(c(f)=\lambda f_2^D\) on \(U\), with \(\lambda\ne0\) and \(f_2=[z^2]f\). If \(D>2\), lift a witness of multiplier one to \(H_\infty\) and put
\[
 g(z)=\frac{f(z+b)-f(b)}{f'(b)},\qquad b^{D+1}=0 .
\]
Then \(g\) belongs to \(U\) after truncation. Since \(f_3=0\), \(g_2=f_2+O(b^2)\), so \(g_2^D=f_2^D\). But the derivative involves only powers of \(z^D\), and \(\binom{2D}D=0\) in the field. Thus \(c(g)=c(f)/(1+c(f)b^D)\ne c(f)\), a contradiction.

For \(D=2\) the relation is \(f_3=\lambda f_2^2\). Take \(f=z+u z^2+v z^3\) in \(U\) with \(v\ne0\). Recentring with \(b^4=0\) gives coefficients \(1+v b^2,u+v b,v\). Normalizing the multiplier gives \(v(1+v b^2)=\lambda(u+v b)^2\), so \(\lambda=1\). These jets are exactly \(z/(1-uz)\), with arbitrary scalings restored. This is the stated exception.

Whenever \(D>1\) and \(D+1\) is free, combining it successively with \(rD\) gives \((r+1)D\) by the commutator rule.

## The smallest compatible subbundle

Assume \(1<D<\infty\) and \(D+1\) free. The argument works also for an exponent \(\lambda=d/N\), \(p\nmid N\), on the coefficient space, taking an \(N\)-th root of the derivative factor up to scalar. Indeed principal units have unique \(N\)-th roots, and scalar ambiguities do not affect subspaces. Put \(e=Dp^{v_p(d)}\), allowing infinity. If \(e\ge q\) the constants are stable. Otherwise the span of \(z^{je}\) for \(0\le j<q/e\) is stable, since \(g(z)^e\) and \(g'(z)^\lambda\) involve only powers of \(z^e\). For the derivative assertion use smoothness of the centred group and the factorization of \(K_q\).

Choose a lift of \(z+z^{D+1}\) to \(H_\infty\). It has no quadratic term and \(f'^\lambda=1+c z^e+\cdots\) with \(c\ne0\). Thus \(f(z)^{je}=z^{je}+O(z^{(j+2)e})\). Acting on \(z^{je}\) gives a nonzero coefficient at \((j+1)e\) whenever in range. Scaling isolates the new monomial. Every nonzero stable subspace contains \(1\) by translation, so the indicated span is the smallest. Its dimension gives the claimed rank.

## Projective common covers

In a finite connected diagram of common covers, every infinite orbit meets each vertex densely by finiteness of the legs and connectedness. One projective vertex \(V\) of genus different from one ensures that \([\omega]\) is non-torsion and \(h\le v_p(2g(V)-2)\) by degree. On every projective vertex \(W\) we obtain \(D\mid 2g(W)-2\).

For a single clumpless projective common cover the compatible lines are the [invariant line bundles of Krishnamoorthy, Definition 8.1](https://msp.org/ant/2018/12-5/ant-v12-n5-p05-p.pdf#page=31). The genus restriction is automatic. By [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1D) the three genera are all zero, all one or all at least two. In genus zero the legs are isomorphisms. In genus one choose origins making both legs isogenies. Each orbit on the source lies in a coset of the sum of their two finite kernels. Both cases give finite orbits.

The distinction for diagrams matters. The self-arrow \([p+1]\) on an elliptic curve is finite étale with infinite inverse orbits and preserves an invariant differential. Conversely the affine automorphisms of \(\mathbf A^1\) act transitively on nonzero tangent vectors. Their affine frames give \(H_n=\mathbf G_m\) at every order and \(h=\infty\).
