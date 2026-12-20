# The residual degrees of exact squares in every characteristic at least five

Let \(X\) be smooth projective connected and hyperbolic over an algebraically closed field of characteristic \(p\ge5\). For a nonzero rational exact differential \(\alpha\) on a connected finite étale level \(Y\to X\), put \(b_Y=g_Y-1\) and
\[
    R_\alpha=\sum_Q j_Q Q,\qquad 0\le j_Q<p,\quad
                       2j_Q\equiv\operatorname{ord}_Q\alpha\pmod p .
\]
Let \(\delta_X\) be the infimum of \(\deg R_\alpha/b_Y\) on the tower.

The set of these ratios is unchanged by finite étale covers. It contains every rational number strictly above \(\delta_X\), with \(0\le\delta_X\le1\). Zero is attained precisely when some cover has a Tango structure, meaning a nonzero exact differential whose divisor is divisible by \(p\).

## Prescribing a line bundle

Suppose \(A^2=\omega_X V^p\) for line bundles \(A,V\), with \(\deg A>\delta_X b_X\). On some connected finite étale cover, \(A\) has a basepoint-free pencil whose pairwise products are killed by Cartier in the \(p\)-power frames of \(V^p\). A general member has only simple zeros and avoids any prescribed finite set pulled back from \(X\).

More precisely, for each fixed \(N\ge2\) one can choose on the final level a space of sections with all pairwise products Cartier-killed, prescribing the first \((p-3)/2\) Taylor coefficients independently at **any \(N\) distinct points**. For \(p\ge7\) this space embeds the curve. A general pencil in it has simple ramification with distinct branch values and full symmetric monodromy.

Writing \(A=\theta P^{-p}\) for a theta characteristic gives the condition \(p\deg P<(1-\delta_X)b_X\). In particular any nonzero effective \(H\) can be used as \(P=\mathcal O(-H)\), giving an exact differential with poles \(2pH\) and only double zeros.

## Uniform zero orders

For \(m>0\) congruent to \(2\bmod p\), let \(E_m\) mean that some connected finite étale cover has a nonzero exact regular differential with divisor \(mD\), \(D\) reduced. Then
\[
             \delta_X<2/m\ \Longrightarrow\ E_m\ \Longrightarrow\ \delta_X\le 2/m .
\]
Thus \(\delta_X=0\) is equivalent both to unbounded such orders and to realizing every such order. It propagates along any finite separable morphism \(v:Y\to C\) from an étale level \(Y\to X\) whose different divisor \(\operatorname{Diff}(v)\) is divisible by \(p\) to any smooth projective connected curve \(C\) carrying a Tango structure on an étale level (including every elliptic curve \(C\) in every characteristic \(p\ge5\), and Bolza and the Fermat quartic in characteristic five). In particular, \(\delta_X=0\) (and an actual Tango structure on an étale level, hence \(\beta_X=1\)) holds for:

* every cyclic \(m\)-cover of an elliptic curve with \(m\equiv1\pmod p\) whose branch points all have ramification index congruent to \(1\bmod p\) (giving arbitrarily high-dimensional moduli families of Tango curves in every characteristic \(p\ge5\)), and
* **every characteristic-five Roquette curve \(R_{5^n}:y^2=x^{5^n}-x\) (\(n\ge1\))**, including \(R_{125}\) and its ordinary companion \(O_{63}\).

[Proof](../../Proofs/primitives/the_residual_degrees_of_exact_squares_in_every_characteristic_at_least_five.md)
