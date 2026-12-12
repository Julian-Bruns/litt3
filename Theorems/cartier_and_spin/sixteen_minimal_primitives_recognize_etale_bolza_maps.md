# Sixteen minimal primitives recognize étale Bolza maps

Let \(Z\) be smooth projective connected of genus \(b+1\ge2\) in characteristic five over an algebraically closed field. Let
\[
             S=\{\epsilon\in\{1,-1\}^5:\prod_i\epsilon_i=1\}.
\]
Suppose \(\omega\) has divisor \(2D\) with \(D\) reduced. Seek functions
\[
              r_\epsilon=F-\sum_{i=1}^5\epsilon_i V_i
              \qquad(\epsilon\in S)
\]
such that

* all \(dr_\epsilon=\omega\),
* all sixteen attain the [sharp pole bound](sharp_pole_counts_for_primitives_with_two_marked_fibres.md), so \(\operatorname{div}r_\epsilon=3D-8J_\epsilon\) for \(J_\epsilon\le D\),
* the pole sets together cover \(D\).

**These data give an étale map from \(Z\) to Bolza.** No ratios of leading coefficients, assignments of the pole sets, or linear independence conditions need to be prescribed. In fact \(V_i=g_i^5\), and the \(g_i^2\) differ by distinct constants. The common double-pole pencil and \(F\) give the map.

Conversely every étale map to Bolza supplies these data after a connected étale step of degree dividing sixteen. Thus existence on some connected finite étale level is equivalent to a common finite étale cover with Bolza. On the tower over \(R_{125}\) one minimal primitive is known to exist. The simultaneous assertion there remains open.

The incidence is forced. The marks divide into sixteen equal nonempty sets labelled by \(u\in S\). At a mark with label \(u\), precisely the ten primitives at Hamming distance two from \(u\) vanish. The remaining six have poles.

[Proof](../../Proofs/cartier_and_spin/sixteen_minimal_primitives_recognize_etale_bolza_maps.md)
