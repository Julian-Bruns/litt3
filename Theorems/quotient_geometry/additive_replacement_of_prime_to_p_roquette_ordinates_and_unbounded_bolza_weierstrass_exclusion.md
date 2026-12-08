# Additive replacement of all prime-to-\(p\) Roquette ordinates and unbounded-degree Weierstrass-fibre exclusion for \(R_p\)

Let \(k\) be algebraically closed of characteristic \(p \ge 5\), \(q = p^a \ge 5\) (\(a \ge 1\)), and \(R_q : y^2 = x^q - x\). Let \(Y/k\) be a smooth projective connected curve of genus \(g(Y) = (q - 1)/2\) equipped with a **subcanonical point** \(P \in Y(k)\) (\(\omega_Y \cong \mathcal O_Y((q - 3) P)\)). Let \(f : W \to Y\) and \(r : W \to R_q\) be finite étale morphisms of smooth projective connected curves with \(f^{-1}(P) = r^{-1}(\infty)\), of **arbitrary** degree \(d = \deg(f) \ge 1\) and **arbitrary** monodromy group \(G\), and put \(d' = [k(Y)(r^* y) : k(Y)]\).

## Statement

1. **Unconditional additive replacement of all prime-to-\(p\) ordinate degrees in Case B.**
   Assume \(p \nmid d'\) (allowing the intermediate common source \(W_0\) of [phase-injectivity bounds](phase_injectivity_bounds_arbitrary_degree_roquette_refinements_and_symmetric_pde.md) to have arbitrary mixed degree \(\deg(f_0) = d' \cdot p^s\) with \(0 \le s \le a\)). Then **exact one** of the following holds:
   - **Hyperelliptic rigid form (Case A):** \(d' > 1\), \(d' S_P^{q-2} \ne 1\), and \(Y\) is hyperelliptic of the exact form \(w^2 = P(z)^p - z\) (\(\deg P = q/p\)) with Weierstrass point \(P\), obeying the universal Cartier and \(p\)-rank ceilings of [prime-to-\(p\) ordinate rigidity](subcanonical_line_bundle_obstruction_hyperelliptic_cartier_ceiling_and_prime_to_p_ordinate_rigidity.md) (\(a(Y) \ge 26\), \(\operatorname{rk}(\mathcal C_5^2) \le 30\), \(\gamma(Y) \le 28\) at \(q = 125\)).
   - **Pure additive replacement at \(d' = 1\) (Case B, including \(d' = 1\)):** There exists an **actual** smooth projective connected **pure \(\mathbf F_q\)-translation cover** \(\tilde f : \widetilde W^\circ \to Y\) of degree \(p^{s'} \mid p^s \mid q\) carrying an actual finite étale morphism \(\tilde r : \widetilde W^\circ \to R_q\) with \(\tilde f^{-1}(P) = \tilde r^{-1}(\infty)\) and \(\tilde r^* y \in k(Y)\) (ordinate completely descended to \(Y\)).

2. **All-degree prime-to-\(p\)-ordinate reduction on non-hyperelliptic or low-\(a\)-number curves.**
   If \(Y\) is either non-hyperelliptic or satisfies \(a(Y) < \frac{(p - 1)(q/p + 1)}{4}\) (at \(q = 125\): \(a(Y) \le 25\) or \(\gamma(Y) \ge 29\), covering \(O_{63}\), every prime-to-\(5\) abelian Bolza level, and every Bolza level with \(5\)-rank defect \(\le 33\)), then **every** matched-fibre span \(f^{-1}(P) = r^{-1}(\infty)\) of arbitrary degree \(d\) and arbitrary monodromy \(G\) with \(p \nmid d'\) is replaceable by a pure \(\mathbf F_q\)-translation span \(\widetilde W^\circ \to Y\) of degree dividing \(q\) with \(d' = 1\). In particular:
   - Whenever the [two-polar-class additive residue test](../jacobians/two_polar_classes_measure_additive_roquette_descent.md) fails at \(P\) (for instance on every prime-to-\(5\) abelian Bolza level and every square-zero Bolza Singer level by [descent before additive refinement](../jacobians/translation_invariants_bound_roquette_atlases_before_refinement.md)), **no** matched-fibre span \(f^{-1}(P) = r^{-1}(\infty)\) with \(p \nmid d'\) exists in **any** degree \(d\) and **any** monodromy \(G\).
   - If \(p \nmid \deg(f)\) (so \(s = 0\)), then Case B forces \(s' = 0\) and \(Y \cong R_q\) directly.

3. **Unbounded-degree, arbitrary-monodromy Weierstrass-fibre exclusion for Bolza \(B = R_5\) and every hyperelliptic \(Y \not\cong R_p\).**
   - Let \(p \ge 5\) be prime and let \(Y \not\cong R_p\) be any smooth **hyperelliptic** curve of genus \((p - 1)/2\) over \(\overline{\mathbf F}_p\) with a Weierstrass point \(P \in Y(\overline{\mathbf F}_p)\). Then there is **no** smooth projective connected common finite étale cover \(Y \xleftarrow{f} W \xrightarrow{r} R_p\) — of **any** unbounded degree \(d \ge 1\) and **any** monodromy group \(G\) — satisfying \(f^{-1}(P) = r^{-1}(\infty)\).
   - In particular, for \(p = 5\) (Bolza \(B = R_5\)), **no** smooth genus-\(2\) curve \(Y \not\cong B\) over \(\overline{\mathbf F}_5\) (ordinary, \(5\)-rank \(1\), or supersingular — including all Bolza-class curves \(Y \not\cong B\)) admits a finite étale span \(Y \xleftarrow{f} W \xrightarrow{r} B\) in **any** degree \(d \ge 1\) and **any** monodromy group \(G\) sending the full fibre over a Weierstrass point \(P \in Y(\overline{\mathbf F}_5)\) to \(r^{-1}(\infty)\).

## Scope

Purely conceptual over every algebraically closed field \(k\) of characteristic \(p \ge 5\) and every \(q = p^a \ge 5\), with zero monodromy or degree restrictions under the single-point fibre matching hypothesis \(f^{-1}(P) = r^{-1}(\infty)\) at a subcanonical point \(P\).

[Proof](../../Proofs/quotient_geometry/additive_replacement_of_prime_to_p_roquette_ordinates_and_unbounded_bolza_weierstrass_exclusion.md)
