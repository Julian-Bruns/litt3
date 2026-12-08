# Exact line-bundle obstruction, hyperelliptic Cartier ceiling, and prime-to-\(p\) ordinate rigidity for matched-fibre Roquette spans

Let \(k\) be algebraically closed of characteristic \(p \ge 5\), \(q = p^a \ge 5\) (\(a \ge 1\)), and \(R_q : y^2 = x^q - x\). Let \(f : W \to Y\) and \(r : W \to R_q\) be finite étale morphisms of smooth projective connected curves over \(k\) such that \(f^{-1}(D) = r^{-1}(\infty)\) for a nonempty reduced divisor \(D \subset Y(k)\) of degree \(m = |D| \ge 1\). Let \(Z \to Y\) be the connected étale Galois closure of \(f\) with group \(G = \operatorname{Gal}(Z/Y)\), and let \(\chi : G \to k^\times\) be the character of \(G\) acting on the line spanned by the pullback of \(r^* dy\).

## Statement

1. **Exact line-bundle identification of \(\chi\) and unconditional bounds at subcanonical divisors.**
   Set \(M := \omega_Y \otimes \mathcal O_Y(-(q - 3) D) \in \operatorname{Pic}^0(Y) = J(Y)\). Then \(M\) is torsion of prime-to-\(p\) order equal to \(e := |\chi(G)|\), \(e \mid \deg(f)\), and \(f\) factors through the unique cyclic tame étale cover \(Y_1 \to Y\) of degree \(e\) trivializing \(M\). In particular:
   - If \(p \mid \operatorname{ord}_{J(Y)}(\omega_Y(-(q - 3)D))\), then **no** matched-fibre span \(f^{-1}(D) = r^{-1}(\infty)\) exists in any degree \(d\) or any monodromy group \(G\).
   - If \(D\) is **subcanonical** (\(\omega_Y \cong \mathcal O_Y((q - 3)D)\)), then **\(\chi = 1\) holds automatically for every degree \(d \ge 1\) and every monodromy group \(G\)** (requiring no hypothesis on \(d\) or \(G\)). Consequently, at every subcanonical divisor \(D\), the universal phase-injectivity bound \(d' = [k(Y)(r^* y) : k(Y)] \le (q - 2)^m\), intermediate source bound \(\deg(f_0) \le q(q - 2)^m\), and exclusion of all primitive refinements of degree \(d > \max(p, (q - 2)^m)\) (including all cyclic tame covers of prime degree \(\ell > (q - 2)^m\)) hold unconditionally.

2. **Rigid dichotomy for prime-to-\(p\) ordinate degree \(d' > 1\) at a subcanonical point and universal Cartier ceiling.**
   Assume \(D = \{P\}\) (\(m = 1\), so \(g(Y) = (q - 1)/2\)) is subcanonical, \(d' > 1\), and \(p \nmid d'\) (allowing \(W_0 \to Y'\) to be an arbitrary \(\mathbf F_q\)-translation cover of degree \(p^s \mid q\), so \(\deg(f_0) = d' \cdot p^s\) may be mixed wild and tame). Write \(z_1, \dots, z_{d'} \in \mu_{q-2}(k)\) for the \(d'\) distinct local phases of \(r^* y\) at \(P\) and \(S_P = \sum_{i=1}^{d'} z_i\). Then \(S_P \ne 0\) unconditionally, and **exact one** of the following holds:
   - **Case A (\(d' S_P^{q-2} \ne 1\), equivalently \(\sum_{1 \le i < j \le d'} (z_i - z_j)^2 \ne 0\)):**
     The ordinate-only function \(\tilde z := e_2(y) - \frac{e_2(z)}{S_P^2} e_1(y)^2 \in k(Y)\) has exact pole divisor \(2 P\), forcing \(Y\) to be **hyperelliptic** with Weierstrass point \(P\) and affine equation
     \[
       Y : w^2 \;=\; P(z)^p - z, \qquad \deg P(z) = q/p.
     \]
     Every smooth curve of this form obeys the universal Cartier and \(p\)-rank ceilings
     \[
       a(Y) \;\ge\; \frac{(p - 1)(q/p + 1)}{4}, \qquad \gamma(Y) \;\le\; \frac{q - 1}{2} - \frac{(p - 1)(q/p + 1)}{4},
     \]
     and specifically for \(p = 5, q = 125\) (\(g(Y) = 62\)) obeys the sharp bounds
     \[
       a(Y) \;\ge\; 26, \qquad \operatorname{rk}(\mathcal C_5^2) \;\le\; 30, \qquad \gamma(Y) \;\le\; 28 \quad (\text{five-rank defect } g(Y) - \gamma(Y) \ge 34).
     \]
   - **Case B (\(d' S_P^{q-2} = 1\), equivalently \(\sum_{1 \le i < j \le d'} (z_i - z_j)^2 = 0\)):**
     Every centered ordinate \(\tilde y_i := y_i - \frac{1}{d'} e_1(y)\) satisfies \(d_Z(\tilde y_i) = 0\), so \(\tilde y_i = \eta_i^p \in k(Z)^p\) with \(e_1(\eta) = 0\) and \(e_2(\eta) \in k\) constant. Moreover, Case B is **unconditionally impossible** for:
     - \(d' = 2\) (for every \(p \ge 5\) and every \(q = p^a \ge 5\));
     - \(d' = 3\) at \(q = 125\) (conceptually via \(z_1 + \omega z_2 + \omega^2 z_3 = 0\) and \(\mu_3\)-coset rigidity in \(\mu_{123}\));
     - \(d' = 4\) at \(q = 125\) (certified exhaustively over all normalized quadruples in \(\mu_{123}\)).

3. **Unconditional exclusions on non-hyperelliptic or low-\(a\)-number curves (including mixed wild-tame degrees).**
   Let \(Y/k\) be any smooth projective connected curve of genus \((q - 1)/2\) that is either non-hyperelliptic or satisfies \(a(Y) < \frac{(p - 1)(q/p + 1)}{4}\) (at \(q = 125\): \(a(Y) \le 25\) or \(\gamma(Y) \ge 29\), covering every ordinary genus-\(62\) curve such as \(O_{63}\), every prime-to-\(5\) abelian Bolza level, and every Bolza level with \(5\)-rank defect \(\le 33\)), and let \(P \in Y(k)\) be subcanonical. Then:
   - For every \(q = p^a \ge 5\), no matched-fibre span \(f^{-1}(P) = r^{-1}(\infty)\) of any degree \(d\) can have \(d' = 2\).
   - At \(q = 125\), no matched-fibre span \(f^{-1}(P) = r^{-1}(\infty)\) of any degree \(d\) can have \(d' \in \{2, 3, 4\}\); in particular, every mixed-degree refinement of degree \(2 \cdot 5^r\) (\(r \ge 0\) arbitrary) has \(d' \in \{1, 10, 25, 50\}\).

## Scope

Parts 1, 2 (except the \(d' = 4\) Case-B exhaustion in \(\mu_{123}\)), and 3 (for \(d' = 2, 3\)) are purely conceptual over every algebraically closed field \(k\) of characteristic \(p \ge 5\) and every \(q = p^a \ge 5\); the \(d' = 4\) Case-B exclusion at \(q = 125\) is certified exhaustively in \(\mu_{123} \subset \mathbf F_{5^{20}}^\times\). The fibre matching condition \(f^{-1}(D) = r^{-1}(\infty)\) is essential.

[Proof](../../Proofs/quotient_geometry/subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md)
