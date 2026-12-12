# Extracting a common smooth curve from the inertia weights

Suppose \(\mathcal S\) is tame. Its canonical degree is five-integral, while \(5^j-3\) is a five-adic unit for each endpoint \(j=m,n\). Both atlas degrees \(d_j=(5^j-3)/\eta\) are therefore prime to five. The [disjoint \(5\)-torsion periods](../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) force the coarse curve of \(\mathcal S\) to be rational.

If \(\eta\ge2\), then \(d_j\le g(R_{5^j})-1\). By Castelnuovo–Severi the degree-\(d_j\) map to the coarse rational curve factors through the hyperelliptic pencil. Write \(\phi_j:\mathbf P^1_{x_j}\to\mathbf P^1_t\) for the factor map. At a point above a mark of order \(e\), its local degree is \(e/2\) at a hyperelliptic branch value in \(\mathbf P^1_{x_j}\), and \(e\) elsewhere. This follows from the uniform index \(e\) for the scheme atlas of the tame orbicurve. Each hyperelliptic branch value thus lies over an even mark.

Let \(v\) be the largest \(2\)-adic valuation of an inertia order, and suppose an even number of marks attain it. Since there are even marks, \(v\ge1\). Put \(L=2^v\). Construct a cyclic Kummer cover \(D\to\mathbf P^1_t\) of degree \(L\) whose local ramification orders are exactly the \(2\)-parts of the inertia orders. Indeed for a mark of order \(e\), choose an exponent modulo \(L\) of exact additive order \(2^{v_2(e)}\), taking zero at the odd marks. The exponents of order \(L\) are odd and their number is even. By choosing the last such exponent to be the negative of the sum of all the others, they sum to zero. This supplies a connected cyclic cover on the given line, unramified away from the listed marks.

Pull this cover back along \(\phi_j\). The valuation of the pulled-back Kummer function is zero modulo \(L\) at every nonbranch point of the hyperelliptic pencil and \(L/2\) modulo \(L\) at every branch value. Indeed at a mark the multiplier is \(e\) or \(e/2\), respectively. On the rational line the pulled-back function is an \(L/2\)-th power up to a constant, since its divisor is divisible by \(L/2\) and the projective line has trivial degree-zero Picard group. Each component of the normalized pullback is therefore precisely the hyperelliptic double branched at the branch values of \(R_{5^j}\). It gives an actual separating map \(R_{5^j}\to D\) of degree \(d_j/L\), prime to five. This map, together with the original hyperelliptic pencil, generates \(k(R_{5^j})\) by the pullback construction.

If \(D\) has positive genus its \(5\)-torsion would split into both endpoint group schemes, which is impossible. If \(D\) is rational the map to it has degree at most \(d_j\le g(R_{5^j})-1\). Castelnuovo–Severi again forces factorization through the hyperelliptic pencil, contrary to joint generation. Thus an even number of marks of maximal \(2\)-adic valuation is impossible.

## An obstruction without tameness

Write \(Q=5^n\) and \(q=5^m\). The two atlas degrees have ratio \((Q-3)/(q-3)\), so the degree from the larger endpoint is divisible by
\[
\frac{(Q-3)/2}{\gcd((Q-3)/2,(q-3)/2)}>1.
\]
The numerator \((Q-3)/2\) is coprime to \(2Q(Q^2-1)\). It is odd, coprime to \(Q\), and modulo any odd prime dividing it the number \(Q^2-1\) is congruent to eight. But \(2Q(Q^2-1)\) is the order of the automorphism group of \(R_Q\), by its projective subline branch set. A Galois map from \(R_Q\) to the coarse quotient would have degree dividing that order, which is impossible. On a simultaneous Galois refinement, normality of the larger-endpoint deck group would make the induced coarse map Galois, giving the same contradiction on the actual span.

[Statement](../../Theorems/quotient_geometry/tame_rational_roquette_cores_obstructed_by_cyclic_two_power_covers.md)
