# Proof by Fourier–Mukai inversion on the Jacobian surface

[Statement](../../Theorems/jacobians/the_even_theta_double_of_the_duplication_cover_detects_degree_one_lines.md). The symmetric theta divisor satisfies \(i^*\mathcal O(\Theta)=\omega_X\) by adjunction. Noneffective theta characteristics exist since the effective ones are the six Weierstrass points among sixteen choices. The cover \(Y\) is smooth and étale over \(X\), and is connected since it is an ample divisor on an abelian surface. The identity \([2]^*\mathcal O(\Theta)=\mathcal O(4\Theta)\) gives \(\mathcal L^2=\mathcal O\). If \(\mathcal L\) were trivial, \(\mathcal O_Y(2\Theta)\) would carry the pullback linearization for \(J[2]\). The translations preserving \(\mathcal O_J(2\Theta)\) have nontrivial commutator pairing, the perfect Weil pairing on \(J[2]\). Restricting the isomorphisms to \(Y\) preserves the scalar commutators. Changing them on the connected projective curve only rescales them, so they cannot commute. Thus \(\mathcal L\ne\mathcal O\).

## The transform

Identify \(J\) with its dual by the polarization. Use the normalized symmetric Poincaré kernel and write \(\Phi\) for its derived Fourier–Mukai transform. We use [Mukai's inversion theorem, Theorem 2.2](https://doi.org/10.1017/S002776300001922X), \(\Phi^2=(-1)^*[-2]\). The rank-four bundle
\[
                R=\Phi(\mathcal O(-2\Theta))[2]
\]
is the Raynaud construction, cf. [Pauly, §2.2](https://arxiv.org/pdf/0804.3001#page=5). Here are the needed calculations in odd characteristic. A negative theta multiple has cohomology only in degree two under every degree-zero twist, by duality and vanishing for ample bundles on abelian varieties. For \(m=1,2\),
\[
     [m]^*\Phi(\mathcal O(-m\Theta))[2]
                  \simeq \mathcal O(m\Theta)^{\oplus m^2}.
\]
Indeed pull back the kernel by multiplication on the second factor. By the theorem of the square the twisted first-factor line becomes the pullback of \(\mathcal O(-m\Theta)\) along subtraction, tensored by the second-factor \(\mathcal O(m\Theta)\). Integrate in the first factor. Also \(R\otimes\xi\simeq R\) for \(\xi\in J[2]\), by translating \(\mathcal O(-2\Theta)\) before transforming.

The projection formula and the character decomposition of \([2]_*\mathcal O\) thus give, for \(B\) on \(X\),
\[
 h^0(Y,\pi^*B\otimes\mathcal O_Y(2\Theta))
             =4h^0(X,B\otimes i^*R).
\]
Indeed taking four copies on the left gives the sections of \(\pi^*(B\otimes i^*R)\), of dimension sixteen times the dimension on the right before multiplying by four.

## Lines and stable planes

If \(\Phi(i_*B)=\mathcal F[-1]\), symmetry of the kernel and the projection formula give
\[
       H^0(X,B\otimes i^*R)=H^1(J,\mathcal F(-2\Theta)).
\]
For \(B=\mathcal O_X\), the sequence cutting out \(\Theta\) gives \(\mathcal F=\mathcal I_0(\Theta)\). Indeed \(\Phi(\mathcal O_J)=k(0)[-2]\) and the map from \(\mathcal O(\Theta)\) to \(k(0)\) is nonzero by equivalence. For any degree-zero \(B\) obtain a translate of this answer by extending \(B\) to a degree-zero line on \(J\). The ideal of one point tensored with a negative principal polarization has first cohomology of dimension one. This gives the first formula by taking \(B=A\kappa^{-1}\).

For \(B=G\kappa^{-1}\), stability and degree zero give zero sections under every degree-zero twist. Thus \(\mathcal F\) is locally free of rank two by base change. Since \(B\) has trivial determinant its class on the curve is \(2[\mathcal O_X]\) in \(K_0\), by rank and determinant. Hence \(\det\mathcal F=\mathcal O(2\Theta)\) by the preceding line calculation. Now
\[
       \mathcal F(-2\Theta)\simeq\mathcal F^\vee,\qquad
       \Phi(\mathcal F)=(-1)^*i_*B[-1].
\]
By duality the required dimension on \(J\) is \(h^1(\mathcal F)\). The derived fibre of the last formula at the origin gives zero for this dimension when \(0\notin\Theta\), and two when \(0\in\Theta\). These are the two parity cases.

## The ordinary character

In characteristic three take \(G=B_{1,X}\) on the absolute Frobenius convention. A subline \(D\subset B_{1,X}\subset F_*\omega_X\) satisfies \(3\deg D\le2\) by adjunction, so \(G\) is stable. Its determinant is canonical by the perfect [alternating Cartier pairing](../cartier_and_spin/pairing_of_regular_exact_differentials.md). The bundle commutes with étale pullback. The section vanishing for \(G\) says that Frobenius on \(H^1(Y,\mathcal L)\) is injective, hence bijective, since \(\mathcal L^3=\mathcal L\). This is exactly the nontrivial character space in first coherent cohomology of the double. Equivalently its Prym is ordinary.
