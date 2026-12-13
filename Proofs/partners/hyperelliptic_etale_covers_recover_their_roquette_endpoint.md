# A pole bound for coefficients over the field of \(p\)-th powers

Write \(m=(p-1)/2,\ v=q/p,\ b=(q-3)/2,\ \eta=dx/y\). On \(R_q\),
\(\operatorname{div}(\eta)=b\,x^*(\infty)\). Consider a finite étale map \(C\to R_q\), and regard \(x,y,\eta\) as pulled back. For a regular Cartier-killed form \(\omega\) on \(C\), write \(\omega=H\eta\). Suppose \(H,x\) belong to an intermediate curve field \(k(D)\subset k(C)\), and write \(d=\deg(x:D\to\mathbf P^1)\). The map \(x\) on \(D\) is separating, has indices one or two, and can ramify only over the original finite subline. On \(D\) the poles of \(H\) are bounded by \(b\,x^*(\infty)\). This follows by pulling both divisors to \(C\): its map to \(R_q\) is étale.

Use \(x\) as a separating variable on \(D\) to write
\[
 H=\sum_{i=0}^{p-1} h_i^p x^i .
\]
At a point above a finite \(c\), use \(x-c\) in place of \(x\). The coefficient vectors differ by an invertible constant matrix. The summand valuations \(p\operatorname{ord}(\widetilde h_i)+ie\), where \(e\) is the local index, are distinct modulo \(p\). Since \(H\) is regular, each coefficient is regular at \(e=1\) and has at most a simple pole at \(e=2\). At a pole of \(x\), the same distinct-residue argument gives \(\operatorname{ord}(h_i)\ge-\lfloor(b-i)e/p\rfloor\). Since \(v\) is odd and \(e\le2\), \(\lfloor be/p\rfloor=e(v-1)/2\). Consequently all \(h_i\) have poles bounded by
\[
 L=\tfrac{v-1}{2}x^*(\infty)+\operatorname{Ram}_{\mathrm{finite}}(x),\qquad
 \deg L\le\tfrac{v-1}{2}d+2g(D)-2+2d.
\]

Now write \(\omega=H(x^q-x)^m\,dx/y^p\). In the Cartier formula the coefficient with \(x\)-exponent \(p-1\bmod p\) must vanish. Taking its \(p\)-th root yields
\[
 \sum_{j=0}^m(-1)^j\binom mj x^{v(m-j)}h_{p-1-j}=0.
\]
All displayed binomial coefficients are units. Whenever \(\deg L<vd\), the term with highest power of \(x^v\) in any nonzero such relation would force its coefficient, as a section of \(\mathcal O_D(L)\), to vanish along \(v\,x^*(\infty)\). Indeed divide the relation by its highest power of \(x^v\) and use the regular local trivialization of \(\mathcal O_D(L)\) at each pole. This contradicts the degree bound. Thus \(h_m=\cdots=h_{p-1}=0\), and
\[
 \omega\in P_x=\eta\cdot\langle 1,x,\dots,x^{m-1}\rangle_{k(C)^p}.
\]
In particular the sufficient bound is \(2g(D)-2<(v-3)d/2\). Conversely the \(m\) indicated basis forms on \(R_q\) are regular and Cartier-killed by the same coefficient formula, so their pullbacks always realize all of \(P_x\) in the rational span.

# Recovering the branch set without a prescribed marking

For an étale map \(C\to R_s\), with \(s\) any positive power of \(p\), write \(z,w\) for its coordinates and \(\eta_z=dz/w\). The \(m\) forms \(z^i\eta_z,\ 0\le i<m\), are likewise independent over \(k(C)^p\) and Cartier-killed. The Wronskian of this basis, regarded as a meromorphic section of the \((m+t)\)-th tensor power of the canonical bundle, is
\[
 c\,(dz)^t \eta_z^m,\qquad t=m(m-1)/2,\quad c\ne0.
\]
This follows by differentiating \(1,z,\ldots,z^{m-1}\) through order \(m-1<p\); the factorials are units. A basis change over \(k(C)^p\) multiplies it by the determinant, a \(p\)-th power. Its divisor modulo \(p\) therefore depends only on the rational plane. At the finite Weierstrass points the coefficient is \(t\), at other finite points it is zero, and at infinity it is \(-3t+m(s-3)\). The difference between this last coefficient and \(t\) is \(m(s-p)\), divisible by \(p\). Since \(p\ge5\), \(t\ne0\bmod p\). Étale pullback preserves all orders. Hence this plane recovers precisely the reduced inverse image of all \(s+1\) Weierstrass points.

Suppose an involution \(\tau\) on \(C\) has the indicated small quotient genus \(h\), and let \(D=C/\tau\). For every étale map \(C\to R_q\) of degree \(n\), its function \(x\) belongs to \(k(D)\). Otherwise \(x,k(D)\) generate \(k(C)\); the Castelnuovo–Severi bound from degrees \(2n,2\) gives
\(1+bn=g(C)\le2h+2n-1\), or \(2h-2\ge(q-7)n/2\), incompatible with the hypothesis. It follows that \(\tau(y)=\pm y\). The plus sign would make \(\tau\) a deck transformation on the étale cover of \(R_q\), hence free, giving \(2h-2=bn\), also excluded. Thus \(\tau\) induces the hyperelliptic involution. The ratio of **any** anti-invariant regular differential to \(\eta\) lies in \(k(D)\), with \(d=n\) in the coefficient bound. The rational span of the anti-invariant Cartier kernel is therefore exactly \(P_x\).

If a second étale map to \(R_s\) intertwines \(\tau\) with its hyperelliptic involution, its \(m\) basis forms lie in the same anti-invariant kernel. Their rational span has dimension \(m\) and is the same plane. By the Wronskian calculation both full Weierstrass preimages are equal. Writing \(n'\) for the second degree and using Hurwitz gives simultaneously
\[
 (q+1)n=(s+1)n',\qquad (q-3)n=(s-3)n'.
\]
Thus \(q=s,\ n=n'\). In that case the [marked pencil rigidity theorem](ramification_and_marked_fibres_recover_a_separating_pencil.md) identifies the actual fields: the two hyperelliptic pencils have equal pullback of their subline, with coefficient two, and the same different, the reduced pullback. The projectivity relating them preserves the subline and lifts through the hyperelliptic double. If \(C\) is hyperelliptic, every map to a hyperelliptic curve of positive genus at least two intertwines the two hyperelliptic involutions, by pushing forward the source degree-two pencil. All regular differentials of \(C\) are anti-invariant. This proves the unrestricted-degree hyperelliptic assertion. In the small-involution case every other map to \(R_q\), including a translate by any automorphism of \(C\), intertwines this same \(\tau\) by the Castelnuovo–Severi argument.

# Bielliptic sources and arbitrary Bolza-side Galois closures

Suppose \(C\) is bielliptic and étale over \(R_{125}\) and \(B=R_5\), with degrees \(n\) and \(61n\). Its bielliptic involution has quotient genus one. Its action on the Roquette map is hyperelliptic, and by the preceding result it cannot be hyperelliptic on the Bolza map. The [bielliptic genus-two classification](etale_genus_two_quotients_of_bielliptic_curves.md) then exhibits \(C\) as the pullback of a double cover by an étale elliptic isogeny. The intermediate map to \(B\) has degree \(k\in\{1,2,3\}\). The isogeny kernel acts faithfully on \(C\) over \(B\), with order \(61n/k\). It preserves the unique Roquette field, and the kernel of its action on that field has order dividing \(n\), since it acts freely over \(R_{125}\). The image in \(\operatorname{Aut}(R_{125})\) must therefore have order divisible by 61. This is impossible: projective automorphisms preserving the 126 branch points form \(\mathrm{PGL}_2(\mathbf F_{125})\), whose order is \(125(125^2-1)\), and the hyperelliptic kernel has order two.

For an étale Galois cover \(C\to B\), use its entire deck group of order \(61n\) in the same argument. A low-genus involution would again give one invariant Roquette field, with the same impossible divisibility. Thus \(2h-2\ge11n\) for every involution. Riemann–Hurwitz for this tame double gives at most \(122n-22n=100n\) fixed points.

Finally let \(u\) be any separating pencil of degree \(d\le31\) on an étale degree-\(n\) cover of \(R_{125}\). Put \(F_0=k(x,u)\), \(e=[k(C):F_0]\). If \(F_0\) contains \(k(R_{125})\), its smooth curve is an étale cover of \(R_{125}\) of degree \(n/e\). But \(x,u\) generate \(F_0\), so
\[
 1+61n/e\le(2n/e-1)(d/e-1)<61n/e .
\]
The last strict bound uses \(d/e\le31\) and \(2n/e\ge1\). This is impossible. Adjoining \(y\) to \(F_0\) therefore gives a quadratic subextension of \(k(C)/F_0\), so \(d\) is even. A pencil of minimum degree is separating over the algebraically closed field. The hyperelliptic exclusion now gives gonality at least four.

# Branch equations linear over \(p\)-th powers

The same argument works for a squarefree binary form of degree \(pv+1\) linear in \(X,Y\) over \(p\)-th powers. This condition is invariant under projectivities. Move a branch point to infinity. The affine equation \(y^2=P(x)\) then has \(\deg P=pv\), \(P=A(x)^p+xB(x)^p\), with \(\deg A=v,\ \deg B<v\) and \(\gcd(A,B)=1\) by squarefreeness. Thus \(A/B\) has degree \(v\), and the remaining kernel relation is
\[
 \sum_{j=0}^m\binom mj (A/B)^{m-j}h_{p-1-j}=0
\]
on the coefficient field \(k(D)\). The ratio is evaluated at \(x\), so its pole divisor on \(D\) has degree \(vd\), whether or not the ratio is separating. The proof by local trivialization applies at these poles. The bound for \(\deg L\), the Wronskian residue at infinity, and the comparisons using genus and branch count use only \(pv\) in place of \(q\). Thus they hold unchanged. For two equal branch degrees, the marked pencil rigidity theorem applies directly to the two binary forms and forces a projectivity identifying the branch sets. The square roots on the common source then differ by the prescribed rational multiplier and a sign. This proves the family assertion.

# Counting endpoint fields above a small pencil

In the final pencil argument let \(F_i\) denote a given embedded Roquette field and \(x_i\) its hyperelliptic coordinate. Put \(D_i=k(u,x_i)\), \(e_i=[k(C):D_i]\), and \(K_i=k(u)F_i=D_i(y_i)\). The argument gives \([K_i:D_i]=2\), so \(e_i\) is even. If \(d>2\) and the pencil were primitive, \(D_i\) could only be \(k(u)\) or \(k(C)\); the second is excluded, and in the first \(K_i\) supplies a proper quadratic intermediate field. This proves the primitive-pencil bound.

Suppose \(d\le12\). Put \(r=d/e_i\le6,\ n_i=2n/e_i\). The curve of \(K_i\) is étale over \(R_{125}\) of degree \(n_i\). Its involution over \(D_i\) has quotient genus at most \((n_i-1)(r-1)\), by the two generating pencils on \(D_i\). In particular \(2g(D_i)-2<11n_i\). Hence \(K_i\) determines the embedded \(F_i\) uniquely by the small-involution theorem. This bounds the number of Roquette fields on \(C\) by the number of intermediate fields of \(k(C)/k(u)\) of even degree over \(k(u)\).

For \(d\le12\) even there are at most twenty such fields. The quadratic subfields number at most \(2^{v_2(d)}-1\), by taking their elementary abelian compositum. Subfields of index two under the top number at most \(d-1\), as each gives a different involution over the pencil. Subfields of index three number at most \(\lfloor(d-1)/2\rfloor\): in the transitive Galois-closure action their size-three blocks through a fixed sheet have pairwise intersection just that sheet. Indeed an intersection of the corresponding subgroups contains its point stabilizer with index dividing three. The possibilities for degrees over the bottom are \(2\) at \(d=2\), \(2,4\) at \(d=4\), \(2,6\) at \(d=6\), \(2,4,8\) at \(d=8\), \(2,10\) at \(d=10\), and \(2,4,6,12\) at \(d=12\). The last case gives at most \(3+5+11+1=20\); the earlier cases give at most fifteen.

On a Bolza-side Galois common cover the orbit of any Roquette field under the deck group has size divisible by 61. Its stabilizer maps to \(\operatorname{Aut}(R_{125})\), of order prime to 61, with kernel of order dividing \(n\); the whole deck group has order \(61n\). This contradicts the count of twenty. Odd degrees through 13 were already excluded, proving the bound of 14.
