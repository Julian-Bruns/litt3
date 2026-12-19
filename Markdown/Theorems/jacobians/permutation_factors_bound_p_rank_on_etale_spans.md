# Permutation factors and group cohomology bound \(p\)-rank on tame covers

Let \(k\) be algebraically closed of characteristic \(p>0\). For a smooth projective connected curve \(X/k\) write \(\gamma_X\) for its \(p\)-rank and \(\delta_X=g_X-\gamma_X\). For a connected finite separable map \(f:Z\to X\) of degree \(n\) with **tame** Galois closure \(\pi:C\to X\) of group \(G\), write \(m_f(V)\) for the composition multiplicities of simple modules in the \(\mathbf F_p\)-permutation module on the geometric generic fibre. Put \(t_f=m_f(\mathbf 1)\) and
\[
 c_f=\sum_{V\ne\mathbf 1}m_f(V)\dim_{\mathbf F_p} H^1(G,V).
\]
Then
\[
 \delta_Z\ \ge\ t_f\delta_X,\qquad
 \gamma_Z-1\ \ge\ t_f(\gamma_X-1)+c_f.
\]
One has \(t_f\ge1\), and \(t_f\ge2\) if \(p\mid n\). Both inequalities are equalities for \(p\)-group monodromy, including non-Galois maps. If \(G=P\rtimes Q\) with \(P\) a normal Sylow \(p\)-subgroup and \(Q\) of order prime to \(p\), then \(t_f\) is the number of \(Q\)-orbits on the fibre. In particular \(t_f\ge\lceil n/|Q|\rceil\).

For two actual finite étale maps \(f:Z\to X,\ h:Z\to Y\) from a common smooth projective connected source, one therefore has
\[
 t_f\delta_X+t_h(\gamma_Y-1)+c_h\ \le\ g_Z-1.
\]
The inequality also holds with the legs interchanged.

## Additive formulas

For any finite \(\mathbf F_p[G]\)-module \(V\), put
\[
 E(V)=(\pi_*\mathcal O_C\otimes_{\mathbf F_p} V)^G,\qquad
 B(V)=H^1(X,E(V))^{F=1},
\]
using Frobenius on functions. There is a natural exact sequence
\[
 0\to H^1(G,V)\to B(V)\to
 (H^1_{\rm et}(C,\mathbf F_p)\otimes V)^G\to H^2(G,V)\to0 .
\]
The two functions
\[
 b(V)=\dim_{\mathbf F_p}B(V)-\dim_{\mathbf F_p}V^G,\qquad
 a(V)=h^1(E(V))-\dim_{\mathbf F_p}B(V)
\]
are additive, with \(a\ge0\). On the permutation module of any intermediate curve they give its \(p\)-rank minus one and its defect, respectively. All linear relations among modular permutation classes give the same relations on these two numbers.

For étale covers these functions on the associated local system \(\mathcal L\) read
\[
 b_X(\mathcal L)=\dim H^1_{\rm et}(X,\mathcal L)-\dim H^0_{\rm et}(X,\mathcal L),\qquad
 a_X(\mathcal L)=\operatorname{rk}(\mathcal L)(g_X-1)-b_X(\mathcal L).
\]
They commute with finite étale pushforward.

If \(G=P\rtimes Q\) as above, let \(T\to X\) be the Galois closure and \(W=T/P\) its prime-to-\(p\) Galois quotient. For one representative \(s\) of each \(Q\)-orbit on the fibre let \(Q_s\) be its stabilizer. Then
\[
 \gamma_Z-1=\sum_{s\in Q\backslash S}\bigl(\gamma_{W/Q_s}-1\bigr),
 \qquad
 \delta_Z=\sum_{s\in Q\backslash S}\delta_{W/Q_s}.
\]
The sums count repeated stabilizers with multiplicity. When \(f\) is étale, for any finite \(\mathbf F_p\)-local system \(\mathcal L\) on \(X\) the same orbit sum holds for the two functions on \(f^*\mathcal L\), using the pullbacks of \(\mathcal L\) to \(W/Q_s\). In particular, pullback under \(p\)-group monodromy multiplies both functions by the degree on **every** coefficient system.

## Consequences for zero \(p\)-rank against ordinary targets

- For any prime \(p\ge3\), every connected degree-\(p\) finite étale cover of **any genus-two curve of \(p\)-rank zero** has \(p\)-rank at most \(p-3\) (so at most \(2\) in characteristic five, and \(0\) in characteristic three). For \(p\in\{3,5\}\) the same source admits no finite étale map to any ordinary curve of genus at least two. This includes every degree-five Bolza cover and applies to arbitrary geometric monodromy.
- In every characteristic \(p\), let \(X\) have genus two and \(p\)-rank zero, and let \(Y\) be ordinary of any genus at least two. If the monodromy groups of a common span are \(P_X\rtimes Q_X\) and \(P_Y\rtimes Q_Y\) as above, their complement orders satisfy \(2/|Q_X|+1/|Q_Y|\le1\). If the two degrees are powers of \(p\) (more generally if \(|Q_X|\nmid\deg f\) or \(|Q_Y|\nmid\deg h\)), the span is also excluded for the two equality pairs \((3,3)\) and \((4,2)\). These exclusions have no degree bound.

[Proof](../../Proofs/jacobians/permutation_factors_bound_p_rank_on_etale_spans.md)
