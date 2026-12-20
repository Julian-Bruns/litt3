# Proof of the Heisenberg cover theorem inside Raynaud theta

[Statement](../../Theorems/jacobians/heisenberg_finite_etale_covers_inside_the_raynaud_theta_divisor.md).

## Existence of positive line subbundles of \(B_{1,X}\)

Fix \(s\ge0\) with \((p-1)s+1\le g\), put \(n=(p-1)s\), and choose any line bundle \(L_0\in\operatorname{Pic}^s(X^{(p)})\). Set \(B=B_{1,X}\otimes L_0^{-1}\) on \(X^{(p)}\), a vector bundle of rank \(p-1\), degree \((p-1)(g-1)-n\), and Euler characteristic \(\chi(B)=-n\). Write \(J=\operatorname{Pic}^0(X^{(p)})\) with principal polarization class \(\theta\), and let \(\mathcal P\) be the Poincaré bundle on \(X^{(p)}\times J\) normalized along a basepoint and \(X^{(p)}\times\{0\}\).

Choose a reduced effective divisor \(D_0\) on \(X^{(p)}\) of degree \(N\) sufficiently large that \(a:=\chi(B(D_0))=(p-1)N-n\ge1\) and \(H^1(X^{(p)},B(D_0)\otimes z)=0\) for every \(z\in J(k)\) (by Serre duality, any \(N>2g-1-\mu_{\min}(B)\) suffices). Pushing forward the short exact sequence \(0\to p_1^*B\otimes\mathcal P\to p_1^*B(D_0)\otimes\mathcal P\to p_1^*(B(D_0)|_{D_0})\otimes\mathcal P\to0\) along \(p_2:X^{(p)}\times J\to J\) gives a morphism of vector bundles \(u:\mathcal A\to\mathcal C\) on \(J\), where \(\mathcal A=p_{2*}(p_1^*B(D_0)\otimes\mathcal P)\) has rank \(a\), \(\mathcal C=p_{2*}(p_1^*(B(D_0)|_{D_0})\otimes\mathcal P)\cong\bigoplus_{x\in D_0}\mathcal P_x^{\oplus(p-1)}\) has rank \(a+n=(p-1)N\), and \(\ker(u_z)=H^0(X^{(p)},B\otimes z)\) at every \(z\in J(k)\).

Fix a prime \(\ell\ne p\) and work in \(H^*(-,\mathbf Q_\ell)\). Using \(\operatorname{ch}(\mathcal P)=1+\gamma-[pt]\otimes\theta\), \(\operatorname{ch}(p_1^*B(D_0))=(p-1)+\deg(B(D_0))[pt]\), and \(\operatorname{td}(T_{X^{(p)}})=1-(g-1)[pt]\), Grothendieck–Riemann–Roch gives
\[
  \operatorname{ch}(\mathcal A)
  = p_{2*}\Bigl(\bigl((p-1)+\deg(B(D_0))[pt]\bigr)\bigl(1+\gamma-[pt]\otimes\theta\bigr)\bigl(1-(g-1)[pt]\bigr)\Bigr)
  = a-(p-1)\theta.
\]
Hence \(c(\mathcal A)=e^{-(p-1)\theta}\) and the total Segre class is \(s(\mathcal A)=c(\mathcal A)^{-1}=e^{(p-1)\theta}\), while \(c(\mathcal C)=1\) since \(\mathcal C\) is a direct sum of algebraically trivial line bundles.

On the projective bundle \(\pi:\mathbf P(\mathcal A)=\operatorname{Proj}(\operatorname{Sym}\mathcal A^\vee)\to J\) of fibre dimension \(a-1\) with \(h=c_1(\mathcal O_{\mathbf P(\mathcal A)}(1))\), the morphism \(u:\mathcal A\to\mathcal C\) defines a global section \(s_u\in H^0(\mathbf P(\mathcal A),\mathcal O(1)\otimes\pi^*\mathcal C)\) whose zero scheme \(I=Z(s_u)\) has image \(\pi(I)=\{z\in J:H^0(X^{(p)},B\otimes z)\ne0\}=L_0^{-1}\cdot W_s(B_{1,X})\). By Fulton's localized top Chern class (Fulton, *Intersection Theory*, §14.1), the cycle class \(\beta=(\pi|_I)_*(s_u^![\mathbf P(\mathcal A)])\in A_{g-(n+1)}(\pi(I))\) has image in \(H^{2(n+1)}(J,\mathbf Q_\ell)\) equal to
\[
  \pi_*\bigl(c_{a+n}(\mathcal O(1)\otimes\pi^*\mathcal C)\bigr)
  = \pi_*(h^{a+n})
  = s_{(a+n)-(a-1)}(\mathcal A)
  = s_{n+1}(\mathcal A)
  = \frac{(p-1)^{n+1}}{(n+1)!}\,\theta^{n+1}.
\]
Because \(n+1=(p-1)s+1\le g\) and \(\theta\) is ample on \(J\), capping with \(\theta^{g-(n+1)}\) yields \(\frac{(p-1)^{n+1}}{(n+1)!}\,g!>0\), so \(\beta\ne0\) and \(\dim W_s(B_{1,X})=\dim\pi(I)\ge g-(p-1)s-1\). This proves Part 1.

## The Heisenberg cover and failure of generic vanishing

Assume now that \(g=ms\) with \(m,s\ge1\), \(p\nmid m\), and \((p-1)s+1\le g\). Then \((p-1)s<ms\), so \(\operatorname{rk}(B_{1,X})=p-1<m\), and by Part 1 the set \(W_s(B_{1,X})\) is nonempty. Apply the [abelian-cover theta test](../../Theorems/sections/a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) on \(X^{(p)}\) with \(P=J=J(X^{(p)})\), \(e=1\), \(\lambda=\mathrm{id}\), multiplier \(m\), and \(B=B_{1,X}\otimes L_0^{-1}\) (where \(L_0^{\otimes m}\cong f^*M\) and \(r=m^g\)). Because \(W_s(B_{1,X})\ne\varnothing\), there exists \(w_0\in J(k)\) with \(h^0(X^{(p)},B\otimes w_0)\ge1\). Hence for **every** \(z\in J(k)\),
\[
  N(z) = h^0\bigl(Y',\,u'^*(B_{1,X}\otimes z)\otimes T\bigr)
       = r\,h^0\bigl(X^{(p)},\,B_{1,X}\otimes E_R\otimes z\bigr)
       \ge r\max_{w\in J}h^0(X^{(p)},B\otimes w) \ge r = m^g,
\]
where \(E_R=f^*R\otimes L_0^{-1}\) has rank \(r=m^g\), degree zero, and pullback \(u'^*E_R\cong T^{\oplus r}\). In particular \(h^0(X^{(p)},B_{1,X}\otimes E_R\otimes z)\ge1\) for every \(z\in J(k)\), so \(B_{1,X}\otimes E_R\) has no theta divisor.

The cover \(u':Y'\to X^{(p)}\) is connected, finite étale, and Galois with group \(J[m]\) acting by translations \(t_a\) on \(J\). Since \(L=M^m\) has \(\phi_L=[m]\), every \(a\in J[m]\) satisfies \(t_a^*L\cong L\), so \(g^*S\cong S\) and hence \(g^*T\cong T\) for every \(g\in\operatorname{Gal}(Y'/X^{(p)})\). Let \(e'\mid m\) be the exact order of \(T\in\operatorname{Pic}^0(Y')\), fix a trivialization \(s_0:T^{\otimes e'}\xrightarrow{\sim}\mathcal O_{Y'}\), and let \(w':Z'\to Y'\) be the connected cyclic finite étale cover \(\operatorname{Spec}\bigoplus_{a=0}^{e'-1}T^{\otimes(-a)}\) of degree \(e'\) trivializing \(T\). For every \(g\in\operatorname{Gal}(Y'/X^{(p)})\), any isomorphism \(\varphi:g^*T\xrightarrow{\sim}T\) compares \(g^*s_0\) with \(s_0\) via a scalar \(c\in H^0(Y',\mathcal O_{Y'}^\times)=k^\times\); rescaling \(\varphi\) by \(c^{-1/e'}\) preserves \(s_0\) strictly and therefore defines a lift \(\tilde g\in\operatorname{Aut}(Z')\) commuting with the deck group \(\operatorname{Gal}(Z'/Y')\cong\mu_{e'}\). Hence \(v'=u'\circ w':Z'\to X^{(p)}\) is Galois of prime-to-\(p\) degree \(e'm^{2g}\), with \(\operatorname{Gal}(Z'/Y')\cong\mathbf Z/e'\mathbf Z\) central in \(\operatorname{Gal}(Z'/X^{(p)})\), and \(v'^*E_R\cong\mathcal O_{Z'}^{\oplus r}\).

By equivalence of finite étale sites under relative Frobenius \(F:X\to X^{(p)}\), the cover \(v':Z'\to X^{(p)}\) is canonically \(v^{(p)}:Z^{(p)}\to X^{(p)}\) for a unique connected Galois finite étale cover \(v:Z\to X\) with the same Galois group. Since \(v\) is étale, \(B_{1,Z}\cong v^{(p)*}B_{1,X}\), and since \(w'_*\mathcal O_{Z'}=\bigoplus_{a=0}^{e'-1}T^{\otimes(-a)}\) contains \(T\cong T^{\otimes(-(e'-1))}\) as a direct summand, the projection formula gives for every \(z\in J(k)\):
\[
  h^0\bigl(Z^{(p)},\,B_{1,Z}\otimes v^{(p)*}z\bigr)
  = h^0\bigl(Y',\,u'^*(B_{1,X}\otimes z)\otimes w'_*\mathcal O_{Z'}\bigr)
  \ge h^0\bigl(Y',\,u'^*(B_{1,X}\otimes z)\otimes T\bigr)
  \ge m^g.
\]
Thus \(v^{(p)*}(J(X^{(p)}))\subseteq\Theta_{1,Z}\). If \(\operatorname{Gal}(Z/X)\) were abelian (which includes the case \(e'=1\)), then because \(p\nmid|\operatorname{Gal}(Z/X)|\) the pushforward \(v'_*\mathcal O_{Z'}\) would split as a direct sum \(\bigoplus_\eta\eta\) of degree-zero line bundles on \(X^{(p)}\); by Raynaud's theorem each \(B_{1,X}\otimes\eta\) has a proper theta divisor in \(J(X^{(p)})\), giving \(h^0(Z^{(p)},B_{1,Z}\otimes v^{(p)*}z)=\sum_\eta h^0(X^{(p)},B_{1,X}\otimes\eta\otimes z)=0\) for general \(z\), a contradiction. Hence \(e'>1\) and \(\operatorname{Gal}(Z/X)\) is genuinely non-abelian.

For any connected prime-to-\(p\) abelian finite étale cover \(X'\to X\) and any connected component \(Z_{X'}\) of \(Z\times_X X'\), the cover \(Z_{X'}\to Z\) is connected finite étale abelian with Galois group \(H\le\operatorname{Gal}(X'/X)\) of prime-to-\(p\) order \(d'=[Z_{X'}:Z]\). Every character \(\psi\in\widehat H\) extends to a character \(\chi\in\widehat{\operatorname{Gal}(X'/X)}\), so its descended line bundle on \(Z^{(p)}\) is \(v^{(p)*}L_\chi^{(p)}\) with \(L_\chi^{(p)}\in J(X^{(p)})\). Summing over \(\psi\in\widehat H\) gives
\[
  a(Z_{X'}) = h^0\bigl(Z_{X'}^{(p)},\,B_{1,Z_{X'}}\bigr)
            = \sum_{\psi\in\widehat H}h^0\bigl(Z^{(p)},\,B_{1,Z}\otimes v^{(p)*}L_\chi^{(p)}\bigr)
            \ge d'\,m^g = [Z_{X'}:Z]\,m^g.
\]
When \(\gcd([X':X],m)=1\), the degrees \([X':X]\) and \([Z:X]=e'm^{2g}\mid m^{2g+1}\) are coprime, so \(Z\times_X X'\) is connected and \([Z_{X'}:Z]=[X':X]\). This proves Part 2.

## Universality on every étale tower

For Part 3, if \(g\ge p\) and \(p\nmid g\), take \(X_1=X\). Otherwise:
* If \(p\ge3\), choose \(k\ge1\) so that \(1+2^k(g-1)\ge p\) and \(p\nmid(1+2^k(g-1))\) (if \(p\mid(g-1)\), every large \(k\) gives \(1\bmod p\); if \(p\nmid(g-1)\), since \(2\not\equiv1\pmod p\) at least one of \(k,k+1\) avoids \(-1\bmod p\)), and let \(X_1\to X\) be any connected cyclic finite étale cover of degree \(2^k\).
* If \(p=2\) and \(g\) is even, [exact \(p\)-rank growth](../../Theorems/jacobians/p_rank_growth_in_every_abelian_tower_away_from_the_characteristic.md) supplies a connected cyclic prime-to-\(2\) finite étale cover \(X_0\to X\) with positive \(2\)-rank \(\gamma_{X_0}\ge1\). If \(g(X_0)\) is odd take \(X_1=X_0\); if \(g(X_0)\) is even, take a connected finite étale double cover \(X_1\to X_0\), whose genus \(g_1=1+2(g(X_0)-1)\ge3\) is odd.

In every case \(g_1\ge p\) and \(p\nmid g_1\), so applying Part 2 to \(X_1\) with \(s=1\) and \(m=g_1\) produces the asserted Heisenberg cover \(v:Z\to X_1\). The final remark follows immediately from Part 2 and [wild different slopes](../../Theorems/jacobians/wild_different_slopes_and_cartier_torsion_on_pullbacks.md).