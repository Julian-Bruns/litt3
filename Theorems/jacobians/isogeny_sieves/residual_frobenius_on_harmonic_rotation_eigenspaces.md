# Residual Frobenius excludes rotation-equivariant harmonic towers

Over \(\overline{\mathbf F}_5\), let \(X=O_{3r}:y^2=x^{6r}+x^{3r}+1\), where \(r\ge1\) and \(5\nmid r\). Use the rotation \(\sigma(x,y)=(\zeta_{3r}x,y)\). Consider any finite étale first leg over \(X\) whose geometric Galois closure has normal \(5\)-Sylow group and abelian tame quotient \(G\). Require \(\sigma\) to lift to the \(G\)-cover over \(X\), acting on the characters of each nontrivial \(\ell\)-primary part by a primitive cube-root scalar. Here the prime support \(S\) of \(G\) consists of primes \(\ell\equiv1\bmod3\).

Let \(W(T)=T^2+T+25\) and let \(L_\ell\) be the order of \(T\) in \((\mathbf F_\ell[T]/W)^\times\). Put \(D=\operatorname{lcm}(24,(L_\ell)_{\ell\in S})\). Let \(b_\ell\) be the greatest \(\ell\)-adic valuation of \(\lambda^D-1\) for the two roots \(\lambda\) of \(W\) in \(\overline{\mathbf Q}_\ell\). Put \(f_\ell=\min\{f\ge1:\ell^f>32\}\). For a character occurring in the Cartier kernel of the tame quotient source, the valuation of its order at \(\ell\) is at most \(b_\ell+2f_\ell-2\). This is uniform in \(r\).

If moreover all the following tests hold, the entire Galois closure is ordinary and no common finite étale source with any nonordinary endpoint can have this first leg.

- Every \(\ell\in S\) is greater than \(32\), \(W\bmod\ell\) is irreducible, and \(T^{L_\ell}-1\) is nonzero modulo \((\ell^2,W)\).
- For distinct \(\ell,q\in S\), \(\ell\nmid L_q\).
- For every nonempty \(I\subseteq S\),
  \[
  \operatorname{lcm}_{\ell\in I}(L_\ell)>4+6\prod_{\ell\in I}\ell .
  \]

In particular these tests hold for \(S=\{43,61,73,79,151,193,277,283,409,523,541,613\}\) and its subsets. The \(5\)-Sylow may be nonabelian and its order is arbitrary. The rotation condition is on the tame stage only.

[Proof and exact prime checks](../../../Proofs/jacobians/isogeny_sieves/residual_frobenius_on_harmonic_rotation_eigenspaces.md)
