# Proof of characteristic-five collapse of \(\mathcal S_{39} = X_0^{39}(1)\) into the Bolza class, exact \(\mathbf Q\)-reconstruction, and infinite four-discriminant Shimura collapse

## Part 1: Unconditional mod-\(5\) identification \(\mathcal S_{39}\bmod 5 \cong Z_{\mathrm{Cand}_0}\)

### Step 1.1: Arithmetic and geometric invariants of \(\mathcal S_{39}\bmod 5\)

Let \(\mathcal S_{39} = X_0^{39}(1)\) be the compact Shimura curve attached to the indefinite quaternion algebra over \(\mathbf Q\) of discriminant \(D = 39 = 3 \cdot 13\). By Eichler's mass/elliptic-point formula,
\[
  e_2 = \prod_{p \mid 39} \left(1 - \left(\frac{-4}{p}\right)\right) = (1 - (-1))(1 - 1) = 0, \qquad
  e_3 = \prod_{p \mid 39} \left(1 - \left(\frac{-3}{p}\right)\right) = (1 - 0)(1 - 1) = 0,
\]
and \(g(\mathcal S_{39}) = 1 + \frac{(3-1)(13-1)}{12} = 3\). Thus \(\mathcal S_{39}\) is torsion-free of genus \(3\) and has good reduction at \(p = 5 \nmid 39\).

By Ogg's classification of hyperelliptic Shimura curves, \(\mathcal S_{39}\) is hyperelliptic over \(\mathbf Q\) with hyperelliptic involution \(\iota = w_{39}^{\mathrm{Sh}} = w_3^{\mathrm{Sh}} w_{13}^{\mathrm{Sh}}\), and the Atkin–Lehner group \(W_{39} = \langle w_3^{\mathrm{Sh}}, w_{13}^{\mathrm{Sh}} \rangle \cong C_2 \times C_2\) acts over \(\mathbf Q\). Exact modular-symbol computation on \(S_2^{\mathrm{new}}(\Gamma_0(39))\) gives the \(T_5\)-characteristic polynomial
\[
  \det\bigl(x - T_5 \mid S_2^{\mathrm{new}}(\Gamma_0(39))\bigr) = (x - 2)(x^2 - 8),
\]
corresponding to the rational elliptic isogeny class `39a` (\(a_5 = 2\)) and the \(\mathbf Q(\sqrt 2)\)-newform \(A_{39}\) (\(a_5 = \pm 2\sqrt 2\)). By Jacquet–Langlands and Ribet's Atkin–Lehner sign rule, \(E_1 = \mathcal S_{39}/\langle w_3^{\mathrm{Sh}} \rangle\) has genus \(1\) with \(a_5(E_1) = 2\), while \(C_{39} = \mathcal S_{39}/\langle w_{13}^{\mathrm{Sh}} \rangle\) has genus \(2\) with Frobenius polynomial over \(\mathbf F_5\) equal to
\[
  P_{C_{39}\bmod 5}(T) = (T^2 - 2\sqrt 2\, T + 5)(T^2 + 2\sqrt 2\, T + 5) = T^4 + 2T^2 + 25.
\]
By Riemann–Hurwitz, \(2(3) - 2 = 2(2(2) - 2) + \deg R \implies \deg R = 0\), so \(\tau := w_{13}^{\mathrm{Sh}}\) acts freely on \(\mathcal S_{39}\bmod 5\).

### Step 1.2: Deuring ordinarity of all \(8\) Weierstrass points

The \(8\) Weierstrass points of \(\mathcal S_{39}\) are the fixed points of \(\iota = w_{39}^{\mathrm{Sh}}\), hence are CM points by orders in \(K = \mathbf Q(\sqrt{-39})\) (specifically \(\mathcal O_K\) of discriminant \(-39\) and \(\mathbf Z[\sqrt{-39}]\) of discriminant \(-156\), with \(h(-39) + h(-156) = 4 + 4 = 8\)). Because
\[
  -39 \equiv 1 \pmod 5 \implies \left(\frac{-39}{5}\right) = \left(\frac{1}{5}\right) = +1,
\]
the prime \(5\) splits in \(K\). By Deuring's criterion, every CM abelian surface by \(K\) has ordinary reduction at \(5\). Therefore **all \(8\) Weierstrass points of \(\mathcal S_{39}\bmod 5\) lie in the ordinary locus**: on any hyperelliptic model \(w^2 = f_0(s)\) over \(\mathbf F_5\), the canonical nilpotent ordinary Mochizuki oper on \(\mathcal S_{39}\bmod 5\) has Hasse polynomial \(H_0(s)\) coprime to \(f_0(s)\), i.e., \(\gcd(H_0, f_0) = 1\).

### Step 1.3: Complete \(\mathbf F_5\) classification (split and non-split involutions)

Over \(\mathbf F_5\), every smooth conic has an \(\mathbf F_5\)-point, so \(\mathcal S_{39,\mathbf F_5}/\langle \iota \rangle \cong \mathbf P^1_{\mathbf F_5}\). Every involution \(\tau \in \mathrm{PGL}_2(\mathbf F_5)\) is conjugate over \(\mathbf F_5\) to one of two normal forms:
1. **Split type** (\(\tau(s) = -s\), fixing \(\{0, \infty\} \subset \mathbf P^1(\mathbf F_5)\)): freeness of \(\tau\) on \(Z : w^2 = Q(s^2)\) forces \(\deg Q = 4\), \(Q(0) \ne 0\), \(\operatorname{disc}(Q) \ne 0\), with \(E_1 : y_1^2 = Q(z)\) and \(C : y_2^2 = z Q(z)\) (rescaling \(z \mapsto 2z\) absorbs any non-square twist of \(z\), and \(a_4 \in \{1, 2\}\) covers both square classes of \(Q\)). Exhausting all \(2 \cdot 5^3 \cdot 4 = 1{,}000\) polynomials \(Q(z)\) with \(a_5(E_1) \in \{+2, -2\}\) and \(P_C(T) = T^4 + 2T^2 + 25\), and deduplicating by the full \(\overline{\mathbf F}_5\)-octic invariant of \(Q(s^2)\) (fixing ordered root triples to \((0, 1, \infty)\) across all \(336\) triples), yields **exactly four** geometric isomorphism classes:
   - `SPLIT #0` (\(Z_{\mathrm{Cand}_1}\)): \(w^2 = x^8 + x^6 + 2x^2 + 4\) (\(a_5(E_1) = 2\));
   - `SPLIT #1`: \(w^2 = x^8 + x^6 + 3x^2 + 1\) (\(a_5(E_1) = -2\));
   - `SPLIT #2`: \(w^2 = x^8 + x^6 + 2x^4 + 3x^2 + 4\) (\(a_5(E_1) = -2\));
   - `SPLIT #3` (\(Z_{\mathrm{Cand}_0}\)): \(w^2 = x^8 + x^6 + 4x^4 + 2x^2 + 4\) (\(a_5(E_1) = -2\)).
2. **Non-split type** (\(\tau\) fixes a Galois-conjugate pair in \(\mathbf P^1(\mathbf F_{25}) \setminus \mathbf P^1(\mathbf F_5)\), normalized to \(B(z) = z^2 + 3\) on \(\mathbf P^1_z = Z/V_4\)): since \(z \mapsto 2/z\) fixes \(\{\pm\sqrt 2\}\) and scales \(z^2 + 3\) by the non-square \(3 \in \mathbf F_5^\times\), every non-split model has \(E_1 : y_1^2 = Q(z)\) (\(\deg Q \in \{3, 4\}\), \(\gcd(Q, z^2 + 3) = 1\)) and \(C : y_2^2 = (z^2 + 3) Q(z)\). Exhausting all \(2(5^3 + 5^4) = 1{,}500\) polynomials and parametrizing the conic \(y_0^2 = z^2 + 3\) via \(z = 3(x^2 + 2)/x\) (sending \(\tau\) to \(x \mapsto 2/x\)) yields **exactly one** geometric class (disjoint from all four split classes):
   - `NONSPLIT #0`: \(w^2 = x^8 + x^5 + 4x^4 + 2x^3 + 1\) (\(Q(z) = z^4 + 3z^2 + 2z + 2\), \(a_5(E_1) = -2\)).

### Step 1.4: Complete nilpotent oper census and \(W_4/W_5\) Mochizuki elimination

On a hyperelliptic curve \(w^2 = f(x)\) of genus \(3\) in characteristic \(5\), a projective connection \(u(x) = \bigl(3(f')^2 + f f'' + f C(x)\bigr)/f^2\) (regular at \(\infty\) iff \(\deg(3(f')^2 + f f'' + f C) \le 12\), forcing \(C[6] = 2 f[8]\)) is \(\tau\)-invariant on a \(3\)-dimensional affine \(\mathbf F_5\)-space (\(C(x) = 2f[8] x^6 + c_4 x^4 + c_2 x^2 + c_0\) in the split case; \(C(x) = 2x^6 + p_0 + \operatorname{span}(x^4+4, x^3+2x, x^2)\) for \(\tau(x) = 2/x\) in the non-split case). Its \(p\)-curvature matrix \(A_5\) (where \(A_1 = \bigl(\begin{smallmatrix} 0 & 1 \\ -u & 0 \end{smallmatrix}\bigr)\), \(A_{k+1} = A_k' + A_k A_1\)) is traceless, hence nilpotent nonzero (ordinary) iff \(\det(A_5) = 0\) and \(A_5 \ne 0\). Evaluating all \(5^3 = 125\) connections on each of the \(5\) curves yields all \(25\) \(\mathbf F_5\)-rational \(\langle \iota, \tau \rangle\)-invariant ordinary nilpotent opers, of which exactly \(13\) satisfy \(\gcd(H_0, f_0) = 1\):
- `SPLIT #0` (\(5\) opers), `SPLIT #1` (\(0\) opers with \(\gcd(H_0, f_0) = 1\)), `SPLIT #2` (\(1\) oper), `SPLIT #3` (\(3\) opers), `NONSPLIT #0` (\(4\) opers with \(\gcd(H_0, f_0) = 1\), plus \(3\) supersingular-Weierstrass opers).

For any \(\mathbf Q\)-Shimura curve with good reduction at \(5\), the canonical Frobenius lift \(\Phi\) at every \(\mathbf F_5\)-ordinary point \(x_0\) has Serre–Tate parameter \(\psi(x_*)\) whose squared trace \(t_5^2 = \psi(x_*)^{-1} + 10 + 25\psi(x_*)\) is a rational integer not divisible by \(5\) inside the Weil bound \(|t_5| < 2\sqrt 5\), hence lies in
\[
  \mathcal W_5 := \{1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 18, 19\}.
\]
Solving the exact Witt-vector Schwarzian system \(\frac{1}{2}\{\Phi\} + 25\psi^2 u(\Phi) = u(x)\) with \(\Phi'(x) = 5\psi(x)\) and \(f(x) \mid f(\Phi(x))\) via Cartier integration (`integrate_rat_minimal`) gives the following unconditional eliminations:
- **`SPLIT #0` (`Z_Cand1`, all \(5\) opers eliminated by \(W_4\)):**
  - \(H_0 = (x+1)(x+4)(x^2+3)\): \(t_5^2(0) \equiv 24 \pmod{25}\);
  - \(H_0 = x^4 + 4x^2 + 2\): \(t_5^2(1) \equiv 24 \pmod{25}\);
  - \(H_0 = x(x^2 + 2)\): \(t_5^2(1) \equiv 32, t_5^2(2) \equiv 77 \pmod{125}\);
  - \(H_0 = x(x+2)(x+3)\): \(t_5^2(1) \equiv 9 \pmod{125}\), then \(t_5^2(1) \equiv 509 \pmod{625}\);
  - \(H_0 = x^4 + x^2 + 2\): \(t_5^2(2) \equiv 21 \pmod{25}\).
- **`SPLIT #1`:** \(0\) opers with \(\gcd(H_0, f_0) = 1\).
- **`SPLIT #2` (sole oper eliminated at \(W_3\)):**
  - \(H_0 = x^4 + 2\): \(t_5^2(0) \equiv 104, t_5^2(1) \equiv 39, t_5^2(2) \equiv 51 \pmod{125}\).
- **`NONSPLIT #0` (all \(7\) opers eliminated by \(W_3\) with exact \(\tau\)-equivariance \(x^{12} U(2/x) = 64 U(x)\)):**
  - Oper #0: \(t_5^2(3) \equiv 23 \pmod{25}\); Oper #1: \(t_5^2(1) \equiv 29, t_5^2(3) \equiv 119 \pmod{125}\); Oper #2: \(t_5^2(1) \equiv 23 \pmod{25}\); Oper #3: \(t_5^2(0) \equiv 29, t_5^2(1) \equiv 119 \pmod{125}\); Oper #4: \(t_5^2(0) \equiv 23 \pmod{25}\); Oper #5: \(t_5^2(0) \equiv 119 \pmod{125}\); Oper #6: \(t_5^2 \equiv 33 \pmod{125}\).
- **`SPLIT #3` (\(Z_{\mathrm{Cand}_0}\)):**
  - \(H_0 = x^4 + 3\): eliminated at \(W_2\) (\(t_5^2(0) \equiv 22 \pmod{25}\));
  - \(H_0 = x(x+2)(x+3) = x(x^2 + 1)\): survives through \(W_5\) with \(t_5^2(1) = t_5^2(4) \equiv 1 \pmod{3125}\) and normalized lift \(f \equiv s^8 + 2916 s^6 + 1974 s^4 + 2902 s^2 + 4 \pmod{3125}\);
  - \(H_0 = x(x^2 + 2)\): survives through \(W_5\) with \(t_5^2(1) = t_5^2(4) \equiv 13\), \(t_5^2(2) = t_5^2(3) \equiv 12 \pmod{3125}\) and normalized lift \(f \equiv s^8 + 1451 s^6 + 1974 s^4 + 2707 s^2 + 4 \pmod{3125}\).

Both surviving opers live on the same geometric curve \(Z_{\mathrm{Cand}_0}\) (and both lift \(E_1\) to the exact quartic \(j\)-invariant \(1253 \equiv j(\text{39a1}) \pmod{3125}\), corresponding to the two \(\mathbf Z_5\)-embeddings of \(\sqrt{-1}\)). Hence \(\mathcal S_{39}\bmod 5 \cong Z_{\mathrm{Cand}_0}\) unconditionally over \(\overline{\mathbf F}_5\).

## Part 2: Exact characteristic-zero reconstruction of \(X_{39}/\mathbf Q\)

From the \(W_5\) lift \(Q(u) = u^4 + B u^3 + C u^2 + D u + E \equiv u^4 + 2916 u^3 + 1974 u^2 + 2902 u + 4 \pmod{3125}\), the quartic invariants \(I = 12 AE - 3 BD + C^2 \equiv 653\) and \(J = 72 ACE + 9 BCD - 27 AD^2 - 27 EB^2 - 2 C^3 \equiv 1395\) give
\[
  j(E_1) = \frac{6912 I^3}{4 I^3 - J^2} \equiv 1253 \equiv \frac{10{,}218{,}313}{1{,}521} = j(\text{39a1}) \pmod{3125},
\]
distinguishing `39a1` from `39a2` (\(276\)), `39a3` (\(691\)), and `39a4` (\(953\)).

Using the rational base point \(O = (\infty, +1)\) on \(E_1 : y^2 = Q(u)\), the exact Weierstrass map \(x_0 = \frac{1}{2}(y + u^2 + \frac{B}{2} u)\) satisfies \(b_2 = C\), \(b_4 = \frac{BD - 4E}{8}\), \(b_6 = \frac{B^2 E + D^2 - 4CE}{16}\), and maps the branch points \(P_0^\pm = (0, \pm 2)\) to \(x_0 = \pm 1\). Transporting \(x_0 = \pm 1\) modulo \(3{,}125\) to the minimal model `39a1` : \(y^2 + xy = x^3 + x^2 - 4x - 5\) yields
\[
  x_{\text{39a1}}(P_0^+) \equiv 11, \qquad x_{\text{39a1}}(P_0^-) \equiv 977 \equiv \frac{7}{16} \pmod{3125},
\]
with exact affine scaling \(x_{\text{39a1}} = \alpha x_0 + \beta\), \(\alpha = 169/32\), \(\beta = 183/32\). Substituting into \((2y + x)^2 = 4x^3 + 5x^2 - 16x - 20\) determines \(b_2 = C = 2356/169\) (\(\equiv 1974 \pmod{3125}\)), \(BD = 2{,}233{,}152/28{,}561\), and \(4B^2 + D^2 = 115{,}087{,}104/371{,}293\). The quadratic \(4(B^2)^2 - (4B^2 + D^2) B^2 + (BD)^2 = 0\) has discriminant
\[
  \Delta = -\left(\frac{2^{14} \cdot 3^3 \cdot 5 \cdot 7}{13^5}\right)^2,
\]
so \(B^2, D^2 \in \mathbf Q(i)\) satisfy \(4 B^2 = \overline{D^2}\) and \(26 B^2 = \bigl(\frac{2}{169}(2688 + 180 i)\bigr)^2\). Setting \(u = \sqrt{2}\, \frac{1 + i v}{1 - i v}\) descends \(Q\) to \(\mathbf Q(\sqrt{13})[v]\) with Galois cocycle \(\sigma_2(v) = -1/v\), and substituting \(v = \frac{z + \sqrt{13}}{\frac{3 - \sqrt{13}}{2}(z - \sqrt{13})}\) (using \(N_{\mathbf Q(\sqrt{13})/\mathbf Q}(\frac{3+\sqrt{13}}{2}) = -1\)) descends both \(Q\) and the branch divisor \(B\) to \(\mathbf Q[z]\):
\[
  Q_{\mathrm{int}}(z) = 399 z^4 + 1068 z^3 + 8554 z^2 - 14196 z + 6591, \qquad B_{\mathrm{int}}(z) = z^2 + 6z + 13 = (z + 3)^2 + 4,
\]
with \(E_1 : y_1^2 = -13 Q_{\mathrm{int}}(z) \cong \text{39a1}\), \(C_{39} : y_2^2 = -2 Q_{\mathrm{int}}(z) B_{\mathrm{int}}(z)\), and conic quotient \(26 Y^2 = (z + 3)^2 + 4\). Parametrizing \(26 Y^2 = x^2 + 4\) from the rational point \((10, 2)\), shifting \(t \mapsto t + 5\) so \(w_{13}\) becomes \(u \mapsto -1/u\), and applying the orthogonal Möbius map \(u \mapsto (-u - 1)/(u - 1)\) yields
\[
  X_{39} : y^2 = -7 u^8 + 30 u^7 - 21 u^6 - 48 u^5 + 37 u^4 + 48 u^3 - 21 u^2 - 30 u - 7.
\]
Direct computation verifies \(\operatorname{disc}(X_{39}) = 2^{16} \cdot 3^4 \cdot 13^8\), \(u^8 F(-1/u) = F(u)\), \(F(u) < 0\) for all \(u \in \mathbf R\), exact Frobenius match with \(S_2^{\mathrm{new}}(\Gamma_0(39))\) at every prime \(5 \le p \le 47\) (\(p \ne 13\)), and \((3s + 4)^8 F\bigl(\frac{s+2}{3s+4}\bigr) \equiv 3(s^8 + s^6 + 4s^4 + 2s^2 + 4) \pmod 5\).

## Part 3: Explicit finite étale span to Bolza and four-discriminant collapse

Let \(\mathbf F_{25} = \mathbf F_5(a)\) with \(a^2 + 4a + 2 = 0\), and choose \(\sqrt 2 \in \mathbf F_{25}\) with \((\sqrt 2)^2 = 2\). Under \(s^2 = \sqrt 2\, u^2\), the curve \(Z_{\mathrm{Cand}_0} : w^2 = s^8 + s^6 + 4s^4 + 2s^2 + 4\) becomes
\[
  Z_{\mathrm{Cand}_0} : w^2 = u^8 + c u^6 + 2 u^4 + c u^2 + 1, \qquad c = 2a + 4 \quad (c^2 + 2 = 0).
\]
The involution \(\tau_2(u, w) = (1/u, -w/u^4)\) acts freely on \(Z_{\mathrm{Cand}_0}\) because at the two fixed points \(u = \pm 1\) of \(u \mapsto 1/u\), the polynomial evaluates to \(4 + 2c = 4a + 2 \ne 0\). Setting \(t = u + 1/u\) and \(y = (w/u^2)(u - 1/u)\) yields the smooth projective genus-\(2\) quotient
\[
  M := Z_{\mathrm{Cand}_0}/\langle \tau_2 \rangle : y^2 = (t^2 - 4)\bigl(t^4 + (c + 1) t^2 + 4 - 2c\bigr) = (t + 2)(t + 3)(t + a + 2)(t + 2a + 1)(t + 3a + 4)(t + 4a + 3),
\]
all \(6\) of whose Weierstrass points lie in \(\mathbf F_{25}\).

Unramified double covers of a hyperelliptic genus-\(2\) curve \(M\) correspond bijectively to unordered pairs \(\{r_1, r_2\}\) of its \(6\) Weierstrass points (representing the \(15\) nonzero \(2\)-torsion classes \([r_1 - r_2] \in J(M)[2]\)), via \(z = (t - r_1)/(t - r_2)\) and \(w^2 = \prod_{j \notin \{1,2\}} (u^2 - z_j)\). Evaluating the three disjoint pairs of roots of \(M\):
1. \(\{r_0, r_1\} = \{2, 3\}\) gives the unramified double cover \(Z_{\mathrm{Cand}_0} \to M\);
2. \(\{r_2, r_5\} = \{a + 2, 4a + 3\}\) satisfies the palindromic relation \(z_a z_b = z_c z_d\), producing a genus-\(3\) hyperelliptic \(V_4\)-cover \(W_{\mathrm{Cl}_3} \to M\) (with palindromic invariants \(\operatorname{minpoly}(A) = x^2 + 3x + 4\), \(B = 2\)) whose complementary free genus-\(2\) quotient has exact Rosenhain invariant matching Class 3 (\(X_0^6(11)/\langle w_{11}^{\mathrm{Sh}} \rangle \bmod 5 : y^2 = 2x^6 + x^4 + 4x^2 + 2\));
3. \(\{r_3, r_4\} = \{2a + 1, 3a + 4\}\) similarly produces a genus-\(3\) hyperelliptic \(V_4\)-cover \(W_{\mathrm{Cl}_8} \to M\) whose complementary free genus-\(2\) quotient matches Class 8 (\(X_0^6(11)/\langle w_2^{\mathrm{Sh}} \rangle \bmod 5 : y^2 = 2x^6 + 2x^2 + 4\)).

Because the pairs \(\{r_0, r_1\}\), \(\{r_2, r_5\}\), and \(\{r_3, r_4\}\) are pairwise disjoint, their three \(2\)-torsion line bundles \(\eta_1, \eta_2, \eta_3 \in J(M)[2]\) are pairwise distinct and satisfy \(\eta_1 + \eta_2 + \eta_3 = 0\). Consequently, the fibre product
\[
  Z_5 := Z_{\mathrm{Cand}_0} \times_M W_{\mathrm{Cl}_3}
\]
is a smooth projective connected \(V_4\)-étale cover of \(M\) of genus \(1 + 4(2 - 1) = 5\), admitting actual finite étale morphisms of degree \(2\) to each of \(Z_{\mathrm{Cand}_0} \cong \mathcal S_{39}\bmod 5\), \(W_{\mathrm{Cl}_3}\), and \(W_{\mathrm{Cl}_8}\), and hence degree \(4\) to Class 3 and degree \(4\) to Class 8.

By [multi-Shimura collapse via \(X_0^6(11)\bmod 5\)](../../Theorems/deformations/characteristic_five_collapse_of_s21_s38_x037_and_real_quadratic_shimura_into_bolza_and_m2_mochizuki_atlas.md), the smooth projective connected genus-\(13\) curve \(Z_{13} = (X_0^6(11) \times_{\mathcal S_6} B) \bmod 5\) admits actual finite étale morphisms \(Z_{13} \xrightarrow{\deg 6} Z_3^{\mathrm{new}} \xrightarrow{\deg 2} \text{Class } 3\) and \(Z_{13} \xrightarrow{\deg 12} B\). Taking any connected component \(Z_{\mathrm{conn}}\) of the smooth finite étale fibre product \(Z_5 \times_{\text{Class } 3} Z_{13}\) yields a smooth projective connected curve with actual finite étale morphisms
\[
  \mathcal S_{39}\bmod 5 \;\xleftarrow{\;\deg d_1 \mid 24\;}\; Z_{\mathrm{conn}} \;\xrightarrow{\;\deg d_2 \mid 48\;}\; B,
\]
where \(d_2 = 2 d_1\) by Riemann–Hurwitz (\(2g(Z_{\mathrm{conn}}) - 2 = 4 d_1 = 2 d_2\)).

Finally, for any positive integer \(N\) with \(\gcd(N, 195) = 1\), the forgetful map \(X_0^{39}(N) \to \mathcal S_{39}\) has good reduction at \(5\) and is finite étale everywhere because \(\mathcal S_{39}\) has no elliptic points (\(e_2 = e_3 = 0\)). Taking a connected component of \((X_0^{39}(N)\bmod 5) \times_{\mathcal S_{39}\bmod 5} Z_{\mathrm{conn}}\) places every \(X_0^{39}(N)\bmod 5\) unconditionally in the Bolza common-cover class. \(\square\)
