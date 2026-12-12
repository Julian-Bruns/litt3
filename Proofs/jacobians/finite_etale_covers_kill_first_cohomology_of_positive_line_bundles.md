# Proof by moving the sheets above one point

[Statement](../../Theorems/jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md). We first construct a single cover on which every class of \(H^1(X,\mathcal O_X)\) can be represented by simple principal parts over **any one point**.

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

The following argument works over every algebraically closed field of positive characteristic. First make the genus \(h\) prime to \(p\) if necessary. For this take a cyclic étale cover of degree \(p\), first obtaining positive \(p\)-rank if needed by a large prime étale cover with ordinary Prym as above. After the degree-\(p\) step the genus is one modulo \(p\). Call the resulting curve \(C\), allowing \(C=X\).

Embed \(C\) by an Abel map \(i\) into its Jacobian \(J\) and take a symmetric theta line \(H\). The standard Abel–Jacobi identities give \(\deg i^*H=h\) and \(i^*:\operatorname{Pic}^0 J\to\operatorname{Pic}^0 C\) an isomorphism. Choose a line \(A\) of degree one with \(A^h=i^*H\), possible by divisibility. Take a connected component \(W\) of the pullback of \([h]:J\to J\), with maps \(\pi:W\to C,\ j:W\to J\). It is finite étale over \(C\). Since \([h]^*H=H^{h^2}\), the line
\[
                     \pi^*A\otimes j^*H^{-h}
\]
has order dividing \(h\). Kill it by one fixed cyclic étale cover. Every positive line on \(C\) can be written \(A^d\otimes i^*P\) with \(d>0,\ P\in\operatorname{Pic}^0 J\). Its pullback is now pulled back from \(H^{hd}\otimes[h]^*P\) on \(J\). This is generated because it is a translate of a theta power of exponent at least two. This proves uniform generation, also for all positive lines pulled up from \(X\).

Follow this fixed cover by the one for all nonzero effective divisors on its source. This kills the first cohomology maps simultaneously for all positive lines. For interpolation apply this to \(L(-Z)\) and use the restriction sequence.

## Making a positive line effective with prime avoidance

Over the algebraic closure of a finite field we give the details allowing prime avoidance. Fix a finite set of primes including \(p\). Any line \(L\) of degree \(d>0\) can be written \(\mathcal O(D)\otimes T\) with \(D\) effective and \(T\) of order prime to this set.

Choose \(x_0\in X\) and set \(a=L(-d x_0)\in J=\operatorname{Pic}^0X\). Take a finite field of definition \(\mathbf F_q\) including the geometric \(s\)-torsion points of \(J\) for all listed primes \(s\). Write \(\Phi\) for its Frobenius. Pull back the étale Lang isogeny \(\Phi-1:J\to J\) by \(x\mapsto[x-x_0]-a\). This cover is geometrically connected. Otherwise the map lifts to a proper intermediate isogeny by quotienting out the stabilizer of a component. Translating the lift to preserve the origin at \(x_0\) would split that nontrivial isogeny by the universal property of the Jacobian.

By the Weil bound take a point \((x,b)\) of this cover over \(\mathbf F_{q^m}\) for large \(m\) avoiding the listed primes. The primary parts at each listed prime of \(J(\mathbf F_{q^m})\) are already rational over \(\mathbf F_q\). Indeed on the geometric \(s\)-power torsion of each finite exponent Frobenius acts by an element of \(s\)-power order since it is trivial modulo \(s\). Thus \((\Phi-1)b=[x-x_0]-a\) has no such primary part. Take \(D=x+(d-1)x_0\). Now kill \(T\) by its cyclic étale cover and apply the effective case there.

## Other degrees and jets

If a line stays without sections on every étale level, triviality of a pulled-back extension of \(\mathcal O\) by it gives a unique splitting upstairs. Passing to a Galois closure this splitting descends, proving injectivity. This covers negative degree and degree zero except for prime-to-\(p\) torsion, since a trivialization in degree zero on a Galois cover gives a character into \(k^\times\).

For the trivial line, a class dying on a connected finite étale Galois cover comes from group cohomology in degree one with coefficients in \(k\), by descent of splittings. It thus lies in the \(k\)-span of classes of \(\mathbf F_p\)-torsors. Conversely these classes die on finite étale covers, and their span is the Frobenius-stable part by Artin–Schreier and semilinear algebra. Common refinements give the asserted degree-zero criterion.

For jets kill \(H^1(X,L(-Z))\) under pullback and apply the boundary map of the restriction sequence. For points in the inverse limit first choose a finite level separating them and of sufficiently large degree to make the pulled-back line degree exceed the total prescribed length. Such levels exist by taking further cyclic prime-to-\(p\) étale covers.
