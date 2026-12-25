# Heisenberg covers inside the Raynaud theta divisor

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field \(k\) of characteristic \(p>0\). Write \(B_{1,X}=\ker(C_X:F_*\omega_X\to\omega_{X^{(p)}})\cong F_*\mathcal O_X/\mathcal O_{X^{(p)}}\) on \(X^{(p)}\) and \(\Theta_{1,Y}=\{N\in\operatorname{Pic}^0(Y^{(p)}):H^0(Y^{(p)},B_{1,Y}\otimes N)\ne0\}\) for the Raynaud theta divisor of any curve \(Y\).

1. **Positive line subbundles of \(B_{1,X}\).** For every integer \(s\ge0\) satisfying \((p-1)s+1\le g\), the Brill–Noether locus
   \[
     W_s(B_{1,X}) = \Bigl\{U\in\operatorname{Pic}^s\bigl(X^{(p)}\bigr) : H^0\bigl(X^{(p)},\,B_{1,X}\otimes U^{-1}\bigr)\ne0\Bigr\}
   \]
   is **nonempty** of dimension at least \(g-(p-1)s-1\), certified by the positive cycle class \(\frac{(p-1)^{(p-1)s+1}}{((p-1)s+1)!}\,\theta^{(p-1)s+1}\) on \(J(X^{(p)})\). In particular, \(W_1(B_{1,X})\ne\varnothing\) whenever \(g\ge p\).
2. **Failure of generic vanishing on Heisenberg covers.** Suppose \(g=ms\) for positive integers \(m,s\) with \(p\nmid m\) and \((p-1)s+1\le g\) (in particular \(m>p-1\); for example \(s=1,m=g\) whenever \(g\ge p\) and \(p\nmid g\)). Apply the [abelian-cover theta test](../sections/a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) on \(X^{(p)}\) with \(P=J(X^{(p)})\), \(e=1\), and multiplier \(m\): let \(u':Y'\to X^{(p)}\) be the pullback of \([m]:J(X^{(p)})\to J(X^{(p)})\) along the Abel map \(f\), let \(L_0\in\operatorname{Pic}^s(X^{(p)})\) satisfy \(L_0^{\otimes m}\cong f^*M\), let \(T=S\otimes u'^*L_0^{-1}\) be the resulting \(m\)-torsion line bundle on \(Y'\) of exact order \(e'\mid m\), and let \(v:Z\to X\) be the cover corresponding under relative Frobenius \(F:X\to X^{(p)}\) to the cyclic cover \(w':Z'\to Y'\) trivializing \(T\). Then:
   * \(v:Z\to X\) is Galois of prime-to-\(p\) degree \(e'm^{2g}\), with \(e'>1\) and a **genuinely non-abelian** two-step nilpotent Heisenberg Galois group \(1\to\mathbf Z/e'\mathbf Z\to\operatorname{Gal}(Z/X)\to J(X)[m]\to1\);
   * the étale-trivializable rank-\(m^g\) degree-zero vector bundle \(E_R=f^*R\otimes L_0^{-1}\) on \(X^{(p)}\) satisfies \(h^0(X^{(p)},B_{1,X}\otimes E_R\otimes z)\ge1\) for **every** \(z\in J(X^{(p)})\), so \(B_{1,X}\otimes E_R\) has **no theta divisor** in \(J(X^{(p)})\);
   * for **every** \(z\in J(X^{(p)})\),
     \[
       h^0\bigl(Z^{(p)},\,B_{1,Z}\otimes v^{(p)*}z\bigr)\ \ge\ m^g,
     \]
     so the **entire** pulled-back Jacobian \(v^{(p)*}(J(X^{(p)}))\) lies inside the Raynaud theta divisor \(\Theta_{1,Z}\) (and inside the rank-loss locus \(\{h^0(B_{1,Z}\otimes N)\ge m^g\}\));
   * for **every** connected prime-to-\(p\) abelian cover \(X'\to X\) and every connected component \(Z_{X'}\) of \(Z\times_X X'\), one has \(a(Z_{X'})\ge[Z_{X'}:Z]\,m^g\) (and whenever \(\gcd([X':X],m)=1\), \(Z\times_X X'\) is connected with \(a(Z\times_X X')\ge[X':X]\,m^g\)). In particular, no prime-to-\(p\) abelian pullback of \(Z\to X\) is ever ordinary, even when \(X\) itself is ordinary.
3. **Universality on every étale tower.** For **every** smooth projective connected curve \(X/k\) of genus \(g\ge2\) in **every** characteristic \(p\ge2\), there exists a cover \(X_1\to X\) of genus \(g_1\ge p\) with \(p\nmid g_1\) (taking \(X_1=X\) whenever \(g\ge p\) and \(p\nmid g\)), and therefore a Heisenberg cover \(v:Z\to X_1\) with \(v^{(p)*}(J(X_1^{(p)}))\subseteq\Theta_{1,Z}\) and \(a(Z_{X'})\ge[Z_{X'}:Z]\,g_1^{g_1}\) along every prime-to-\(p\) abelian cover \(X'\to X_1\). In particular, the wild-ramification implication \(\mu_x(f)\ge2\implies f^{(p)*}(J(X^{(p)}))\subseteq\Theta_{1,C}\) of [wild different slopes](wild_different_slopes_and_cartier_torsion_on_pullbacks.md) has **no converse**: a completely étale (zero Cartier-torsion) non-abelian cover can already force the entire pulled-back Jacobian into \(\Theta_{1,Z}\).

[Proof](../../Proofs/jacobians/heisenberg_finite_etale_covers_inside_the_raynaud_theta_divisor.md).