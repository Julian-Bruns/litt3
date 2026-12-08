# Proof of the Bolza theta computation and the span exclusion

## Identify the theta divisor

Write \(f=x^5-x\), \(W=\infty\), and \(F:B\to B^{(1)}\) for relative Frobenius. The bundle of locally exact differentials is the kernel of the relative Cartier map on \(F_*\Omega^1_B\). Its [Raynaud theta divisor has class four times the principal polarization](https://arxiv.org/abs/0712.2046).

Take a finite non-Weierstrass point \(P\) with \(x(P)=r\). In the \(x\)-coordinate at \(P\), write \(u=(x-r)^2\) and choose \(v\in k[x]\) of degree at most one with \(y\equiv v(x)\bmod u\). Put \(U(T)=T^2-sT+t\) and \(V(T)\) for the polynomials obtained by raising the coefficients of \(u,v\) to the fifth power. Then \(t=-s^2\), \(U(x^5)=u(x)^5\), and \(y^5\equiv V(x^5)\bmod u^5\) at \(P\).

Choose \(A(T)\equiv(s+2T)V(T)\bmod U\) with degree at most one, and put \(a(x)=A(x^5)+xV(x^5)\). In the expansion of \(af^2\) by powers \(1,x,\dots,x^4\) over \(k[x^5]\), the coefficient of \(x^4\) is zero, and the other four coefficients, in \(T=x^5\), are
\[
T^2A,\quad T^2 V-2TA,\quad A-2TV,\quad V.
\]
Modulo \(U\) these are all scalar multiples of \(V\). For the second expression the multiplier is \(2(T^2-sT)\). In the first expression the coefficient of \(T\) in the reduced multiplier is \(3(s^2+t)=0\). Thus there is \(b(x)\) of degree at most three such that \(af^2+by^5\equiv0\bmod u^5\) at \(P\).

The differential \((a+by)\,dx/y\) is nonzero and regular off \(W\). It has pole order at most ten at \(W\) and vanishes to order at least ten at \(P\). The zero coefficient of \(x^4\) shows Cartier kills \(af^2\,dx\), hence \(a\,dx/y\) since \(y^4=f^2\). Cartier also kills \(b\,dx\). By projection formula the resulting section puts \(\mathcal O_{B^{(1)}}(2W^{(1)}-2P^{(1)})\) in Raynaud theta. The image \(C\) is symmetric by the hyperelliptic pencil, so \([2]C\) is contained in the divisor.

The curve \(C\) has trivial translation stabilizer, since its line bundle is a principal polarization. Thus \([2]|_C\) is generically one-to-one, by comparing the finitely many translates by nonzero two-torsion. It is separable since \([2]\) is étale. Its image has class \(4[C]\) by multiplication pushforward on the abelian surface. Equality of classes with Raynaud theta proves that \(D=[2]C\) is the whole divisor, reduced. The same translate argument gives a trivial translation stabilizer for \(D\). Indeed, lift a translation of \(D\) through \([2]\) and take the inverse image of \(D\), the union of the two-torsion translates of \(C\).

The normalization \(C\to D\) has six points over zero, one from each Weierstrass point. They give smooth branches since \([2]\) is étale. This gives multiplicity six and a singularity of genus defect at least \(\binom{6}{2}\). Adjunction gives \(p_a(D)=1+D^2/2=17\), so the total genus defect from normalization is \(17-2=15\). Thus the branches have pairwise intersection multiplicity one, and the origin is the only singularity.

## Frobenius and torsion

For \(q=5^r\), the curve \(y^2=x^q-x\) has \(q+1\) points over \(\mathbf F_{q^2}\). For \(x\notin\mathbf F_q\), the value \(z=x^q-x\) satisfies \(z^{q-1}=-1\), so it is a nonsquare because \((q+1)/2\) is odd. The \(q\) affine zeros and infinity attain the lower Weil bound. The \(q^2\)-power Frobenius on the Jacobian is therefore \([q]\). Indeed, equality gives all eigenvalues \(q\), and Frobenius lies in the centre of the semisimple rational endomorphism algebra over the field of definition. In particular \(R_{125}\) has genus \(62\) and \(5\)-rank zero. On \(J\), \([5]\) preserves \(C\) and \(D\) on geometric points, since both curves are defined over \(\mathbf F_5\).

If \(z\in C\) and \([3]z\in C\), then \([2]z=0\). Write \(z=[P-W]\), \([3]z=[Q-W]\). The equivalence \(3P\sim Q+2W\) makes \(Q\) a point of \(3P\), since the systems \(|Q+2W|\) and \(Q+|2W|\) coincide by Riemann–Roch. Then \(Q=P\) and \(2P\sim2W\), so \(P\) is Weierstrass. For \(x=[2]z\in D\cap J[n]\), one has \([2n]z=0\). The congruence \(5^j\equiv\pm3\pmod{2n}\) then gives \([3]z\in C\), using Frobenius and the symmetry of \(C\). Here \(5^3=125\equiv3\pmod{122}\), and \(5^{18}\equiv-3\pmod{244}\).

For \(q=5^r\), set \(d=(q-3)/2\). If \(x=[2]z\in D\) with \([d]x=b\), then
\[
[q]z=[3]z+b\in C.
\]
Hence \([3]z\in [3]C\cap(C-b)\). The two curves have different numerical classes, and their intersection number is \(9[C]^2=18\). Distinct \(x\) in the fibre have distinct \([3]x=[2]([3]z)\), since their differences are killed by \(d\) and \(3\nmid d\). This proves the claimed bound for every fibre.

The congruence with \(-3\) excludes nonzero \(J[4]\) from \(D\). If \(x\in D\cap J[244]\), then \([61]x\in J[4]\) is fixed by \([5]\). A nonzero \(61\)-component would give a \(30\)-point orbit in that single fibre, since \(\operatorname{ord}_{61}(5)=30\). This exceeds \(18\), so \(x\) has order dividing four and is zero.

## Defect of abelian covers

The tame character decomposition of \(H^1(V,\mathcal O_V)\) has \(H^1(B,L)\) for each character line bundle \(L\in M\). For nontrivial \(L\) this space has dimension one. Frobenius sends it to the \(L^5\) component and is zero precisely on the characters in Raynaud theta, by the exact differential sequence and \(H^0(B,L)=H^0(B,L^5)=0\). The Frobenius twist in this criterion preserves \(D\) because \(D\) is defined over \(\mathbf F_5\). The subset \(D\cap M\) is stable under \(L\mapsto L^5\), which on geometric points equals the \(25\)-power Frobenius of \(J\). It follows that the nonzero arrows between character lines give an invertible semilinear map, and all other arrows are zero. The trivial component is two-dimensional and has Frobenius zero, as one sees by Cartier on \(dx/y,x\,dx/y\). This proves \(a(V)=\delta(V)=1+\#(D\cap M)\).

Put \(N=\#(D\cap M)\). Count the \(N(N-1)\) ordered differences in \(M\setminus\{0\}\). For each \(b\ne0\) the translate intersection \(D\cap(D+b)\) is proper of length \(32\). If \(b\in D\), the intersections at \(0\) and \(b\) have multiplicity at least six each by symmetry and the multiplicity at zero. The number of ordered differences equal to such a \(b\) is at most \(32-10\). Consequently
\[
(N+10)(N-1)\le32(m-1).
\]

For use in the span, suppose \(61\mid m\). We show \(\delta(V)/m<31/122\). If \(m\ge488\) and \(\delta(V)\ge (31/122)m\), then \(\delta(V)+9\ge133\) and \(\delta(V)-2\ge m/4\). Their product would exceed \(32(m-1)\).

In the remaining case \(m=61r\) with \(r\in\{1,2,3,4,6,7\}\). Split \(M\) into its cyclic \(61\)-part and a subgroup of order \(r\). On each fibre of \([61]|_M\), the prime-to-\(61\) coordinate is constant. Its period under multiplication by five is \(j\in\{1,2,6\}\). The order of five modulo \(61\) is \(30\), so the points of the fibre with nonzero \(61\)-coordinate in \(D\cap M\) occur in orbits of size \(30/j\in\{30,15,5\}\) under multiplication by \(5^j\). There are at most \(18\) points in the fibre by the preceding intersection bound, so at most \(15\) with nonzero \(61\)-coordinate and at most one more. The zero fibre contributes only the origin. Hence \(\delta(V)\le2+16(r-1)<(31/2)r\), as required.

For general \(d=(q-3)/2\), if \(d\mid m\), then \(M[d]\) has order at least \(d\), by the elementary divisors of each primary subgroup. The zero fibre on \(D\cap M\) has one point by \(q\equiv3\bmod 2d\), and each remaining fibre has at most \(18\). Thus
\[
\delta(V)\le 2+18\bigl(m/|M[d]|-1\bigr)<18m/d.
\]

## Compare the two étale legs

Use the [modular permutation formulas](../../../Theorems/cartier_and_spin/permutation_factors_bound_p_rank_on_etale_spans.md). Let \(T\to B\) be the first leg's geometric Galois closure with group \(P\rtimes Q\), \(P\) a \(5\)-group and \(Q\) abelian of order prime to five. Write \(Z=T/H\) and \(W_B=T/P\). For the complement \(Q\) acting on the coset fibre, let \(Q_s\) be the stabilizer of one \(s\) in each orbit. Then
\[
\delta(Z)=\sum_s \delta(W_B/Q_s),\qquad
\deg(Z/B)=\sum_s [Q:Q_s].
\]
Every \(Q_s\) lies in the image \(\overline H\subset Q\) of \(H\), since that image is invariant under conjugation by abelian \(Q\). Thus each orbit degree is divisible by \([Q:\overline H]\). This index is the prime-to-five part of \(\deg(Z/B)\) by the index formula for \(PH\). It is divisible by \(61\) because the two actual étale legs give \(\deg(Z/B)=61\deg(Z/R_{125})\). Each \(W_B/Q_s\to B\) is abelian étale, so the bound just proved gives \(\delta(Z)<(31/122)\deg(Z/B)\).

On the Roquette side the trivial composition multiplicity is at least \(\deg(Z/R_{125})/4\) by the orbit bound for its complement. Since \(\delta(R_{125})=62\), this gives \(\delta(Z)\ge (62/4)\deg(Z/R_{125})=(31/122)\deg(Z/B)\), a contradiction.

For general \(q\), use \(\deg(Z/B)=d\deg(Z/R_q)\) and \(5\nmid d\). Every Bolza-side orbit degree is divisible by \(d\), which yields \(\delta(Z)<18\deg(Z/R_q)\). The Roquette-side lower bound is \((q-1)\deg(Z/R_q)/(2|Q_Y|)\), since the same point count gives \(5\)-rank zero. This contradicts the strict upper bound when \(|Q_Y|\le (q-1)/36\).

Finally, on a tame abelian Bolza source the Cartier operator kills its whole nilpotent part because \(a(V)=\delta(V)\). Pullback of regular differentials along an étale map is Cartier-equivariant and injective. Hence any second endpoint \(Y\) has the same property. On \(R_q\) for \(r\ge2\), Cartier sends \(x^2\,dx/y\) to \(dx/y\) and sends \(dx/y\) to zero. This follows from \((x^q-x)^2=x^{2q}-2x^{q+1}+x^2\) by the residue-four rule in the separating coordinate \(x\). Thus \(a(R_q)<\delta(R_q)\), ruling out these second legs independently of their monodromy.
