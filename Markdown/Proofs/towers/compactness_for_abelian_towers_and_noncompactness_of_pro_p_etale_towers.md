# Proof by bi-Galois orbifolds and the Dickson \((p+1)\)-differential

[Statement](../../Theorems/towers/compactness_for_abelian_towers_and_noncompactness_of_pro_p_etale_towers.md).

## Topology and abelian compactness

Write \(M\) for \(M_X^{\mathrm{ab},S}\) (in Part 1) or \(M_X^{\mathrm{ab}}\) (in Part 2), and put \(U=\operatorname{Gal}(M/k(X))\). Under the topology of pointwise convergence on the discrete field \(M\), the subgroup \(U\) is open (as the pointwise stabilizer of a finite generating set of \(k(X)/k\)) and compact Hausdorff (its Krull topology). For any \(\gamma\in\operatorname{Aut}_k(M)\), the field \(\gamma(k(X))\) is finitely generated over \(k\) inside \(M\), hence contained in a finite abelian Galois étale extension \(L/k(X)\) inside \(M\); thus \(\operatorname{Gal}(M/L)\le U\cap\gamma U\gamma^{-1}\) has finite index in \(U\). Consequently \(\operatorname{Aut}_k(M)\) is a locally compact totally disconnected Hausdorff group with compact open subgroup \(U\), and it is compact if and only if \([\operatorname{Aut}_k(M):U]<\infty\), which holds if and only if the double-coset space \(U\backslash\operatorname{Aut}_k(M)/U\) is finite (each double coset \(U\gamma U\) being a union of \([U:U\cap\gamma U\gamma^{-1}]<\infty\) left cosets of \(U\)).

Fix \(\gamma\in\operatorname{Aut}_k(M)\) and put \(V:=U\cap\gamma U\gamma^{-1}\). By infinite Galois theory, the fixed field \(M^V\) equals the compositum \(k(Z_\gamma):=k(X)\cdot\gamma(k(X))\) of a smooth projective connected curve \(Z_\gamma/k\). Because \(U\) is abelian, \(V\trianglelefteq U\), so \(k(Z_\gamma)/k(X)\) is finite étale Galois with abelian group \(C_1:=U/V\le\operatorname{Aut}_k(Z_\gamma)\). Applying \(\gamma^{-1}\) identifies \(k(Z_\gamma)/\gamma(k(X))\) with \(\gamma^{-1}(k(Z_\gamma))/k(X)\subset M\), so \(k(Z_\gamma)/\gamma(k(X))\) is likewise finite étale Galois with abelian group \(C_2:=\gamma U\gamma^{-1}/V\le\operatorname{Aut}_k(Z_\gamma)\). Both \(C_1\) and \(C_2\) are \(S\)-groups when \(M=M_X^{\mathrm{ab},S}\). Moreover:
* \(C_1\cap C_2=\{1\}\), because any automorphism in \(C_1\cap C_2\) fixes both \(k(X)\) and \(\gamma(k(X))\), hence fixes \(k(Z_\gamma)\);
* \(|C_1|=|C_2|\), because \(Z_\gamma\to X\) and \(Z_\gamma\to\gamma(X)\) are finite étale to curves of the same genus \(g\ge2\), so Riemann–Hurwitz gives \(|C_1|(g-1)=g(Z_\gamma)-1=|C_2|(g-1)\).

Since \(g(Z_\gamma)\ge g\ge2\), the group \(\operatorname{Aut}_k(Z_\gamma)\) is finite, so \(\Gamma:=\langle C_1,C_2\rangle\le\operatorname{Aut}_k(Z_\gamma)\) is a finite group acting faithfully on \(Z_\gamma\). Put \(\mathcal O_\gamma:=[Z_\gamma/\Gamma]\), an [effective orbifold](../../Definitions/orbifolds.md) receiving the representable finite étale curve atlas \(X=Z_\gamma/C_1\to\mathcal O_\gamma\) of degree \(d:=[\Gamma:C_1]\). Let \(N_0:=\bigcap_{\sigma\in\Gamma}\sigma C_1\sigma^{-1}\trianglelefteq\Gamma\) be the normal core of \(C_1\) in \(\Gamma\). Since \(C_1\) acts freely on \(Z_\gamma\), so does \(N_0\), and \(Z_\gamma/N_0\to\mathcal O_\gamma\) is the connected Galois closure of \(X\to\mathcal O_\gamma\), with Galois group \(\bar\Gamma:=\Gamma/N_0\) and \(\bar C_1:=C_1/N_0\) of index \(d\) and trivial normal core.

* **Degree bound:** In Part 1 (\(M=M_X^{\mathrm{ab},S}\), \(S\) finite), every prime divisor of \(|\bar C_1|\) belongs to \(S\), so [bounded prime support](../../Theorems/towers/bounded_prime_support_bounds_the_degree_of_an_orbifold_atlas.md) gives an effective bound \(d\le D=D(g,p,S)\) independent of \(\gamma\). In Part 2 (\(M=M_X^{\mathrm{ab}}\)), classical Hurwitz (\(p=0\)), [tameness and Hurwitz bounds](../../Theorems/towers/tame_orbifold_hurwitz_bound_in_large_characteristic.md) (\(p>12(g-1)\) or \(g=2,p\ge7\)), and [char-5 genus-two bounds](../../Theorems/towers/genus_two_orbifold_bound_characteristic_five.md) (\(g=2,p=5\)) give an effective bound \(d\le L(g,p)\) independent of \(\gamma\).
* **Index bound:** Because \(\bar\Gamma\) acts faithfully on the \(d\) cosets \(\bar\Gamma/\bar C_1\), we have \(|\bar\Gamma|\le d!\), hence \(|\bar C_1|=|\bar\Gamma|/d\le(d-1)!\). On the other hand, \(N_0\cap C_2\le C_1\cap C_2=\{1\}\), so \(N_0\) injects into \(\Gamma/C_2\), giving \(|N_0|\le[\Gamma:C_2]=[\Gamma:C_1]=d\) (using \(|C_1|=|C_2|\)). Therefore
  \[
    [U : U\cap\gamma U\gamma^{-1}] = |C_1| = |N_0|\cdot|\bar C_1| \ \le\ d\cdot(d-1)! = d! \ \le\ B!
  \]
  with \(B=D\) in Part 1 and \(B=L(g,p)\) in Part 2.
* **Finiteness of double cosets:** Every continuous homomorphism from \(U\) (a quotient of \(\pi_1(X)^{\mathrm{ab}}\cong\prod_{\ell\ne p}\mathbf Z_\ell^{2g}\times\mathbf Z_p^{\gamma_X}\), or \(\prod_\ell\mathbf Z_\ell^{2g}\) in characteristic \(0\)) to a finite abelian group of order \(m\le B!\) factors through the finite quotient \(\pi_1(X)^{\mathrm{ab}}/m\pi_1(X)^{\mathrm{ab}}\) of order dividing \(m^{2g}\). Hence \(U\) has only finitely many open subgroups \(V\) of index at most \(B!\). For each such \(V\) (with curve \(Z_V\)), any \(\gamma\in\operatorname{Aut}_k(M)\) with \(U\cap\gamma U\gamma^{-1}=V\) determines a subgroup \(C_2\le\operatorname{Aut}_k(Z_V)\) and a \(k\)-isomorphism \(\phi_\gamma:k(X)\xrightarrow{\sim}k(Z_V)^{C_2}\); since \(\operatorname{Aut}_k(Z_V)\) and \(\operatorname{Aut}_k(X)\) are finite, there are only finitely many possibilities for \((V,\phi_\gamma)\). If \(\gamma_1,\gamma_2\) share the same \((V,\phi_{\gamma_1}=\phi_{\gamma_2})\), then \(\gamma_1^{-1}\gamma_2\) fixes \(k(X)\) pointwise, so \(\gamma_2\in\gamma_1 U\subseteq U\gamma_1 U\). Thus \(U\backslash\operatorname{Aut}_k(M)/U\) is finite and \(\operatorname{Aut}_k(M)\) is compact.

For the \(p\)-rank \(\le1\) corollary in Part 1, let \(p>0\) and \(\gamma_X=\dim_{\mathbf F_p}H^1_{\mathrm{\acute{e}t}}(X,\mathbf F_p)\le1\). Every finite Galois étale \(p\)-group cover \(D\to X\) with group \(P\) satisfies \(\dim_{\mathbf F_p}(P/\Phi(P))=\dim_{\mathbf F_p}\operatorname{Hom}(P,\mathbf F_p)\le\gamma_X\le1\), so by Burnside's basis theorem \(P\) is cyclic (hence abelian). Therefore \(M_X^{\{p\}}=M_X^{\mathrm{ab},\{p\}}\), and \(\operatorname{Aut}_k(M_X^{\{p\}})\) is compact.

## Bi-Galois and abelian rigidity

For the sharp statements in Part 2, let \(X\xleftarrow{f}Z\xrightarrow{h}Y\) be any connected bi-Galois finite étale span in arbitrary characteristic \(p\ge0\), with finite deck groups \(C_1=\operatorname{Aut}_k(Z/X)\) and \(C_2=\operatorname{Aut}_k(Z/Y)\). Putting \(\Gamma=\langle C_1,C_2\rangle\le\operatorname{Aut}_k(Z)\) and \(\mathcal O=[Z/\Gamma]\), both \(X\) and \(Y\) are representable finite étale curve atlases of \(\mathcal O\).
* If \(X\) admits no nontrivial effective orbifold atlas, then \(\mathcal O=X\), so \(Y\to X\) is finite étale (and an isomorphism if \(g(Y)=g\)). For any \(\gamma\in\operatorname{Aut}_k(M_X^{\mathrm{ab}})\), applying this to \(Z_\gamma\) gives \([\Gamma:C_1]=1\), hence \(C_2\le C_1\) and \(C_1=C_2=\{1\}\), so \(\gamma\) restricts to an automorphism of \(X\). Since \([X/\operatorname{Aut}_k(X)]\) is an effective orbifold atlas of \(X\), \(\operatorname{Aut}_k(X)=\{1\}\), forcing \(\gamma\in\pi_1(X)^{\mathrm{ab}}\).
* If \(X\) is hyperelliptic and its only nontrivial effective orbifold atlas is \(X\to\mathcal S=[X/\langle\iota\rangle]\), then for a bi-Galois span to \(Y\) with \(g(Y)=g\) either \(\mathcal O=X\) (giving \(Y\cong_k X\)) or \(\mathcal O=\mathcal S\), in which case \(Y\to\mathcal S\) has degree \((2g-2)/\deg\omega_{\mathcal S}=2\), so both \(X\to\mathbf P^1\) and \(Y\to\mathbf P^1\) are degree-two Galois covers of the coarse line. Let \(W\) be a connected component of the normalization of \(X\times_{\mathbf P^1}Y\); since \(X,Y\to\mathcal S\) are representable finite étale, \(W\to X\) and \(W\to Y\) are étale. If \(k(X)\ne k(Y)\) inside \(k(W)\), then \(W\to\mathbf P^1\) is a connected \(V_4\)-Galois cover in which every inertia group \(I_b\le V_4\) meets both \(\operatorname{Gal}(W/X)\) and \(\operatorname{Gal}(W/Y)\) trivially, hence lies in the unique third order-two subgroup \(H_3\le V_4\), making \(W/H_3\to\mathbf P^1\) a connected finite étale degree-two cover of \(\mathbf P^1\), impossible in any characteristic. Thus \(Y\cong_k X\). Likewise, for any \(\gamma\in\operatorname{Aut}_k(M_X^{\mathrm{ab}})\), if \([\Gamma:C_1]=2\) then \(C_1,C_2\trianglelefteq\Gamma\) have index \(2\) and \(C_1\cap C_2=\{1\}\), forcing \(|C_1|=|C_2|=2\) and \(\Gamma=C_1\times C_2\cong V_4\) with \(Z_\gamma\to\mathbf P^1\) ruled out by the same \(V_4\)-inertia contradiction. Hence \(C_1=C_2=\{1\}\), \(\gamma(k(X))=k(X)\), and \(\operatorname{Aut}_k(X)=\langle\iota\rangle\) (otherwise \([X/\operatorname{Aut}_k(X)]\) would have degree \(>2\)), giving \([\operatorname{Aut}_k(M_X^{\mathrm{ab}}):\pi_1(X)^{\mathrm{ab}}]=2\) since \(\iota\) lifts to \(M_X^{\mathrm{ab}}\).

## The ordinary pro-\(p\) construction in every characteristic \(p\ge2\)

Now let \(k\) be algebraically closed of characteristic \(p\ge2\) and let \(z\in\overline{\mathbf F}_p^\times\subset k^\times\) be a primitive \((2p+1)\)-th root of unity (which exists since \(p\nmid(2p+1)\)). Put \(\lambda:=z^{p-1}\). Because \(0<p-1<2p+1=\operatorname{ord}(z)\), we have \(\lambda\ne1\) and \(z\notin\mathbf F_p\). Set \(u_0:=z-1\ne0\), \(d:=u_0^{1/p}\) (so \(d^p=z-1\)), \(c:=d^p-d\), \(c':=zc\), and \(d':=(u_0/z)^{1/p}\). Then \(c\ne0\) (otherwise \(d\in\mathbf F_p\) and \(z=1+d^p\in\mathbf F_p\)), \(c'd'^p=(zc)(u_0/z)=cu_0=cd^p\), and since \(z^{2p+1}=1\implies z^{-p}=z^{p+1}\),
\[
  (d'^p-d')^p = \frac{z^p-1}{z^p}-\frac{z-1}{z} = \frac{z^{p-1}-1}{z^p}
  = z^{p+1}(z^{p-1}-1) = z^p\bigl((z^p-1)-(z-1)\bigr) = (zc)^p = c'^p,
\]
whence \(d'^p-d'=c'\) by injectivity of Frobenius.

Define the function field \(k(C)=k(u,x,t,w)\) over \(k(u)\) by the three Artin–Schreier equations
\[
  x^p-x = cu,\qquad t^p-t = c'u,\qquad w^p-w = \frac{1}{u}-cd^p u.
\]
We verify \([k(C):k(u)]=p^3\). If \(a_1 cu+a_2 c'u+a_3(u^{-1}-cd^p u)=\wp(f):=f^p-f\) for \(a_i\in\mathbf F_p\) and \(f\in k(u)\), then comparing valuations at \(u=0\) forces \(a_3=0\) (as \(\operatorname{ord}_0(\wp(f))\) is never \(-1\)), and comparing valuations at \(u=\infty\) forces \(a_1 c+a_2 c'=0\); since \(c'/c=z\notin\mathbf F_p\), we get \(a_1=a_2=0\). Thus \(C\to\mathbf P^1_u\) is a connected \((\mathbf Z/p\mathbf Z)^3\)-Galois cover.

Inside \(k(C)\), consider the index-\(p\) subfields \(k(X_c):=k(x,w)\) and \(k(X_{c'}):=k(t,w)\). Because \(u=(x^p-x)/c\in k(x)\), setting \(y:=w+dx\in k(X_c)\) gives
\[
  y^p-y = \left(\frac{c}{x^p-x}-d^p(x^p-x)\right) + d^p(x^p-x) + (d^p-d)x
  = c\!\left(x+\frac{1}{x^p-x}\right),
\]
and identically \(v:=w+d't\in k(X_{c'})\) satisfies \(v^p-v=c'(t+(t^p-t)^{-1})\). Using the partial-fraction identity \((x^p-x)^{-1}=-\sum_{a\in\mathbf F_p}(x-a)^{-1}\), the \(C_p\)-cover \(X_c\to\mathbf P^1_x\) is ramified precisely at the \(p+1\) points \(\mathbf P^1(\mathbf F_p)\), each with a simple pole (jump \(1\), different exponent \(2(p-1)\)). Riemann–Hurwitz and Deuring–Shafarevich yield
\[
  2g(X_c)-2 = p(-2)+(p+1)\cdot2(p-1) = 2(p^2-p-1) \implies g(X_c)=p(p-1)\ge2,
\]
\[
  \gamma(X_c)-1 = p(-1)+(p+1)(p-1) = p^2-p-1 \implies \gamma(X_c)=p(p-1)=g(X_c),
\]
so \(X_c\) and \(X_{c'}\) are ordinary. Moreover \(C\to X_c\) is finite étale: away from \(u=\infty\), \(t^p-t=c'u\) is regular; at \(u=\infty\), the identity \(z=1+d^p\) gives \(c'u=cu+cd^p u=(x^p-x)-(w^p-w)+u^{-1}\), so \(\tilde t:=t-x+w\) satisfies \(\tilde t^p-\tilde t=u^{-1}\), which is regular at \(u=\infty\). By exact symmetry (using \((x-t-w)^p-(x-t-w)=-u^{-1}\)), \(C\to X_{c'}\) is also finite étale. Hence \(M_{X_c}^{\{p\}}=M_C^{\{p\}}=M_{X_{c'}}^{\{p\}}\). (For \(p=2\), \(z\in\mathbf F_{16}^\times\) satisfies \(z^4+z^3+z^2+z+1=0\), \(d^2=z+1\), \(d=z^3+1\), \(c=d^2+d=z^3+z\), so \(cd^2=(z^3+z)(z+1)=1\), \(c'=zc=z^4+z^2=c+1=c^4\), and \(c^2=z^2+z\notin\{c,c+1\}\); thus \(X_{c'}=X_c^{(4)}\not\cong_k X_c\) while \(g(C)=3\).)

Next define \(Y_c\) over \(k(x)\) by adjoining roots of
\[
  y_\infty^p-y_\infty = cx,\qquad y_a^p-y_a = \frac{c}{x-a}\quad (a\in\mathbf F_p).
\]
Any nontrivial \(\mathbf F_p\)-linear combination of these \(p+1\) functions has a simple pole at some point of \(\mathbf P^1(\mathbf F_p)\), hence cannot lie in \(\wp(k(x))\); thus \(Y_c\to\mathbf P^1_x\) is a connected \((\mathbf Z/p\mathbf Z)^{p+1}\)-Galois cover. Setting \(y:=y_\infty-\sum_{a\in\mathbf F_p}y_a\in k(Y_c)\) embeds \(k(X_c)\hookrightarrow k(Y_c)\) with \(\operatorname{Gal}(Y_c/X_c)\cong(\mathbf Z/p\mathbf Z)^p\). At each point of \(\mathbf P^1(\mathbf F_p)\), only one of the \(p+1\) generators has a pole, so the inertia group of \(Y_c\to\mathbf P^1_x\) has order \(p=e(X_c/\mathbf P^1_x)\); outside \(\mathbf P^1(\mathbf F_p)\), \(Y_c\to\mathbf P^1_x\) is unramified. Therefore \(Y_c\to X_c\) is **finite étale** of degree \(p^p\) with Galois group \((\mathbf Z/p\mathbf Z)^p\), giving \(2g(Y_c)-2=2p^p(p^2-p-1)\). Define \(Y_{c'}\to X_{c'}\) identically using \(t\) and \(c'\).

We lift \(\mathrm{PGL}_2(\mathbf F_p)\) to \(\operatorname{Aut}_k(Y_c)\). Let \(V_p:=\operatorname{span}_{\mathbf F_p}(\{x\}\cup\{(x-a)^{-1}:a\in\mathbf F_p\})\subset\mathbf F_p(x)\). Every \(\gamma\in\mathrm{PGL}_2(\mathbf F_p)\) preserves \(\mathbf P^1(\mathbf F_p)\), so for every \(f\in V_p\) the pullback \(\gamma^*f\in\mathbf F_p(x)\) has at most simple poles at \(\mathbf P^1(\mathbf F_p)\) and therefore lies uniquely in \(V_p+\mathbf F_p\) by partial fractions over \(\mathbf F_p\). Multiplying by \(c=d^p-d\) gives \(\gamma^*(cf)\equiv cg\pmod{\wp(k)}\) for some \(g\in V_p\), so \(\gamma^*\) preserves the Artin–Schreier subspace \(cV_p\bmod\wp(k(x))\) and hence extends to a \(k\)-automorphism of \(Y_c\). Let \(A_0\le\operatorname{Aut}_k(Y_c)\) be the full preimage of \(\mathrm{PGL}_2(\mathbf F_p)\); then \(|A_0|=p^{p+2}(p^2-1)\) and \(k(Y_c)^{A_0}=k(x)^{\mathrm{PGL}_2(\mathbf F_p)}\). Put \(s_1:=(x^p-x)^{p-1}=(cu)^{p-1}\) and \(F_p(s):=(s+1)^{p+1}/s^p\). Then \(s_1\) is invariant under \(x\mapsto ax+b\) (\(a\in\mathbf F_p^\times,b\in\mathbf F_p\)); under \(x\mapsto1/x\), we have \(x^p-x\mapsto-(x^p-x)/x^{p+1}\), so \(s_1\mapsto s_1/x^{p^2-1}\) (using \((-1)^{p-1}=1\) in characteristic \(p\)) and \(s_1+1=(x^{p^2}-x)/(x^p-x)\mapsto(s_1+1)/x^{p^2-p}\), whence \(F_p(s_1)\) is invariant under \(x\mapsto1/x\) as well. Since \([k(x):k(F_p(s_1))]=p(p-1)(p+1)=|\mathrm{PGL}_2(\mathbf F_p)|\), we obtain
\[
  k(Y_c)^{A_0} = k\bigl(F_p(s_1)\bigr),
\]
and identically \(A_1\le\operatorname{Aut}_k(Y_{c'})\) satisfies \(k(Y_{c'})^{A_1}=k(F_p(s_2))\), where \(s_2=(t^p-t)^{p-1}=(c'u)^{p-1}=z^{p-1}s_1=\lambda s_1\) inside \(k(u)\subset k(C)\).

## Proof that \(k(F_p(s_1))\cap k(F_p(\lambda s_1))=k\)

Write \(s=s_1\), \(F_1=F_p(s)\), and \(F_2=F_p(\lambda s)\). Suppose for contradiction that \(F:=k(F_1)\cap k(F_2)\supsetneq k\). By Lüroth's theorem, \(F=k(Q)\) for some nonconstant \(Q\in k(s)\).

1. **Separability:** Since \([k(s):k(F_1)]=p+1\) is coprime to \(p\), we have \([k(s):k(s)^p]=p\) and \(k(s)^p\cap k(F_1)=k(F_1)^p\), and similarly \(k(s)^p\cap k(F_2)=k(F_2)^p\). Thus \(k(s)^p\cap k(Q)=k(Q)^p\), so \(k(s)/k(Q)\) is separable. Embed \(k(C),k(Y_c),k(Y_{c'})\) inside \(M^{\{p\}}:=M_{X_c}^{\{p\}}\) and form the compositum \(k(\widetilde C):=k(Y_c)\cdot k(C)\cdot k(Y_{c'})\subset M^{\{p\}}\). Then \(\widetilde C\to Y_c\) and \(\widetilde C\to Y_{c'}\) are finite étale, and \(k(\widetilde C)/k(Q)\) is separable (as a tower \(k(\widetilde C)/k(Y_c)/k(F_1)/k(Q)\)).

2. **Étale Galois closure:** Let \(N\) be the Galois closure of \(k(\widetilde C)/k(Q)\) with smooth projective curve \(C_N\), Galois group \(G=\operatorname{Gal}(N/k(Q))\), and subgroups \(H_0=\operatorname{Gal}(N/k(F_1))\), \(H_1=\operatorname{Gal}(N/k(F_2))\), \(K_0=\operatorname{Gal}(N/k(Y_c))\trianglelefteq H_0\), \(K_1=\operatorname{Gal}(N/k(Y_{c'}))\trianglelefteq H_1\), and \(G_0=\operatorname{Gal}(N/k(\widetilde C))\). Because \(k(F_1)\cap k(F_2)=k(Q)\), we have \(G=\langle H_0,H_1\rangle\). Because \(\widetilde C\to Y_c\) and \(\widetilde C\to Y_{c'}\) are étale, every inertia group \(I_{P'}\le G\) at a place \(P'\) of \(C_N\) satisfies \(I_{P'}\cap K_i\subseteq G_0\) (\(i=0,1\)). Fix a place \(P\) of \(C_N\) and \(\sigma\in I_P\cap G_0\), and set \(S_\sigma:=\{g\in G:\sigma\in gG_0 g^{-1}\}\). Then \(1\in S_\sigma\), and if \(g\in S_\sigma\) then for \(i\in\{0,1\}\) and \(h\in H_i\) we have \(g^{-1}\sigma g\in I_{g^{-1}(P)}\cap K_i\), hence (since \(K_i\trianglelefteq H_i\)) \(h^{-1}g^{-1}\sigma gh\in I_{(gh)^{-1}(P)}\cap K_i\subseteq G_0\), so \(gh\in S_\sigma\). As \(G=\langle H_0,H_1\rangle\), we get \(S_\sigma=G\), so \(\sigma\in\bigcap_{g\in G}gG_0 g^{-1}=\{1\}\). Therefore \(C_N\to\widetilde C\) (and hence \(C_N\to Y_c\) and \(C_N\to Y_{c'}\)) is **étale**.

3. **Descent of the \((p+1)\)-differential \(\eta_p\):** Expanding \(F_p(s)=(s^p+1)(s+1)/s^p=s+1+s^{1-p}+s^{-p}\) gives \(F_p'(s)=1+s^{-p}=(s+1)^p/s^p\), whence
   \[
     \eta_p := \frac{(dF_1)^{p+1}}{F_1^p} = \frac{(s+1)^{p(p+1)}/s^{p(p+1)}}{(s+1)^{p(p+1)}/s^{p^2}}(ds)^{p+1} = \frac{(ds)^{p+1}}{s^p},
     \qquad
     \frac{(dF_2)^{p+1}}{F_2^p} = \frac{\lambda^{p+1}(ds)^{p+1}}{\lambda^p s^p} = \lambda\,\eta_p.
   \]
   On \(C_N\), every element of \(H_0\) fixes \(F_1\) (hence \(\eta_p\)), and every element of \(H_1\) fixes \(F_2\) and \(\lambda\in k^\times\) (hence \(\lambda\eta_p\) and \(\eta_p\)). Since \(G=\langle H_0,H_1\rangle\), writing \(\eta_p=A(dQ)^{p+1}\) gives \(A\in N^G=k(Q)^\times\), so \(\eta_p\) descends to a nonzero rational \((p+1)\)-differential \(\eta_Q\) on \(\mathbf P^1_Q\).

4. **Polynomiality of \(q_1,q_2\) and the divisor of \(\eta_Q\):** Write \(q_1:\mathbf P^1_{F_1}\to\mathbf P^1_Q\), \(q_2:\mathbf P^1_{F_2}\to\mathbf P^1_Q\), and \(\pi_s=q_1\circ F_1:\mathbf P^1_s\to\mathbf P^1_Q\). On \(\mathbf P^1_{F_1}\) (and on \(\mathbf P^1_s\)), \(\operatorname{div}(\eta_p)=-p[0]-(p+2)[\infty]\). Check the divisor of \(\eta_p\) on \(Y_c\): the Galois cover \(Y_c\to\mathbf P^1_{F_1}\) is unramified outside \(\{F_1=0,\infty\}\) (indeed \(F_1'(s)=(s+1)^p/s^p\) vanishes only at \(s=-1\), where \(F_1=0\); \(s_1'(x)=(x^p-x)^{p-2}\) vanishes only on \(\mathbf F_p\); and \(Y_c\to\mathbf P^1_x\) branches only on \(\mathbf P^1(\mathbf F_p)\), all mapping to \(F_1=\infty\)), and over \(F_1=0\) it is tame of index \(p+1\) (different exponent \(p\)). Hence for \(P_Y\in Y_c\) over \(y\in\mathbf P^1_{F_1}\),
   * if \(y\notin\{0,\infty\}\): \(\operatorname{ord}_{P_Y}(\eta_p)=0\);
   * if \(y=0\): \(\operatorname{ord}_{P_Y}(\eta_p)=(p+1)(-p)+(p+1)p=0\);
   * if \(y=\infty\): since \(\deg(\operatorname{div}_{Y_c}(\eta_p))=(p+1)(2g(Y_c)-2)=2(p+1)p^p(p^2-p-1)>0\) and \(A_0\) acts transitively over \(y=\infty\), we have \(\operatorname{ord}_{P_Y}(\eta_p)>0\).

   Since \(C_N\to Y_c\) is étale, the zero locus of \(\eta_p\) on \(C_N\) is precisely the fibre of \(C_N\to\mathbf P^1_{F_1}\) over \(F_1=\infty\). Because \(\eta_p\) is \(G\)-invariant, its zero locus on \(C_N\) is a union of full fibres of \(C_N\to\mathbf P^1_Q\), so setting \(P_\infty:=q_1(\infty)\in\mathbf P^1_Q\), every point of \(q_1^{-1}(P_\infty)\) must equal \(\infty\). Thus \(q_1^{-1}(P_\infty)=\{\infty\}\), and symmetrically \(q_2^{-1}(P_\infty)=\{\infty\}\) (since \(s=\infty\) maps to \(\infty\) on both \(\mathbf P^1_{F_1}\) and \(\mathbf P^1_{F_2}\), so \(q_2(\infty)=P_\infty\)). In particular, \(P_0:=q_1(0)\ne P_\infty\).

   For every \(P\in\mathbf P^1_Q\), choosing \(x\in\pi_s^{-1}(P)\) gives \(e_x(\pi_s)\operatorname{ord}_P(\eta_Q)=\operatorname{ord}_x(\eta_p)-(p+1)d_x(\pi_s)\le0\), so \(k_P:=-\operatorname{ord}_P(\eta_Q)\ge0\) with \(\sum_{P\in\mathbf P^1_Q}k_P=2(p+1)\). Applying \(\operatorname{ord}_y(\eta_p)=-e_y(q_1)k_{q_1(y)}+(p+1)d_y(q_1)\) with \(d_y(q_1)\ge e_y(q_1)-1\) at \(y=\infty\) and \(y=0\) yields:
   \[
     -(p+2)\ge e_\infty(q_1)(p+1-k_{P_\infty})-(p+1) \implies k_{P_\infty}\ge p+2,
   \]
   \[
     -p\ge e_0(q_1)(p+1-k_{P_0})-(p+1) \implies e_0(q_1)(p+1-k_{P_0})\le 1.
   \]
   Since \(P_0\ne P_\infty\) and \(k_P\ge0\), we have \(k_{P_0}\le 2(p+1)-k_{P_\infty}\le p\), whence \(p+1-k_{P_0}\ge1\). Combined with the second inequality, this forces \(k_{P_0}=p\), \(k_{P_\infty}=p+2\), and \(k_P=0\) for all \(P\notin\{P_0,P_\infty\}\). Choose the coordinate \(Q\) on \(\mathbf P^1_Q\) so that \(P_0=0\) and \(P_\infty=\infty\). Then \(q_1(x)\in k[x]\) and \(q_2(y)\in k[y]\) are **polynomials**, and \(\eta_Q=a_1^p(dQ)^{p+1}/Q^p\) for some \(a_1\in k^\times\).

5. **Polynomial differential equation and residue contradiction:** Pulling back \(\eta_Q\) along \(q_1(x)\in k[x]\) yields \(a_1^p q_1'(x)^{p+1}/q_1(x)^p=1/x^p\), i.e. \(q_1'(x)^{p+1}=(q_1(x)/(a_1 x))^p\). Set \(U:=q_1'(x)\in k[x]\setminus\{0\}\), \(V:=q_1(x)/(a_1 x)\in k(x)^\times\), and \(R:=V/U\in k(x)^\times\). Then \(R^p=V^p/U^p=U\in k[x]\) forces \(R\in k[x]\) (integrality over the UFD \(k[x]\)), and \(R^{p+1}=V\) gives \(q_1(x)=a_1 x R(x)^{p+1}\). Differentiating in characteristic \(p\) yields
   \[
     R(x)^p = q_1'(x) = a_1 R(x)^{p+1} + a_1 x(p+1)R(x)^p R'(x) = a_1 R(x)^p\bigl(xR(x)\bigr)',
   \]
   so \((xR(x)-a_1^{-1}x)'=0\). Thus \(xR(x)-a_1^{-1}x=h_1(x)^p\) for some \(h_1(x)\in k[x]\); evaluating at \(x=0\) gives \(h_1(0)=0\), so \(g_1(x):=a_1^{1/p}h_1(x)=xP_1(x)\) for some \(P_1(x)\in k[x]\), and
   \[
     q_1(x) = a_1 x R(x)^{p+1} = \frac{\bigl(x+g_1(x)^p\bigr)^{p+1}}{a_1^p x^p}.
   \]
   Identically, putting \(a_2:=\lambda^{1/p}a_1\) (since \((dF_2)^{p+1}/F_2^p=\lambda\eta_p=\lambda a_1^p(dQ)^{p+1}/Q^p\)), there exists \(P_2(y)\in k[y]\) such that \(q_2(y)=(y+(yP_2(y))^p)^{p+1}/(a_2^p y^p)\).

   Substitute \(x=F_1(s)=(s+1)^{p+1}/s^p\) and \(y=F_2(s)=(\lambda s+1)^{p+1}/(\lambda^p s^p)\), and define \(R_1(s):=\frac{(s+1)^p}{s^{p-1}}P_1(F_1(s))\) and \(R_2(s):=\frac{(\lambda s+1)^p}{(\lambda s)^{p-1}}P_2(F_2(s))\). Then \(g_1(F_1)=\frac{s+1}{s}R_1(s)\) and \(g_2(F_2)=\frac{\lambda s+1}{\lambda s}R_2(s)\), whence direct cancellation gives
   \[
     q_1\bigl(F_1(s)\bigr) = \frac{\bigl(s+1+R_1(s)^p\bigr)^{p+1}}{a_1^p s^p},\qquad
     q_2\bigl(F_2(s)\bigr) = \frac{\bigl(\lambda s+1+R_2(s)^p\bigr)^{p+1}}{a_1^p\lambda^{p+1}s^p}
     = \frac{\bigl(s+\lambda^{-1}+\lambda^{-1}R_2(s)^p\bigr)^{p+1}}{a_1^p s^p}.
   \]
   Equating \(q_1(F_1(s))=q_2(F_2(s))\) and multiplying by \(a_1^p s^p\) yields a \((p+1)\)-th root of unity \(\omega\in k^\times\) such that
   \[
     s+1+R_1(s)^p = \omega\bigl(s+\lambda^{-1}+\lambda^{-1}R_2(s)^p\bigr).
   \]
   Differentiating with respect to \(s\) in characteristic \(p\) forces \(\omega=1\). Cancelling \(s\) and taking \(p\)-th roots (with \(C:=(\lambda^{-1}-1)^{1/p}\in k^\times\), nonzero since \(\lambda\ne1\)) yields
   \[
     R_1(s) - \lambda^{-1/p} R_2(s) = C.
   \]
   Multiplying by \(ds/s\) and noting \(dF_1=\frac{(s+1)^p}{s^p}ds\) and \(dF_2=\frac{(\lambda s+1)^p}{\lambda^{p-1}s^p}ds\) transforms this into
   \[
     P_1(F_1)\,dF_1 - \lambda^{-1/p}P_2(F_2)\,dF_2 = C\,\frac{ds}{s}.
   \]
   At \(s=\infty\), both \(F_1(s)=s+1+s^{1-p}+s^{-p}\) and \(F_2(s)=\lambda s+1+(\lambda s)^{1-p}+(\lambda s)^{-p}\) have simple poles (ramification index \(1\)), inducing isomorphisms of completed local rings at \(\infty\). Because \(P_1(x)\,dx\) and \(P_2(y)\,dy\) are regular on \(\mathbf A^1\), the residue theorem on \(\mathbf P^1\) gives \(\operatorname{Res}_{x=\infty}(P_1(x)\,dx)=\operatorname{Res}_{y=\infty}(P_2(y)\,dy)=0\), hence \(\operatorname{Res}_{s=\infty}(P_1(F_1)\,dF_1)=\operatorname{Res}_{s=\infty}(P_2(F_2)\,dF_2)=0\). Yet \(\operatorname{Res}_{s=\infty}(C\,ds/s)=-C\ne0\), a contradiction. Therefore \(k(F_1)\cap k(F_2)=k\).

## Noncompactness, coreless clumped self-spans, partner finiteness, and Part 4

Set \(U_0:=\operatorname{Gal}(M^{\{p\}}/k(X_c))\), \(V_0:=\operatorname{Gal}(M^{\{p\}}/k(Y_c))\le U_0\), and \(V_1:=\operatorname{Gal}(M^{\{p\}}/k(Y_{c'}))\le\operatorname{Gal}(M^{\{p\}}/k(X_{c'}))\). Every \(\alpha\in A_0\le\operatorname{Aut}_k(Y_c)\) extends to a \(k\)-automorphism of \(\overline{k(Y_c)}\) preserving the maximal pro-\(p\) unramified extension \(M^{\{p\}}=M_{Y_c}^{\{p\}}\). Let \(\widetilde A_0\le\operatorname{Aut}_k(M^{\{p\}})\) be the full preimage of \(A_0\) (so \((M^{\{p\}})^{\widetilde A_0}=k(Y_c)^{A_0}=k(F_1)\)), define \(\widetilde A_1\) identically for \(A_1\) (so \((M^{\{p\}})^{\widetilde A_1}=k(F_2)\)), and put \(H:=\langle\widetilde A_0,\widetilde A_1\rangle\le\operatorname{Aut}_k(M^{\{p\}})\).

If \(\operatorname{Aut}_k(M^{\{p\}})\) were compact, its open subgroup \(H\) (containing the open subgroup \(V_0\)) would satisfy \([H:V_0]<\infty\), so \(N_H:=\bigcap_{h\in H/V_0}hV_0 h^{-1}\) would be open of finite index in \(H\); letting \(L_H:=(M^{\{p\}})^{N_H}\), the finite group \(H/N_H\) would have fixed field \((M^{\{p\}})^H=L_H^{H/N_H}\supsetneq k\), contradicting \((M^{\{p\}})^H\subseteq k(F_1)\cap k(F_2)=k\). Hence \(H\) and \(\operatorname{Aut}_k(M^{\{p\}})\) are **noncompact**, and \(U_0\backslash H/U_0\) is infinite.

Every \(\gamma\in\operatorname{Aut}_k(M^{\{p\}})\) extends to \(\tilde\gamma\in\operatorname{Aut}_k(M_{X_c})\) (since \(M_{X_c}\) is the maximal unramified extension of \(M^{\{p\}}\)), and the induced map \(U_0\backslash\operatorname{Aut}_k(M^{\{p\}})/U_0\to\pi_1(X_c)\backslash\operatorname{Aut}_k(M_{X_c})/\pi_1(X_c)\) is injective because restriction \(\pi_1(X_c)\twoheadrightarrow U_0\) preserves double cosets. Each double coset \(U_0\gamma U_0\) (\(\gamma\in H\)) thus produces a distinct normalized bi-étale self-span \(X_c\xleftarrow{f_\gamma}Z_\gamma\xrightarrow{g_\gamma}X_c\) whose Galois closures on both legs are quotients of the pro-\(p\) group \(U_0\) (hence finite \(p\)-groups). By [the coreless dichotomy](../../Theorems/towers/one_coreless_etale_correspondence_gives_infinitely_many_at_fixed_prime_support.md) with prime support \(S=\{p\}\), only finitely many such normalized self-spans have a core; hence infinitely many double cosets in \(U_0\backslash H/U_0\) yield pairwise non-isomorphic **coreless** pure pro-\(p\) self-spans of \(X_c\). Moreover, on \(C\), the preimages of the ramification clumps \(S_{X_c}\) (over \(\mathbf P^1(\mathbf F_p)\subset\mathbf P^1_x\)) and \(S_{X_{c'}}\) (over \(\mathbf P^1(\mathbf F_p)\subset\mathbf P^1_t\)) both equal \(u^{-1}(\{0,\infty\})\), and both \(A_0\) and \(A_1\) preserve the preimages of \(\mathbf P^1(\mathbf F_p)\) on \(Y_c\) and \(Y_{c'}\); therefore every \(\gamma\in H\) preserves the set of places of \(M^{\{p\}}\) over \(S_{X_c}\), giving \(f_\gamma^{-1}(S_{X_c})=g_\gamma^{-1}(S_{X_c})\).

For partner finiteness in Part 3, any curve \(Y\) of genus \(h\ge2\) sharing a connected finite étale cover with \(X_c\) whose monodromy groups are both \(p\)-groups satisfies \(M_p(Y)\cong M_p(X_c)\) by [primary confluence](../../Theorems/towers/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md), hence admits a representable finite étale atlas to the single effective orbifold \(M_p(X_c)\). By [partner finiteness](../../Theorems/towers/bounded_atlas_partner_finiteness.md), there are only finitely many isomorphism classes of genus-\(h\) curves admitting such an atlas. (For \(p=2,h=2\), the explicit \(2\)-primary class of \(X_c\) has size \(3\), corresponding to the three nonzero elements of the \(\mathbf F_2\)-plane \(c\langle1,d^2\rangle=\langle1,c\rangle\).)

Finally, for Part 4, if \(Z\to X\) is any connected finite étale cover of degree \(d\) with finite \(p\)-group monodromy, then factoring its Galois closure into cyclic degree-\(p\) étale steps and applying Deuring–Shafarevich and Riemann–Hurwitz gives \(\gamma_Z-1=d(\gamma_X-1)\) and \(g_Z-1=d(g_X-1)\), so \((\gamma_X-1)/(g_X-1)\) is invariant under pure pro-\(p\) étale equivalence. Applying [wild Artin–Schreier clump branching](../../Theorems/towers/wild_branching_along_a_clump_preserves_noncompactness.md) to a clumped coreless pure pro-\(p\) self-span of \(X_c\) over \(\overline{\mathbf F}_p\) with conductor jump \(m\ge1\) (\(p\nmid m\)) and a sufficiently large finite field \(\mathbf F_q\subset\overline{\mathbf F}_p\) yields a canonical Galois atlas \(X_{q,m}\to A_{q,m}\to X_c\) with noncompact \(\operatorname{Aut}_{\overline{\mathbf F}_p}(M_{X_{q,m}}^{\{p\}})\). Writing \(e=q^{m-\lfloor m/p\rfloor}\) for the inertia order at each point of \(S_{A_{q,m}}\) and \(d_{\mathrm{loc}}\) for the local different exponent of \(L_{q,m}(P)/K_P\), Deuring–Shafarevich and Riemann–Hurwitz on \(X_{q,m}\to A_{q,m}\) give
\[
  \frac{\gamma(X_{q,m})-1}{g(X_{q,m})-1}
  = \frac{(\gamma(X_c)-1)+|S_{X_c}|(1-1/e)}{(g(X_c)-1)+\frac{1}{2}|S_{X_c}|(d_{\mathrm{loc}}/e)}.
\]
By the conductor-discriminant formula for abelian \(p\)-extensions of \(k((t))\), the \((q-1)(e/q)\) characters in \(W_{q,m}(t)\) of leading pole order \(m\) each contribute \(m+1\) to \(d_{\mathrm{loc}}\), so \(d_{\mathrm{loc}}/e\ge(1-1/q)(m+1)\). Hence \(0<(\gamma(X_{q,m})-1)/(g(X_{q,m})-1)\to0\) as \(m\to\infty\), producing infinitely many distinct pure pro-\(p\) common-cover classes with noncompact \(\operatorname{Aut}_{\overline{\mathbf F}_p}(M^{\{p\}})\).

## Universal pro-\(p\) partner rigidity for \(p>2g+1\)

For Part 5, let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) in odd characteristic \(p\ge5\), and suppose \(p^r=\deg(X/M_p(X))>1\), so \(p^r\ge p\). We apply the degree bounds of [primary confluence](../../Theorems/towers/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md) at \(\ell=p>2\):
* If \(\gamma_X\ge2\), then \(p\le p^r\le p(\gamma_X-1)/(p-2)\), forcing \(p-2\le\gamma_X-1\le g-1\), i.e. \(p\le g+1<2g+1\) (and for \(g=2\), \(p\le3\)).
* If \(\gamma_X=1\), then \(p\le p^r\le g-1<2g+1\).
* If \(\gamma_X=0\), then \(X\to M_p(X)\) is Galois of order \(p^r\ge p\), so \(X\) admits an automorphism \(\sigma\in\operatorname{Aut}_k(X)\) of order \(p\). Let \(C=X/\langle\sigma\rangle\) have genus \(g_0\ge0\), and let \(s\ge0\) be the number of branch points of \(X\to C\) with ramification jumps \(m_1,\dots,m_s\ge1\) (\(p\nmid m_i\)). Riemann–Hurwitz gives \(2g-2=p(2g_0-2)+\sum_{i=1}^s(p-1)(m_i+1)\). If \(g_0\ge2\), then \(2g-2\ge2p\implies p\le g-1\); if \(g_0=1\), then \(s\ge1\) gives \(2g-2\ge2(p-1)\implies p\le g\); if \(g_0=0\), then \(2g-2>0\) forces \(\sum_{i=1}^s(m_i+1)\ge3\), giving \(2g-2\ge-2p+3(p-1)=p-3\), i.e. \(p\le 2g+1\).

Thus \(p>2g+1\) forces \(r=0\), i.e. \(M_p(X)=X\). When \(g=2\) and \(p=5\), equality \(2=-10+4\sum_{i=1}^s(m_i+1)\) forces \(s=1,m_1=2\), so \(X\) is an Artin–Schreier cover \(y^5-y=ax^2+bx+c\) (\(a\ne0\)), which after an affine change of \(x\) and translation of \(y\) is isomorphic to \(B:\,x^2=y^5-y\); hence \(M_5(X)=X\) for every genus-\(2\) curve \(X\not\cong_k B\).

Now assume \(M_p(X)=X\). If \(Y/k\) is any hyperbolic curve sharing a connected finite étale cover with \(X\) whose monodromy groups on both legs are finite \(p\)-groups, then [primary confluence](../../Theorems/towers/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md) gives \(M_p(Y)\cong M_p(X)=X\). Composing the canonical \(p\)-group-monodromy atlas \(Y\to M_p(Y)\) with \(M_p(Y)\xrightarrow{\sim}X\) gives a finite étale morphism \(Y\to X\) with finite \(p\)-group monodromy; when \(g(Y)=g\), its degree is \((g-1)/(g-1)=1\), forcing \(Y\cong_k X\).

Finally, let \(Z\to X\) be any connected finite étale cover with finite \(p\)-group monodromy, and let \(Q\le\operatorname{Aut}_k(Z)\) be any \(p\)-subgroup. Since both \(Z\to X\) and \(Z\to[Z/Q]\) factor into cyclic quotients of order \(p\), primary confluence gives \(M_p([Z/Q])\cong M_p(Z)\cong M_p(X)=X\), yielding a representable finite étale orbifold morphism \([Z/Q]\to X\). Because \(X\) is a smooth curve (trivial stabilizers everywhere), representability forces every stabilizer of \([Z/Q]\) to be trivial, so \(Q\) acts freely on \(Z\) and \(Z/Q\to X\) is finite étale with finite \(p\)-group monodromy. As every \(p\)-subgroup of \(\operatorname{Aut}_k(Z)\) acts freely on \(Z\), every point stabilizer in \(\operatorname{Aut}_k(Z)\) has order prime to \(p\); thus the hyperbolic effective orbifold \(\mathcal O=[Z/\operatorname{Aut}_k(Z)]\) is purely tame, whence \(\deg\omega_{\mathcal O}\ge1/42\) and \(|\operatorname{Aut}_k(Z)|=(2g(Z)-2)/\deg\omega_{\mathcal O}\le 84(g(Z)-1)\).
