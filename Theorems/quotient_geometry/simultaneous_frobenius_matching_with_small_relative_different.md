# Simultaneous Frobenius matching with small relative different

Let \(X_1,\ldots,X_n\) be smooth projective connected hyperbolic curves over an algebraically closed field of characteristic two. **For every power \(q\ge4\) of two** there is a smooth projective connected \(C\) and finite separable maps \(f_i:C\to X_i\) of degrees \(d_i\) with the following simultaneous properties.

* The [Frobenius algebras](frobenius_algebras_and_the_degree_cost_of_matched_ramification.md) agree at level \(q\). All maps have the same different divisor \(R\).
* At any point their completed extensions are elementary abelian of the same order \(e\le q^{n-1}\), with different exponent \(2(e-1)\).
* For every \(i\),
  \[
       \frac{\deg R}{d_i(2g_{X_i}-2)}<\frac{2}{q-2},
       \qquad
       \frac{d_i(2g_{X_i}-2)}{2g_C-2}>\frac{q-2}{q}.
  \]

Thus the relative ramification goes to zero while the order of Frobenius matching goes to infinity. **Neither map in a pair is required to be étale.** This does not give a sequence of maps from the étale tower of one fixed endpoint.

In odd characteristic use \(q>2\) a power of \(p\). The same conclusions hold with different exponent at most \(3(e-1)\) and bounds \(3/(q-2)\) and \((q-2)/(q+1)\), whenever each tower admits an exact form with zeros of order \(q-2\). This includes \(q=3\) unconditionally and every \(q\) on towers with a Tango structure.

For \(q=3\) and a pair, the two pulled-back rank-two Raynaud bundles agree on the first twist. At each point either both legs are étale or both are cyclic cubic locally with the same jump, one or two. The preliminary maps to the line have pole orders six and different exponents thirteen.

## Exact test at the next level

Use [the one-branch maps with coefficients \(U_i,V_i\)](tame_covers/one_branch_maps_with_two_local_coefficients_for_hermitian_covers.md) on connected finite étale levels \(Y_i\to X_i\). Take **any** connected component of the normalized fibre product over \(J\). Above infinity use the same \(T^{q-1}=J\) for all coefficients at a point.

The algebras match locally at \(pq\) if and only if all pairs \((U_i,V_i)\) agree, equivalently \(e=1\). For two different pairs the first nonintegral Hasse derivative of one endpoint parameter in the other occurs in order \(q\), except in characteristic two for equal \(V\)'s, when the order is \(q+2\).

In characteristic two, for comparison with \(S:y^2+y=x^{q+1}\) take its map directly, with \(U=V=0\). The source has degree at most \(q(q-1)\) over the other preliminary level, and the only possible branch value on \(S\) is infinity. At a pole on the other level with coefficients \(U,V\), the common index is
\[
           2^{\dim_{\mathbf F_2}\{\lambda^{1/2}U^{1/2}+\lambda V:
                                             \lambda\in\mathbf F_q\}} .
\]
This is \(1\) for agreement, \(q/2\) if \(UV\ne0\) and \(U/V^2\in\mathbf F_q\), and \(q\) otherwise. The proof gives the indices for any number of factors.

[Proof](../../Proofs/quotient_geometry/simultaneous_frobenius_matching_with_small_relative_different.md)
