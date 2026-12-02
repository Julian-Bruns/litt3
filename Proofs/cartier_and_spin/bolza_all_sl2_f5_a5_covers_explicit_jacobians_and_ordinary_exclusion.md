# Proof of Explicit Equations, Jacobian Decompositions, and Universal Ordinary-Curve Exclusion for All \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-Liftable \(A_5\)-Covers of the Bolza Curve

Let \(k = \overline{\mathbf F}_5\) and \(B : y^2 = x^5 - x\).

## Step 1: Three \((\operatorname{Aut}(B) \times \operatorname{Gal}(k/\mathbf F_5))\)-orbits

By [Exact Bolza Verschiebung on \(\mathbf P^3\) and complete census of all \(\mathrm{SL}_2(\mathbf F_5)\)-covers](../../Theorems/cartier_and_spin/exact_bolza_verschiebung_on_p3_and_complete_census_of_all_sl2_f5_covers.md), the \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of \(B\) decompose under \(\operatorname{Aut}(B)/\langle\iota_B\rangle \cong \mathrm{PGL}_2(\mathbf F_5)\) into:
- **Orbit A:** one \(\operatorname{Aut}(B)\)-orbit of size \(60\) (moduli field \(\mathbf F_{5^3}\), point stabilizer of order \(120/60 = 2\));
- **Orbit B:** two \(\operatorname{Aut}(B)\)-orbits of size \(20\) (moduli field \(\mathbf F_{5^4}\), point stabilizer of order \(120/20 = 6\), i.e., \(S_3\));
- **Orbit C:** three \(\operatorname{Aut}(B)\)-orbits of size \(30\) (moduli field \(\mathbf F_{5^6}\), point stabilizer of order \(120/30 = 4\)).

Direct action of \(\operatorname{Frob}_5\) on the moduli points in \(\mathbf P^3/\mathcal H_2\) verifies that:
- on Orbit C, starting from the trope-plane point \([0 : u_C : 0 : 1 + u_C] \in \mathbf P^3(\mathbf F_{5^6})\) with \(u_C^6 + u_C^5 + 2u_C^4 + u_C^3 + 3u_C^2 + 3u_C + 2 = 0\), the \(\operatorname{Aut}(B)\)-orbit in \(\mathbf P^3/\mathcal H_2\) has size \(30\) and the \((\operatorname{Aut}(B) \times \langle\operatorname{Frob}_5\rangle)\)-orbit has size \(90\);
- on Orbit B, only Orbit B has stabilizer order divisible by \(3\), and each \(S_3\)-stabilizer contains a unique subgroup \(C_3 \subset \mathrm{PGL}_2(\mathbf F_5)\) out of the \(10\) conjugates, so each \(\operatorname{Aut}(B)\)-orbit of size \(20\) contains \(20 \cdot 1 / 10 = 2\) covers fixed by a given \(C_3\) (hence \(4\) in total across the two orbits of size \(20\)). As shown in Step 3 below, these \(4\) \(C_3\)-invariant covers correspond to the four roots of the irreducible quartic \(\lambda^4 + 3\lambda^2 + 3 = 0\) over \(\mathbf F_5\), which form a single \(\operatorname{Gal}(\mathbf F_{5^4}/\mathbf F_5)\)-orbit, proving that \(\operatorname{Frob}_5\) swaps the two \(\operatorname{Aut}(B)\)-orbits of size \(20\).

Because \(\operatorname{Aut}(B)\) and \(\operatorname{Gal}(k/\mathbf F_5)\) preserve the geometric isogeny decomposition of \(J(Z_5)\), the \(5\)-rank \(\gamma(Z_5)\), and the existence of finite étale morphisms \(Z_5 \to Y\) to ordinary curves, it suffices to compute one explicit representative from each of the three orbits A, B, and C.

## Step 2: Explicit Lange–Stuhler equations and exact Jacobians for Orbits A and C

On \(B : y^2 = x^5 - x\) with uniformizer \(t = x^2/y\) at \(\infty\) (so \(x = t^{-2} + O(t^6)\), \(y = t^{-5} + O(t^3)\)), a rank-\(2\) bundle \(E \in \mathcal SU_B(2, \mathcal O_B)\) on the trope plane \(X_0 = 0\) is given as an extension \(0 \to \mathcal O(-\infty) \to E \to \mathcal O(\infty) \to 0\) with Čech transition matrix
\[
g(t) = \begin{pmatrix} t^{-1} & h(t) \\ 0 & t \end{pmatrix}, \qquad h(t) = c_0 t^{-4} + c_1 t^{-2} + c_2,
\]
where \([0 : c_0 : c_1 : c_2] \in \mathbf P^3\) are Cassels–Flynn coordinates. Since \(\infty\) is \(\mathbf F_5\)-rational, \(F_{\mathrm{abs}}^* E\) has transition matrix \(g_5(t) = \begin{pmatrix} t^{-5} & h^{(5)}(t) \\ 0 & t^5 \end{pmatrix}\) at \(\infty\). A morphism \(M \in \operatorname{Hom}(F_{\mathrm{abs}}^* E, E)\) is an affine matrix \(M(x, y) \in M_2(k[x, y]/(y^2 - x^5 + x))\) such that \(N(t) = g(t) M(t) g_5(t)^{-1}\) is regular at \(t = 0\). By Lange–Stuhler, the associated \(\mathrm{PGL}_2(\mathbf F_5)\)-torsor (giving the finite étale degree-\(6\) cover \(Z_6 = \mathbf P(E)^{\text{flat}} \to B\)) is cut out by the projective flat-section equation \(M(x, y) \cdot v^{(5)} = v\), i.e. for \(v = [z : 1]^T\):
\[
m_{21} z^6 - m_{11} z^5 + m_{22} z - m_{12} = 0,
\]
and is everywhere étale precisely when \(\det(M) \in k^*\) is a nonzero constant and \(N(0)\) is invertible.

### Orbit A (moduli field \(\mathbf F_{5^3}\))
Taking \([0 : 1 : u_A : 1 + u_A]\) over \(\mathbf F_{125} = \mathbf F_5(w)\) (with \(w\) the Conway generator \(w^3 + 3w + 3 = 0\)), solving the linear system for regularity of \(g(t) M(t) g_5(t)^{-1}\) at \(t = 0\) yields a \(1\)-dimensional solution space spanned (after normalizing \(m_{21} = y\)) by \(m_{21} = y\), \(m_{11} = P_{11}^A(x)\), \(m_{22} = P_{22}^A(x)\), \(m_{12} = y P_{12}^A(x)\) where:
- \(P_{11}^A(x) = (w + 1) x^4 + (2w + 1) x^3 + (-w^2 - w + 1) x^2 + (2w^2 + 2w + 1) x + (2w^2 + 2w)\),
- \(P_{22}^A(x) = (-2w^2 + w) x^{10} + (w^2 + 2w) x^6 + (w^2 + 2w + 1) x^5 + (-w^2 - 2w) x^2 + (2w^2 - w + 2) x + (-2w^2 + w + 2)\),
- \(P_{12}^A(x) = (-w^2 + 2w + 1) x^9 + (-2w + 2) x^8 + (w^2 + 2w + 2) x^7 + (2w^2 - w + 1) x^6 + (w^2 - w - 1) x^5 + (-2w^2 - w - 1) x^4 + (-2w^2 - w + 1) x^3 + (2w^2 - 2) x^2 + (2w^2 + w + 2) x + (-w^2 + w - 2)\).

Direct polynomial identity verifies \(P_{11}^A P_{22}^A - (x^5 - x) P_{12}^A = \det(M_A) \in \mathbf F_{125}^* \setminus (\mathbf F_{125}^*)^2\) (constant non-square), and at \(t = 0\) we have \(N(0) = \operatorname{diag}(a_\infty, d_\infty)\) with \(a_\infty / d_\infty = 4w^2 + 4w + 2 \ne 0\). Moreover, \(P_{11}^A(x_W) \ne 0\) and \(P_{22}^A(x_W) \ne 0\) for all \(x_W \in \mathbf F_5\). Thus the involution \(\tilde\iota(x, y, z) = (x, -y, -z)\) lifts \(\iota_B\) and fixes exactly \(z = 0\) and \(z = \infty\) above each of the \(6\) Weierstrass points \(W \in B\) (cycle type \((1, 1, 2, 2)\) on \(Z_6|_W\), hence even involution of cycle type \((2, 2, 1)\) with \(1\) fixed point on \(Z_5|_W\)). By Riemann–Hurwitz, \(g(C) = g(Z_6/\langle\tilde\iota\rangle) = 1\) and \(g(X_{A_5}) = g(Z_5/\langle\tilde\iota\rangle) = 2\).

Because \(\det(M_A)\) is a non-square in \(\mathbf F_{125}\), Frobenius over \(\mathbf F_{125}\) lies in \(S_5 \setminus A_5\) (cycle types \((1,1,4), (2,2,2), (6)\) on \(Z_6\) contributing \((2, 0, 0)\) points to \(Z_6\) and \((1, 3, 0)\) points to \(Z_5\)), while over \(\mathbf F_{5^6}\) it lies in \(A_5\) (cycle types \((1^6), (1^2, 2^2), (1, 5), (3^2)\) contributing \((6, 2, 1, 0)\) to \(Z_6\) and \((5, 1, 0, 2)\) to \(Z_5\)). Counting fibers on both \(B\) and its \(\tilde\iota\)-twist \(y_0^2 = \nu^{-1}(x^5 - x)\) over \(\mathbf F_{125}\) and \(\mathbf F_{5^6}\) yields:
- Over \(\mathbf F_{125}\): \(a_{125}(C) = -22\); \(s_1(\operatorname{Prym}(Z_5/B)) = 4\); \(s_1(X_{A_5}) = 4\); \(s_1(\mathrm{Comp}) = 0\).
- Over \(\mathbf F_{5^6}\): \(a_{5^6}(C) = +234 = (-22)^2 - 2 \cdot 125\) (exact genus-\(1\) consistency check, giving \(C \cong_k E_{j=1728}\)); \(s_2(\operatorname{Prym}(Z_5/B)) = +520\); \(s_2(X_{A_5}) = +20\); \(s_2(\mathrm{Comp}) = +500\).

By Newton's identities for \(2\)-dimensional abelian varieties over \(\mathbf F_{125}\):
\[
P_{X_{A_5}/\mathbf F_{125}}(T) = T^4 - 4 T^3 + 2 T^2 - 500 T + 15625 = (T^2 - 18 T + 125)(T^2 + 14 T + 125),
\]
\[
P_{\mathrm{Comp}/\mathbf F_{125}}(T) = T^4 - 250 T^2 + 15625 = (T^2 - 125)^2.
\]
Hence \(J(X_{A_5}) \sim_k E_{j=2} \times E_{j=4}\) (ordinary) and \(\mathrm{Comp} \sim_k E_{\mathrm{ss}}^2\) (supersingular, \(5\)-rank \(0\)).

### Orbit C (moduli field \(\mathbf F_{5^6}\))
Taking \([0 : u_C : 0 : 1 + u_C] \in \mathbf P^3(\mathbf F_{5^6})\) with \(u_C^6 + u_C^5 + 2u_C^4 + u_C^3 + 3u_C^2 + 3u_C + 2 = 0\), solving the identical linear system over \(\mathbf F_{5^6} = \mathbf F_5(b)\) yields a \(1\)-dimensional solution space with \(m_{21} = y\), \(m_{11} = P_{11}^C(x)\) (purely even quartic), \(m_{22} = P_{22}^C(x)\), \(m_{12} = y P_{12}^C(x)\), constant **square** determinant \(\det(M_C) = 3b^5 + b^4 + 3b^3 + 4b + 2 \in (\mathbf F_{5^6}^*)^2\), nonzero \(a_\infty/d_\infty\), and \(P_{11}^C(x_W) \ne 0\), \(P_{22}^C(x_W) \ne 0\) for all \(x_W \in \mathbf F_5\). Again \(\tilde\iota(x, y, z) = (x, -y, -z)\) fixes exactly \(2\) points of \(Z_6|_W\) and \(1\) point of \(Z_5|_W\) at all \(6\) Weierstrass points, giving \(g(C) = 1\) and \(g(X_{A_5}) = 2\).

Exhaustive untwisted and \(\tilde\iota\)-twisted fiber counts over \(\mathbf F_{5^6}\) (\(q = 15625\)) give:
- \(a_{5^6}(C) = -246\),
- \(s_1(\operatorname{Prym}(Z_5/B)/\mathbf F_{5^6}) = +160\),
- \(s_1(X_{A_5}/\mathbf F_{5^6}) = -340\),
- \(\operatorname{Tr}(\operatorname{Frob}_{5^6} \mid \mathrm{Comp}) = 160 - (-340) = +500 = +4\sqrt{5^6}\).

Since \(\dim(\mathrm{Comp}) = 2\), the four Frobenius eigenvalues \(\alpha_1, \dots, \alpha_4\) of \(\operatorname{Frob}_{5^6}\) on \(H^1_{\text{ét}}(\mathrm{Comp}, \mathbf Q_\ell)\) each satisfy \(|\alpha_i| = \sqrt{5^6} = 125\) and \(\sum_{i=1}^4 \alpha_i = +500 = 4 \cdot 125\). By the triangle inequality, \(\alpha_1 = \alpha_2 = \alpha_3 = \alpha_4 = +125\) unconditionally, so \(P_{\mathrm{Comp}/\mathbf F_{5^6}}(T) = (T - 125)^4\) and \(\mathrm{Comp} \sim_k E_{\mathrm{ss}}^2\) (\(5\)-rank \(0\)).

## Step 3: Explicit Lange–Stuhler equation and exact supersingular complement for Orbit B

Over \(\mathbf F_5\), consider the smooth projective genus-\(2\) curve \(B' : w^2 = 1 + 2 z^6\), which has \(L(B'/\mathbf F_5, T) = (1 + 5 T^2)^2\) and is isomorphic to Bolza \(B\) over \(\mathbf F_{25}\). The automorphism \(\omega : (z, w) \mapsto (\zeta_3 z, w)\) (\(\zeta_3 \in \mathbf F_{25} \setminus \mathbf F_5\)) generates a subgroup \(C_3 \subset \mathrm{PGL}_2(\mathbf F_5) \cong \operatorname{Aut}(B')/\langle\iota_{B'}\rangle\) fixing the two \(\mathbf F_{25}\)-rational points \(P_0, I_0 = \iota_{B'}(P_0)\) above \(z = \infty\) (with \(w = \pm \sqrt{2} z^3 (1 + O(z^{-6}))\) in uniformizer \(u = z^{-1}\)). Note that \(\operatorname{Frob}_5(P_0) = I_0\) because \(\sqrt{2}^5 = -\sqrt{2}\).

Consider the \(1\)-parameter family of \(C_3\)-invariant rank-\(2\) bundles \(E_\lambda \in \operatorname{Ext}^1(\mathcal O(P_0), \mathcal O(-P_0))\) defined by transition matrix \(g_P(u) = \begin{pmatrix} u^{-1} & u^{-3} + \lambda \\ 0 & u \end{pmatrix}\) at \(P_0\) and the identity at \(I_0\). Because \(3 P_0 \sim 3 I_0\), the pullback \(\iota_{B'}^* E_\lambda\) has \(g_P(u)\) at \(I_0\) and \(I\) at \(P_0\), while the relative Frobenius pullback \(F_{\mathrm{rel}}^* E_\lambda\) has \(g_P^{[5]}(u) = \begin{pmatrix} u^{-5} & u^{-15} + \lambda^5 \\ 0 & u^5 \end{pmatrix}\) at \(P_0\) and \(I\) at \(I_0\), so \(\iota_{B'}^*(F_{\mathrm{rel}}^* E_\lambda)\) has \(g_P^{[5]}(u)\) at \(I_0\) and \(I\) at \(P_0\).
1. Solving the \(17 \times 17\) linear system for a \(C_3\)-equivariant morphism \(M_{\mathrm{rel}} \in \operatorname{Hom}(\iota_{B'}^*(F_{\mathrm{rel}}^* E_\lambda), E_\lambda)\) over \(\mathbf F_{625}\) gives exactly \(9\) solutions \(\lambda \in \mathbf F_{625}\): \(\lambda \in \{0, 1, 4\}\) (degree \(1\)), \(\lambda^2 + 3 = 0\) (degree \(2\)), and \(\lambda^4 + 3\lambda^2 + 3 = 0\) (degree \(4\)).
2. Solving the \(17 \times 17\) linear system for \(\Psi \in \operatorname{Hom}(\iota_{B'}^* E_\lambda, E_\lambda)\) yields a unique (up to scaling) morphism with constant determinant \(\det(\Psi)\) that vanishes for \(\lambda^2 + 3 = 0\) (the two strictly semistable Kummer bundles) and is nonzero for the remaining \(7\) values of \(\lambda\).
3. Raising \(\Psi\) entrywise to the \(5\)th power preserves all pole and zero orders at \(P_0\) and \(I_0\) (multiplying divisors by \(5\)), yielding an exact isomorphism \(\Psi^{[5]} : \iota_{B'}^*(F_{\mathrm{rel}}^* E_\lambda) \xrightarrow{\sim} F_{\mathrm{rel}}^* E_\lambda\). Therefore the true everywhere-étale Lange–Stuhler morphism \(M_B : F_{\mathrm{rel}}^* E_\lambda \xrightarrow{\sim} E_\lambda\) is
   \[
   M_B(z, w) \;=\; M_{\mathrm{rel}}(z, w) \cdot \bigl(\Psi^{[5]}(z, w)\bigr)^{-1} \pmod{w^2 - 1 - 2 z^6}.
   \]
   For \(\lambda \in \{0, 1, 4\}\), the resulting cover has Galois group \(V_4\) (the \(3\) \(C_3\)-invariant \(Q_8\)-bundles). For any root \(\lambda\) of the irreducible quartic \(\lambda^4 + 3\lambda^2 + 3 = 0\) over \(\mathbf F_5\):
   - \(\det(M_B) = 4 \in (\mathbf F_{625}^*)^2\) and the local transitions at \(P_0\) and \(I_0\) both have determinant \(4 \ne 0\), certifying étaleness everywhere;
   - \(M_B\) is explicitly \(C_3\)-equivariant: \(\operatorname{diag}(\zeta_3^2, 1) M_B(z, w) \operatorname{diag}(\zeta_3^{-10}, 1) = c_3 M_B(\zeta_3 z, w)\) with \(c_3 \in \mathbf F_{625}^*\);
   - \(\Psi\) satisfies \(\Psi(z, w) \Psi(z, -w) \in \mathbf F_{625}^* \cdot I\) and \(\Psi(z, w) M_B(z, -w) = c M_B(z, w) \Psi^{[5]}(z, w)\) with nonzero constant \(c \in \mathbf F_{625}^*\), so the projective map \(\tilde\iota(P, t) = (\iota_{B'}(P), \Psi(\iota_{B'}(P)) \cdot t)\) is an exact \(\mathbf F_{625}\)-defined involution of \(Z_6\) (and hence of \(Z_5\)) lifting \(\iota_{B'}\);
   - at each of the six Weierstrass points \(W = (z_W, 0)\) (\(1 + 2 z_W^6 = 0\)), \(\operatorname{tr}(\Psi(W)) = 0\), \(\det(\Psi(W)) \ne 0\), and \(\Psi(W)\) fixes exactly \(2\) of the \(6\) points of \(Z_6|_W\) (hence \(1\) of the \(5\) points of \(Z_5|_W\)), proving \(g(C) = 1\) and \(g(X_{A_5}) = 2\).

Exhaustive untwisted and \(\tilde\iota\)-twisted fiber counts over \(\mathbf F_{625}\) give:
- Untwisted histogram over \(B'(\mathbf F_{625})\) (\(526\) points): \((1^6): 12\), \((1^2, 2^2): 186\), \((1, 5): 192\), \((3^2): 136\) — all four \(A_5\) cycle types occur, certifying geometric Galois group \(A_5\) (hence Orbit B by \(C_3\)-invariance);
- \(\tilde\iota\)-twisted histogram over \(B'^{(\nu)}(\mathbf F_{625})\) (\(726\) points): \((1^6): 18\), \((1^2, 2^2): 204\), \((1, 5): 192\), \((3^2): 312\);
- \(a_{625}(C) = -46\); \(s_1(\operatorname{Prym}(Z_5/B')/\mathbf F_{625}) = +8\); \(s_1(X_{A_5}/\mathbf F_{625}) = -92\);
- \(\operatorname{Tr}(\operatorname{Frob}_{625} \mid \mathrm{Comp}) = 8 - (-92) = +100 = +4\sqrt{625}\).

Since \(\dim(\mathrm{Comp}) = 2\) and each of the four eigenvalues of \(\operatorname{Frob}_{625}\) on \(H^1_{\text{ét}}(\mathrm{Comp}, \mathbf Q_\ell)\) has modulus \(\sqrt{625} = 25\), the triangle inequality forces all four eigenvalues to equal \(+25\), so \(P_{\mathrm{Comp}/\mathbf F_{625}}(T) = (T - 25)^4\) and \(\mathrm{Comp} \sim_k E_{\mathrm{ss}}^2\) (\(5\)-rank \(0\)).

Combining Steps 1–3, for every one of the \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers of \(B\),
\[
J(Z_5) \;\sim_k\; J(B) \times \mathrm{Comp} \times J(X_{A_5}) \;\sim_k\; E_{\mathrm{ss}}^4 \times J(X_{A_5}),
\]
and therefore the \(5\)-rank satisfies \(\gamma(Z_5) = \gamma(X_{A_5}) \le 2\).

## Step 4: Universal exclusion of all ordinary curves of genus \(g \ge 2\)

Let \(Z_5 \to B\) be the degree-\(5\) cover associated to any of the \(190\) \(\mathrm{SL}_2(\mathbf F_5)\)-liftable \(A_5\)-covers, so \(g(Z_5) = 6\) and \(\pi : Z_5 \to X_{A_5}\) is a separable (degree-\(2\)) cover of the genus-\(2\) curve \(X_{A_5}\). Suppose \(f : Z_5 \to Y\) is a finite étale morphism to an ordinary smooth projective connected curve \(Y/k\) of genus \(g(Y) \ge 2\). By Riemann–Hurwitz,
\[
10 = 2 g(Z_5) - 2 = (\deg f) \cdot (2 g(Y) - 2),
\]
so either \((g(Y), \deg f) = (6, 1)\) or \((g(Y), \deg f) = (2, 5)\).
- The case \((g(Y), \deg f) = (6, 1)\) is impossible because \(Y\) is ordinary (\(\gamma(Y) = 6\)), whereas \(\gamma(Z_5) \le 2\).
- Suppose more generally that \(f : Z_5 \to Y\) is any separable morphism to an ordinary genus-\(2\) curve \(Y/k\). Because \(f\) is separable, pullback on regular differentials \(f^* : H^0(Y, \Omega^1_Y) \to H^0(Z_5, \Omega^1_{Z_5})\) is injective and commutes with the Cartier operator \(\mathcal C\). Since \(Y\) is ordinary of genus \(2\), \(\mathcal C\) acts bijectively on \(H^0(Y, \Omega^1_Y)\), so \(f^* H^0(Y, \Omega^1_Y)\) is a \(2\)-dimensional subspace of the semisimple Cartier subspace \(H^0(Z_5, \Omega^1_{Z_5})^{\mathrm{ss}}\). Because \(\dim_k H^0(Z_5, \Omega^1_{Z_5})^{\mathrm{ss}} = \gamma(Z_5) = \gamma(X_{A_5}) \le 2\), we must have \(\gamma(X_{A_5}) = 2\) (so \(X_{A_5}\) is ordinary) and
  \[
  f^* H^0(Y, \Omega^1_Y) \;=\; H^0(Z_5, \Omega^1_{Z_5})^{\mathrm{ss}} \;=\; \pi^* H^0(X_{A_5}, \Omega^1_{X_{A_5}}),
  \]
  since \(\pi\) has degree \(2\) coprime to \(5\) and is therefore also separable. Choosing bases \(\omega_1, \omega_2\) of \(H^0(Y, \Omega^1_Y)\) and \(\eta_1, \eta_2\) of \(H^0(X_{A_5}, \Omega^1_{X_{A_5}})\), the canonical morphisms \(\kappa_Y = [\omega_1 : \omega_2] : Y \to \mathbf P^1\) and \(\kappa_{X_{A_5}} = [\eta_1 : \eta_2] : X_{A_5} \to \mathbf P^1\) both have degree \(2\), and the equality of \(2\)-dimensional subspaces forces \(\kappa_Y \circ f = A \circ \kappa_{X_{A_5}} \circ \pi\) for some \(A \in \mathrm{PGL}_2(k)\). Comparing degrees gives
  \[
  2 \deg(f) \;=\; \deg(\kappa_Y \circ f) \;=\; \deg(\kappa_{X_{A_5}} \circ \pi) \;=\; 2 \cdot 2 \;=\; 4,
  \]
  so \(\deg(f) = 2\) (which is ramified at \(6\) points by Riemann–Hurwitz and contradicts \(\deg(f) = 5\) when \(f\) is finite étale).

Part 4 follows immediately by combining Part 3 with [Bolza \(P \rtimes C_2\) collapse and solvable degree-\(5\) ordinary exclusion](../../Theorems/cartier_and_spin/bolza_side_five_rank_collapse_and_solvable_degree_five_ordinary_exclusion.md), since the transitive permutation groups of degree \(5\) are \(C_5, D_{10}, F_{20}, A_5, S_5\). \(\square\)
