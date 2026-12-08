# Proof of unconditional \(5\)-power Roquette ordinate descent at \(q = 5, 25\) and \(5\)-group block rigidity at \(q = 125\)

[Statement](../../Theorems/quotient_geometry/unconditional_five_power_roquette_ordinate_descent_at_25_and_five_group_block_structure_at_125.md).

## 1. Unconditional \(5\)-power ordinate descent at \(q = 5\) and \(q = 25\)

Since \(\deg(f) = 5^r\) is a \(5\)-power, Part 1 of [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md) gives \(\chi = 1\) (so \(r^* dy = f^* \alpha\) descends to \(Y\)), and Part 2 gives \(d' \mid 5^r\) and \(d' \le q - 2\).
- At \(q = 5\), \(q - 2 = 3\), so \(d' \mid 5^r\) and \(d' \le 3\) force \(d' = 1\).
- At \(q = 25\), \(q - 2 = 23\), so \(d' \mid 5^r\) and \(d' \le 23\) force \(d' \in \{1, 5\}\). If \(d' = 5\), then Part 4 of [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md) forces \(S_P = \sum_{i=1}^5 z_i = 0\) for the \(5\) distinct phases \(z_i \in \mu_{23}(k)\). By five-phase cancellation in \(\mu_{q-2}(k)\) ([five-sheet descent](../../Proofs/quotient_geometry/five_phases_force_roquette_ordinate_descent.md), Paragraph 1, which holds for every \(q = 5^a \ge 5\)), \(S_P = 0\) forces all five phases equal, contradicting phase injectivity. Thus \(d' = 1\).

Once \(d' = 1\), \(r^* y \in k(Y)\) and \(k(W_0)/k(Y) = k(Y)(r^* x)/k(Y)\) is a Galois \(\mathbf F_q\)-translation extension of degree \(5^s \mid q\).

## 2. \(5\)-group block non-vanishing, Artin–Schreier rigidity, and gonality bounds at \(q = 125\)

Now let \(q = 125\) and suppose \(G = \operatorname{Gal}(Z/Y)\) is a finite \(5\)-group and \(r^* y \notin k(Y)\). By [phase-injectivity bounds](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md), Part 4, we have \(d' = 25\) and \(S_P = \sum_{i=1}^{25} z_i = 0\). Because every subgroup of a finite \(5\)-group is subnormal, the index-\(25\) subgroup \(H' = \operatorname{Gal}(Z/Y') \le G\) lies in an intermediate subgroup \(H' \triangleleft H_1 \triangleleft G\) with \([G : H_1] = [H_1 : H'] = 5\). Putting \(Y_1 = Z/H_1\) gives two cyclic degree-\(5\) étale covers \(Y' \to Y_1 \to Y\), with \(\operatorname{Gal}(Y_1/Y) = \langle\sigma\rangle \cong C_5\) permuting \(D_1 = \pi^{-1}(P) = \{P_1, \dots, P_5\}\) transitively.

### Step 1: Strict non-vanishing of every block sum \(S_j\)
Let \(u = b/t + c_0 \in k((t))\) be the canonical simple polar jet attached to \(\alpha\) at \(P \in Y(k)\), pulled back to a \(G\)-invariant local parameter on all sheets of \(Z\) above \(P\). By phase injectivity on \(Y' \to Y\), the \(25\) conjugates \(\tau(r^* y)\) (\(\tau \in G/H'\)) have \(25\) pairwise distinct phases at a fixed point \(\widehat P \in Z\) above \(P\); since \(G\) acts transitively on the \(25\) points of \(Y'\) above \(P\) and fixes \(u\), these \(25\) distinct phases coincide with the \(25\) local phases of the single function \(r^* y\) at the \(25\) points of \(Y'\) above \(P\), partitioned into the five disjoint \(5\)-element sets \(B_1, \dots, B_5 \subset \mu_{123}(k)\) above \(P_1, \dots, P_5\).

If \(S_j = \sum_{z \in B_j} z = 0\) for any \(j \in \{1, \dots, 5\}\), five-phase cancellation in \(\mu_{123}(k)\) forces all five elements of \(B_j\) to be equal, contradicting pairwise distinctness of all \(25\) phases. Hence \(S_j \ne 0\) for every \(j \in \{1, \dots, 5\}\), while \(\sum_{j=1}^5 S_j = S_P = 0\).

On \(Y_1\), \(e_1(Y'/Y_1) = \operatorname{Tr}_{Y'/Y_1}(r^* y)\) satisfies \(d_{Y_1}(e_1) = 5 \alpha_1 = 0\), so \(e_1 = h_1^5\) for a function \(h_1 \in k(Y_1)\) regular away from \(D_1\) with local expansion \(h_1 = S_j^{1/5} u^{25} + O(t^{25})\) at each \(P_j \in D_1\). Since every \(S_j \ne 0\), \(h_1\) has exact pole divisor \(25 D_1\), and taking the norm along \(Y_1 \to Y\) yields \(\operatorname{Norm}_{Y_1/Y}(h_1) = (\prod_{j=1}^5 S_j)^{1/5} u^{125} + O(t^{-124}) \in k(Y)\) with exact pole divisor \(125 P\).

### Step 2: Equal-sum Artin–Schreier rigidity
Suppose \(S_1 = S_2 = S_3 = S_4 = S_5 = S_0 \ne 0\). Then at every \(P_j \in D_1\), \(h_1 = S_0^{1/5} u^{25} + O(t^{25})\). Because \(\sigma(u) = u\), \(\sigma(h_1) - h_1 = O(t^{25})\) is regular everywhere on \(Y_1\) and vanishes on \(D_1\), hence vanishes identically. Thus \(h_1 \in k(Y)\) descends to \(Y\) with exact pole divisor \(25 P\).

For each \(j\), since every \(z \in B_j \subset \mu_{123}\) satisfies \(z^2 = z^{125}\), we have \(s_2(B_j) = \sum_{z \in B_j} z^{125} = S_j^{125} = S_0^{125}\) and therefore
\[
  e_2(B_j) \;=\; \frac{1}{2}\bigl(S_j^2 - s_2(B_j)\bigr) \;=\; \frac{1}{2}\bigl(S_0^2 - S_0^{125}\bigr)
\]
is independent of \(j\). Expanding \(e_2(Y'/Y_1)\) at each \(P_j \in D_1\) gives \(e_2(Y'/Y_1) = e_2(B_j) u^{250} + \frac{1}{2} S_0 u^2 + O(1)\), while \(h_1^{10} = (S_0 u^{125} + O(t^{125}))^2 = S_0^2 u^{250} + O(1)\). Therefore
\[
  \tilde z_1 \;:=\; e_2(Y'/Y_1) - \frac{S_0^2 - S_0^{125}}{2 S_0^2}\, h_1^{10} \;\in\; k(Y_1)
\]
is regular on \(Y_1 \setminus D_1\) and satisfies \(\tilde z_1 = \frac{1}{2} S_0 u^2 + O(1)\) at every \(P_j \in D_1\). Since \(\sigma(u) = u\), \(\sigma(\tilde z_1) - \tilde z_1 = O(1)\) is regular everywhere on \(Y_1\), hence equal to a constant \(c \in k\).

If \(c = 0\), then \(\tilde z_1 \in k(Y)\) has exact pole divisor \(2 P\) and \(h_1 \in k(Y)\) has exact pole divisor \(25 P\), so the Weierstrass pole semigroup of \(Y\) at \(P\) has at most \((25 - 1)/2 = 12 < 62 = g(Y)\) gaps, a contradiction. Thus \(c \ne 0\). Setting \(w = \tilde z_1 / c \in k(Y_1)\) gives \(\sigma(w) = w + 1\), so \(F := w^5 - w \in k(Y)\) generates the cyclic Artin–Schreier extension \(Y_1/Y\) and has exact pole divisor \(10 P\) on \(Y\) (since \(w\) has exact pole order \(2\) at each \(P_j \in D_1\)), forcing \(\operatorname{gon}(Y) \le 10\). Finally, differentiating \(F = w^5 - w\) in characteristic \(5\) and using the \(k = 2\) PDE \(d_{Y_1}(e_2(Y'/Y_1)) = -h_1^5 \alpha_1\) yields
\[
  d_Y(F) \;=\; -d_{Y_1}(w) \;=\; -\frac{1}{c}\, d_{Y_1}\bigl(e_2(Y'/Y_1)\bigr) \;=\; \frac{1}{c}\, h_1^5\, \alpha.
\]

### Step 3: Unequal sums when \(r^* x \in k(Y')\)
Suppose \(r^* x \in k(Y')\) and \(S_1, \dots, S_5\) are not all equal. Then \(z_1 = \operatorname{Tr}_{Y'/Y_1}(r^* x) \in k(Y_1)\) is regular away from \(D_1\) and satisfies \(z_1 = S_j u^2 + O(1)\) at each \(P_j \in D_1\). Since \(e_1(S) = \sum_{j=1}^5 S_j = 0\) and not all \(S_j\) coincide, \(\prod_{j=1}^5 (T - S_j) \ne T^5 - e_5(S)\), so at least one of \(e_2(S), e_3(S), e_4(S)\) is nonzero. For any \(k \in \{2, 3, 4\}\) with \(e_k(S) \ne 0\), the symmetric function \(e_k^{(Y_1/Y)}(z_1) \in k(Y)\) has exact pole divisor \(2k P\) (in \(\{4P, 6P, 8P\}\)), forcing \(\operatorname{gon}(Y) \le 8\).

Moreover, if both \(e_2(S) \ne 0\) and \(e_3(S) \ne 0\), then \(e_2^{(Y_1/Y)}(z_1)\) gives pole \(4 P\), \(\operatorname{Norm}_{Y_1/Y}(z_1)\) gives pole \(10 P\) (since \(\prod S_j \ne 0\)), and \(e_3^{(Y_1/Y)}(h_1)\) has leading coefficient \(e_3(S^{1/5}) = e_3(S)^{1/5} \ne 0\), giving odd pole \(75 P\). The numerical semigroup \(\langle 4, 10, 75 \rangle\) misses at most \(2\) even integers (\(2, 6\)) and at most \(37\) odd integers (\(< 75\)), for at most \(39 < 62 = g(Y)\) gaps, contradicting the Weierstrass gap theorem. Combining Steps 2 and 3 yields \(\operatorname{gon}(Y) \le 10\) in all cases when \(W_0 = Y'\).
