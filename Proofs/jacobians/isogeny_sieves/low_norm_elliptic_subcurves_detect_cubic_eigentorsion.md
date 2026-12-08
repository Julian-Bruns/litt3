# Proof by Eisenstein norms and elliptic Frobenius

## The two cyclic cubic levels

Write \(G=x^5-x\). For monic \(u\) of degree two and \(r\) of degree three satisfying \(r^2-u^3=\lambda G\) with \(\lambda\ne0\), choose \(a\) with \(a^2\lambda=1\). If \(u\) has no common root with \(G\), the function \(y-ar(x)\) on Bolza has divisor three times the degree-zero class supported on the chosen lifts of the two roots of \(u\), minus twice infinity inside the tripling. This follows from \((ar)^2-y^2=a^2u^3\) and the pole of order six at infinity. The class is nonzero if the divisor of the two points is not hyperelliptic-canonical. Its order-three line defines an étale cubic.

Choose \(b^2=2\). The distinct-root pair is
\[
u=x^2+3,\qquad r=x^3+bx^2+x-b,\qquad \lambda=2b .
\]
The rule \(x\mapsto -x\), with monic normalization for \(r\), replaces \(b\) by \(-b\). The two classes up to inversion are distinct: on the roots \(x=\pm b\), the ordinates \(ar(x)\) differ between the two constructions by opposite signs, as \(a\) changes by a factor with square \(-1\). The automorphisms of \(B\) act transitively on the ten conjugate pairs in \(\mathbf F_{25}\setminus\mathbf F_5\), and therefore these give twenty distinct cyclic covers in one orbit.

For each of the four \(\beta\) with \(\beta^4=-1\), take \(r_0=\beta+c\) with \(c\in\mathbf F_5\), and put \(w=x-r_0\). Then
\[
u=w^2,\qquad r=w^3+\beta w^2-\beta^2w/2+\beta^3/2,\qquad \lambda=2\beta
\]
gives the same identity, using \(r_0^5-r_0=3\beta\). These twenty distinct abscissas give twenty more classes up to inversion, now represented by a doubled non-Weierstrass point. They are in one orbit by transitivity on \(\mathbf F_{25}\setminus\mathbf F_5\). Both transitivity statements follow from the order-six stabilizer of a nonrational point for \(\operatorname{PGL}_2(\mathbf F_5)\). This accounts for all forty lines in \(J(B)[3]\).

In each model the hyperelliptic involution lifts and inverts the cubic deck action. The quotient by a lift of that involution is the elliptic plane cubic
\[
E:\quad \nu^3-3u(x)\nu-2r(x)=0.
\]
Indeed the Kummer cube root of \(y+ar\) and its conjugate have product \(a^{2/3}u\); after dividing their sum by \(a^{1/3}\) one obtains the equation. The cubic cover of the \(x\)-line has six order-two branch permutations, coming from the six hyperelliptic marks. Its Galois closure is geometrically \(S_3\) and remains \(S_3\) over the \(\mathbf F_{25}\)-model given by the cubic, so the deck maps and quotients used here are defined over \(\mathbf F_{25}\). Riemann–Hurwitz gives genus one. The Jacobian of the \(S_3\)-cover is isogenous to \(JB\times E^2\) by the rational isotypic decomposition, or by the independent pullbacks from the quadratic quotient and two different reflection quotients. The point count on the displayed cubics gives \(27\) points for the distinct-root model and \(36\) for the repeated-root model over \(\mathbf F_{25}\). These give the asserted Frobenius polynomials and ranks.

## One elliptic test point

Use the distinct-root model from now on. Write \(f:W\to E\) for the double quotient. If \(H\) is the line at infinity on the plane cubic, \(W/E\) is obtained from the square root of the section \(k=\nu^2-4u\) of \(\mathcal O_E(2H)\). Indeed
\[
(\nu^2-u)^2(\nu^2-4u)=4(r^2-u^3)=4\lambda G .
\]
There are six ramification points for \(W/E\), one over each hyperelliptic mark. Thus this section has six simple zeros, and the negative coefficient line of \(f_*\mathcal O_W\) is \(\mathcal O_E(-H)\).

Let \(O=[2:1:0]\) and \(P=[-1:1:0]\) in \([\nu:x:1]\) coordinates on the cubic, so \(H=O+2P\). The exact function-field replay checks that \(P-O\) has order three and gives a basis of \(H^0(E,\mathcal O_E(H+5(O-P)))\). For this twist the invariant sector has no \(H^1\). The dual test in the other sector is injectivity of Cartier on the three sections after multiplication by \(k^2\), using the plane cubic differential \(dx/(3(\nu^2-u))\). The replay verifies rank three. In detail the \(x\)-separating field basis \((1,\nu^5,\nu^{10})\) over \(k(x)\) expresses the rational coefficients of these differentials. In each of the three coordinates, four ordinary \(x\)-derivatives extract the residue-four coefficient for Cartier, up to a nonzero factor. Clearing denominators and taking coefficient rank certifies the test over \(k\). Hence \(f^*(P-O)\) misses Raynaud theta.

## The order-dependent elliptic graph

Use additive notation for the character lines. The map
\[
E^2\longrightarrow J(W),\qquad (P_1,P_2)\longmapsto f^*P_1+\sigma^*f^*P_2
\]
is an isogeny onto the cubic Prym. Its induced polarization has Gram matrix \(\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\). The diagonal terms are two by norm. The off-diagonal endomorphism \(f_*\sigma^*f^*\) is self-adjoint by the reflection conjugating \(\sigma\) to \(\sigma^{-1}\), hence an integer scalar. The relation \(1+\sigma^*+(\sigma^*)^2=0\) on the image of \(f^*\) follows by the full \(S_3\) norm to the rational \(x\)-line, so this scalar is \(-1\). The matrix in these coordinates for \(\sigma^*\) is \((p,q)\mapsto(-q,p-q)\). For orders prime to three the map is an isomorphism on Prym torsion, by the polarization determinant.

Let \(\zeta^2+\zeta+1=0\) in the Eisenstein integers. The kernel of the surjection \(\mathbf Z[\zeta]\to\mathbf Z/N\) sending \(\zeta\) to \(\lambda^{-1}\) is a principal ideal of norm \(N\). Choose its generator \(p+q\zeta\), of norm \(p^2-pq+q^2=N\). At each prime of \(N\) it is a unit at the conjugate prime of \(\mathbf Z[\zeta]\), so \(p,q\) are not both divisible by that prime. Its congruence gives \(q=-\lambda p\bmod N\), hence \(p\) is invertible modulo \(N\). Therefore the full \(\lambda\)-eigenspace on \(N\)-torsion is realized by the image of \(E[N]\) under
\[
j=p f^*+q\sigma^*f^* .
\]
This follows from the matrix of \(\sigma^*\). An eigenpoint lies in the Prym because the norm \(1+\sigma^*+(\sigma^*)^2\) kills it and its order is prime to three.

The degree on \(E\) of the pulled-back principal polarization is \(2N\) by the Gram matrix. The pullback \(j^*\Theta_W\) is proper. In fact \(N\not\equiv0\bmod3\), so \(p+q\ne0\bmod3\) by the norm. Modulo three the pair \((p,q)\) is a sign times one of \((1,0),(0,1),(1,1)\). On the test point \(P-O\) from above, these three pairs give deck conjugates of \(f^*(P-O)\) up to sign, using \(1+\sigma^*+(\sigma^*)^2=0\). Raynaud theta is deck-invariant and symmetric, so the test point is outside the pullback. The effective pullback divisor therefore has degree \(8N\).

The map \(j\) is defined over \(\mathbf F_{25}\) and injective on the relevant torsion. For a prime power \(\ell^e\mid N\) and a point of exact order \(\ell^e\) on \(E\), that point and its Frobenius image are a basis of \(E[\ell^e]\) over \(\mathbf Z/\ell^e\). Reduction modulo \(\ell\) proves this by irreducibility of the characteristic polynomial, followed by Nakayama. The Frobenius orbit thus has length the order of the polynomial variable in the stated quadratic algebra, taking the least common multiple over the prime powers. If the length exceeds \(8N\), this orbit cannot lie in the pullback divisor. When \(N=61^e\), the order modulo \(61\) is \(930\) and modulo \(61^2\) the exact identity is \(T^{930}-1=61(56+32T)\). The factor in parentheses is a unit modulo \(61\) by irreducibility. The binomial lifting identity gives length \(930\cdot61^{e-1}>8\cdot61^e\).

## The actual second leg

Pull any proposed second étale map up to the Galois closure \(T\to B\), so both actual maps start on \(T\). The tame nontrivial characters of the abelian kernel belong to the tested eigenspaces, and all miss Raynaud theta. Their cohomology still has zero Cartier kernel after the abelian wild part, by the trivial-quotient filtration of its pushforward. Hence the Prym discarded by quotienting out the full tame part of \(A\) is ordinary. Since a Roquette Jacobian has \(5\)-rank zero, [isogeny descent](../../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md) descends its second map, still étale, to that quotient. The first leg to Bolza remains étale of degree three times a power of five. Riemann–Hurwitz requires this degree to be a multiple of \((5^r-3)/2>1\), which is prime to three and five. This is impossible.
