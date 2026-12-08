# Torsion-free Bolza-class simple RM curves, the \(X_0^6(29)^{\mathrm{coarse}}\)–\(\mathcal S_{26}\) mod-\(5\) bridge, and the complete \(16\)-twist oper census on \(X_3\)

Work over \(k = \overline{\mathbf F}_5\) unless a characteristic-zero base is explicitly specified. Write \(B : y^2 = x^5 - x\) for the Bolza curve, \(\mathcal S_6 = (0; 2, 2, 3, 3)\) for the level-one discriminant-\(6\) Shimura orbicurve, and \(\mathcal S_{26} \bmod 5 : y^2 = 3x^6 + 4x^4 + x^2 + 1\).

## Statement

1. **Torsion-free Shimura collapses into the Bolza class: \(X_0^{14}(3) \bmod 5 \cong Z_3\) and geometrically simple ordinary RM curves of genus \(2\) and \(3\).**
   - **\(X_0^{14}(3) \bmod 5 \cong Z_3\):** The Shimura curve \(X_0^{14}(3)\) is torsion-free of genus \(3\) (\(e_2 = e_3 = 0\)), hyperelliptic with \(\iota = w_{14}^{\mathrm{Sh}}\), and its three elliptic quotients under \(W_{42} \cong C_2^3\) lie in Cremona classes `14a`, `14a`, and `42a` (mod-\(5\) \(j\)-invariants in \(\{0\}, \{0\}, \{1, 3\}\)). Exhaustive elimination on \(Y^2 = s^8 + a s^6 + b s^4 + a s^2 + 1\) over \(\overline{\mathbf F}_5\) yields zero smooth solutions for \(\{0, 0, 1\}\) and a unique geometric isomorphism class for \(\{0, 0, 3\}\), namely
     \[
       X_0^{14}(3) \bmod 5 \;\cong\; Z_3 : Y^2 = s^8 + 1 \qquad (\text{over } \overline{\mathbf F}_5),
     \]
     whose three free genus-\(2\) quotients are Bolza \(B\) (\(a = 2\)) and two copies of \(C_1 \cong X_0(37) \bmod 5\), providing a direct self-contained proof of the \(\mathcal S_{14} \bmod 5\) collapse.
   - **Geometrically simple ordinary genus-\(2\) curve with \(|\operatorname{Aut}_{\mathrm{red}}| = 1\) in the Bolza class:** The Shimura curve \(X_0^6(23)\) is torsion-free of genus \(5\) (\(e_2 = e_3 = 0\), \(\deg(X_0^6(23) \to \mathcal S_6) = 24\), yielding a smooth connected genus-\(25\) common finite étale cover \((X_0^6(23) \times_{\mathcal S_6} B) \bmod 5\) with \(B\)). Its free \(V_4\)-quotient \(C_{23} := X_0^6(23)/\langle w_2^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle \bmod 5\) is a **smooth ordinary genus-\(2\) curve in the Bolza common-cover class** whose Jacobian has Frobenius polynomial \(T^4 + 2T^3 + 6T^2 + 10T + 25\) with zero cyclotomic root-ratio divisors. Hence \(J(C_{23})\) is **geometrically simple over \(\overline{\mathbf F}_5\)** with real multiplication by \(\mathbf Q(\sqrt 5)\); in particular \(C_{23}\) is non-bielliptic and **automatically satisfies \(\operatorname{Aut}_{\mathrm{red}}(C_{23}) = \{1\}\)**, providing a sharpness control for [primary-monodromy exclusion](../quotient_geometry/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md) via non-primary \(\mathrm{PSL}_2(\mathbf F_{23})\) monodromy.
   - **Geometrically simple ordinary RM genus-\(3\) curve in the Bolza class:** Likewise \(X_0^6(47)\) is torsion-free of genus \(9\) (\(e_2 = e_3 = 0\), connected genus-\(49\) common finite étale cover with \(B\)), and its free \(V_4\)-quotient \(C_{47} := X_0^6(47)/\langle w_2^{\mathrm{Sh}}, w_3^{\mathrm{Sh}}\rangle \bmod 5\) is a smooth ordinary genus-\(3\) curve in the Bolza class whose Jacobian has Frobenius polynomial \(T^6 - 2T^5 + 7T^4 - 24T^3 + 35T^2 - 50T + 125\) with zero cyclotomic root-ratio divisors, hence is **geometrically simple over \(\overline{\mathbf F}_5\)** with real multiplication by the totally real cubic field defined by \(x^3 - 2x^2 - 8x - 4 = 0\).

2. **Exact coarse coincidence \(X_0^6(29)^{\mathrm{coarse}} \bmod 5 \cong Z_5^{\mathrm{cand}} : Y^2 = 2\frac{s^{14}+1}{s^2+1}\) bridging \(\mathcal S_{26} \bmod 5\) and \((Z_5^{\mathrm{cand}}; 2^4)\).**
   - Over \(\mathbf F_5\), the explicit degree-\(4\) rational maps \(\phi_{26}(t) = (t^4 + 2t^3 + t^2 + 4t + 4)/(t^4 + 1)\) and \(\psi(s) = (s^4 + s^2 + 1)/(s^4 + 3s^2 + 1)\) define a chain of actual smooth projective connected degree-\(4\) **finite étale** morphisms
     \[
       \mathcal S_{26} \bmod 5 \;\xleftarrow[\;\phi_{26}\;]{\deg 4}\; H_{12} \;\xrightarrow[\;V_4\;]{\deg 4}\; C_2^{(26)} \;\xleftarrow[\;V_4\;]{\deg 4}\; Z_5^{\mathrm{cand}},
     \]
     where \(H_{12} : y^2 = t^{12} + t^{11} + 4t^{10} + 3t^9 + 3t^8 + 3t^6 + 2t^4 + 4t^3 + 4t^2 + 2t + 4\) (genus \(5\)), \(C_2^{(26)} : y^2 = 4(x+1)(x+4)(x^3+2x+4)\) (genus \(2\)), and
     \[
       Z_5^{\mathrm{cand}} : Y^2 \;=\; 2\bigl(s^{12} + 4s^{10} + s^8 + 4s^6 + s^4 + 4s^2 + 1\bigr) \;=\; 2\,\frac{s^{14} + 1}{s^2 + 1} \qquad (\text{genus } 5).
     \]
   - Over \(\mathbf Q\), \(X_0^6(29)\) has genus \(5\) with \(e_2(6; 29) = 4\) order-\(2\) elliptic points (\(e_3 = 0\)), is hyperelliptic with \(\iota = w_{174}^{\mathrm{Sh}}\), and under \(W_{174} \cong C_2^3\) has three elliptic \(V_4\)-quotients (`174e, 174c, 174b`, mod-\(5\) \(j\)-invariants \((2, 4, 4)\)) and one free genus-\(2\) \(V_4\)-quotient \(X_0^6(29)/\langle w_3^{\mathrm{Sh}}, w_{29}^{\mathrm{Sh}}\rangle\) with \(J \sim 174a \times 174d\) (mod-\(5\) CM fields \(\mathbf Q(\sqrt{-11}) \times \mathbf Q(i)\)). Exhaustive elimination on the \(3\)-parameter normal form \(Y^2 = s^6 \cdot \mathrm{cub}_v(s^2 + 1/s^2)\) over \(\overline{\mathbf F}_5\) yields exactly \(30\) smooth geometric tuples \((c_0, c_1, c_2)\) with \((j_1, j_2, j_3) = (2, 4, 4)\), of which **only** the single \(v \mapsto -v\) pair of \(Z_5^{\mathrm{cand}}\) matches the geometric isogeny class of \(J(X_0^6(29)/V_4 \bmod 5)\). Hence
     \[
       X_0^6(29)^{\mathrm{coarse}} \bmod 5 \;\cong\; Z_5^{\mathrm{cand}} : Y^2 = 2\,\frac{s^{14} + 1}{s^2 + 1} \qquad (\text{over } \overline{\mathbf F}_5).
     \]
   - Consequently, the **unmarked** genus-\(5\) curve \(Z_5^{\mathrm{cand}}\) lies unconditionally in the **\(\mathcal S_{26} \bmod 5\) common-cover class**, whereas the effective Shimura orbicurve \(X_0^6(29) \bmod 5 = (Z_5^{\mathrm{cand}}; 2, 2, 2, 2)\) lies in the **Bolza common-cover class**.

3. **Universal twisted Cartier–Hasse system, generic genus-\(2\) oper count \(85\) in characteristic \(5\), and complete \(16\)-twist census and odd-rank exclusion on \(X_3\).**
   - For any smooth genus-\(2\) curve \(X : y^2 = x g_4(x)\) over \(\overline{\mathbf F}_5\) and nontrivial twist \(\eta = \mathcal O_X(P_0 - \infty) \in J_X[2] \setminus \{0\}\), a section \(h = (a_0 + a_1 x + a_2 y/x)\, x^{1/2}(dx/y)^2 \in H^0(X, \omega_X^{\otimes 2} \otimes \eta)\) lies in \(\mathcal Z_\eta(X)\) iff
     \[
       a_0^5 = [x^4] E(x),\qquad a_1^5 = [x^9] E(x),\qquad a_2^5 = [x^4]\bigl(3x^3(a_0+a_1 x)^2 a_2 + x^2 g_4(x) a_2^3\bigr),
     \]
     where \(E(x) = x g_4(x)^2(a_0+a_1 x)^3 + 3 g_4(x)^3(a_0+a_1 x) a_2^2\). Generically each of the \(15\) nontrivial twists contributes \(4\) Case-A solutions (\(a_2 = 0\)) plus \(1\) Case-B complementary-Weierstrass solution (\(a_0 = a_1 = 0\), \(a_2^2 = g_4[2]\)), giving the generic genus-\(2\) char-\(5\) count \(10 + 15 \cdot 5 = 85 = (2 \cdot 5^3 + 5)/3\) (every one \(\iota\)-invariant), dropping to \(70\) on Bolza (all \(15\) \(g_4[2] = 0\)).
   - On \(X_3 : y^2 = x^5 + 4x^4 + 4x^3 + 4x^2 + 2x\) (\(|\operatorname{Aut}_{\mathrm{red}}| = 1\), \(5\)-rank \(1\)), exact Gröbner saturation across all \(7\) Galois orbits of the \(15\) nontrivial twists yields exactly \(58\) Case-A and \(10\) Case-B simple-zero twisted opers, hence **exact total \(1 + 68 = 69\)** nowhere-vanishing nilpotent \(\mathrm{PGL}_2\)-opers across all \(16\) twists.
   - Combining the unique untwisted simple-zero oper on \(X_3\) (\([K_{\mathrm{ad}} : \mathbf Q] \ge 3\)) with [all-rank \(W_2\)-factorization](all_rank_w2_factorization_superspecial_collapse_and_odd_rank_char_three_exclusion.md) (which forces \(\eta = \mathcal O_X\) for every odd rank \(r\)) proves unconditionally that **\(X_3\) admits zero \(W_2(\overline{\mathbf F}_5)\)-liftable generically ordinary Arakelov-tight abelian schemes of any odd rank \(r \ge 1\)** over \(\mathbf Q\) or any real-quadratic field (in particular zero \(\mathcal O_D\)-QM or \(\mathbf Z\)-Trace-\(A_1\) abelian surfaces).

## Scope

Parts 1 and 2 are proved unconditionally over \(\overline{\mathbf F}_5\) from exact modular-symbol computations, Cremona isogeny-class reductions mod \(5\), exact Gröbner elimination, cyclotomic root-ratio factorization, and explicit finite étale morphisms over \(\mathbf F_5\). Part 3 holds over \(\overline{\mathbf F}_5\) via exact Gröbner saturation across all \(16\) twists of \(J_{X_3}[2]\).

[Proof](../../Proofs/deformations/torsion_free_shimura_bolza_simple_rm_curves_x0629_coarse_s26_bridge_and_x3_all_twists.md)
