# Proof of generic and cofinite corelessness in one-parameter families

[Statement](../../Theorems/partners/one_parameter_families_with_coreless_etale_self_correspondences.md).

## Generic corelessness over \(\overline{\mathbf F_p(\lambda)}\)

Work over \(K_0=\overline{\mathbf F_p(\lambda)}\) and suppose for contradiction that \(L=f_\lambda^*K_0(K_{q+1}(\lambda))\cap g_\lambda^*K_0(K_{q+1}(\lambda))\supsetneq K_0\) inside \(K_0(Z_{q,r,\lambda})\). Let \(\tau\) generate \(\operatorname{Gal}(K_0(Z_{q,r,\lambda})/K_0(C_{q,r,\lambda}))\cong C_{q+1}\), acting by \(\tau(x_1)=\zeta x_1\) for a primitive \((q+1)\)-st root of unity \(\zeta\) while fixing \(u,z_1,z_2\). From \(x_1x_2=\beta(u-1)(u-r)/u\) we have \(\tau(x_2)=\zeta^{-1}x_2\). Hence \(\tau\) preserves both \(K_0(z_1,x_1)\) and \(K_0(z_2,x_2)\), and therefore preserves their intersection \(L\). Since \(\langle\tau\rangle\) is finite and \(\operatorname{trdeg}_{K_0}L=1\), the fixed field
\[
  L^{\langle\tau\rangle}=K_0(z_1,x_1)^{\langle\tau\rangle}\cap K_0(z_2,x_2)^{\langle\tau\rangle}=K_0(z_1)\cap K_0(z_2)\subset K_0(C_{q,r,\lambda})
\]
still strictly contains \(K_0\). Pick a nonconstant \(h\in K_0(z_1)\cap K_0(z_2)\). The hyperelliptic involution \(\sigma\) swaps \(z_1\leftrightarrow z_2\) and therefore preserves \(K_0(z_1)\cap K_0(z_2)\). Not both \(h+\sigma(h)\) and \(h\sigma(h)\) can lie in \(K_0\) (else \(h\) would be algebraic over \(K_0\), hence constant). Choosing one that is nonconstant and writing it as \(\phi(z_1)\) gives a nonconstant rational function \(\phi\in K_0(T)\) satisfying \(\phi(z_1)=\phi(z_2)\) in \(K_0(C_{q,r,\lambda})\).

Set \(t=\lambda-r\) and extend the \(t\)-adic valuation on \(\mathbf F_p(\lambda)\) to a valuation \(v:K_0^\times\to\mathbf Q\) with \(v(t)=1\) and \(v(\overline{\mathbf F}_p^\times)=0\). The fibre \(S=\phi^{-1}(\phi(0))\subset\mathbf P^1(K_0)\) is finite, contains \(0\), and is closed under the correspondence \(z_1\leftrightarrow z_2\) on \(C_{q,r,\lambda}\): if \(P\in C_{q,r,\lambda}(K_0)\) satisfies \(z_1(P)\in S\), then \(\phi(z_2(P))=\phi(z_1(P))=\phi(0)\), so \(z_2(P)\in S\).

We construct a sequence \(z^{(1)},z^{(2)},\dots\in S\) with \(v(z^{(n)})=q^{-(n-1)}\). Starting from \(z^{(0)}=0\in S\), the equation \(F(0,u)=\lambda(1-r)u^{q+1}=0\) gives \(u=0\), and \(F(z,0)=rz((1-r)z-t)=0\) gives \(z^{(1)}=t/(1-r)\in S\) with \(v(z^{(1)})=1\). Inductively, suppose \(z\in S\) satisfies \(\alpha=v(z)\in(0,1]\), with \(z=z^{(1)}\) if \(\alpha=1\). Write \(F(z,u)=c_{q+1}u^{q+1}+c_qu^q+c_1u+c_0\), where (substituting \(\lambda=r+t\))
\[
  c_{q+1}=r(1-r)+(1-r)t-tz,\qquad
  c_q=c_1=-r(1-r-t)z,\qquad
  c_0=rz\bigl((1-r)z-t\bigr).
\]
Thus \(v(c_{q+1})=0\) and \(v(c_q)=v(c_1)=\alpha\).

* If \(\alpha=1\) (so \(z=z^{(1)}=t/(1-r)\)), then \(c_0=0\). Dividing by \(u\) gives \(c_{q+1}u^q+c_qu^{q-1}+c_1=0\), whose Newton polygon has vertices \((0,1)\) and \((q,0)\) (as \((q-1,1)\) lies strictly above the joining segment). Thus there are \(q\) roots \(u\in K_0\) with \(v(u)=1/q\).
* If \(0<\alpha<1\), then \(v((1-r)z-t)=\alpha\), so \(v(c_0)=2\alpha\). The Newton polygon has vertices \((0,2\alpha)\), \((1,\alpha)\), and \((q+1,0)\) (as \((q,\alpha)\) lies strictly above the segment from \((1,\alpha)\) to \((q+1,0)\) for \(q\ge3\)). Thus there are \(q\) roots \(u\in K_0\) with \(v(u)=\alpha/q\).

In either case, choose a root \(u\in K_0\) with \(v(u)=\alpha/q\). The Vieta identity \(z_1z_2=(\lambda/r)u^{q+1}\) (with \(v(\lambda/r)=0\)) gives a point of \(C_{q,r,\lambda}(K_0)\) with \(z_1=z\) and \(z_2\in S\) satisfying
\[
  v(z_2)=(q+1)\frac{\alpha}{q}-\alpha=\frac{\alpha}{q}.
\]
Setting \(z^{(n+1)}=z_2\) produces infinitely many distinct valuations \(1,q^{-1},q^{-2},\dots\) in the finite set \(S\), a contradiction. Hence \(Z_{q,r,\lambda}\) is coreless over \(K_0\).

## Cofinite specialization over \(\overline{\mathbf F}_p\)

Let \(k=\overline{\mathbf F}_p\) and \(S_0=\mathbf P^1_{\lambda,k}\setminus\{0,1,r\}\). Adjoining \(\beta\) with \(\beta^{(q+1)/2}=(1-\lambda)/(1-r)\) defines a smooth irreducible finite étale cover \(S\to S_0\) (since \(p\nmid(q+1)/2\)). Over \(S\), the curves \(K_{q+1}(\lambda)\) and \(C_{q,r,\lambda}\) form smooth projective families \(\mathcal K\to S\) and \(\mathcal C\to S\) of genus \(q\). On \(\mathcal C\), the four totally ramified points \(P_0=(0,0)\), \(P_1=(1,1)\), \(P_\lambda=(\lambda,r)\), and \(P_\infty=(\infty,\infty)\) are disjoint sections, and \(\mathcal D=[P_1]+[P_\lambda]-[P_0]-[P_\infty]\) satisfies \((q+1)\mathcal D=\operatorname{div}((z_1-1)(z_1-\lambda)/z_1)\). Extracting the \((q+1)\)-st root of this global trivialization of \(\mathcal O_{\mathcal C}((q+1)\mathcal D)\) constructs a finite étale \(\mu_{q+1}\)-torsor \(\mathcal Z\to\mathcal C\), hence a smooth projective family \(\mathcal Z\to S\) whose fibre at every \(s\in S(k)\) is \(Z_{q,r,\lambda(s)}\), together with finite étale projections \(f,g:\mathcal Z\to\mathcal K\) specializing to \(f_{\lambda(s)},g_{\lambda(s)}\).

Let \(P_q\) be the finite set of prime divisors of \(|\mathrm{PSL}_2(\mathbf F_q)|\), and let \(D=D(q,p,P_q)\) be the effective upper bound on the degrees of normalized joint images of cored self-spans of genus-\(q\) curves over \(k\) whose legs have monodromy primes in \(P_q\), given by the [coreless dichotomy](../towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md). For \(m\ge1\), let \(\mathcal Y_m\to S\) be the \(m\)-fold alternating fibre product of \(\mathcal K\xleftarrow{f}\mathcal Z\xrightarrow{g}\mathcal K\) with outer projections \(a_m,b_m:\mathcal Y_m\to\mathcal K\); since \(f,g\) are finite étale, \(a_m,b_m\) are finite étale and \(\mathcal Y_m\to S\) is smooth and proper.

By generic corelessness over \(K_0=\overline{k(S)}\) and the [coreless dichotomy](../towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md), some \(m\ge1\) and some connected component \(W_{K_0}\) of \(\mathcal Y_{m,K_0}\) have normalized joint image \(\widetilde\Gamma_{K_0}\to\mathcal K_{K_0}\times_{K_0}\mathcal K_{K_0}\) of degree greater than \(D\) over \(\mathcal K_{K_0}\). Choose a finite extension \(F/k(S)\) over which \(W_{K_0}\), \(\widetilde\Gamma_{K_0}\), and the finite étale maps \(W_{K_0}\to\widetilde\Gamma_{K_0}\to\mathcal K_{K_0}\times\mathcal K_{K_0}\) are defined, and let \(U'\to S\) be a finite dominant morphism from a smooth irreducible curve \(U'/k\) with function field \(F\). Shrinking \(U'\) to a nonempty Zariski-open subset, we obtain an open-and-closed subscheme \(\mathcal W\subset\mathcal Y_m\times_S U'\) and a smooth projective curve \(\widetilde{\mathcal G}\to U'\) together with finite étale morphisms
\[
  \mathcal W\xrightarrow{\ \pi\ }\widetilde{\mathcal G}\xrightarrow{\ \psi=(\bar a,\bar b)\ }\mathcal K_{U'}\times_{U'}\mathcal K_{U'},
\]
with \(\deg\bar a>D\). By upper semicontinuity of \(u'\mapsto h^0(-,\mathcal O)\) for flat proper morphisms and geometric connectedness of the generic fibres, shrinking \(U'\) further ensures that every fibre \(\mathcal W_{u'}\) and \(\widetilde{\mathcal G}_{u'}\) is smooth and connected.

Because \(\mathrm{pr}_1\circ\psi=\bar a\) is finite étale, \(\psi\) is unramified, so the diagonal \(\Delta(\widetilde{\mathcal G})\) is open and closed in \(\widetilde{\mathcal G}\times_{\mathcal K_{U'}\times_{U'}\mathcal K_{U'}}\widetilde{\mathcal G}\). Its complement \(\mathcal P\) is therefore proper over \(U'\) with finite (zero-dimensional) generic fibre \(\mathcal P_F\) (since \(\psi_{K_0}\) is birational onto its image). Each irreducible component of \(\mathcal P\) either dominates \(U'\) (hence has dimension one and generically finite fibres over \(U'\)) or maps to a single closed point of \(U'\). Removing finitely many points of \(U'\) yields a nonempty open subset \(U''\subseteq U'\) on which every fibre \(\mathcal P_{u'}\) is finite.

Fix any \(u'\in U''(k)\) and put \(\lambda_0=\lambda(u')\). Then \(\psi_{u'}=(\bar a_{u'},\bar b_{u'})\) is generically injective on \(k\)-points, and it is separable because \(\mathrm{pr}_1\circ\psi_{u'}=\bar a_{u'}\) is étale; hence \(\psi_{u'}\) is birational onto its image. Because \(\pi_{u'}:\mathcal W_{u'}\to\widetilde{\mathcal G}_{u'}\) is surjective and \(\widetilde{\mathcal G}_{u'}\) is smooth connected, \(\widetilde{\mathcal G}_{u'}\) is the normalized joint image of the connected component \(\mathcal W_{u'}\) of \(\mathcal Y_{m,\lambda_0}\). Since every leg of \(Z_{q,r,\lambda_0}\) has monodromy \(\mathrm{PSL}_2(\mathbf F_q)\) (primes in \(P_q\)), iterated wreath-product embeddings show that the Galois closures of the outer legs of \(\mathcal W_{u'}\to K_{q+1}(\lambda_0)\)—and hence those of the intermediate covers \(\bar a_{u'},\bar b_{u'}\)—also have all prime divisors in \(P_q\). Since \(\deg\bar a_{u'}>D(q,p,P_q)\), the bound of the [coreless dichotomy](../towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) forces \(\widetilde{\mathcal G}_{u'}\) to be coreless, and therefore \(Z_{q,r,\lambda_0}\) is coreless. Because \(U''\to S\to S_0\) is dominant, its image omits only finitely many \(\lambda_0\in k\setminus\{0,1,r\}\).

## Low-genus families and non-isotriviality

On the elliptic curve \(E_\lambda:y^2=z(z-1)(z-\lambda)\), translation by \(E_\lambda[2]\cong V_4\) induces the \(V_4\)-action on \(\mathbf P^1_z=E_\lambda/\{\pm1\}\), so the duplication map \([2]:E_\lambda\to E_\lambda\) fits into a commutative square of finite étale morphisms of tame orbifolds:
\[
  \bigl(E_\lambda,\ n([O]+[P_0]+[P_1]+[P_\lambda])\bigr)\xrightarrow{\ [2]\ } (E_\lambda,\ n[O]),\qquad
  \mathcal O_{q+1}(\lambda)\xrightarrow{\ w\ }\mathcal Q_{q+1}(\lambda)=\bigl(\mathbf P^1_w,\ (q+1)[\infty]+2([0]+[1]+[\lambda])\bigr),
\]
where \(n=(q+1)/2\) and the vertical maps are the degree-two quotients by \(\{\pm1\}\). Hence \(\mathcal O_{q+1}(\lambda)\) and \((E_\lambda,n[O])\) have the same common-cover class.

For \(q=3\), \(r=-1\), we have \(B(u)=-(\lambda+1)(u^4-1)+(1-\lambda)(u^3+u)\), \(\Delta(u)=B(u)^2+\lambda u^4\), and \((\sigma\iota_1)(u,y)=(-1/u,-y/u^4)\). Thus \(t=u-1/u\) is invariant while \(s=u+1/u\) (with \(s^2=t^2+1\)) and \(y/u^2\) are anti-invariant. Putting \(W=s(y/u^2)\) and noting \(B(u)/u^2=s\bigl(-(\lambda+1)t+1-\lambda\bigr)\) gives
\[
  W^2 = s^2\frac{\Delta(u)}{u^4} = (t^2+1)\Bigl((t^2+1)\bigl((\lambda+1)t+\lambda-1\bigr)^2+\lambda\Bigr).
\]
Since \(W^2\) has degree six with simple roots at \(t=\pm\sqrt{-1}\), \([k(t,W):k(t)]=2\), so \(k(t,W)=k(C_{3,-1,\lambda})^{\langle\sigma\iota_1\rangle}\) gives the smooth genus-two quotient \(C_{3,-1,\lambda}/\langle\sigma\iota_1\rangle\).

For \(q\equiv1\pmod4\), \(n=(q+1)/2\) is odd and prime to \(p\). Writing \(t=(s+s^{-1})/2\) gives
\[
  T_n(t)-1 = \frac{(s^n-1)^2}{2s^n} = (t-1)Q_+(t)^2,\qquad
  T_n(t)+1 = \frac{(s^n+1)^2}{2s^n} = (t+1)Q_-(t)^2,
\]
where \(Q_\pm(t)\) have degree \((n-1)/2\) and distinct simple roots away from \(\pm1\) (as \(p\nmid n\)). For \(c=2\lambda-1\notin\{\pm1\}\), \(T_n(t)-c\) has \(n\) distinct simple roots away from \(\pm1\), so \(X_{q,c}:v^2=(t^2-1)(T_n(t)-c)\) is smooth hyperelliptic of genus \((n+1)/2=(q+3)/4\). Putting \(w=T_n(t)\) and \(y=Q_+(t)Q_-(t)v\) gives \(y^2=(w-1)(w+1)(w-c)\), defining a degree-\(n\) map \(X_{q,c}\to E_\lambda\) totally ramified of index \(n\) over \(O=(\infty,\infty)\) and unramified elsewhere (since the map \(w:X_{q,c}\to\mathbf P^1_w\) of degree \(2n=q+1\) has a single point of index \(q+1\) over \(\infty\) and \(n\) points of index \(2\) over each of \(1,-1,c\)). Thus \(X_{q,c}\) is a finite étale atlas of \((E_\lambda,n[O])\) and of \(\mathcal Q_{q+1}(\lambda)\); taking any connected component of \(\widetilde{K_{q+1}(\lambda)\times_{\mathbf P^1_w}X_{q,c}}\) places \(X_{q,c}\) in the common-cover class of \(K_{q+1}(\lambda)\) by Abhyankar's lemma.

Finally, each family is non-isotrivial because cross-ratios of its hyperelliptic branch points degenerate at a boundary value. For \(C_{q,r,\lambda}\) as \(t=\lambda-r\to0\), \(\Delta(u)\) specializes to \(r^2(1-r)^2(u^q-u)^2\) with \(q+1\) distinct double roots on \(\mathbf P^1_u\); specifically, near \(u=0\), \(B(u)=0\) has a simple root \(u_*=-t/(1-r)+O(t^2)\) where \(\Delta(u_*)\sim -4r^2(1-r)^2u_*^{q+1}\), so two Weierstrass points collide at \(u=0\) at distance \(t^{(q+1)/2}\) while others converge to \(1\) and \(r\). The cross-ratio of this colliding pair with two roots near \(1,r\) has positive \(t\)-adic valuation, preventing any constant model over \(\overline{k((t))}\). On the quotient \(C_{q,r,\lambda}/\langle\sigma^{\epsilon_1}\iota_1\rangle\) (resp. \(C_{q,r,\lambda}/H\)), the branch points on \(\mathbf P^1_u/\langle\iota_1\rangle\) (resp. \(\mathbf P^1_u/V_4\)) are the images of the \(2q+2\) Weierstrass points of \(C_{q,r,\lambda}\) together with the two (resp. three) branch values of the quotient map on \(\mathbf P^1_u\) (because \(\Delta\ne0\) at all fixed points of \(V_4\), and at each fixed point of \(\iota_j\) the unique non-free element in \(\{\iota_j,\sigma\iota_j\}\) descends to the hyperelliptic involution of the quotient and fixes the image point). As \(\lambda\to r\), the two Weierstrass points near \(u=0\) lie in distinct \(V_4\)-orbits (since their nontrivial \(V_4\)-translates converge to \(1,r,\infty\)) and map to a colliding pair at the unramified image of \(0\), while the two (resp. three) quotient branch values stay distinct and constant, again giving a vanishing cross-ratio. For \(X_{q,c}\), as \(c\to1\) one root of \(T_n(t)-c\) collides with \(t=1\) while \(t=-1\) and \(t=\infty\) stay fixed, giving a vanishing cross-ratio as well.
