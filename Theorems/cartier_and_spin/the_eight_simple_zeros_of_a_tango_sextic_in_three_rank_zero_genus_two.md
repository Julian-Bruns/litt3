# Eight simple zeros for every Tango sextic in three-rank-zero genus two

Let \(X\) be a genus-two curve of three-rank zero over an algebraically closed field of characteristic three. Use any model
\[
           y^2=a x^6+x+\kappa,\qquad a\ne0 .
\]
Its [geometric parameter](../quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md#degenerate-critical-sets) is \(a\kappa^5\).

On **every** connected degree-six finite étale cover of \(X\), a Tango class has six conjugates with trace zero. The [quartic differential](a_quartic_differential_and_a_signed_residue_test_for_tango_sextics.md) of these conjugates has **eight distinct zeros**. At a point of the Galois closure at most one unordered pair of the six classes has vanishing difference.

## Exact test on \(X\)

Use the signed residue test with
\[
 \begin{aligned}
 P&=y(\alpha^3-a x^3)+b^3 x^3+c^3 x^2+d^3 x+e^3,\\
 Q&=\big(a x^3-\alpha^3+(d^3-c^3 x)y\big)(dy)^4.
 \end{aligned}
\]
Vary \((\alpha,c,d)\) with \(Q\) reduced. For every choice of a line \(T\) of order dividing two and signs at the eight zeros, solve the linear equations on \(\ell,b,e\). There is at most one solution. When \(T\) is trivial only four plus and four minus signs can occur. Up to overall sign this leaves at most \(35+15\cdot128\) linear systems per quartic.

**Every solution works**, including irreducibility. There are finitely many over the algebraic closure for a fixed \(X\). If the [imprimitive test](imprimitive_degree_six_and_the_first_tango_degree_in_three_rank_zero_genus_two.md) fails, every solution is primitive. Its ten zeros counted with multiplicity in \(D=\operatorname{div}(Q\ell)\) give the normalized multiple-zero count \(|\operatorname{supp}D|/15\) for each pair on the Galois closure.

This reduces all monodromy groups to the same three parameters. It does not assert existence of a solution or bound the score on higher levels.

[Proof](../../Proofs/cartier_and_spin/the_eight_simple_zeros_of_a_tango_sextic_in_three_rank_zero_genus_two.md) · [Exact polynomial checks](../../Proofs/cartier_and_spin/tango_sextic_collisions.py)
