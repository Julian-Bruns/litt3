# Nonexistence of \(w^2 = P(z)^5 - z\) Bolza levels and unconditional elimination of all prime-to-\(5\) Roquette ordinates on every degree-\((q-3)/2\) Bolza level

Let \(k = \overline{\mathbf F}_5\), \(q = 5^a \ge 25\) (\(a \ge 2\)), \(B : y^2 = x^5 - x\) the Bolza curve, and \(R_q : y^2 = x^q - x\).

## Statement

1. **No degree-\((q - 3)/2\) finite étale Bolza cover has the form \(w^2 = P(z)^5 - z\).**
   Let \(\pi : Y \to B\) be any connected finite étale morphism of degree \((q - 3)/2\) (so \(g(Y) = (q - 1)/2\); for \(q = 125\), any degree-\(61\) étale cover \(Y \to B\)). Then \(Y\) is **never** isomorphic over \(k\) to a smooth hyperelliptic curve of the form
   \[
     w^2 \;=\; P(z)^5 - z, \qquad \deg P(z) = q/5.
   \]
   More generally, for every smooth hyperelliptic curve \(Y : w^2 = P(z)^5 - z\) (\(\deg P = q/5\), \(q = 5^a \ge 25\)), the Cartier kernel on \(H^0(Y, \Omega^1_Y)\) consists **exclusively** of differentials \(Q(z)\,\frac{dz}{w}\) with \(Q(z) \in k[z^5] + z k[z^5]\) (so \(a(Y) = \frac{q/5 + 1}{2} \cdot 2 = q/5 + 1\) is **exact** for every degree-\(q/5\) polynomial \(P(z)\)!); consequently, any separable hyperelliptic map \(\pi : Y \to B\) of degree \((q - 3)/2\) forces the pullback Wronskian \(G(z) = \lambda^{-1}(A' C - A C')\) to be a fifth power \(H(z)^5\) of degree \(q - 5 > 0\), forcing ramification index at least \(5\) at every root of \(H(z)\).

2. **Complete unconditional elimination of all prime-to-\(5\) ordinate degrees on every degree-\((q - 3)/2\) Bolza level.**
   Let \(\pi : Y \to B\) be **any** connected finite étale cover of degree \((q - 3)/2\) (\(q = 5^a \ge 25\); with **no** assumption on \(a(Y)\), \(\gamma(Y)\), hyperellipticity, or monodromy of \(\pi\)), and let \(P \in Y(k)\) be **any** subcanonical point (\(\omega_Y \cong \mathcal O_Y((q - 3) P)\)). Suppose \(Y \xleftarrow{f} W \xrightarrow{r} R_q\) is **any** smooth projective connected common finite étale cover of **arbitrary** degree \(d \ge 1\) and **arbitrary** monodromy group \(G\) satisfying \(f^{-1}(P) = r^{-1}(\infty)\), and set \(d' = [k(Y)(r^* y) : k(Y)]\).
   - If \(5 \nmid d'\) (allowing arbitrary mixed wild-tame refinement degree \(\deg(f_0) = d' \cdot 5^s\)), then **Case A of [prime-to-\(p\) ordinate rigidity](subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md) is unconditionally excluded by Part 1**, so \((W, r)\) is replaced by an **actual** smooth projective connected pure \(\mathbf F_q\)-translation cover \(\tilde f : \widetilde W^\circ \to Y\) of degree \(5^{s'} \mid q\) carrying a finite étale morphism \(\tilde r : \widetilde W^\circ \to R_q\) with \(\tilde f^{-1}(P) = \tilde r^{-1}(\infty)\) and \(\tilde r^* y \in k(Y)\) (\(d' = 1\)).
   - Consequently, on **every** degree-\(61\) finite étale Bolza level \(Y \to B\) and **every** subcanonical point \(P \in Y(k)\), any matched-fibre span \(f^{-1}(P) = r^{-1}(\infty)\) of arbitrary degree and monodromy must either:
     1. pass the [two-polar-class pure-translation residue test](../jacobians/two_polar_classes_measure_additive_roquette_descent.md) at \(P\) (yielding an actual \(\mathbf F_{125}\)-translation cover of \(Y\) of degree \(5, 25,\) or \(125\)), **or**
     2. have ordinate degree \(d'\) **divisible by \(5\)** with \(d' \in \{10, 15, 20, 25, \dots, 120\}\) (every prime-to-\(5\) value \(d' > 1\) and \(d' = 5\) are unconditionally excluded).

## Scope

Purely conceptual over \(k = \overline{\mathbf F}_5\) for every \(q = 5^a \ge 25\) (\(a \ge 2\)) and every degree-\((q - 3)/2\) finite étale cover \(Y \to B\), with no restriction on \(Y\), \(\deg(f)\), or monodromy \(G\), under the single-point subcanonical fibre-matching hypothesis \(f^{-1}(P) = r^{-1}(\infty)\).

[Proof](../../Proofs/quotient_geometry/bolza_levels_never_equal_artin_schreier_hyperelliptic_and_unconditional_prime_to_five_ordinate_elimination.md)
