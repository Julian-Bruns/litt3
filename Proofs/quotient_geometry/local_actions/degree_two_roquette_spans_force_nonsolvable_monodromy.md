# Proof using pairwise composita over the prime-degree intermediate closure

Write \(\pi:W\to R_Q\), \(h:W\to C\), and \(\beta=h_*\pi^*\). If \(\beta=0\), the [moving-pair argument](../../../Theorems/quotient_geometry/abel_images_factor_degree_two_spans.md) gives equivariance of \(h\) for the free involution of \(\pi\) and the hyperelliptic involution of \(C\). Thus the span comes from a six-double-mark atlas. The [full monodromy result](../../../Theorems/quotient_geometry/local_actions/smallest_tame_roquette_cores_force_full_monodromy.md) gives \(S_{2A}\) on the coarse atlas and a group containing \(A_{2A}\) on its quadratic base change to \(C\). The claims follow in this case.

Assume \(\beta\ne0\). The degree-two first leg and the absence of a [prime-to-five genus-two quotient of \(R_Q\)](../../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) ensure that \(k(W)\) is the compositum of the endpoint fields. For Weierstrass origins \(w\) on \(R_Q\) and \(c_0\) on \(C\), the map of generic fibre divisors to \(JC\) is
\[
[h_*\pi^*[x]-2c_0]=\beta([x-w])+z,\qquad
z=[h_*\pi^*[w]-2c_0].
\]
The norm of the canonical divisor gives \(2Az=0\). Over \(\mathbf F_{5^{2un}}\) the two Jacobians have the same scalar Frobenius \([Q^u]\), so \(\beta\) is defined there. The class \(z\) is fixed over an extension of degree \(s\mid(A-1)/2\): its odd-order part is killed by \(A\), and \(Q^u\equiv3^u\bmod A\) is a square. The Abel map on the symmetric square of \(C\) is an isomorphism away from zero. Since \(\beta\ne0\), the generic divisor is recovered, and the joint image and its normalization descend to \(\mathbf F_{5^{2uns}}\).

The leg \(h\) cannot be Galois by the [low-degree Roquette field bound for arbitrary targets](../../../Theorems/quotient_geometry/low_degree_etale_levels_bound_the_number_of_roquette_fields.md), since \(A\nmid g(C)-1\) and \(Q\ge16\). In the transitive degree-\(2A\) geometric monodromy action, any block system of pairs defines an involution commuting with the action, by swapping the two letters in each pair. The permutation centralizer is semiregular, so its order divides \(2A\). Two distinct involutions would force its order to be \(2A\) and make the monodromy regular, contrary to the Galois exclusion. Thus a block system of pairs is unique when it exists. Arithmetic monodromy preserves it, giving descent of \(W\to E_0\to C\) over the same field.

If \(E_0\to C\) has solvable geometric monodromy, it is \(C_A\rtimes H\) in the affine group. The normalizer of the characteristic Sylow \(A\)-subgroup is affine too, so arithmetic Frobenius acts trivially on the cyclic quotient \(H\). As \(C\) has five-rank zero, \(|H|\) is prime to five. Frobenius on the prime-to-five geometric abelian fundamental group of \(C\) is the scalar \(Q^{us}\). Consequently
\[
|H|\ \mid\ \gcd((5^{n-1}-1)/2,Q^{us}-1)
=(5^{b}-1)/2,\qquad b=\gcd(n-1,us).
\]
As in the [minimum-degree arithmetic argument](../../../Theorems/quotient_geometry/local_actions/minimal_roquette_spans_force_nonsolvable_monodromy.md), the smallest prime of \(n-1=2^v-1\) is absent from \((A-1)/2\). It is absent from \(us\) by the hypothesis on \(u\). Hence \(b\le(n-1)/3\).

Now apply the [pairwise-compositum bound](../../../Theorems/quotient_geometry/local_actions/pairwise_composita_bound_intermediate_monodromy.md) with \(D=d_0=2,\ s_{\mathrm{cl}}=|H|\), and prime \(\ell=A\). The order \(A\) divides the intermediate geometric monodromy, and it is prime to \(2|H|\,|\operatorname{Aut}(R_Q)|\), since \(Q\equiv3\bmod A\) and \(|\operatorname{Aut}(R_Q)|=2Q(Q^2-1)\). The bound requires \(Q<4(4|H|)^2\), whereas
\[
4(4|H|)^2 < 16\cdot 5^{2b}\le Q
\]
for \(n\ge4\). This excludes solvable monodromy of the intermediate prime leg.

A solvable transitive group of degree \(2A\) is imprimitive, since a solvable primitive degree is a prime power. A block system of pairs has just been excluded. For blocks of size \(A\), the intermediate cover of \(C\) is an étale double \(Y'\) of genus three and \(W\to Y'\) has degree \(A\). There are finitely many such \(Y'\), so the [fixed-target theorem](../../../Theorems/curve_arithmetic/fixed_targets_exclude_solvable_minimum_roquette_spans.md) excludes solvable monodromy for the prime-degree leg over every one of them for sufficiently large \(n\).
