# Proof of persistence and the explicit towers

Let \(X_n\to X\) be an unramified \(\mathbf Z_p\)-tower and \(W\to X\) a connected finite étale map. Restriction of its character \(\pi_1(X)\to\mathbf Z_p\) to \(\pi_1(W)\) has open image. The connected fibre-product components form an unramified tower over \(W\) after reindexing. Each component surjects finite étale onto the corresponding \(X_n\). Pullback of exact regular differentials is injective, so their unbounded dimensions persist on the new tower. Now given a common source \(U\) of \(X,Y\), and a tower based on a finite étale cover of \(X\), take a connected component of its base's fibre product with \(U\). This component maps étale to \(Y\) and still carries an unbounded tower. Interchanging \(X,Y\) proves invariance.

## The six-sheeted étale maps

Let \(P=(0,0)\), \(Q=\infty\) on \(E\). The function \(t\) has pole divisor \(5P+Q\), and direct differentiation gives \(dt=x\,dx/y\). In fact \(d(y/x)=(x/2-A/(2x))\,dx/y\) and \(d(y/x^3)=x^{-1}\,dx/y\). Thus the degree-six map to the \(t\)-line is separable, unramified over finite \(t\) and unramified at \(Q\).

One also has
\[
 t^2=4x+3A/x+A^3/x^5
     =4x+(2A/x)^5-2A/x .
\]
At \(P\), the equation \(z^5-z=4x\) splits in the completed local ring. Taking any root there shows that the local degree-five extension of the \(t\)-line supplied by \(E\) is the extension \(x_R^5-x_R=t^2\). This is a local subextension of \(x_R^q-x_R=t^2\), using \(\sum_{i=0}^{r-1}x_R^{5^i}\). Consequently the normalized pullback from \(E\) is étale over \(R_q\) at infinity, both at \(P\), where the local extension embeds, and at \(Q\), where the extension is trivial. The pullback is étale over every finite value since \(E\to\mathbf P^1_t\) is étale there. The extensions of the \(t\)-field of degrees \(6\) and \(q\) are linearly disjoint since those degrees are coprime. This gives the asserted connected degree-six étale map.

The elliptic curve \(E\) is ordinary because the Cartier coefficient of \(dx/y\) is the fifth root of the \(x^4\)-coefficient \(2A\) in \((x^3+Ax)^2\). Its étale \(5^n\)-isogenies give a \(\mathbf Z_5\)-tower \(E_n\to E\). The composite \(Z_q\to E\) is Galois of degree \(q\) and totally ramified at \(Q\), so its pullback along \(E_n\to E\) is connected. At the \(m=5^n\) points of \(E_n\) over \(Q\), the different exponent of \(Z_{q,n}\to E_n\) is \(3(q-1)\). This is the exponent at infinity of \(R_q\to\mathbf P^1_t\), obtained by Riemann–Hurwitz, and the local parameter map at \(Q\) and the unramified change of base preserve it.

Let \(D\) be the reduced divisor of those \(m\) points on \(E_n\). For \(g\in H^0(E_n,\mathcal O(D))\), the differential \(dg\) has poles of order at most two along \(D\). After pullback its orders there are at least \(3(q-1)-2q=q-3\), so it is regular and exact. The derivative kills only constants on this space since any fifth power with poles has pole order at least five. Riemann–Roch on the elliptic curve gives \(m-1\) independent exact forms. This proves the unboundedness on each Roquette level and hence on its common-cover class.

## Cyclic Artin–Schreier quotients and exact Newton slopes

The [double-pole calculation](../../Theorems/cartier_and_spin/double_pole_artin_schreier_elliptic_towers.md) shows that a cyclic quintic over \(E\) with \(h\) double poles has \(a=2h5^n\) after pulling back to \(E_n\). Its nonordinary slopes are all \(1/2\).

On \(Z_q\), the cyclic quintic quotients of its additive group over \(E\) are indexed by \(\alpha\in\mathbf F_q^\times/\mathbf F_5^\times\). The function \(v=\sum_{i=0}^{r-1}(\alpha x_R)^{5^i}\) satisfies \(v^5-v=\alpha t^2\). Subtracting \(\alpha^{1/5}(2A/x)\) from \(v\) changes the right hand side to
\[
 4\alpha x+2A(\alpha^{1/5}-\alpha)/x .
\]
There is a double pole at \(Q\), and a double pole at \(P\) exactly when \(\alpha\notin\mathbf F_5^\times\). Thus one quotient has \(h=1\) and \((q-5)/4\) have \(h=2\). The same quotients apply over \(E_n\).

Rational averaging idempotents of the additive group decompose \(J Z_{q,n}\) up to isogeny as \(J E_n\) and the Pryms of all these cyclic quintic quotients over \(E_n\). Indeed, each nontrivial rational character orbit consists of the four characters with one kernel, giving precisely the corresponding Prym. Each supplies slopes from the preceding calculation with the ordinary elliptic factor subtracted. Since the total number of double poles counted across quotients is \(m(q-3)/2\), the slope and genus formulas follow. For \(q=5\) there is one quotient, with \(v=z\) after the change above, giving the claimed explicit map and exact \(a\)-number.

## The geometric monodromy and the Bolza endpoint \(L\)

Over \(\mathbf F_{25}(t)\), a polynomial for \(E\to\mathbf P^1_t\) is
\[
 P(X)=4X^6-t^2X^5+3AX^4+A^3 .
\]
It generates the extension since \(y=t x^3/(2x^2+A)\). The discriminant equals \(t^4\), using \(P'=X^3(4X^2+2A)\) in the resultant. The arithmetic group is therefore a subgroup of \(A_6\). At \(t=3A\) the factorization is
\[
 4\bigl(X^2+(3A+4)X+3\bigr)
  \bigl(X^4+(2A+3)X^3+2X^2+(3A+3)X+4A\bigr),
\]
with both factors irreducible over \(\mathbf F_{25}\). For example modular exponentiation verifies that each factor of degree \(d\) divides \(X^{25^d}-X\) and has coprime gcd with \(X^{25^{d/2}}-X\). This unramified specialization gives cycle type \((2,4)\), of order four, in the arithmetic group.

The geometric group is transitive and contains a \(5\)-cycle from its order-five inertia. It is primitive: a block system on six letters has blocks and number of blocks at most three, so a \(5\)-cycle could act neither on the blocks nor inside them. Its order is divisible by \(30\). The orders \(90,120,180\) are impossible for subgroups of \(A_6\) by simplicity and their coset actions. Order \(30\) is impossible as well. A normal \(5\)- or \(3\)-Sylow would contradict primitivity, whereas six \(5\)-Sylows and ten \(3\)-Sylows already account for more than \(30\) elements. A subgroup of order \(60\) is \(A_5\) by the faithful degree-six coset action of \(A_6\). It would have no proper intermediate supergroup in \(A_6\) and could not be normal in \(A_6\); normality in the arithmetic group would thus force the latter to be \(A_5\), contradicting the order-four element. This proves geometric monodromy \(A_6\).

The sole nontrivial local extension in the degree-six cover is already Galois of degree five. Its normal closure hence has exactly that inertia in \(L\), with different exponent \(12\). Riemann–Hurwitz gives \(g_L=1+(-720+72\cdot12)/2=73\). The map \(L\to E\) has the point stabilizer \(A_5\) as group. The degree-five local extension at \(P\) of \(E\) accounts for all the inertia there, while the unramified point \(Q\) inherits the order-five inertia in \(L\). The fields of \(L\) and \(R_q\) over the line are linearly disjoint by simplicity and the additive group on \(R_q\). The normalized compositum is the Galois closure of \(Z_q\to R_q\). For \(q=5\) both sets of local extensions coincide at infinity, so its projection to \(L\) is étale of degree five and its projection to \(B\) is étale of degree \(360\).
