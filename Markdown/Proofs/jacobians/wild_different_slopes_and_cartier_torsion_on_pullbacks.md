# Proof of the wild different-slope Cartier-torsion formula

[Statement](../../Theorems/jacobians/wild_different_slopes_and_cartier_torsion_on_pullbacks.md).

## Elementary divisors and saturation

Fix a point \(x\in X\) with local uniformizer \(t_X\), so that \(T=t_X^q\) is a local uniformizer of \(X^{(q)}\) at \(x^{(q)}\). Since \(C^e_X(t_X^{qm+k}\,dt_X)=0\) for \(0\le k\le q-2\) and \(C^e_X(t_X^{qm+q-1}\,dt_X)=t_{X^{(q)}}^m\,dt_{X^{(q)}}\), the locally free \(\mathcal O_{X^{(q)}}\)-module \(B_{e,X}=\ker(C^e_X:F^e_*\omega_X\to\omega_{X^{(q)}})\) has completed \(k[[T]]\)-basis \(e_k=t_X^k\,dt_X\) (\(0\le k\le q-2\)).

Let \(\eta=\sum_{k=0}^{q-2}a_k(T)e_k\in B_{e,X}\otimes_{k[[T]]}k((T))\). Because \(T=t_X^q\) is a \(q\)-th power in \(k(X)\subseteq k(C)\), functoriality of the Cartier operator gives \(C^e_C(f^*\eta)=f^{(q)*}C^e_X(\eta)=0\). By definition of \(B_{e,C}=\ker(C^e_C:F^e_*\omega_C\to\omega_{C^{(q)}})\), the meromorphic \(C^e_C\)-killed form \(f^*\eta\) lies in \((f^{(q)}_*B_{e,C})_{x^{(q)}}\) if and only if it is regular at every point \(P\in f^{-1}(x)\).

At any \(P\in f^{-1}(x)\) with ramification index \(e_P\) and different exponent \(d_P\), we have \(\operatorname{ord}_P(T)=q e_P\) and
\[
  \operatorname{ord}_P\bigl(a_k(T)e_k\bigr) = \bigl(q\operatorname{ord}_T(a_k)+k\bigr)e_P + d_P.
\]
As \(k\) varies over \(\{0,1,\dots,q-2\}\), the integers \(q\operatorname{ord}_T(a_k)+k\) lie in pairwise distinct residue classes modulo \(q\), so the valuations \(\operatorname{ord}_P(a_k(T)e_k)\) are pairwise distinct whenever nonzero. No leading-term cancellation can occur among distinct \(k\), whence
\[
  \operatorname{ord}_P(f^*\eta) = \min_{0\le k\le q-2}\Bigl(\bigl(q\operatorname{ord}_T(a_k)+k\bigr)e_P+d_P\Bigr).
\]
Thus \(f^*\eta\in(f^{(q)}_*B_{e,C})_{x^{(q)}}\) if and only if, for every \(0\le k\le q-2\) and every \(P\in f^{-1}(x)\),
\[
  -\operatorname{ord}_T(a_k)\ \le\ \left\lfloor\frac{k+d_P/e_P}{q}\right\rfloor,
\]
that is, \(-\operatorname{ord}_T(a_k)\le s_{e,k}(x):=\min_{P\in f^{-1}(x)}\lfloor(k+d_P/e_P)/q\rfloor=\lfloor(k+\mu_x(f))/q\rfloor\).

Consequently the saturation of \((B_{e,X})_{x^{(q)}}\) in \((f^{(q)}_*B_{e,C})_{x^{(q)}}\) is \(\bigoplus_{k=0}^{q-2}k[[T]]\cdot T^{-s_{e,k}(x)}e_k\), proving the elementary-divisor formula. Writing \(n_x=\lfloor\mu_x(f)\rfloor\), we have \(\lfloor(k+\mu_x(f))/q\rfloor=\lfloor(k+n_x)/q\rfloor\) for every integer \(k\), and by Hermite's identity \(\sum_{k=0}^{q-1}\lfloor(k+n_x)/q\rfloor=n_x\),
\[
  \operatorname{length}_{x^{(q)}}\!\bigl((\mathcal C_{f,e})_{\mathrm{tors}}\bigr)
  = \sum_{k=0}^{q-2}\left\lfloor\frac{k+n_x}{q}\right\rfloor
  = n_x - \left\lfloor\frac{n_x+q-1}{q}\right\rfloor
  = n_x - \left\lceil\frac{n_x}{q}\right\rceil.
\]
Moreover, the condition \(-\operatorname{ord}_T(a_k)\le\lfloor(k+n_x)/q\rfloor\) is equivalent to \(q\operatorname{ord}_T(a_k)+k\ge -n_x\), i.e. \(\operatorname{ord}_x(\eta)\ge -n_x\), so the saturation equals \(\widetilde B_{e,X}(M_f)=\ker\bigl(C^e_X:F^e_*(\omega_X(M_f))\to\omega_{X^{(q)}}(\lceil M_f/q\rceil)\bigr)\). The Cartier map \(C^e_X\) is surjective onto \(\omega_{X^{(q)}}(\lceil M_f/q\rceil)\) because \(qm+q-1\ge -n_x\iff -m\le\lfloor(n_x+q-1)/q\rfloor=\lceil n_x/q\rceil\).

For any point \(P\in f^{-1}(x)\) with local uniformizer \(t_P\), write \(f^*t_X=\sum_{n\ge e_P}c_n t_P^n\) with \(c_{e_P}\neq0\). Then \(d_P=\operatorname{ord}_P(f^*dt_X)=\operatorname{ord}_P\!\bigl(\sum_{n\ge e_P}n c_n t_P^{n-1}\bigr)\). If \(p\nmid e_P\), then \(e_P c_{e_P}\neq0\), so \(d_P=e_P-1\) and \(d_P/e_P<1\); if \(p\mid e_P\), then the \(t_P^{e_P-1}\) term vanishes, so \(d_P\ge e_P\) and \(d_P/e_P\ge1\). Finally, for any \(q=p^e\ge2\) and integer \(n_x\ge0\), we have \(n_x-\lceil n_x/q\rceil=0\) if and only if \(n_x\le1\) (since \(n_x\ge2\implies\lceil n_x/q\rceil\le\lceil n_x/2\rceil<n_x\)), and for \(q>n_x\ge2\) we have \(\lceil n_x/q\rceil=1\), giving stabilization at \(\tau_\infty(f)\). This proves Part 1.

## Uniform lower bound and étale pullbacks

For Part 2, take any \(L\in\operatorname{Pic}^0(X^{(q)})\). If \(M_f=0\) then \(\tau_e(f)=0\) and the bound is trivial, so assume \(M_f>0\) (whence \(\lceil M_f/q\rceil>0\)). Tensoring the short exact sequence
\[
  0\longrightarrow \widetilde B_{e,X}(M_f)
   \longrightarrow F^e_*\bigl(\omega_X(M_f)\bigr)
   \xrightarrow{\ C^e_X\ } \omega_{X^{(q)}}\bigl(\lceil M_f/q\rceil\bigr)
   \longrightarrow 0
\]
by \(L\) and using the projection formula together with the injection \(\widetilde B_{e,X}(M_f)\hookrightarrow f^{(q)}_*B_{e,C}\) yields
\[
  h^0\bigl(C^{(q)},\,B_{e,C}\otimes f^{(q)*}L\bigr)
  \ge h^0\bigl(X^{(q)},\,\widetilde B_{e,X}(M_f)\otimes L\bigr)
  \ge h^0\bigl(X,\,\omega_X(M_f)\otimes F^{e*}L\bigr)
      - h^0\bigl(X^{(q)},\,\omega_{X^{(q)}}(\lceil M_f/q\rceil)\otimes L\bigr).
\]
Since \(\deg(-M_f)<0\) and \(\deg(-\lceil M_f/q\rceil)<0\), Serre duality gives \(h^1(X,\omega_X(M_f)\otimes F^{e*}L)=0\) and \(h^1(X^{(q)},\omega_{X^{(q)}}(\lceil M_f/q\rceil)\otimes L)=0\) for every \(g_X\ge0\). Riemann–Roch therefore evaluates the right-hand side as
\[
  (g_X-1+\deg M_f)-(g_X-1+\deg\lceil M_f/q\rceil)=\tau_e(f).
\]
Whenever \(\tau_e(f)>0\), this places all of \(f^{(q)*}(\operatorname{Pic}^0(X^{(q)}))\) inside the indicated rank-loss locus in \(\Theta_{e,C}\).

For Part 3, let \(u:Y\to X\) be any connected finite étale cover of degree \(d\) and let \(C_Y\) be any connected component of \(C\times_X Y\), with induced finite separable surjection \(f_Y:C_Y\to Y\). For every \(y\in Y\) lying over \(x=u(y)\in X\), the fibre \(f_Y^{-1}(y)\) is nonempty and every \(Q\in f_Y^{-1}(y)\) maps étale to a point \(P\in f^{-1}(x)\) with identical ramification index \(e_Q=e_P\) and different exponent \(d_Q=d_P\). Hence
\[
  \mu_y(f_Y) = \min_{Q\in f_Y^{-1}(y)}\frac{d_Q}{e_Q}
             \ge \min_{P\in f^{-1}(x)}\frac{d_P}{e_P}
             = \mu_x(f).
\]
Since \(n\mapsto n-\lceil n/q\rceil\) is nondecreasing on \(\mathbf Z_{\ge0}\), summing over the \(d\) points \(y\in u^{-1}(x)\) for each \(x\in X\) yields \(\tau_e(f_Y)\ge d\,\tau_e(f)\). Applying Part 2 to \(f_Y:C_Y\to Y\) at \(L=\mathcal O_{Y^{(q)}}\) gives \(\dim_k\ker(C^e_{C_Y})=h^0(C_Y^{(q)},B_{e,C_Y})\ge\tau_e(f_Y)\ge d\,\tau_e(f)\).

For the upper bound \(g_{C_Y}-\gamma_{C_Y}\ge\dim_k\ker(C^e_{C_Y})\), Serre duality for \(F^e:C_Y\to C_Y^{(q)}\) identifies \(C^e_{C_Y}\) as the \(k\)-linear dual of \(F^{e*}:H^1(C_Y^{(q)},\mathcal O_{C_Y^{(q)}})\to H^1(C_Y,\mathcal O_{C_Y})\), which is the \(k\)-linearization of the \(e\)-th iterate \(\phi^e\) of absolute Frobenius \(\phi\) on \(H^1(C_Y,\mathcal O_{C_Y})\). Hence \(\dim_k\ker(C^e_{C_Y})=\dim_k\operatorname{coker}(F^{e*})=\dim_k\ker(\phi^e)\). Under the Fitting decomposition \(H^1(C_Y,\mathcal O_{C_Y})=H^1_{\mathrm{ss}}\oplus H^1_{\mathrm{nilp}}\) for \(\phi\), the operator \(\phi\) is bijective on \(H^1_{\mathrm{ss}}\) (of dimension \(\gamma_{C_Y}\)), so \(\ker(\phi^e)\subseteq H^1_{\mathrm{nilp}}\) and \(\dim_k\ker(C^e_{C_Y})\le\dim_k H^1_{\mathrm{nilp}}=g_{C_Y}-\gamma_{C_Y}\). Taking \(e=1\) gives \(a(C_Y)=\dim_k\ker(C^1_{C_Y})\ge d\,\tau_1(f)\), and taking \(q>\max_x\mu_x(f)\) gives \(\gamma_{C_Y}\le g_{C_Y}-d\,\tau_\infty(f)\). Finally, since \(\tau_e(f)\in\mathbf Z_{\ge0}\) and \(\tau_e(f)=0\iff\mu_x(f)<2\) for all \(x\in X\), any of the hypotheses in the converse forces \(\tau_e(f)=0\), whence every \(x\in X\) has a preimage \(P\in f^{-1}(x)\) with \(d_P/e_P<2\).
