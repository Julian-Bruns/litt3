# Unconditional \(5\)-power Roquette ordinate descent at \(q = 5, 25\) and \(5\)-group block rigidity and gonality bounds at \(q = 125\)

Let \(k\) be algebraically closed of characteristic \(5\), \(q = 5^a\) (\(a \ge 1\)), and \(R_q : y^2 = x^q - x\). Let \(f : W \to Y\) and \(r : W \to R_q\) be finite étale morphisms of smooth projective connected curves over \(k\) with \(f^{-1}(P) = r^{-1}(\infty)\) for a single point \(P \in Y(k)\) (so \(g(Y) = (q - 1)/2\)), and suppose \(\deg(f) = 5^r\) for an arbitrary integer \(r \ge 1\). Write \(L = k(Y)(r^* y) \subseteq k(W)\), \(d' = [L : k(Y)]\), \(Y'\) for the smooth projective connected curve with field \(L\), and \(W_0\) for the intermediate common source with field \(k(Y)(r^* x, r^* y)\).

## Statement

1. **Unconditional arbitrary \(5\)-power ordinate descent at \(q = 5\) and \(q = 25\).**
   For \(q = 5\) (Bolza) and \(q = 25\) (the positive control \(R_{25}\)), and for **every** \(5\)-power degree \(\deg(f) = 5^r\) (\(r \ge 1\), with arbitrary non-Galois monodromy), we have \(d' = 1\) unconditionally. Thus \(r^* y \in k(Y)\) always descends to \(Y\), and \(W_0 \to Y\) is a pure \(\mathbf F_q\)-translation cover of degree dividing \(q\) (\(1\) or \(5\) at \(q = 5\); \(1, 5,\) or \(25\) at \(q = 25\)).

2. **\(5\)-group block non-vanishing, Artin–Schreier rigidity, and gonality bounds for \(d' = 25\) at \(q = 125\).**
   Suppose \(q = 125\) and \(f : W \to Y\) has **\(5\)-group geometric Galois closure \(G\)** (arbitrary degree \(5^r\), including non-Galois \(5\)-group covers), and suppose \(r^* y \notin k(Y)\). Then \(d' = 25\) by [phase-injectivity bounds](phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), and \(Y' \to Y\) factors through an intermediate cyclic degree-\(5\) étale cover \(Y' \xrightarrow{C_5} Y_1 \xrightarrow{C_5} Y\) (\(\operatorname{Gal}(Y_1/Y) = \langle\sigma\rangle \cong C_5\), \(D_1 = \pi^{-1}(P) = \{P_1, \dots, P_5\}\)), with the \(25\) distinct phases of \(r^* y\) above \(P\) partitioned into five \(5\)-element blocks \(B_1, \dots, B_5 \subset \mu_{123}(k)\) above \(P_1, \dots, P_5\). Writing \(S_j = \sum_{z \in B_j} z\):
   - **Strict block non-vanishing:** \(S_j \ne 0\) for **every** \(j \in \{1, 2, 3, 4, 5\}\), while \(\sum_{j=1}^5 S_j = 0\). Consequently \(h_1 := (\operatorname{Tr}_{Y'/Y_1}(r^* y))^{1/5} \in k(Y_1)\) has exact pole divisor \(25 D_1\) and \(\operatorname{Norm}_{Y_1/Y}(h_1) \in k(Y)\) has exact pole divisor \(125 P\).
   - **Equal-sum Artin–Schreier rigidity:** If \(S_1 = S_2 = S_3 = S_4 = S_5 = S_0 \ne 0\), then \(h_1 \in k(Y)\) descends directly to \(Y\) with exact pole divisor \(25 P\), the ordinate-only function
     \[
       \tilde z_1 \;:=\; e_2(Y'/Y_1) \;-\; \frac{S_0^2 - S_0^{125}}{2 S_0^2}\, h_1^{10} \;\in\; k(Y_1)
     \]
     satisfies \(\sigma(\tilde z_1) = \tilde z_1 + c\) for a **nonzero** constant \(c \in k^\times\), and \(F := (\tilde z_1/c)^5 - (\tilde z_1/c) \in k(Y)\) has **exact pole divisor \(10 P\)** on \(Y\) satisfying \(d_Y(F) = \frac{1}{c} h_1^5 \alpha\) and realizing \(Y_1 \to Y\) explicitly as the Artin–Schreier cover \(w^5 - w = F\). In particular, **\(\operatorname{gon}(Y) \le 10\)**.
   - **Gonality bound when \(r^* x \in L\) (\(W_0 = Y'\)):** If \(r^* x \in k(Y')\) and not all \(S_j\) are equal, then for \(z_1 = \operatorname{Tr}_{Y'/Y_1}(r^* x)\) at least one of \(e_2^{(Y_1/Y)}(z_1), e_3^{(Y_1/Y)}(z_1), e_4^{(Y_1/Y)}(z_1) \in k(Y)\) has exact pole divisor \(4P, 6P,\) or \(8P\) (forcing \(\operatorname{gon}(Y) \le 8\)), and the case \(e_2(S) \ne 0 \ne e_3(S)\) is unconditionally impossible. In particular, **every** \(5\)-group refinement with \(W_0 = Y'\) and \(d' = 25\) forces \(\operatorname{gon}(Y) \le 10\).

## Scope

Purely conceptual over every algebraically closed field \(k\) of characteristic \(5\), assuming the single-point fibre matching condition \(f^{-1}(P) = r^{-1}(\infty)\). Part 1 allows arbitrary (non-solvable) monodromy of degree \(5^r\); Part 2 assumes \(5\)-group monodromy.

[Proof](../../Proofs/quotient_geometry/unconditional_five_power_roquette_ordinate_descent_at_25_and_five_group_block_structure_at_125.md)
