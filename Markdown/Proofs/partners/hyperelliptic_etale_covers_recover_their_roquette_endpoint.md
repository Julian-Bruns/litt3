# A pole bound for coefficients over the field of \(p\)-th powers

Treat both families together. Move a branch point to infinity. A squarefree binary form of degree \(pv+1\) linear over \(p\)-th powers keeps this shape under projectivities. The affine double \(X\) now has equation
\[
 y^2=A(x)^p+xB(x)^p,\qquad \deg A=v,\quad\deg B<v,\quad (A,B)=1.
\]
Indeed the root at infinity is simple and a common factor would contradict squarefreeness. For \(R_q\) take \(v=q/p,\ A=x^v,\ B=-1\).

Write \(m=(p-1)/2,\ b=(pv-3)/2,\ \eta=dx/y\), so \(\operatorname{div}(\eta)=b\,x^*(\infty)\). On an étale level \(C\to X\), write a regular Cartier-killed form as \(\omega=H\eta\). Suppose \(H,x\) belong to an intermediate field \(k(D)\subset k(C)\), with \(d=\deg(x:D\to\mathbf P^1)\). On \(D\) the poles of \(H\) are bounded by \(b\,x^*(\infty)\) by pulling back to \(C\), and the indices of \(x\) are one or two.

Use \(x\) as a separating variable on \(D\) to write
\[
 H=\sum_{i=0}^{p-1} h_i^p x^i .
\]
At a point above a finite \(c\), use \(x-c\) in place of \(x\). The coefficient vectors differ by an invertible constant matrix. The summand valuations \(p\operatorname{ord}(\widetilde h_i)+ie\), where \(e\) is the local index, are distinct modulo \(p\). Since \(H\) is regular, each coefficient is regular at \(e=1\) and has at most a simple pole at \(e=2\). At a pole of \(x\), the same distinct-residue argument gives \(\operatorname{ord}(h_i)\ge-\lfloor(b-i)e/p\rfloor\). Since \(v\) is odd and \(e\le2\), \(\lfloor be/p\rfloor=e(v-1)/2\). Consequently all \(h_i\) have poles bounded by
\[
 L=\tfrac{v-1}{2}x^*(\infty)+\operatorname{Ram}_{\mathrm{finite}}(x),\qquad
 \deg L\le\tfrac{v-1}{2}d+2g(D)-2+2d.
\]

Now write \(\omega=H(A^p+xB^p)^m\,dx/y^p\). In the Cartier formula the coefficient with \(x\)-exponent \(p-1\bmod p\) must vanish. Taking its \(p\)-th root yields
\[
 \sum_{j=0}^m\binom mj (A/B)^{m-j}h_{p-1-j}=0.
\]
All displayed binomial coefficients are units. Whenever \(\deg L<vd\), the term with highest power of \(A/B\) in any nonzero such relation would force its coefficient, as a section of \(\mathcal O_D(L)\), to vanish along the pole divisor of \(A/B\), of degree \(vd\). Indeed divide the relation by its highest power of \(A/B\) and use the regular local trivialization of \(\mathcal O_D(L)\) at each pole. This contradicts the degree bound. Thus \(h_m=\cdots=h_{p-1}=0\), and
\[
 \omega\in P_x=\eta\cdot\langle 1,x,\dots,x^{m-1}\rangle_{k(C)^p}.
\]
In particular the sufficient bound is \(2g(D)-2<(v-3)d/2\). Conversely the \(m\) indicated basis forms on \(X\) are regular and Cartier-killed by the same coefficient formula, so their pullbacks always realize all of \(P_x\) in the rational span.

## Recovering the branch set without a prescribed marking

The plane \(P_x\) detects the reduced Weierstrass pullback. Indeed the [Wronskian residue formula](wronskian_residues_force_ramification_for_shared_differential_spaces.md) gives order \(t=\binom m2\) at the finite branch points, zero at other finite points, and \(-3t+m(pv-3)\equiv t\bmod p\) at infinity, using the Wronskian \(c(dx)^t\eta^m\) with \(c\ne0\). Here \(t\ne0\bmod p\). This applies also to \(v=1\).

Suppose an involution \(\tau\) on \(C\) has the indicated small quotient genus \(h\), and let \(D=C/\tau\). For every étale map \(C\to X\) of degree \(n\), its function \(x\) belongs to \(k(D)\). Otherwise \(x,k(D)\) generate \(k(C)\); the Castelnuovo–Severi bound from degrees \(2n,2\) gives
\(1+bn=g(C)\le2h+2n-1\), or \(2h-2\ge(pv-7)n/2\), incompatible with the hypothesis. It follows that \(\tau(y)=\pm y\). The plus sign would make \(\tau\) a deck transformation on the étale cover of \(X\), hence free, giving \(2h-2=bn\), also excluded. Thus \(\tau\) induces the hyperelliptic involution. The ratio of **any** anti-invariant regular differential to \(\eta\) lies in \(k(D)\), with \(d=n\) in the coefficient bound. The rational span of the anti-invariant Cartier kernel is therefore exactly \(P_x\).

If a second map of the given type intertwines \(\tau\) with hyperelliptic inversion, its \(m\) independent forms belong to this anti-invariant kernel, hence span the same plane. Thus the two Weierstrass preimages agree. Writing \(s=pv'\), \(q=pv\) and \(n'\) for the second degree, branch count and Hurwitz give
\[
 (q+1)n=(s+1)n',\qquad (q-3)n=(s-3)n'.
\]
Thus \(q=s,\ n=n'\), and [marked pencil rigidity](ramification_and_marked_fibres_recover_a_separating_pencil.md) identifies the embedded fields. For a hyperelliptic source, pushing forward the hyperelliptic pencil shows that every map to a hyperelliptic curve of genus at least two intertwines the inversions. This proves both recovery assertions.

## Small pencils

Let \(u\) be separating of degree \(d\) with \(2(d-1)\le b\) on an étale level \(C\to R_q\) of degree \(n\). Write \(F=k(R_q)\subset k(C)\). Put \(D_0=k(u,x)\), of index \(t\) in \(k(C)\). If \(F\subset D_0\), étaleness and Castelnuovo–Severi give
\[
                1+bn/t\le(d/t-1)(2n/t-1)<1+bn/t .
\]
Thus \(D_0 F/D_0\) is quadratic. This forces \(d\) even and gives a proper intermediate field over \(k(u)\) if \(d>2\), taking \(D_0\) or \(D_0 F\).

## A free action in characteristic five

Here \(b\ge11\) is odd and coprime to \(2q(q^2-1)=|\operatorname{Aut}(R_q)|\), since \(q\equiv3\bmod b\) and \(3\nmid b\). The automorphism count uses the stabilizer of the rational subline and the two lifts of each projectivity. No group of automorphisms of \(C\) of order \(bn/k\), \(1\le k\le3\), can preserve \(F\). Indeed the kernel on \(F\) has order dividing \(n\), forcing \(b\mid k\).

On a bielliptic common source the involution gives a unique field \(F\). It cannot act by hyperelliptic inversion on the Bolza map by recovery. The [genus-two classification](etale_genus_two_quotients_of_bielliptic_curves.md) now gives just such a deck subgroup of order \(bn/k\), a contradiction.

Suppose the second leg to a genus-two curve is Galois with group \(G\) of order \(bn\). For any \(G\)-stable intermediate curve \(D\) of index \(t\) in \(C\), the different of \(C\to D\) is \(G\)-invariant. Freeness and Hurwitz give
\[
                    bn\mid t(2g_D-2).
\]
If an involution had quotient genus \(h\) with \(4h<bn\), it would be unique among its conjugates by Castelnuovo–Severi, since two distinct quotients would give \(1+bn\le4h+1\). Its quotient is therefore \(G\)-stable. The divisibility forces \(h\le1\), so recovery would make \(F\) invariant, impossible. The fixed-point estimate follows by Hurwitz.

## The orbit of a pencil

Take a pencil of minimum degree \(d\), necessarily separating and of degree at most \(2n\). Suppose \(2(d-1)\le b\). Let \(D\) now be the curve of the field generated by **all** \(G\)-translates of both \(u\) and \(x\), again of index \(t\). The [genus bound for a compositum of pencils](../sections/a_uniform_first_nongap_bound_on_prime_cyclic_covers.md#the-intermediate-curve) gives
\[
                        g_D\le(d/t-1)(2n/t-1).
\]
As above \(F\) cannot be contained, so \(t\ge2\). Consequently
\[
               t(2g_D-2)\le4n(d/t-1)-2d<bn.
\]
The divisibility forces \(g_D\le1\).

Adjoin to \(k(D)\) all the translates of \(y\), obtaining a \(G\)-stable field with smooth model \(L\). The map \(L\to R_q\) is étale since \(C\to R_q\) is. Each quadratic extension obtained by adjoining just one translate has the same branch set on \(D\), namely the branch set of \(C\to D\), since \(C\) is étale over each such double. This set is nonempty by genus. In the multiquadratic compositum every nontrivial inertia group is therefore generated by the **same** involution, negating all these square roots. Its quotient is étale over \(D\), hence has genus at most one. Recovery on \(L\) makes \(F\) invariant under \(G\), the final contradiction.
