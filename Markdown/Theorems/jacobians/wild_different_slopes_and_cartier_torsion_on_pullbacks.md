# Wild different slopes, Cartier torsion, and forced Raynaud-theta inclusion

Let \(f:C\to X\) be any finite separable morphism of smooth projective connected curves over an algebraically closed field \(k\) of characteristic \(p>0\), with \(g_X\ge0\). For each point \(x\in X\), write \(e_P\) and \(d_P\) for the ramification index and different exponent of \(f\) at \(P\in f^{-1}(x)\), and define the **minimum fibre different slope** and effective divisor on \(X\) by
\[
  \mu_x(f) = \min_{P\in f^{-1}(x)}\frac{d_P}{e_P}\in\mathbf Q_{\ge0},
  \qquad
  M_f = \sum_{x\in X}\lfloor\mu_x(f)\rfloor\cdot x.
\]
Note that \(\mu_x(f)<1\) if and only if at least one \(P\in f^{-1}(x)\) is unramified or tamely ramified, while \(\mu_x(f)\ge1\) forces every \(P\in f^{-1}(x)\) to be wildly ramified.

For every integer \(e\ge1\) with \(q=p^e\), let \(F^e:X\to X^{(q)}\) be the \(e\)-fold relative Frobenius, \(B_{e,X}=\ker(C^e_X:F^e_*\omega_X\to\omega_{X^{(q)}})\), \(\Theta_{e,C}=\{M\in\operatorname{Pic}^0(C^{(q)}):H^0(C^{(q)},B_{e,C}\otimes M)\neq0\}\), and \(\mathcal C_{f,e}=(f^{(q)}_*B_{e,C})/B_{e,X}\) on \(X^{(q)}\). Put
\[
  \lceil M_f/q\rceil = \sum_{x\in X}\left\lceil\frac{\lfloor\mu_x(f)\rfloor}{q}\right\rceil x^{(q)},
  \qquad
  \tau_e(f) = \deg(M_f)-\deg\bigl(\lceil M_f/q\rceil\bigr)
            = \sum_{x\in X}\left(\lfloor\mu_x(f)\rfloor-\left\lceil\frac{\lfloor\mu_x(f)\rfloor}{q}\right\rceil\right),
\]
and write \(\tau_\infty(f)=\sum_{x:\,\mu_x(f)\ge2}\bigl(\lfloor\mu_x(f)\rfloor-1\bigr)\) for its stable limit as \(q\to\infty\).

1. **Exact local elementary divisors and saturation.** At every point \(x\in X\), the \(q-1\) elementary divisors of the inclusion \(B_{e,X}\hookrightarrow f^{(q)}_*B_{e,C}\) at \(x^{(q)}\) are \(T^{s_{e,k}(x)}\) (\(0\le k\le q-2\)) with
   \[
     s_{e,k}(x) = \left\lfloor\frac{k+\mu_x(f)}{q}\right\rfloor,
     \qquad
     \operatorname{length}_{x^{(q)}}\!\bigl((\mathcal C_{f,e})_{\mathrm{tors}}\bigr)
     = \lfloor\mu_x(f)\rfloor - \left\lceil\frac{\lfloor\mu_x(f)\rfloor}{q}\right\rceil.
   \]
   Globally, the saturation of \(B_{e,X}\) inside \(f^{(q)}_*B_{e,C}\) is canonically the kernel
   \[
     \widetilde B_{e,X}(M_f)
     = \ker\Bigl(C^e_X:F^e_*\bigl(\omega_X(M_f)\bigr)\longrightarrow\omega_{X^{(q)}}\bigl(\lceil M_f/q\rceil\bigr)\Bigr),
   \]
   and \(\operatorname{length}\bigl((\mathcal C_{f,e})_{\mathrm{tors}}\bigr)=\tau_e(f)\). In particular, for any fixed \(e\ge1\), \(\tau_e(f)=0\) if and only if \(\mu_x(f)<2\) at every \(x\in X\), and \(\tau_e(f)=\tau_\infty(f)\) for all \(q>\max_x\mu_x(f)\).
2. **Uniform Cartier-kernel lower bound and forced Raynaud-theta inclusion.** For **every** degree-zero line bundle \(L\in\operatorname{Pic}^0(X^{(q)})\),
   \[
     h^0\bigl(C^{(q)},\,B_{e,C}\otimes f^{(q)*}L\bigr)\ \ge\ \tau_e(f).
   \]
   In particular, whenever \(\tau_e(f)>0\) (equivalently, some \(x\in X\) has \(\mu_x(f)\ge2\)), the entire pulled-back Jacobian \(f^{(q)*}(\operatorname{Pic}^0(X^{(q)}))\) lies inside the Raynaud-theta rank-loss locus
   \[
     \bigl\{M\in\operatorname{Pic}^0(C^{(q)}):h^0(C^{(q)},B_{e,C}\otimes M)\ge\tau_e(f)\bigr\}\ \subseteq\ \Theta_{e,C}.
   \]
3. **Persistence on every finite étale pullback from \(X\).** For **every** connected finite étale cover \(Y\to X\) of degree \(d\) and every connected component \(C_Y\) of \(C\times_X Y\), the induced map \(f_Y:C_Y\to Y\) satisfies \(\tau_e(f_Y)\ge d\,\tau_e(f)\), whence
   \[
     g_{C_Y}-\gamma_{C_Y}\ \ge\ \dim_k\ker\bigl(C^e_{C_Y}:H^0(C_Y,\omega_{C_Y})\to H^0(C_Y^{(q)},\omega_{C_Y^{(q)}})\bigr)\ \ge\ d\,\tau_e(f).
   \]
   In particular, \(a(C_Y)\ge d\,\tau_1(f)\) and \(\gamma_{C_Y}\le g_{C_Y}-d\,\tau_\infty(f)\), so \(C_Y\) is never ordinary whenever some \(x\in X\) has \(\mu_x(f)\ge2\). Conversely, if for some \(e\ge1\) either \(f^{(q)*}(\operatorname{Pic}^0(X^{(q)}))\not\subseteq\Theta_{e,C}\), or there exists a connected finite étale cover \(Y\to X\) of degree \(d\) and a component \(C_Y\) of \(C\times_X Y\) with \(\dim_k\ker(C^e_{C_Y})<d\) (for instance, if \(C_Y\) is ordinary, or if \(\liminf_m\dim\ker(C^e_{C_{Y_m}})/[Y_m:X]<1\) along some sequence of finite étale covers \(Y_m\to X\)), then every \(x\in X\) has at least one preimage \(P\in f^{-1}(x)\) with \(d_P/e_P<2\).

[Proof](../../Proofs/jacobians/wild_different_slopes_and_cartier_torsion_on_pullbacks.md).
