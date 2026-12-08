# Proof of residue-polynomial elimination of all \(s = 0\) arbitrary-monodromy Roquette spans through \(d' \le 90\) (\(1 \le k \le 18\)), sharpness at \(k = 19\), and all-\(s\) imprimitive \(C_\ell\)-quotient exclusions

[Statement](../../Theorems/quotient_geometry/residue_polynomial_s0_arbitrary_monodromy_through_d90_and_all_s_imprimitive_quotients.md).

## 1. Proof of the characteristic-\(5\) residue-polynomial obstruction at \(s = 0\) and complete arbitrary-monodromy elimination for \(1 \le k \le 18\)

Let \(Y \xleftarrow{f} W \xrightarrow{r} R_{125}\) be an \(s = 0\) single-point matched-fibre span at a subcanonical point \(P \in Y\) (\(g(Y) = 62\), \(123 \notin \Gamma_P(Y)\)), factoring as \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg k} Y\) with \(1 \le k \le 24\) (\(d' = 5 k \le 120\)) and \(r^* x \in k(Y')\). No Galois hypothesis is imposed on either step.

Take a uniformizer \(t = u^{-1}\) at \(P\) normalized (as in Part 1 of [all-\(s\) \(5\)-group and abelian elimination](../../Theorems/quotient_geometry/all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md)) so that \(\alpha = d(-\frac{1}{2} t^{123})\) and the \(d' = 5 k\) conjugates \(x_i, y_i\) of \(r^* x, r^* y\) over \(k(Y)\) have local expansions \(x_i = c_i u^2 + O(1)\) and \(y_i = c_i u^{125} - \frac{1}{2} u^{-123} + O(u^{-125})\) with pairwise distinct leading phases \(c_i \in \mu_{123}(k) \subset \mathbf F_{5^{20}}^\times\) (using \(c_i^{125} = c_i^2\)). Partitioning the \(5 k\) sheets into the \(k\) fibres of \(Y'/Y_0\) (each of size \(5\)), we have \(d(\operatorname{Tr}_{Y'/Y_0}(r^* y)) = 5 \alpha = 0\), so \(\operatorname{Tr}_{Y'/Y_0}(r^* y) = h_1^5\) for a function \(h_1 \in k(Y_0)\) regular outside the fibre over \(P\). Together with \(Z := \operatorname{Tr}_{Y'/Y_0}(r^* x) \in k(Y_0)\), the \(k\) conjugates \(Z_1, \dots, Z_k\) and \(h_{1, 1}, \dots, h_{1, k}\) over \(k(Y)\) have local expansions
\[
  Z_j \;=\; S_j \, u^2 + O(1), \qquad h_{1, j} \;=\; S_j^{1/5} \, u^{25} + O(u^{-25}) \qquad (j = 1, \dots, k),
\]
where \(S_1, \dots, S_k \in \mathbf F_{5^{20}}\) are the sums of \(k\) pairwise disjoint \(5\)-element subsets of \(\mu_{123}(k)\).

By [phase-injectivity and symmetric-polynomial PDE](../../Theorems/quotient_geometry/phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md) and [\(\mu_{123}\) zero-sum phase obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md), the multiset \(\{S_1, \dots, S_k\}\) satisfies:
- \(\sum_{j=1}^k S_j = 0\) (so \(e_1 = 0\));
- \(S_j \ne 0\) for all \(j\) (no zero-sum \(5\)-subset in \(\mu_{123}(k)\), so \(e_k = \prod_{j=1}^k S_j \ne 0\) and \(k \in E\));
- \(S_a + S_b \ne 0\) for all \(a \ne b\) (no zero-sum \(10\)-subset in \(\mu_{123}(k)\));
- every distinct value \(v_r\) among \(S_1, \dots, S_k\) has multiplicity \(\mu_r \in \{1, 2\}\) (no three disjoint \(5\)-subsets of \(\mu_{123}(k)\) share a common sum).

Write the characteristic polynomial of \(\{S_1, \dots, S_k\}\) as
\[
  F(T) \;:=\; \prod_{j=1}^k (T - S_j) \;=\; \prod_{r=1}^n (T - v_r)^{\mu_r} \;=\; T^k + \sum_{r \in E} (-1)^r e_r T^{k - r},
\]
where \(E := \{r \in \{2, \dots, k\} : e_r \ne 0\}\) contains \(k\). For each \(r \in E\), the elementary symmetric polynomial \(e_r(Z_1, \dots, Z_k) \in k(Y)\) is regular on \(Y \setminus \{P\}\) and has exact pole order \(2 r\) at \(P\), placing \(2 r \in \Gamma_P(Y)\).

### 1.1. Proof that \(G_{\mathrm{even}} := \gcd(E) \in \{1, 3\}\) for all \(1 \le k \le 24\)

Since \(k \in E\), we have \(G_{\mathrm{even}} \mid k\), so \(1 \le G_{\mathrm{even}} \le 24\). For any divisor \(d > 1\) of \(G_{\mathrm{even}}\), \(F(T)\) is a polynomial in \(T^d\), so the multiset \(\{S_1, \dots, S_k\} \subset \mathbf F_{5^{20}}^\times\) is invariant under multiplication by \(\mu_d(k)\):
- \(2 \nmid G_{\mathrm{even}}\), since \(-S_j\) cannot appear alongside \(S_j\) (\(S_a + S_b \ne 0\)).
- \(5 \nmid G_{\mathrm{even}}\), since \(F(T) = \widetilde F(T^5) = \widetilde F^{\,(-1)}(T)^5\) in characteristic \(5\) would force every root multiplicity \(\mu_r\) to be divisible by \(5\), contradicting \(\mu_r \in \{1, 2\}\).
- If \(d \mid G_{\mathrm{even}}\) with \(\gcd(d, 10) = 1\), then multiplication by \(\mu_d(k)\) acts freely on \(\{S_1, \dots, S_k\} \subset \mathbf F_{5^{20}}^\times\), forcing \(\mu_d(k) \subset \mathbf F_{5^{20}}^\times\), i.e., \(d \mid 5^{20} - 1\). Computing multiplicative orders modulo \(d\) gives \(\operatorname{ord}_7(5) = 6 \nmid 20\), \(\operatorname{ord}_9(5) = 6 \nmid 20\), \(\operatorname{ord}_{17}(5) = 16 \nmid 20\), \(\operatorname{ord}_{19}(5) = 9 \nmid 20\), and \(\operatorname{ord}_{23}(5) = 22 \nmid 20\), excluding \(d \in \{7, 9, 17, 19, 23\}\) and all their multiples (in particular \(21\)).
- Finally, \(d = 11\) and \(d = 13\) are excluded by [\(\mu_{123}\) geometric-progression bounds](../../Theorems/quotient_geometry/mu_123_geometric_progression_bounds_and_unconditional_c11_c22_all_s_roquette_elimination.md): in \(\mu_{123}(k)\), the maximal length of a geometric progression of pairwise disjoint \(5\)-subset sums is \(\le 3\) for ratio \(\zeta_{11}\) and \(2\) for ratio \(\zeta_{13}\), so no \(\mu_{11}\)- or \(\mu_{13}\)-invariant multiset of disjoint \(5\)-subset sums exists.

Every integer \(d \in \{2, \dots, 24\}\) other than \(3\) is divisible by one of \(\{2, 5, 7, 9, 11, 13, 17, 19, 23\}\). Hence \(G_{\mathrm{even}} \in \{1, 3\}\).

### 1.2. Proof of exact residue-polynomial divisibility across all root multiplicities

For every \(m \in \{1, 2, 3, 4\}\) and \(a \in \{0, \dots, k - 1\}\), the mixed trace
\[
  W_{m, a} \;:=\; \operatorname{Tr}_{Y_0/Y}\!\bigl(Z^a \, h_1^m\bigr) \;=\; \sum_{j=1}^k Z_j^a \, h_{1, j}^m \;\in\; k(Y)
\]
is regular on \(Y \setminus \{P\}\) and expands at \(P\) as
\[
  W_{m, a} \;=\; C_{m, a} \, u^{2 a + 25 m} + O\bigl(u^{2 a + 25 m - 1}\bigr), \qquad C_{m, a} \;:=\; \sum_{j=1}^k S_j^a \, S_j^{m/5} \;=\; \sum_{r=1}^n \mu_r v_r^{m/5} v_r^a.
\]
Hence every \(a \in B_m := \{a \in \{0, \dots, k - 1\} : C_{m, a} \ne 0\}\) places \(2 a + 25 m \in \Gamma_P(Y)\).

For \(m = 1\), \(C_{1, 0} = \sum_{j=1}^k S_j^{1/5} = (\sum_{j=1}^k S_j)^{1/5} = 0\), so \(0 \notin B_1\). On the other hand, since \(\mu_r \in \{1, 2\} \subset \mathbf F_5^\times\) and \(v_r \ne 0\), the vector \((\mu_r v_r^{1/5})_{r=1}^n\) is nowhere zero; by invertibility of the \(n \times n\) Vandermonde matrix \((v_r^a)_{0 \le a \le n-1,\, 1 \le r \le n}\), at least one of \(C_{1, 0}, \dots, C_{1, n-1}\) is nonzero. Thus \(n \ge 2\) and \(B_1 \subseteq \{1, \dots, k - 1\}\) is nonempty.

Consider the formal Laurent series at \(T = \infty\):
\[
  G_m(T) \;:=\; \sum_{j=1}^k \frac{S_j^{m/5}}{T - S_j} \;=\; \sum_{r=1}^n \frac{\mu_r v_r^{m/5}}{T - v_r} \;=\; \sum_{a = 0}^\infty C_{m, a} \, T^{-a - 1} \;\in\; k[[T^{-1}]].
\]
Multiplying by \(F(T)\) yields a polynomial \(H_m(T) := F(T) G_m(T) \in k[T]\) of degree \(\le k - 1\):
\[
  H_m(T) \;=\; \sum_{r=1}^n \mu_r v_r^{m/5} \, \frac{F(T)}{T - v_r} \;=\; \bigl(F(T) G_m(T)\bigr)_{\ge 0} \;=\; \sum_{a=0}^{k-1} C_{m, a} \, \bigl(F(T) T^{-a - 1}\bigr)_{\ge 0} \;=\; \sum_{a \in B_m} C_{m, a} \, P_a(T),
\]
because for every \(a \ge k\) the product \(F(T) T^{-a - 1} \in T^{-1} k[[T^{-1}]]\) has zero polynomial part. Raising to the \(5\)-th power in characteristic \(5\) gives
\[
  H_m(T)^5 \;=\; \sum_{a \in B_m} C_{m, a}^5 \, P_a(T)^5.
\]
We compare \(T^m F'(T)^5\) and \(H_m(T)^5\) modulo every primary factor \((T - v_r)^{\mu_r}\) of \(F(T)\):
- **Simple root (\(\mu_r = 1\)):** Evaluating \(H_m(T) = \sum_{s=1}^n \mu_s v_s^{m/5} \frac{F(T)}{T - v_s}\) at \(T = v_r\) kills all terms \(s \ne r\) and gives \(H_m(v_r) = v_r^{m/5} F'(v_r)\). Raising to the \(5\)-th power gives \(H_m(v_r)^5 = v_r^m F'(v_r)^5\), so \((T - v_r) \mid T^m F'(T)^5 - H_m(T)^5\).
- **Double root (\(\mu_r = 2\)):** Since \((T - v_r)^2 \mid F(T)\), both \(F'(T)\) and every quotient \(F(T)/(T - v_s)\) (including \(s = r\), since \(\mu_r - 1 = 1\)) vanish at \(T = v_r\). Thus \((T - v_r) \mid F'(T)\) and \((T - v_r) \mid H_m(T)\). Raising to the \(5\)-th power gives \((T - v_r)^5 \mid T^m F'(T)^5 - H_m(T)^5\), and in particular \((T - v_r)^2 \mid T^m F'(T)^5 - H_m(T)^5\).

Because the primary factors \((T - v_r)^{\mu_r}\) are pairwise coprime with product \(F(T)\), we obtain the exact global divisibility
\[
  F(T) \;\Big|\; T^m \, F'(T)^5 \;-\; \sum_{a \in B_m} C_{m, a}^5 \, P_a(T)^5
\]
simultaneously across all root-multiplicity patterns \(\mu_r \in \{1, 2\}\).

For the moreover statements:
- As just proved, every double root \(v_r\) of \(F(T)\) satisfies \(H_m(v_r) = 0\). If \(B_1 = \{a_0\}\) with \(k - 1 - a_0 < \min(E)\), then \(P_{a_0}(T) = T^{k - 1 - a_0}\) has no nonzero roots, so \(H_1(v_r) = C_{1, a_0} v_r^{k - 1 - a_0} \ne 0\) forces \(F(T)\) to be squarefree.
- If \(F(T) = A(T)^2\) with \(A(T) = \prod_{r=1}^{k/2} (T - v_r)\) squarefree of degree \(k/2\), then every root has \(\mu_r = 2\), so \(G_1(T) = \sum_{r=1}^{k/2} \frac{2 v_r^{1/5}}{T - v_r} = 2 G_A(T)\). Consequently \(C_{1, a} = 2 C_{A, a}\) for all \(a \ge 0\), so the restriction \(B_{A, 1} = B_1 \cap \{0, \dots, k/2 - 1\}\) satisfies the degree-\(k/2\) divisibility \(A(T) \mid T A'(T)^5 - \sum_{a \in B_{A, 1}} C_{A, a}^5 P_{A, a}(T)^5\) with \(B_{A, 1} \ne \emptyset\).

### 1.3. Complete arbitrary-monodromy elimination for \(1 \le k \le 18\) (\(d' \le 90\))

Rescaling \(T \mapsto (-e_k)^{1/k} T\) (equivalently rescaling the uniformizer \(u\)), we normalize \((-1)^k e_k = 1\), so \(F(T) = T^k + \sum_{r \in E \setminus \{k\}} (-1)^r e_r T^{k - r} + 1\) with unknowns \(e_r \in k^\times\) (\(r \in E \setminus \{k\}\)) and \(c_a := C_{1, a}^5 \in k\) (\(a \in B_1\)), subject to the nonvanishing conditions \(e_r \ne 0\) for all \(r \in E \setminus \{k\}\) and \((c_a)_{a \in B_1} \ne 0\) (since \(B_1 \ne \emptyset\)).

Because \(123 \notin \Gamma_P(Y)\) and \(g(Y) = 62\) forces \(\#(\mathbf N \setminus \Gamma_P(Y)) = 62\), the numerical semigroup
\[
  \Gamma(E, B_1) \;:=\; \langle \{2 r : r \in E\} \cup \{2 a + 25 : a \in B_1\} \rangle \;\subseteq\; \Gamma_P(Y)
\]
must satisfy:
1. \(123 \notin \Gamma(E, B_1)\);
2. \(\#(\mathbf N \setminus \Gamma(E, B_1)) \ge 62\);
3. \(G_{\mathrm{even}} = \gcd(E) \in \{1, 3\}\), \(1 \notin E\), \(k \in E\), and \(B_1 \subseteq \{1, \dots, k - 1\}\) nonempty.

For each \(k \in \{1, \dots, 18\}\), we enumerate all subsets \(E \subseteq \{2, \dots, k\}\) with \(k \in E\) and \(\gcd(E) \in \{1, 3\}\), and for each \(E\) we enumerate all maximal (inclusion-maximal) nonempty subsets \(B_1 \subseteq \{1, \dots, k - 1\}\) such that \(\Gamma(E, B_1)\) avoids \(123\) and has at least \(62\) gaps (every admissible pair \((E, B_1')\) has \(B_1' \subseteq B_1\) for some maximal clique \(B_1\), and our algebraic ideal allows some \(c_a = 0\) as long as not all \(c_a\) vanish).

- **\(1 \le k \le 8\) (\(d' \le 40\)):** Already eliminated for \(k \in \{1, 2, 3, 4, 5, 7, 8\}\) in [\(\mu_{123}\) zero-sum phase obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md). For the remaining \(k = 6\) (\(d' = 30\)) case, \(G_{\mathrm{even}} \in \{1, 3\}\) and \(6 \in E\):
  - If \(G_{\mathrm{even}} = 3\), then \(E = \{3, 6\}\), placing \(6 \in \Gamma_P(Y)\). Every odd pole \(o = 2 a + 25\) with \(a \in \{1, 2, 3, 4, 5\}\) satisfies \(o \in \{27, 29, 31, 33, 35\}\), and \(123 - o \in \{96, 94, 92, 90, 88\}\). For \(o \in \{27, 33\}\), \(6 \mid 123 - o\) immediately places \(123 \in \langle 6, o \rangle\); for \(o \in \{29, 31, 35\}\), \(3 o \in \{87, 93, 105\}\) satisfies \(6 \mid 123 - 3 o\) (since \(3 \cdot 29 + 6 \cdot 6 = 123\), \(3 \cdot 31 + 5 \cdot 6 = 123\), \(3 \cdot 35 + 3 \cdot 6 = 123\)), again placing \(123 \in \langle 6, o \rangle\).
  - If \(G_{\mathrm{even}} = 1\), then \(E\) contains at least one of \(\{2, 4, 5\}\); exhaustive check over all \(E\) with \(G_{\mathrm{even}} = 1\) and all \(o \in \{27, 29, 31, 33, 35\}\) confirms \(0\) surviving cliques (every pair either hits \(123\) or has \(< 62\) gaps).
  Thus **\(k = 1, \dots, 8\) have \(0\) admissible \((E, B_1)\)-cliques** (`/tmp/litt3_exp/exp337_s0_arbitrary_monodromy_upto_k24.py`).

- **\(9 \le k \le 18\) (\(45 \le d' \le 90\)):** For each maximal clique \((E, B_1)\), we form the ideal \(I_0 \subset \mathbf F_5[e_r, c_a]\) generated by the \(k\) coefficients of the polynomial remainder \((T F'(T)^5 - \sum_{a \in B_1} c_a P_a(T)^5) \bmod F(T)\), saturate \(I_0\) sequentially by every \(e_r\) (\(r \in E \setminus \{k\}\)) to obtain \(I_E := (I_0 : (\prod_{r \in E \setminus \{k\}} e_r)^\infty)\), and check whether \(1 \in (I_E : c_a^\infty)\) for every \(a \in B_1\) (which forces \(c_a = 0\) for all \(a \in B_1\), contradicting \(B_1 \ne \emptyset\)). Whenever a clique survives the \(m = 1\) ideal, we adjoin the \(m = 2\) divisibility \(F(T) \mid T^2 F'(T)^5 - \sum_{a \in B_2} c_{2, a} P_a(T)^5\) over all maximal \(B_2\) compatible with \((E, B_1)\). Exact Gröbner-basis computation over \(\mathbf F_5\) (`/tmp/litt3_exp/exp344_exact_Pa_residue_k9_to_k15.sage`, `exp345_exact_Pa_residue_k15_k16.sage`, `exp346_enum_cliques_k16_k24.c`, `exp348_kill_k16_to_k20_exact.sage`, `exp348b_fast_sat_k17_k20.sage`, `exp349_kill_k17_3surv.sage`, `exp350_kill_k18_last_and_run_k19_k20.sage`) yields the following complete table:

| \(k\) | \(d' = 5k\) | Max cliques \((E, B_1)\) | Killed by \(m = 1\) (\(I_0\)/sat/Vand.) | Remaining cliques and exact elimination |
|---:|---:|---:|---:|:---|
| \(1\text{--}8\) | \(5\text{--}40\) | \(0\) | \(0\) | None (pure semigroup + \(G_{\mathrm{even}} \in \{1,3\}\)) |
| \(9\) | \(45\) | \(1\) | \(1\) | \(0\) (`exp344`) |
| \(10\) | \(50\) | \(2\) | \(2\) | \(0\) (`exp344`) |
| \(11\) | \(55\) | \(9\) | \(9\) | \(0\) (`exp344`) |
| \(12\) | \(60\) | \(9\) | \(9\) | \(0\) (`exp344`) |
| \(13\) | \(65\) | \(33\) | \(33\) | \(0\) (`exp344`) |
| \(14\) | \(70\) | \(39\) | \(39\) | \(0\) (`exp344`) |
| \(15\) | \(75\) | \(82\) | \(79\) | \(3\) cliques on \(E = (14, 15)\), all killed by \(m = 1 + 2\) (`exp345`) |
| \(16\) | \(80\) | \(144\) | \(144\) | \(143\) by \(I_E\); \(E = (7, 8, 14, 15, 16), B_1 = (15,)\) killed by \(c_{15} \ne 0\) (`exp348`) |
| \(17\) | \(85\) | \(378\) | \(375\) | \(3\) cliques on \(E = (15, 17)\), all killed by \(m = 1 + 2\) (`exp348b`, `exp349`) |
| \(18\) | \(90\) | \(430\) | \(429\) | \(1\) clique \(E = (8, 9, 16, 17, 18), B_1 = (3, 11, 12)\), killed by square reduction below (`exp350`) |

We detail the three special reductions:
1. **\(k = 15\) (\(3\) survivors on \(E = \{14, 15\}\)) and \(k = 17\) (\(3\) survivors on \(E = \{15, 17\}\)):** Each has a single parameter \(e_{14}\) or \(e_{15}\). Adjoining the \(m = 2\) divisibility equations over every maximal \(B_2\) such that \(\Gamma(E, B_1, B_2)\) avoids \(123\) and has \(\ge 62\) gaps yields \(1 \in I_{E, m=1,2}\) in every case (`exp345`, `exp349`).
2. **\(k = 16\), \(E = \{7, 8, 14, 15, 16\}\), \(B_1 = \{15\}\):** Here \(k - 1 - 15 = 0 < 7 = \min(E)\), so \(P_{15}(T) = 1\). Saturation by \(e_7, e_8, e_{14}, e_{15}\) forces \(c_{15} = 0\) (`exp348`, reflecting the perfect-square locus \(F = (T^8 + a T + 1)^2\)), contradicting \(B_1 \ne \emptyset\).
3. **\(k = 18\), \(E = \{8, 9, 16, 17, 18\}\), \(B_1 = \{3, 11, 12\}\):** Saturating \(I_0\) by \(e_8, e_9, e_{16}, e_{17}\) yields an ideal \(I_E\) containing the three exact polynomials
   \[
     e_9^2 - 4, \qquad e_{16} - 4 e_8^2, \qquad 2 e_{17} - e_8 e_9 \;\in\; I_E
   \]
   (verified in `exp350`). Setting \(b := 2 e_9\) (so \(b^2 = 4 e_9^2 = 16 \equiv 1 \pmod 5\) and \(2 b = 4 e_9 = -e_9\)) and \(a := 3 e_8\) (so \(2 a = 6 e_8 = e_8\), \(a^2 = 9 e_8^2 = 4 e_8^2 = e_{16}\), and \(2 a b = e_8 \cdot 2 e_9 = -e_8 e_9 / 2 = -e_{17}\)), the polynomial \(F(T) = T^{18} + e_8 T^{10} - e_9 T^9 + e_{16} T^2 - e_{17} T + 1\) is forced to be an exact square:
   \[
     F(T) \;=\; \bigl(T^9 + a T + b\bigr)^2 \;=\; A(T)^2 \qquad (a \in k^\times, \; b \in \{\pm 1\}).
   \]
   Because every root of \(F(T)\) has multiplicity \(\le 2\), \(A(T) = T^9 + a T + b\) is squarefree of degree \(9\). By Section 1.2, \(G_1(T) = 2 G_A(T)\), so \(C_{A, a} = 3 C_{1, a}\) vanishes for all \(a \in \{0, 1, 2, 4, 5, 6, 7, 8\}\), forcing \(B_{A, 1} = \{3\}\) and \(A(T) \mid T A'(T)^5 - C_{A, 3}^5 T^{25}\). Explicitly, \(A'(T) = 4 T^8 + a = -T^8 + a\), and reducing \(T (-T^8 + a)^5 - c T^{25}\) modulo \(A(T) = T^9 + a T + b\) produces a \(T^5\)-coefficient equal to \(-b^4 = -1 \ne 0\) (the exact \(k = 9, E = \{8, 9\}, B_1 = \{3\}\) contradiction already eliminated above).

Hence every \(s = 0\) matched-fibre span \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg k} Y\) with \(1 \le k \le 18\) (\(d' \le 90\)) is unconditionally eliminated.

### 1.4. Proof of the exact sharpness boundary at \(k = 19\) (\(d' = 95\))

After rescaling \(T\) so that \(e_{19} = -1\), consider the one-parameter trinomial family over \(\mathbf F_5(e_{10})\):
\[
  F(T) \;=\; T^{19} + e_{10} T^9 + 1 \qquad (E = \{10, 19\}).
\]
Differentiating in characteristic \(5\) gives \(F'(T) = 4 T^{18} + 4 e_{10} T^8 = -T^8(T^{10} + e_{10})\), so
\[
  T F'(T) \;=\; -T^9(T^{10} + e_{10}) \;=\; 1 - F(T) \;\equiv\; 1 \pmod{F(T)}.
\]
Therefore \(F'(T)^5 \equiv T^{-5} \pmod{F(T)}\) and hence \(T^m F'(T)^5 \equiv T^{m - 5} \pmod{F(T)}\) for all \(m \in \{1, 2, 3, 4\}\). Writing \(1 - F(T) = -T^{19} - e_{10} T^9 \equiv 1 \pmod{F(T)}\) and expanding \((1 - F(T))^r \equiv 1 \pmod{F(T)}\) for \(r = 1, 2, 3, 4\) (noting \(P_a(T) = T^{18 - a}\) for \(a \ge 9\) and \(P_a(T) = T^{18 - a} + e_{10} T^{8 - a}\) for \(a \le 8\)) yields exact closed-form polynomial identities modulo \(F(T)\):
- **\(m = 1\) (\(r = 1\)):**
  \[
    T F'(T)^5 \;\equiv\; T^{-4}(-T^{19} - e_{10} T^9) \;=\; 4 P_{15}(T)^5 + 4 e_{10} P_{17}(T)^5 \pmod{F(T)},
  \]
  giving \(B_1 = \{15, 17\}\) (poles \(55, 59\)).
- **\(m = 2\) (\(r = 2\)):**
  \[
    T^2 F'(T)^5 \;\equiv\; T^{-3}(-T^{19} - e_{10} T^9)^2 \;=\; P_{11}(T)^5 + 2 e_{10} P_{13}(T)^5 + e_{10}^2 P_{15}(T)^5 \pmod{F(T)},
  \]
  giving \(B_2 = \{11, 13, 15\}\) (poles \(72, 76, 80\)).
- **\(m = 3\) (\(r = 3\)):** Using \(P_7(T)^5 = T^{55} + e_{10}^5 T^5 = T^{55} + e_{10}^5 P_{17}(T)^5\),
  \[
    T^3 F'(T)^5 \;\equiv\; T^{-2}(-T^{19} - e_{10} T^9)^3 \;=\; 4 P_7(T)^5 + 2 e_{10} P_9(T)^5 + 2 e_{10}^2 P_{11}(T)^5 + 4 e_{10}^3 P_{13}(T)^5 + e_{10}^5 P_{17}(T)^5 \pmod{F(T)},
  \]
  giving \(B_3 = \{7, 9, 11, 13, 17\}\) (poles \(89, 93, 97, 101, 109\)).
- **\(m = 4\) (\(r = 4\)):** Using \(P_3(T)^5 = T^{75} + e_{10}^5 P_{13}(T)^5\), \(P_5(T)^5 = T^{65} + e_{10}^5 P_{15}(T)^5\), \(P_7(T)^5 = T^{55} + e_{10}^5 P_{17}(T)^5\),
  \begin{align*}
    T^4 F'(T)^5 &\;\equiv\; T^{-1}(-T^{19} - e_{10} T^9)^4 \\
    &\;=\; P_3(T)^5 + 4 e_{10} P_5(T)^5 + e_{10}^2 P_7(T)^5 + 4 e_{10}^3 P_9(T)^5 + e_{10}^4 P_{11}(T)^5 + 4 e_{10}^5 P_{13}(T)^5 + e_{10}^6 P_{15}(T)^5 + 4 e_{10}^7 P_{17}(T)^5 \pmod{F(T)},
  \end{align*}
  giving \(B_4 = \{3, 5, 7, 9, 11, 13, 15, 17\}\) (poles \(106, 110, 114, 118, 122, 126, 130, 134\)).

Because \(F(T)\) is separable over \(\mathbf F_5(e_{10})\) (\(T F'(T) \equiv 1 \pmod F\)), Frobenius is an automorphism of \(\mathbf F_5(e_{10})[T]/(F)\) and \(\{P_a(T)^5 \bmod F\}_{a=0}^{18}\) is a basis, so these coefficients \(C_{m, a}^5\) are uniquely determined and every nonzero coefficient is a nonzero monomial in \(e_{10}\). The combined numerical semigroup generated by \(\{20, 38\} \cup \bigcup_{m=1}^4 \{2 a + 25 m : a \in B_m\}\) (verified independently in `/tmp/litt3_exp/exp353_k19_last3_check.sage`) avoids \(123\) and has exactly \(93 \ge 62\) gaps.

## 2. Proof of all-\(s\) block-sum vanishing for \(C_\ell\)-quotients and imprimitive degree-\(6, 10, 14, 18\) eliminations

Let \(W \xrightarrow{5^s} Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{C_\ell} Y\) be a single-point matched-fibre span at \(q = 125\) with \(s \in \{0, 1, 2, 3\}\), \(5 \mid d_0\), \(d_0 \ell \le 123\), \(\ell \in \{3, 5, 7, 9, 17, 19, 23\}\), \(g(Y) = 62\), and \(r^* dy = f^* \alpha\) descending to \(Y\) (no Bolza hypothesis).

By Part 1 of [all-\(s\) \(5\)-group and abelian Roquette ordinate elimination](../../Theorems/quotient_geometry/all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md) (which assumes only \(5 \mid d_0\), not \(d_0 = 5\)), we have \(e_1(Y'/Y_0) = \operatorname{Tr}_{Y'/Y_0}(r^* y) = h_1^5\) with \(h_1 = T_x^{1/5} u^{25} + O(u^{-25})\) at each \(x \in D_0 = (Y_0 \to Y)^{-1}(P)\), and the quadratic symmetric reduction
\[
  F \;:=\; 2 e_2(Y'/Y_0) - h_1^{10} \;=\; -T_x^{125} u^{250} + T_x u^2 + O(1) \;\in\; k(Y_0)
\]
is regular on \(Y_0 \setminus D_0\), where \(T_x = \sum_{z \in B_x} z \in \mathbf F_{5^{20}}\) is the block sum of size \(d_0\) above \(x\).

Now inspect Parts 2 and 3 of [all-\(s\) \(5\)-group and abelian elimination](../../Theorems/quotient_geometry/all_s_five_group_and_abelian_roquette_ordinate_elimination_via_e2_reduction.md) for cyclic bottom steps \(Y_0 \xrightarrow{C_\ell} Y\) with \(\ell \in \{3, 5, 7, 9, 17, 19, 23\}\):
- **\(\ell = 5\) (Part 2, telescoping Artin–Schreier collapse):** The proof applies verbatim for every \(d_0\) divisible by \(5\) at \(q = 125\) with \(g(Y) = 62\), forcing \(T_1 = \dots = T_5 = 0\) identically.
- **\(\ell \in \{3, 7, 9, 17, 19, 23\}\) (Part 3, eigencomponent pole-drop + \(\operatorname{Frob}_{5^{20}}\)-closure):** Every step of the proof for \(A = C_\ell\) — eigencomponent decomposition \(T_x = \sum_{\chi \in T} v_\chi\), pole-drop \(\Phi_\chi \in H^0(Y, \mathcal L_\chi(2 P))\) when \(\chi^{1/125} \notin T\) or \(\chi \in T \cdot T\), \(\operatorname{Frob}_{5^{20}}\)-closure \(5^{20} T = T\) (which uses only \(T_x \in \mathbf F_{5^{20}}\) since every \(c_i \in \mu_{123}(k) \subset \mathbf F_{5^{20}}\)), and for \(C_9\) the trigonal fibre-multiplicity obstruction against \(g(Y) = 62\) — uses **only** that \(T \ne \emptyset\). Hence \(T = \emptyset\), meaning all \(\ell\) block sums \(T_1, \dots, T_\ell\) are equal. Since their total sum is \(\sum_{j=1}^\ell T_j = S_P = 0\) and \(5 \nmid \ell\), this forces \(T_1 = \dots = T_\ell = 0\) identically.

Therefore, for every \(\ell \in \{3, 5, 7, 9, 17, 19, 23\}\) and every \(d_0\) divisible by \(5\) with \(d_0 \ell \le 123\), all \(\ell\) block sums of size \(d_0\) vanish identically.

Finally, specialize to \(d_0 = 10\) (so \(d' = 10 \ell \in \{30, 50, 70, 90\}\) for \(\ell \in \{3, 5, 7, 9\}\)). By [\(\mu_{123}\) zero-sum phase obstructions](../../Theorems/quotient_geometry/mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md), \(\mu_{123}(k)\) has **no** zero-sum \(10\)-element subset, so every block sum of size \(10\) is strictly nonzero — an immediate contradiction.

For any transitive permutation group \(G \le S_{2 \ell}\) of degree \(2 \ell\) acting on the \(2 \ell\) blocks of size \(5\) (i.e. on the fibre of \(Y_1 \to Y\) of degree \(2\ell\) beneath \(Y' \xrightarrow{\deg 5} Y_1\)), the existence of an intermediate cyclic quotient \(Y_1 \xrightarrow{\deg 2} Y_0 \xrightarrow{C_\ell} Y\) is equivalent to the condition \(\ell \mid [G : H G']\) where \(H = \operatorname{Stab}_G(1)\) and \(G' = [G, G]\). Enumerating all transitive permutation groups of degrees \(6, 10, 14\) in Sage/GAP (`/tmp/litt3_exp/exp354_count_imprim_deg6_10_14.sage`) gives the exact lists of \(3\), \(3\), and \(5\) unconditionally eliminated groups stated in Part 2, together with every imprimitive \(C_2^r \rtimes C_9\) group of degree \(18\) (all of which admit a \(C_9\)-quotient with blocks of size \(2\), hence \(d_0 = 10\), up to the wreath product \(C_2 \wr C_9\) of order \(2^9 \cdot 9 = 4{,}608\)).
