# Residue-polynomial elimination of all \(s = 0\) arbitrary-monodromy Roquette spans through \(d' \le 90\) (\(1 \le k \le 18\)), sharpness at \(k = 19\), and all-\(s\) imprimitive \(C_\ell\)-quotient exclusions

Work at \(q = 125\) over an algebraically closed field \(k\) of characteristic \(5\). Let \(Y \xleftarrow{f} W \xrightarrow{r} R_{125}\) be a smooth projective connected finite étale matched-fibre span at a single marked point \(P \in Y\) (\(f^{-1}(P) = r^{-1}(\infty)\), \(g(Y) = 62\)) with translation quotient \(W \xrightarrow{5^s} Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{\deg k} Y\) (\(s \in \{0, 1, 2, 3\}\), \(5 \mid d_0\), \(d' = d_0 k \le 123\)). No Galois assumption is placed on either step unless explicitly stated.

## 1. Universal characteristic-\(5\) residue-polynomial obstruction at \(s = 0\) and complete arbitrary-monodromy elimination for \(1 \le k \le 18\) (\(d' \le 90\))

Assume \(s = 0\) (\(r^* x \in k(Y')\)), \(d_0 = 5\), and \(1 \le k \le 24\) (\(d' = 5 k \le 120\)), with \(P \in Y\) subcanonical (\(123 \notin \Gamma_P(Y)\)). Let \(S_1, \dots, S_k \in \mathbf F_{5^{20}}^\times\) be the \(k\) pairwise disjoint \(5\)-subset sums of \(\mu_{123}(k)\) (\(\sum_{j=1}^k S_j = 0\), root multiplicities \(\mu(v) \in \{1, 2\}\), and \(S_a + S_b \ne 0\) for all \(a \ne b\)), with characteristic polynomial
\[
  F(T) \;=\; \prod_{j=1}^k (T - S_j) \;=\; T^k + \sum_{r \in E} (-1)^r e_r T^{k - r}
  \qquad \bigl(E = \{r \in \{2, \dots, k\} : e_r \ne 0\}\bigr).
\]
1. **Even-pole divisor restriction:** For every \(1 \le k \le 24\), \(G_{\mathrm{even}} := \gcd(E) \in \{1, 3\}\).
2. **Exact residue-polynomial divisibility across all root multiplicities:** For each \(m \in \{1, 2, 3, 4\}\), put \(G_m(T) := \sum_{j=1}^k \frac{S_j^{m/5}}{T - S_j} = \sum_{a \ge 0} C_{m, a} T^{-a - 1}\), let \(B_m := \{a \in \{0, \dots, k - 1\} : C_{m, a} \ne 0\}\), and set
   \[
     P_a(T) \;:=\; \bigl(F(T) T^{-a - 1}\bigr)_{\ge 0} \;=\; T^{k - 1 - a} + \sum_{\substack{r \in E \\ r \le k - 1 - a}} (-1)^r e_r T^{k - 1 - a - r}.
   \]
   Then every \(a \in B_m\) places \(2 a + 25 m \in \Gamma_P(Y)\), \(B_1\) is nonempty (with \(0 \notin B_1\)), and **regardless of the number of double roots of \(F(T)\)**,
   \[
     F(T) \;\Big|\; T^m \, F'(T)^5 \;-\; \sum_{a \in B_m} C_{m, a}^5 \, P_a(T)^5.
   \]
   Moreover, if \(B_1 = \{a_0\}\) with \(k - 1 - a_0 < \min(E)\) then \(P_{a_0}(T) = T^{k - 1 - a_0}\) and \(F(T)\) is necessarily squarefree (while in general every double root \(v_r\) of \(F(T)\) is a root of \(H_m(T)\)), and if \(F(T) = A(T)^2\) is a perfect square (\(A\) squarefree of degree \(k/2\)) then \(G_1(T) = 2 G_A(T)\) reduces directly to degree \(k/2\).
3. **Complete arbitrary-monodromy \(s = 0\) elimination for \(1 \le k \le 18\) (\(d' \le 90\)):** Every \(s = 0\) matched-fibre span \(Y' \xrightarrow{\deg 5} Y_0 \xrightarrow{\deg k} Y\) with \(1 \le k \le 18\) (\(d' \in \{5, 10, 15, \dots, 90\}\)) and **completely arbitrary (possibly non-Galois, non-abelian) monodromy** is unconditionally eliminated. In particular, this closes the \(k = 6\) (\(d' = 30\)) gap of [\(\mu_{123}\) zero-sum obstructions](mu_123_zero_sum_phase_obstructions_unconditional_d10_and_s0_five_group_roquette_elimination.md) and extends the arbitrary-monodromy \(s = 0\) elimination frontier from \(d' \le 40\) to \(d' \le 90\).
4. **Exact sharpness boundary at \(k = 19\) (\(d' = 95\)):** The residue-polynomial semigroup obstruction is sharp at \(k = 19\): for the one-parameter trinomial family \(F(T) = T^{19} + e_{10} T^9 - e_{19}\) (\(e_{10}, e_{19} \in k^\times\)), all four residue-polynomial identities \(m \in \{1, 2, 3, 4\}\) hold identically over \(\mathbf F_5(e_{10})\) with exact nonzero supports \(B_1 = \{15, 17\}\), \(B_2 = \{11, 13, 15\}\), \(B_3 = \{7, 9, 11, 13, 17\}\), and \(B_4 = \{3, 5, 7, 9, 11, 13, 15, 17\}\), generating a numerical semigroup that avoids \(123\) and has \(93 \ge 62\) gaps.

## 2. All-\(s\) block-sum vanishing for \(C_\ell\)-quotients (\(\ell \in \{3, 5, 7, 9, 17, 19, 23\}\)) and imprimitive degree-\(10, 14, 18\) eliminations

For every \(s \in \{0, 1, 2, 3\}\), every \(\ell \in \{3, 5, 7, 9, 17, 19, 23\}\), and every \(d_0\) divisible by \(5\) with \(d_0 \ell \le 123\) (assuming \(g(Y) = 62\) and \(r^* dy = f^* \alpha\) descends to \(Y\), automatic whenever \(P\) is subcanonical; no Bolza hypothesis), any matched-fibre span factoring through a cyclic quotient \(W \xrightarrow{5^s} Y' \xrightarrow{\deg d_0} Y_0 \xrightarrow{C_\ell} Y\) forces all \(\ell\) block sums of size \(d_0\) to vanish identically.

Consequently, at \(d_0 = 10\) (where every \(10\)-subset sum in \(\mu_{123}(k)\) is nonzero), **every** transitive permutation group of degree \(2\ell \in \{6, 10, 14, 18\}\) (\(d' \in \{30, 50, 70, 90\}\)) admitting a block system of \(\ell\) blocks of size \(2\) with cyclic quotient action \(C_\ell\) is unconditionally eliminated across all \(s \in \{0, 1, 2, 3\}\) — including:
- all \(3\) such groups at degree \(6\) (\(d' = 30\)): \(C_6, A_4, C_2 \times A_4\);
- all \(3\) such groups at degree \(10\) (\(d' = 50\)): \(C_{10}\), \(C_2^4 \rtimes C_5\) (`T(10, 8)`, order \(80\)), and \(C_2 \wr C_5\) (`T(10, 14)`, order \(160\));
- all \(5\) such groups at degree \(14\) (\(d' = 70\)): \(C_{14}\), \(C_2^3 \rtimes C_7\) (`T(14, 6)`, order \(56\)), \(C_2 \times (C_2^3 \rtimes C_7)\) (`T(14, 9)`, order \(112\)), \(C_2^6 \rtimes C_7\) (`T(14, 21)`, order \(448\)), and \(C_2 \wr C_7\) (`T(14, 29)`, order \(896\));
- all such imprimitive \(C_2^r \rtimes C_9\) groups at degree \(18\) (\(d' = 90\), orders up to \(4{,}608\)).

[Proof](../../Proofs/quotient_geometry/residue_polynomial_s0_arbitrary_monodromy_through_d90_and_all_s_imprimitive_quotients.md)
