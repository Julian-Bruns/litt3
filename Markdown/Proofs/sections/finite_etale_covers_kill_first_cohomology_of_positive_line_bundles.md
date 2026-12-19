# Proof by moving the sheets above one point

[Statement](../../Theorems/sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). We first construct a single cover on which every class of \(H^1(X,\mathcal O_X)\) can be represented by simple principal parts over **any one point**.

## Trivializing infinitesimal Prym classes

Take a connected cyclic étale \(u:U\to X\) of prime degree \(\ell>2g-1,\ \ell\ne p\), with ordinary Prym \(P=\ker(\operatorname{Nm}_u)^0\). Such covers exist for every sufficiently large prime by Raynaud's theorem, recalled in [Ozman–Pries, Theorem 8.2(1)](https://www.intlpress.com/site/pub/files/_fulltext/journals/ajm/2019/0023/0003/AJM-2019-0023-0003-a005.pdf#page=19).

Choose \(p^n>2g-1\). There is one connected abelian étale \(p\)-cover \(w:V\to U\) killing every deformation of the trivial line in \(P\) over \(k[t]/t^{r+1}\), \(1\le r\le2g-1\). Indeed take the map \(U\to P^\vee\) induced by the dual of \(P\hookrightarrow\operatorname{Pic}^0 U\) and the Abel map. Its pullback on degree-zero Picard varieties is the inclusion. Pull back the \(n\)-fold Verschiebung
\[
 (P^\vee)^{(n)}\longrightarrow P^\vee
\]
and take a connected component. This is étale by ordinariness, with deck group a subgroup of the kernel and exponent dividing \(p^n\). On Picard varieties the dual is relative Frobenius to exponent \(n\), which kills these infinitesimal points because \(t^{p^n}=0\). Over the local Artin base triviality in the Picard functor implies triviality of the line bundle.

## Principal parts of arbitrary order from moving simple points

Fix \(x\in X(k)\), a parameter \(z\) and \(1\le r\le2g-1\). Work over \(R=k[t]/t^{r+1}\). Starting with \(D=u^*x\), move \(r\) distinct points of \(D\) to the sections
\[
 z=\zeta t,\qquad \zeta^r=1
\]
using all roots **with multiplicities** on separate sheets. Leave the other points fixed. This defines an effective relative divisor \(D_t\) since \(u\) is étale. Put \(\mathcal A=\mathcal O_U(D_t-D)\) over \(R\). Its norm is represented near \(x\), up to the convention for transition functions, by
\[
 \frac{z^r-t^r}{z^r}=1-t^r z^{-r}.
\]
This identity also holds when \(p\mid r\). Thus the norm is trivial modulo \(t^r\) and its last coefficient in \(H^1(X,\mathcal O_X)\) is, up to sign, the principal-part class \([z^{-r}]\).

In the formal Jacobian take the unique \(\ell\)-th root \(\mathcal B\) of this norm reducing to the identity. Its last coefficient is \(\pm[z^{-r}]/\ell\). Since \(\operatorname{Nm}_u u^*=[\ell]\), the class \(\mathcal A\otimes u^*\mathcal B^{-1}\) lies in the formal Prym and dies on \(V\). Write \(v=uw\). Consequently
\[
 \mathcal O_V(w^*D_t)\simeq\mathcal O_V(v^*x)\otimes v^*\mathcal B .
\]

The section on the left cutting out \(w^*D_t\) specializes to the section cutting out \(v^*x\), up to a nonzero scalar. On the right the line is constant modulo \(t^r\). For a section to lift to \(R\), the product of its special fibre with the last coefficient of \(v^*\mathcal B\) must vanish in \(H^1(V,\mathcal O_V(v^*x))\). Indeed in transition functions \(1+t^r b_{ij}\) the term at \(t^r\) contributes only \(b_{ij}\) times the constant term of the section. Hence \(v^*[z^{-r}]\) dies upon allowing simple poles over \(x\).

The classes with \(1\le r\le2g-1\) span \(H^1(X,\mathcal O_X)\) by duality or \(H^1(\mathcal O_X((2g-1)x))=0\). The cover did not depend on \(x\) or \(r\). For \(D>0\) use any \(x\) in its support and the surjection \(H^1(\mathcal O_X)\to H^1(\mathcal O_X(D))\).

## One cover generating all positive lines

Work on a connected finite étale level \(C\) of genus \(h\) prime to \(2p\). The next subsection constructs such a level with the required prime avoidance.

Embed \(C\) by an Abel map \(i\) into its Jacobian \(J\) and take a symmetric theta line \(H\). The standard Abel–Jacobi identities give \(\deg i^*H=h\) and \(i^*:\operatorname{Pic}^0 J\to\operatorname{Pic}^0 C\) an isomorphism. Choose a line \(A\) of degree one with \(A^h=i^*H\), possible by divisibility. Take a connected component \(W\) of the pullback of \([h]:J\to J\), with maps \(\pi:W\to C,\ j:W\to J\). It is finite étale over \(C\). Since \([h]^*H=H^{h^2}\), the line
\[
                     \pi^*A\otimes j^*H^{-h}
\]
has order dividing \(h\). Kill it by one fixed cyclic étale cover. Every positive line on \(C\) can be written \(A^d\otimes i^*P\) with \(d>0,\ P\in\operatorname{Pic}^0 J\). Its pullback is now pulled back from \(H^{hd}\otimes[h]^*P\) on \(J\). This is generated because it is a translate of a theta power of exponent at least two. This proves uniform generation, also for all positive lines pulled up from \(X\).

**Lifting symmetries.** The two Jacobian steps together are Galois over any base over which \(C\) is Galois. Indeed write \(T=\pi^*A\otimes j^*H^{-h}\). Each automorphism \(s\) of \(C\) lifts to \(W\) by the induced group automorphism on \(J\) followed by a translation lifting the change of Abel base point under \([h]\). Adjust by \(J[h]\) to preserve the chosen component. This also accounts for all deck translations of \(W/C\).

Write \(f\) for a lift, \(u\) for the group automorphism of \(J\) and \(a\) for the translating point, so
\[
 jf=(t_a u)j,\qquad is=(t_{ha} u)i.
\]
Put \(R=(t_a u)^*H\otimes H^{-1}\in\operatorname{Pic}^0 J\). Since \(u\) preserves the principal polarization and \(H\) is symmetric, \(u^*H\otimes H^{-1}\) has order dividing two. As \(h\) is odd, the theorem of the square gives
\[
 R^h=(t_{ha}u)^*H\otimes H^{-1},\qquad
 (i^*R)^h=(s^*A\otimes A^{-1})^h .
\]
Now \(\pi^*\) kills all \(h\)-torsion in \(\operatorname{Pic}^0 C\) since \(i\pi=[h]j\). Hence \(\pi^*(s^*A\otimes A^{-1})=j^*R^h\), exactly \(f^*T=T\) in the Picard group. Thus \(f\) lifts through the cyclic cover trivializing \(T\) of its exact order, since a scalar discrepancy in the power trivialization has a root in \(k\). This proves the Galois assertion.

Follow this fixed cover by the one for all nonzero effective divisors on its source. This kills the first cohomology maps simultaneously for all positive lines. For interpolation apply this to \(L(-Z)\) and use the restriction sequence.

## Avoiding prescribed quotients

Enlarge \(S\) to contain \(2\) and \(p\). We can make the uniform cover Galois and solvable with abelianization of order prime to \(S\). We describe the construction also when starting at a Galois intermediate level \(Y\to X\) with this property, in order to allow iteration. All additional covers are closed under conjugation over \(X\). An abelian step of order prime to \(S\) adds at most one to the derived length and preserves the property, since the relative Galois group embeds in a product of the conjugate groups.

Two other steps can be taken together. Start over \(Y\) with a large cyclic prime cover \(U\) of degree \(\ell\notin S\) with ordinary Prym. Then use an abelian cover of \(U\) on whose group the norm \(1+\sigma+\cdots+\sigma^{\ell-1}\) of the cyclic action vanishes. The cover is to be stable under this action and the group has order supported in \(S\). The Verschiebung cover above satisfies this condition. Indeed the Abel map into the dual Prym is equivariant up to translations, which lift under Verschiebung. The kernel action comes from the dual Prym on which the norm is zero. The same holds for the subgroup on one connected component, since a lift can be adjusted by translation to preserve the component.

After adjoining all conjugates, the first step has elementary abelian \(\ell\)-group \(T\) over \(Y\). The second group embeds \(T\)-equivariantly in the product of the conjugate abelian groups. On each coordinate \(T\) acts through the corresponding cyclic quotient, and its norm is zero. A homomorphism from the composite Galois group over \(Y\) to \(C_r\), \(r\in S\), must kill this second group, since the norm acts on the target by the unit \(|T|\). It kills \(T\) as well. This proves the assertion, adding at most two to the derived length.

To implement the genus adjustment use such a pair of steps. For each \(r\in S\), take the elementary abelian cover of \(U\) given by the kernel of the norm on \(H^1_{\rm ét}(U,\mathbf F_r)\), and take their product. These spaces are nonzero by the genus formula for \(r\ne p\) and ordinariness of the Prym for \(r=p\). Invariants are precisely the pullbacks from \(Y\) by averaging. Duality of characters gives the required norm condition on the groups. On the resulting Galois level the genus \(h\) is one modulo every prime in \(S\). The two steps involving \([h]\) and the residual \(h\)-torsion line therefore have orders prime to \(S\). Finish by the cyclic and Verschiebung steps for effective divisors. This proves the bound of six steps.

Every nontrivial common quotient with a solvable group has a cyclic quotient of prime order. Thus the uniform cover is disjoint from any prescribed finite Galois cover by including in \(S\) the primes dividing the abelianization of its group.

## Making a positive line effective with prime avoidance

Fix a positive line \(L\) of degree \(d\) over \(\overline{\mathbf F}_p\). The image of \(X^d\to J\) taking a tuple with sum \(D\) to \(\mathcal O(D)L^{-1}\) generates by differences since one entry may vary freely. By [prescribing primary components](../../Theorems/sections/prescribing_primary_components_on_subvarieties_of_abelian_varieties.md), choose \(D\) reduced, avoiding any prescribed finite set of points, with the twist of order prime to any given finite set of primes including \(p\). Indeed the good tuples form a dense open with constructible dense image. Choose two such divisors for each line in the list, avoiding the earlier supports and the primes in all earlier orders at each step. The twists generate a cyclic group. After trivializing it by a connected cyclic étale cover, the two sections for each line have no common zero.

## Other degrees and jets

If a line stays without sections on every étale level, triviality of a pulled-back extension of \(\mathcal O\) by it gives a unique splitting upstairs. Passing to a Galois closure this splitting descends, proving injectivity. This covers negative degree and degree zero except for prime-to-\(p\) torsion, since a trivialization in degree zero on a Galois cover gives a character into \(k^\times\).

For the trivial line, a class dying on a connected finite étale Galois cover comes from group cohomology in degree one with coefficients in \(k\), by descent of splittings. It thus lies in the \(k\)-span of classes of \(\mathbf F_p\)-torsors. Conversely these classes die on finite étale covers, and their span is the Frobenius-stable part by Artin–Schreier and semilinear algebra. Common refinements give the asserted degree-zero criterion.

For jets kill \(H^1(X,L(-Z))\) under pullback and apply the boundary map of the restriction sequence. For points in the inverse limit first choose a finite level separating them and of sufficiently large degree to make the pulled-back line degree exceed the total prescribed length. Such levels exist by taking further cyclic prime-to-\(p\) étale covers.
