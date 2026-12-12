# The perpendicular and the two sign characters

## Canonical pencils

By [the coincidence rule](../../Theorems/quotient_geometry/coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md) \(x\) has only index-two ramification. The degree follows from \(6\deg x=2(2g-2+2\deg x)\). The lines satisfy \(L_y^5=K^2L_x^3\).

For canonical \(x,y\), write \(x=\beta/\alpha,\ y=\delta/\gamma\) with both pairs generating \(K\). The [canonical-pair argument](../quotient_geometry/coincidences_on_two_pencils_and_the_branch_value_gap_for_roquette_covers.md#uniqueness-and-descent) gives exactness and isotropy of \(P=\langle\alpha,\beta\rangle\). At every point the orders of an adapted basis are \(0,1\) or \(0,2\). The [maximal system argument](../../Theorems/cartier_and_spin/pairing_of_regular_exact_differentials.md#a-maximal-system-with-short-zero-orders) gives \(P^\perp=P\). A radical of dimension two would therefore equal \(P\), forcing \(V_Z=P\).

On a hyperelliptic curve the regular pairing vanishes. Moreover the canonical line is the pullback of \(\mathcal O(g-1)\) from the hyperelliptic line, with all sections pulled back. A canonical \(x\) is thus invariant under inversion. By uniqueness of its successor, \(y\) is invariant too, so both factor through the line in degree \(g-1\) and both are canonical. The preceding argument forces \(a(Z)=2\).

Conversely a simple Wronskian precludes a common zero and forces separation. For a basis of \(V_Z\) at \(a(Z)=2\), isotropy now gives \(w^2=\alpha\delta^5-\beta\gamma^5\) with regular output forms by the [isotropic cubic identity](../../Theorems/cartier_and_spin/wronskian_and_cubic_equations_recognize_bolza_maps_on_any_curve.md). They have no common zero, since otherwise the right side vanishes to order at least five. Taking divisors gives the rule. For the descent claim, the pullback of \(V_X\) must exhaust \(V_Z\), hence \(x\) descends and so does its successor.

## Inversion acting nontrivially

Uniqueness makes the action on \(y\) negation too. At a fixed point, in odd local parameters equivariance gives odd index for \(x\), hence index one. There is no coincidence, forcing the opposite choices of fixed values. Every other point occurs in a pair under inversion. Thus the split is even, and neither part can be empty since \(2g+2>2g-2\).

For the hyperelliptic fibre class \(F\), the zero fibre of \(x\) is the sum of the Weierstrass points over \(S\) plus whole fibres. Thus
\[
            L_x=K\eta,\qquad
            \eta=\mathcal O\Big(\sum_{b\in S}W_b-\tfrac{|S|}{2} F\Big).
\]
Here \(\eta^2=\mathcal O\). It is nontrivial since \(x\) is not invariant. Also \(L_yK^{-1}\) is invariant under inversion, so it has order dividing two by the action on the Jacobian. The relation between the lines gives \(L_y=K\eta\).

On the normalized biquadratic product of the two partial doubles, the map to \(Z\) is the connected étale double of class \(\eta\), by taking the square root of the branch polynomial of \(S\) in an affine coordinate off the marks. There the two pencils are canonical. The input pair lies in the negative character for the deck involution and its two lines are interchanged in sign under a lift of inversion. Hence they come one from each partial double, by the character decomposition on the biquadratic product. Exactness descends by Cartier functoriality. Over a mark of \(S\), the map to the \(T\)-double ramifies simply. A form from that double with order \(j\) pulls back with order \(2j+1\), which must be one since the orders here are \(0,1\). This proves the nonvanishing assertion, and interchanging the parts proves the other one.

Apply the [branch interpolation formula](../../Theorems/cartier_and_spin/the_cartier_kernel_from_inverse_frobenius_at_hyperelliptic_branch_points.md) to each large partial double, using \(\phi=t^{q/5}\). It contradicts nonvanishing whenever the omitted part has size at most \(q/5+1\). On the full curve the same formula gives \(a(R_q)=q/5+1>2\). This bound persists under every finite étale pullback.
