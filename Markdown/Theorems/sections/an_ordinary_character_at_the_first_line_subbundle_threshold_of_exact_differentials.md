# Ordinary characters and Frobenius orbits on a quotient of the Jacobian

Let \(X\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of odd characteristic \(p\). Use \(m=p-1\) and the [abelian cover test](a_theta_test_for_rank_m_bundles_on_the_multiplication_cover.md) for \(P\subset J_X\) of dimension \(h=ms>0\). Use its cover \(u:Y\to X\), character \(T\), and line \(L_0\). Suppose
\[
             p\equiv\epsilon\pmod{em},\qquad \epsilon\in\{1,-1\}.
\]
Thus one can use the whole Jacobian when \(m\mid g\), and also Pryms of doubles of even Prym dimension in characteristic three. On each curve \(V\) use the absolute Frobenius convention \(B_V=F_*\mathcal O_V/\mathcal O_V\), equivalently [the relative bundle](../../Definitions/theta_cartier.md) \(B_{1,V^{(-1)}}\) on \(V\). Write \(B_1=B_X\).

**One coset.** For a line \(\beta\in J_X\) of finite order prime to \(p\), an [ordinary character](lifting_an_ordinary_character_section_makes_a_degree_zero_subline_positive.md) of the form
\[
                         T\otimes u^*(\beta z),\qquad z\in P
\]
exists if and only if all the cosets
\[
              L_0\beta^{-(\epsilon p)^i}P,\qquad i\ge0,
\]
miss \(W_s(B_1)\). This is a finite test on \(J_X/P\). If it passes, \(z\) can be taken of any sufficiently large prime order. Every line \(A\) with \(A\beta L_0^{-1}\) effective up to a twist from \(P\) then has a section after pullback and twisting by this character.

**Uniformly in the line.** If the image of \(W_s(B_1)\) in \(\operatorname{Pic}^s X/P\) is proper, one ordinary character \(T'\) of order dividing \(em\ell\) for any sufficiently large prime \(\ell\) satisfies
\[
          H^0(Y,u^*A\otimes T')\ne0
          \quad\text{for every line }A\text{ of degree at least }g-h+s .
\]
For \(P=J_X\) the hypothesis is precisely that \(B_1\) has no line subbundle of degree at least \(g/(p-1)\).

Under the same hypothesis, a single connected solvable Galois étale cover gives a filtration by positive lines for every rank-two bundle \(E\) of degree at least \(g-1\) with all quotient lines positive. Consequently one cover suffices for global generation, vanishing of the pullback maps on \(H^1\), and interpolation for every \(E(-Z)\) satisfying these bounds, including independent interpolation of bounded length upstairs.

[Proof](../../Proofs/sections/an_ordinary_character_at_the_first_line_subbundle_threshold_of_exact_differentials.md)
