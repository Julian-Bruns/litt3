# Raynaud theta bounds new Newton slopes in unramified cyclic \(p\)-towers

Let \(X/k\) be a smooth projective connected hyperbolic curve over an algebraically closed field of characteristic \(p>0\). Consider a connected unramified \(\mathbf Z_p\)-tower \(X_n\to X\). Assume its formal character direction meets the Raynaud theta divisor in finite order \(e\), as in the [Cartier kernel formula](raynaud_theta_controls_unramified_cyclic_p_towers.md). If \(\varphi(p^n)>2e\), all the Newton slopes of the new Prym at the step \(X_n\to X_{n-1}\) belong to
\[
 \left[0,\frac{e}{\varphi(p^n)}\right]\ \cup\
 \left[1-\frac{e}{\varphi(p^n)},1\right].
\]
Here the new Prym denotes the connected kernel of the Jacobian norm, up to isogeny. In particular the multiplicity of every fixed geometric simple isogeny class with a slope in \((0,1)\) stabilizes. Whenever the untwisted contact orders have a common bound, the slope bound is uniform over the tower directions with the same \(E_X\) as in the Cartier kernel formula.

For all smooth projective connected \(Y\) with **nonordinary Jacobian** and \(2\le g_Y\le h\), every étale map \(X_n\to Y\) descends to stage at most
\[
           m+\lfloor\log_p(4(h-1))\rfloor,\qquad
           \varphi(p^{m+1})>he,\quad m\ge0 .
\]
This holds simultaneously even with ordinary factors. Use \(E_X\) for \(e\) for uniformity over directions. If every factor of \(JY\) is nonordinary, stage \(m\) suffices even for separating maps. Both legs stay étale for an actual span.

## Arbitrary finite abelian first legs

Assume the [uniform bound \(E\) for all translates](raynaud_theta_controls_unramified_cyclic_p_towers.md) of its formal character directions. This holds for simple Jacobians and in genus two. For any connected finite abelian étale cover \(Z\to X\) with group \(G=G_p\times G_{p'}\), and any actual étale map \(Z\to Y\) to any \(Y\) as above, one can take the same bound \(N=m+\lfloor\log_p(4(h-1))\rfloor\) with \(E\) replacing \(e\), so that the map descends to
\[
 Z/\{g^{p^N}:g\in G_p\}.
\]
This source still maps étale to both endpoints. Its degree over \(X\) is at most \(|G_{p'}|p^{N\gamma_X}\). The bound on the \(p\)-exponent is independent of the order and rank of either deck factor. For Bolza, one may take any \(N\ge0\) with \(\varphi(p^{N+1})>2E\) in characteristic five.

The same degree bound holds with \(|G/P|\) in place of \(|G_{p'}|\) if the first leg has a geometric Galois closure \(T\to X\) with group \(G\), normal abelian Sylow \(p\)-subgroup \(P\), and abelian quotient \(G/P\), provided \(\gamma_{T/P}=\gamma_X\). If the initial source is \(Z=T/H\), the descended source is \(T/(H\,p^N P)\).

[Proof](../../Proofs/jacobians/raynaud_theta_bounds_newton_slopes_in_cyclic_p_towers.md)
