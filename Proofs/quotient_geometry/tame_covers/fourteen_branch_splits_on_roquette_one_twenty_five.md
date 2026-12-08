# Proof: Complete exclusion of fourteen-point branch splits on \(R_{125}\)

Let \(S \subset \mathbf P^1(\mathbf F_{125})\) be any fourteen-point branch subset (\(|S| = 14\), \(g = 6\)), let \(V \to R_{125}\) be the corresponding étale double cover, and suppose \(h : V \to B\) is a finite étale morphism to the Bolza curve \(B : y^2 = x^5 - x\).

## Step 1. Reduction to \(\mathbf F_{125}\)-rational maps \(\phi : \mathbf P^1 \to \mathbf P^1\) of degree \(d \in \{3, 4, 5\}\)

By [fourteen-point Bolza descent](../../../Theorems/quotient_geometry/tame_covers/universal_trace_rank_two_and_cubic_descent_through_twenty_point_roquette_splits.md), trace rank \(2\), \(k(x^5)\)-independence of \(P_Y\), and \(\operatorname{rk}(M_{34}) = 3\) hold unconditionally at \(|S| = 14\), forcing a separating morphism \(f_Y : Y \to B\) from the genus-\(6\) hyperelliptic factor \(Y : v^2 = G(x)\) together with the parameter-free mod-\(H\) Wronskian congruence of [small-split Cartier rigidity](../../../Theorems/quotient_geometry/tame_covers/twelve_branch_splits_and_small_split_cartier_rigidity_on_roquette_one_twenty_five.md).

Because the hyperelliptic involution \(\iota_Y\) acts by \(-1\) on all of \(H^0(Y, \Omega^1_Y)\), the ratio \(x_B \circ f_Y = f_Y^*(x_B\,dx_B/y_B)/f_Y^*(dx_B/y_B)\) is \(\iota_Y\)-invariant and descends to a separable rational map \(\phi : \mathbf P^1_x \to \mathbf P^1_u\) of degree \(d = \deg(f_Y)\) whose odd-ramification locus over \(B_6 = \mathbf P^1(\mathbf F_5)\) equals \(S \subset \mathbf P^1(\mathbf F_{125})\).

By Riemann–Hurwitz for \(f_Y : Y \to B\), \(10 = 2g(Y) - 2 \ge d(2g(B) - 2) = 2d\), so \(d \le 5\). On the other hand, \(14 = |S| \le |\phi^{-1}(B_6)| \le 6d\), so \(d \ge 3\). Thus \(d \in \{3, 4, 5\}\).

Finally, for every \(d \in \{3, 4, 5\}\), the two degree-\(d\) rational maps \(\phi\) and \(\mathrm{Frob}_{125}(\phi)\) agree at all \(14\) points of \(S \subset \mathbf P^1(\mathbf F_{125})\) (since \(\phi(S) \subseteq \mathbf P^1(\mathbf F_5)\)). Because \(14 > 10 \ge 2d\), the equality \(\mathrm{Frob}_{125}(\phi) = \phi\) holds identically, so \(\phi \in \mathbf F_{125}(x)\) automatically. Moreover, up to replacing \(h\) by \(\alpha \circ h\) with \(\alpha \in \operatorname{Aut}(B)\) (which preserves \(P_Y\) and the mod-\(H\) congruence) and applying \(\mathrm{PGL}_2(\mathbf F_{125}) \subset \operatorname{Aut}(R_{125})\) to \(x\), we may normalize \(\phi\) up to \(\mathrm{PGL}_2(\mathbf F_5)\) on the target \(u\) and \(\mathrm{PGL}_2(\mathbf F_{125})\) on the source \(x\).

## Step 2. Exhaustive elimination of degree \(d = 3\)

Since \(d = 3 < 5\), \(\phi\) is tame. Over each \(u \in B_6\), the partition \(\lambda_u \vdash 3\) contributes \(n_{\mathrm{odd}} = 3\) for \((1,1,1)\) and \(n_{\mathrm{odd}} = 1\) for both \((2,1)\) and \((3)\). Hence \(14 = 18 - 2k\), where \(k = 2\) is the number of ramified fibers of \(\phi\) over \(B_6\). By \(2\)-transitivity of \(\mathrm{PGL}_2(\mathbf F_5)\) on \(B_6\), place these two ramified fibers at \(\{\infty, 0\}\). This gives exactly three unordered partition pairs:

- **Profile `3(i)` (\((3),(3)\)).** The unique triple pole and triple root are \(\mathbf F_{125}\)-rational; moving them to \(\infty, 0\) yields \(\phi(x) = c x^3\) (\(c \in \mathbf F_{125}^\times\)). Since \(\gcd(3, 124) = 1\), the map \(x \mapsto x^3\) is bijective on \(\mathbf F_{125}^\times\), so \(c x^3 = 1\) has only \(1\) root in \(\mathbf F_{125}\), contradicting the \(3\) distinct \(\mathbf F_{125}\)-rational roots required in \(S\).
- **Profile `3(ii)` (\((3),(2,1)\)).** Place \((3)\) at \(\infty\) and \((2,1)\) at \(0\). Moving the unique triple pole, double root, and simple root (all \(\mathbf F_{125}\)-rational) to \(\infty, 0, 1\) yields \(\phi(x) = c x^2(x - 1)\) with \(c \in \mathbf F_{125}^\times\). Exhaustive evaluation over all \(124\) values of \(c \in \mathbf F_{125}^\times\) (`/tmp/litt3_exp/exp187.sage`) gives \(0\) curves for which \((\phi^5 - \phi)/x^2\) is squarefree and splits completely over \(\mathbf F_{125}\).
- **Profile `3(iii)` (\((2,1),(2,1)\)).** Moving the unique double pole, simple pole, and double root (all \(\mathbf F_{125}\)-rational) to \(\infty, 0, 1\) yields \(\phi(x) = c(x - 1)^2(x - r)/x\) with \(r \in \mathbf F_{125} \setminus \{0, 1\}\) and \(c \in \mathbf F_{125}^\times\). Exhaustive search over all \(123 \times 124\) pairs \((r, c)\) (`/tmp/litt3_exp/exp187.sage`) yields exactly \(12\) \(\mathbf F_{125}\)-split covers. Moving the simple pole \(x = 0 \in S\) to \(\infty\) via \(x = 1/t\) gives the degree-\(13\) polynomial \(G(t) = (u_{\mathrm{num}}^5 - u_{\mathrm{num}} t^8)/(1 - t)^2\) and the exact Bolza basis \((r_1, r_2)\) with \(W_Y^2 G = r_1 r_2^5 - r_1^5 r_2\) and \(\operatorname{rk}(M_{34}) = 3\). Testing the parameter-free mod-\(H\) Wronskian congruence
  \[
  (r_1 \mathrm{Sig}_2 - r_2 \mathrm{Sig}_1)^2 \cdot \Bigl[ G (\mathrm{Sig}_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 \mathrm{Sig}_2) W_R^2 - 4 (r_1 \mathrm{Sig}_2^5 - \mathrm{Sig}_1^5 r_2)^2 \Bigr] \equiv 0 \pmod{H(t)}
  \]
  eliminates all \(12\) covers (`0 / 12` survive).

## Step 3. Exhaustive elimination of degree \(d = 4\)

Since \(d = 4 < 5\), \(\phi\) is tame with total ramification degree \(\sum_P (e_P - 1) = 6\). Over \(u \in B_6\), the drop \(4 - n_{\mathrm{odd}}(\lambda_u)\) equals \(2 r_u\) for \((1^4), (2,1,1), (2,2)\) and equals \(2 r_u - 2\) for \((3,1), (4)\), where \(r_u = \sum_{P \in \phi^{-1}(u)} (e_P - 1)\). Since \(\sum_{u \in B_6}(4 - n_{\mathrm{odd}}(\lambda_u)) = 24 - 14 = 10\), we obtain
\[
R_{B_6} - \#\bigl\{u \in B_6 : \lambda_u \in \{(3,1), (4)\}\bigr\} = 5, \qquad R_{B_6} := \sum_{u \in B_6} r_u \le 6.
\]
Hence either \((R_{B_6}, \#\{(3,1),(4)\}) = (6, 1)\) (unramified outside \(B_6\)) or \((R_{B_6}, \#\{(3,1),(4)\}) = (5, 0)\) (exactly one double point \((2,1,1)\) outside \(B_6\)). This yields seven exhaustive profiles (verified in `/tmp/litt3_exp/exp188.sage` and audited in `/tmp/litt3_exp/exp190_audit14.sage`):

1. **Profiles `4(i)-a` (\((4)+(2,2)+(2,1,1)\)) and `4(v)` (\(2(2,2)+(2,1,1)+(2,1,1)_{\mathrm{out}}\)).** Placing the two even-ramification fibers at \(\{\infty, 0\}\) makes \(\operatorname{div}(\phi) = 2 D_0\) an even \(\mathbf F_{125}\)-rational divisor, so \(\phi(x) = c \psi(x)^2\) with \(c \in \mathbf F_{125}^\times\) and \(\psi \in \mathbf F_{125}(x)\) of degree \(2\) (using \(\operatorname{char} = 5 \ne 2\)). Every fiber over \(u \in \mathbf F_5^\times = \{1, 2, 3, 4\}\) contains at least two points of \(S \subset \mathbf P^1(\mathbf F_{125})\), forcing \(u/c \in (\mathbf F_{125}^\times)^2\) for all four \(u \in \{1, 2, 3, 4\}\). This is impossible because \(1, 4\) are squares while \(2, 3\) are non-squares in \(\mathbf F_{125}^\times\) (\(2^{62} = (-1)^{31} = -1\)).

2. **Profile `4(i)-b` (\((4) + 3(2,1,1)\)).** Place \((4)\) at \(\infty\) and, by \(2\)-transitivity of \(\mathrm{AGL}_1(5)\) on \(\mathbf F_5\), place the two unramified fibers at \(\{0, 1\}\) and the three \((2,1,1)\) fibers at \(\{2, 3, 4\}\). Moving the unique pole to \(\infty\) and translating \(x\) over \(\mathbf F_{125}\) (valid since \(4 \ne 0\) in \(\mathbf F_5\)) puts \(\phi(x) = a x^4 + c_0 x^2 + d_0 x + e\) with \(a \in \mathbf F_{125}^\times\) and \(c_0, d_0, e \in \mathbf F_{125}\). Scaling \(x = a^{-1/4}\tilde x\) over \(\overline{\mathbf F}_5\) leaves the constant term \(e \in \mathbf F_{125}\) invariant and gives \(\tilde\phi(\tilde x) = \tilde x^4 + c \tilde x^2 + d \tilde x + e\) whose critical-value characteristic polynomial \(\det(u I - M_{\tilde\phi \bmod \tilde\phi'})\) equals \((u-2)(u-3)(u-4)\). Over \(\mathbf F_5\), this \(0\)-dimensional ideal has elimination polynomial
   \[
   \operatorname{minpoly}_{\mathbf F_5}(e) = e^4 - 2e^3 + 2e^2 - e + 1,
   \]
   which is irreducible of degree \(4 \nmid 3\). Hence no \(\mathbf F_{125}\)-model exists.

3. **Profiles `4(ii)`, `4(iii)`, `4(iv)` (\((3,1)\) at \(\infty\) plus remaining ramification \(4\) in \((2,2),(2,1,1)\) over \(\mathbf F_5\)).** Move the unique triple pole to \(\infty\) and unique simple pole to \(0\) (both \(\mathbf F_{125}\)-rational). Scaling \(x\) by \(a^{-1/3} \in \mathbf F_{125}^\times\) (unique since \(\gcd(3, 124) = 1\)) normalizes \(\phi\) **over \(\mathbf F_{125}\) itself** to
   \[
   \phi(x) = x^3 + b x^2 + c x + d + \frac{e}{x}, \qquad b, c, d \in \mathbf F_{125}, \;\; e \in \mathbf F_{125}^\times,
   \]
   with monic derivative numerator \(D_4(x) = x^4 + 4 b x^3 + 2 c x^2 + 3 e\). Up to \(\mathrm{AGL}_1(5)\), the target critical-value polynomial \(T(u)\) on the four roots of \(D_4\) falls into four orbits:
   - `4(ii)` (\(2(2,2)\)): \(T(u) = u^2(u - 1)^2\);
   - `4(iii)-1` (\((2,2) + 2(2,1,1)\)): \(T(u) = u^2(u - 1)(u - 4)\);
   - `4(iii)-2` (\((2,2) + 2(2,1,1)\)): \(T(u) = u^2(u - 1)(u - 2)\);
   - `4(iv)` (\(4(2,1,1)\)): \(T(u) = u^4 - 1\).
   Equating \(\det(u M_x - M_{x\phi}) = 3e\,T(u)\) (saturated at \(e \ne 0\)) yields four \(0\)-dimensional ideals over \(\mathbf F_5\) with \(3, 7, 3, 1\) solutions in \(\mathbf F_{125}^4\) respectively. Inspecting the odd-multiplicity factor of \(x(N_4^5 - N_4 x^4)\) over \(\mathbf F_{125}\) on all \(14\) solutions confirms that every solution has irreducible factors of degree \(2\) or \(4\) over \(\mathbf F_{125}\) (`0 / 14` split).

4. **Profile `4(vi)` (\((2,2) + 3(2,1,1) + (2,1,1)_{\mathrm{out}}\)).** Place \((2,2)\) at \(\infty\) and, by \(2\)-transitivity of \(\mathrm{AGL}_1(5)\), place the two \((1^4)\) fibers at \(\{0, 1\}\) and the three \((2,1,1)\) fibers at \(\{2, 3, 4\}\). Each of the three \((2,1,1)\) fibers has a unique — hence \(\mathbf F_{125}\)-rational — double point \(P_2, P_3, P_4\). Applying \(\mathrm{PGL}_2(\mathbf F_{125})\) to move \((P_2, P_3, P_4) \mapsto (0, 1, \infty)\) covers both split and non-split double-pole pairs simultaneously: since \(\phi(\infty) = 4\) has multiplicity \(2\), \(\phi(x) = 4 + R_2(x)/B(x)^2\) with monic quadratic \(B(x) = x^2 + p x + q \in \mathbf F_{125}[x]\) and \(\deg R_2 \le 2\). Imposing \(\phi(0) = 2, \phi'(0) = 0, \phi(1) = 3\) determines \(R_2(x) = c_2 x^2 + p q x + 3 q^2\) uniquely with \(c_2 = 4(1 + p + q)^2 - p q - 3 q^2\). The final condition \(\phi'(1) = 0\) factors over \(\mathbf F_5\) as
   \[
   2 (p + q + 1)(p q + q^2 + p + 1) = 0.
   \]
   Since \(B(1) = p + q + 1 \ne 0\), every valid cover lies on the rational curve \(p = -(q^2 + 1)/(q + 1)\) (\(q \in \mathbf F_{125} \setminus \{0, -1\}\)), giving \(123\) non-degenerate models over \(\mathbf F_{125}\) (\(2\) degenerate to \(n_{\mathrm{odd}} = 12\) and \(121\) have \(n_{\mathrm{odd}} = 14\)). Every one has irreducible odd-ramification factors of degree \(\ge 2\) over \(\mathbf F_{125}\) (`0 / 123` split).

5. **Profile `4(vii)` (\(5(2,1,1) + (2,1,1)_{\mathrm{out}}\)).** Place the unique \((1^4)\) fiber at \(0\), so the five \((2,1,1)\) fibers lie at \(\{\infty, 1, 2, 3, 4\}\), with five unique \(\mathbf F_{125}\)-rational double points \(P_\infty, P_1, P_2, P_3, P_4\). Move \((P_\infty, P_1, P_2) \mapsto (\infty, 0, 1)\) by \(\mathrm{PGL}_2(\mathbf F_{125})\). Then \(\phi(x) = N_4(x)/B(x)\) with \(B(x) = x^2 + p x + q\), and imposing \(\phi(0) = 1, \phi'(0) = 0, \phi(1) = 2, \phi'(1) = 0\) eliminates four coefficients linearly:
   \[
   N_4(x) = B(x) + x^2\bigl(a x^2 + (3a + 4p + 3q) x + (1 + a + 2p + 3q)\bigr), \qquad a \in \mathbf F_{125}^\times.
   \]
   For any pair \((t, s) = (P_3, P_4) \in (\mathbf F_{125} \setminus \{0, 1\})^2\) with \(t \ne s\), the four conditions \(N_4(t) - 3 B(t) = 0\), \(N_4'(t) - 3 B'(t) = 0\), \(N_4(s) - 4 B(s) = 0\), \(N_4'(s) - 4 B'(s) = 0\) form a \(4 \times 4\) inhomogeneous linear system \(M_4(t, s)\,[p, q, a, 1]^T = 0\). Its determinant \(\det M_4(t, s) \in \mathbf F_5[t, s]\) is an irreducible degree-\(9\) polynomial of geometric genus \(16\) whose affine zero locus has only \(9\) points over \(\mathbf F_{125}\) (all in \(\mathbf F_5^2\)), of which \(5\) lie in \((\mathbf F_{125} \setminus \{0, 1\})^2 \setminus \Delta\): one is inconsistent (\(\operatorname{rk} A = 2 < \operatorname{rk} M_4 = 3\)), and the remaining \(4\) yield the four \(\mathbf F_5\)-rational triples \((p, q, a) \in \{(0,3,3),(1,1,1),(1,2,2),(3,4,1)\}\). All four have \(n_{\mathrm{odd}} = 14\) with odd-factor degree partition \((1, 1, 2, 2, 2, 2, 4)\) over \(\mathbf F_{125}\) (`0 / 4` split).

## Step 4. Exhaustive elimination of degree \(d = 5\)

At \(d = 5\), Riemann–Hurwitz for \(f_Y : Y \to B\) gives \(10 = 5 \cdot 2 + \deg R(f_Y)\), so \(f_Y : Y \to B\) is **automatically finite étale**. From the commutative square \(\pi_B \circ f_Y = \phi \circ \pi_Y\):
- over every \(u \notin B_6\), \(\pi_B \circ f_Y\) is étale, so \(e(\phi, P) = 1\) and \(P \notin S\);
- over every \(u \in B_6\), \(e(\pi_Y, \tilde P) \cdot e(\phi, P) = 2\), so \(e(\phi, P) \in \{1, 2\}\) everywhere.

Hence \(\phi\) is **strictly tame** (zero wild ramification), unramified outside \(B_6\), and has total ramification \(\sum_{u \in B_6} r_u = 2(5) - 2 = 8\). Let \(a, b, c\) be the numbers of fibers in \(B_6\) of types \((2,2,1)\), \((2,1,1,1)\), \((1^5)\). Then \(a + b + c = 6\) and \(2a + b = 8\), giving exactly three profiles:
- `5(a)`: \((a, b, c) = (4, 0, 2)\);
- `5(b)`: \((a, b, c) = (3, 2, 1)\);
- `5(c)`: \((a, b, c) = (2, 4, 0)\).

In all three profiles, \(a \ge 2\). Placing two \((2,2,1)\) fibers at \(\{0, \infty\}\) and moving the unique simple root to \(0\) and unique simple pole to \(\infty\) (both \(\mathbf F_{125}\)-rational) gives the universal normal form
\[
\phi(x) = c\,\frac{x\,A(x)^2}{B(x)^2}, \qquad A(x) = x^2 + p x + q, \;\; B(x) = x^2 + r x + s, \qquad c, q, s \in \mathbf F_{125}^\times.
\]
In characteristic \(5\), \(A + 2 x A' = 5x^2 + 3px + q = 3px + q\), so the derivative numerator outside \(A\) is the monic quartic
\[
D(x) = (A + 2x A') B - 2x A B' = x^4 + (-p - 2r)x^3 + (pr + 2q)x^2 + (-2ps - qr)x + qs,
\]
whose four roots are the remaining four double points over \(\mathbf F_5^\times = \{1, 2, 3, 4\}\). Under the \(\mathrm{PGL}_2(\mathbf F_5)\)-stabilizer of \(\{0, \infty\}\) (generated by \(u \mapsto ku\) and \(u \mapsto 1/u\)), the multiset of critical values on \(D(x) = 0\) falls into five exact orbits with target monic quartic \(T(u)\):
- `5(a)-1`: \((u-1)^2(u-4)^2\);
- `5(a)-2`: \((u-1)^2(u-2)^2\);
- `5(b)-1`: \((u-1)^2(u-2)(u-3)\);
- `5(b)-2`: \((u-1)^2(u-2)(u-4)\);
- `5(c)`: \(u^4 - 1\).

Scaling \(x \mapsto q^{1/2}\tilde x\) over \(\overline{\mathbf F}_5\) normalizes \(q = 1\) while preserving the invariant \(\tilde s = s/q \in \mathbf F_{125}\) and placing \((\tilde p, \tilde r, \tilde c) = (p, r, c)/q^{1/2} \in \mathbf F_{125} \cup w^{1/2}\mathbf F_{125} \subset \mathbf F_{5^6}\) (where \(w \in \mathbf F_{125}^\times \setminus (\mathbf F_{125}^\times)^2\)). Computing \(\det(u M_{B^2} - M_{c x A^2}) = \operatorname{Res}(D, B)^2 T(u)\) saturated at \(\operatorname{Res}(D, B)\operatorname{Res}(A, B) \ne 0\) (`/tmp/litt3_exp/exp189.sage`, `/tmp/litt3_exp/exp189b.sage`, `/tmp/litt3_exp/exp190_audit14.sage`) shows that all five ideals are **\(0\)-dimensional** over \(\mathbf F_5\):

- **`5(c)`:** Every irreducible factor of \(\operatorname{minpoly}_{\mathbf F_5}(\tilde c)\) has degree \(4, 8,\) or \(14\) (none dividing \(6\)), so \(\tilde c \notin \mathbf F_{5^6}\) and \(0\) \(\mathbf F_{125}\)-models exist (independently confirmed at the unique \(\mathbf F_{125}\)-root \(\tilde s = -2\)).
- **`5(a)-1`:** \(\operatorname{minpoly}_{\mathbf F_5}(\tilde s)\) has factors \((\tilde s + 1)^3 (\tilde s + 2)^4 (\tilde s^2 + \tilde s + 1)^5\). At \(\tilde s = -2\), zero solutions lie in \(\mathbf F_{5^6}\) (all \(\tilde p, \tilde r, \tilde c\) have degree \(4 \nmid 6\)). At \(\tilde s = -1\), the \(2\) geometric solutions in \(\mathbf F_{5^6}\) descend at \(q = w\) to degenerate models with odd-factor degree partition \((1^5, 4^4)\) over \(\mathbf F_{125}\) (`0` split).
- **`5(a)-2`:** \(\operatorname{minpoly}_{\mathbf F_5}(\tilde s)\) has factors \((\tilde s - 1)^3 (\text{deg }4)^4 (\text{deg }4)^5\). At the unique \(\mathbf F_{125}\)-root \(\tilde s = 1\), the \(2\) geometric solutions descend at \(q = w\) to degenerate models with odd-factor degree partition \((1^5, 4^4)\) over \(\mathbf F_{125}\) (`0` split).
- **`5(b)-1`:** \(\operatorname{minpoly}_{\mathbf F_5}(\tilde s)\) has factors \((\tilde s^3 + 2\tilde s^2 - \tilde s - 1)^2 (\text{deg }6)^2 (\text{deg }11)^3\). The unique cubic factor yields \(6\) geometric solutions in \(\mathbf F_{5^6}\), all descending at \(q = 1\) to genuine degree-\(5\) étale Bolza covers over \(\mathbf F_{125}\) (\(\deg G = 13\)), and every one has odd-factor degree partition \((1^7, 2^3)\) over \(\mathbf F_{125}\) (`0 / 6` split).
- **`5(b)-2`:** \(\operatorname{minpoly}_{\mathbf F_5}(\tilde s)\) has factors \((\tilde s^3 - 2\tilde s + 2)^2 (\text{deg }8)^3 (\text{deg }12)^2 (\text{deg }15)^3\). The unique cubic factor yields \(6\) geometric solutions in \(\mathbf F_{5^6}\), all descending at \(q = 1\) to genuine degree-\(5\) étale Bolza covers over \(\mathbf F_{125}\) (\(\deg G = 13\)), and every one has odd-factor degree partition \((1^7, 2^3)\) over \(\mathbf F_{125}\) (`0 / 6` split).

Thus no degree \(d \in \{3, 4, 5\}\) admits a valid fourteen-point branch-split Bolza leg, completing the proof. \(\square\)
