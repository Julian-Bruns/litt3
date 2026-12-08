# Trivial permutation factors bound \(p\)-rank on étale spans

Let \(k\) be algebraically closed of characteristic \(p>0\). For a smooth projective connected curve \(X/k\) write \(\gamma_X\) for its \(p\)-rank and \(\delta_X=g_X-\gamma_X\). For a connected finite étale map \(f:Z\to X\) of degree \(n\), let \(t_f\) be the multiplicity of the trivial simple module in the \(\mathbf F_p\)-permutation module on a geometric fibre, counted in a composition series for the geometric monodromy group \(G\). Then
\[
 \delta_Z\ \ge\ t_f\delta_X,\qquad
 \gamma_Z-1\ \ge\ t_f(\gamma_X-1).
\]
One has \(t_f\ge1\), and \(t_f\ge2\) if \(p\mid n\). Both inequalities are equalities for \(p\)-group monodromy, including non-Galois maps. If \(G=P\rtimes Q\) with \(P\) a normal Sylow \(p\)-subgroup and \(Q\) of order prime to \(p\), then \(t_f\) is the number of \(Q\)-orbits on the fibre. In particular \(t_f\ge\lceil n/|Q|\rceil\).

For two actual finite étale maps \(f:Z\to X,\ h:Z\to Y\) from a common smooth projective connected source, one therefore has
\[
 t_f\delta_X+t_h(\gamma_Y-1)\ \le\ g_Z-1.
\]
The inequality also holds with the legs interchanged.

The bounds come from two additive functions on finite \(\mathbf F_p\)-local systems \(\mathcal L\) on \(X\). The first is \(b_X(\mathcal L)=\dim H^1_{\mathrm{et}}(X,\mathcal L)-\dim H^0_{\mathrm{et}}(X,\mathcal L)\). The second is \(a_X(\mathcal L)=\operatorname{rk}(\mathcal L)(g_X-1)-b_X(\mathcal L)\). The first is nonnegative on nontrivial simple systems, and the second is nonnegative on all systems. Both commute with finite étale pushforward in the sense that their values on \(f_*\mathcal L\) over \(X\) are their values on \(\mathcal L\) over \(Z\). In particular all \(p\)-ranks and defects of intermediate covers of a fixed Galois cover satisfy the linear relations among its modular permutation classes.

If \(G=P\rtimes Q\) as above, let \(T\to X\) be the Galois closure and \(W=T/P\) its prime-to-\(p\) Galois quotient. For one representative \(s\) of each \(Q\)-orbit on the fibre let \(Q_s\) be its stabilizer. Then
\[
 \gamma_Z-1=\sum_{s\in Q\backslash S}\bigl(\gamma_{W/Q_s}-1\bigr),
 \qquad
 \delta_Z=\sum_{s\in Q\backslash S}\delta_{W/Q_s}.
\]
The sums count repeated stabilizers with multiplicity. For any finite \(\mathbf F_p\)-local system \(\mathcal L\) on \(X\), the same orbit sum holds for the two functions on \(f^*\mathcal L\), using the pullbacks of \(\mathcal L\) to \(W/Q_s\). In particular, pullback under \(p\)-group monodromy multiplies both functions by the degree on **every** coefficient system.

## Consequences in characteristic five

- Every connected degree-five finite étale cover of **any genus-two curve of \(5\)-rank zero** has \(5\)-rank at most two. The same source admits no finite étale map to any ordinary curve of genus at least two. This includes every degree-five Bolza cover and applies to arbitrary geometric monodromy.
- Let \(X\) have genus two and \(5\)-rank zero, and let \(Y\) be ordinary of any genus at least two. If the monodromy groups of a common span are \(P_X\rtimes Q_X\) and \(P_Y\rtimes Q_Y\) as above, their complement orders satisfy \(2/|Q_X|+1/|Q_Y|\le1\). If the two degrees are powers of five, the span is also excluded for complement orders \((3,3)\) and \((4,2)\). These exclusions have no degree bound.

[Proof](../../Proofs/cartier_and_spin/permutation_factors_bound_p_rank_on_etale_spans.md)
