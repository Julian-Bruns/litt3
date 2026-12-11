# Proof using descended involutions on a primitive step

Put \(Q=5^n\) and \(a=(Q-3)/2\). The coarse map \(f\) has degree \(20a\), is odd under hyperelliptic inversion \(\iota\) in the normalized coordinate, and maps all \(Q+1\) Weierstrass points to zero. Zero is unramified. These are the [one-mark local model and oddness theorem](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_roquette_atlases_have_a_two_polynomial_criterion.md).

## The involution descends at both sides of the step

An intermediate Galois quotient of \(R_Q\) cannot have degree divisible by five. Every order-five element of \(\operatorname{Aut}(R_Q)\) fixes a Weierstrass point. Indeed its action on the abscissa line is a nonidentity order-five element of \(\operatorname{PGL}_2(\mathbf F_Q)\), with a unique rational fixed point. The point above this branch value is unique. An automorphism over \(f\) acts freely on the unramified zero fibre, so no such element occurs in a subgroup fixing \(f\).

In the given tower the [first large step theorem](../../../Theorems/quotient_geometry/local_actions/large_roquette_atlas_steps_are_almost_simple.md) makes the first map Galois, with \(d\mid20\) and \(dN\ge Q/18\). Thus \(d\in\{1,2,4\}\). The involution \(\iota\) is central in \(\operatorname{Aut}(R_Q)\) and descends to the coarse curve \(T_0=|\mathcal T|\). It acts nontrivially there because it negates \(f\). The quotient \(T_0/\iota\) is rational, since its field is contained in the abscissa field of \(R_Q\). Moreover \(T_0\) has positive genus for sufficiently large \(Q\). A nonidentity deck element of \(R_Q\to T_0\) induces a nonidentity projective transformation, since the deck group omits \(\iota\). It fixes at most four points of \(R_Q\), those above its at most two fixed abscissae. Tame Hurwitz for this group of bounded order gives \(g(T_0)\to\infty\).

Write \(L=k(T_0)\), \(F=k(\mathcal S_0)\), both subfields of \(k(R_Q)\). The involution preserves \(L\). The field \(F\iota(F)\subset L\) is another intermediate field of the atlas to \(\mathcal D\), since \(\iota\) preserves the coarse field \(k(f)\). By primitivity it is \(F\) or \(L\). In the second case \([L:k(f)]\le [F:k(f)]^2=e^2\), which is impossible since \([L:k(f)]=20a/d\) grows and \(e<180\). Thus \(\iota(F)=F\). Its action on \(F\) is nontrivial as it negates \(f\). The fixed field lies in the rational field \(k(x)\), so a positive-genus coarse \(\mathcal S_0\) is hyperelliptic in genus at least two, or has a degree-two rational quotient in genus one.

The \(Q+1\) fixed points in the zero fibre of \(R_Q\) have at least \((Q+1)/d\) distinct fixed images in \(T_0\). There are at most \(e\) points of \(|\mathcal S_0|\) over zero, and each map over this fibre is unramified. Some such point has at least \((Q+1)/(de)\) fixed sheets in \(T_0\). The fixed fraction in this \(N\)-sheet fibre is at least \((Q+1)/(20a)>1/10\). The permutation induced by \(\iota\) normalizes geometric monodromy by the [pointed fibre argument](../../../Theorems/quotient_geometry/local_actions/equivariant_fibres_exclude_projective_roquette_monodromy.md), which works over any smooth coarse base.

## The degree threshold for a pointwise fixed fibre

Suppose the fibre just found is pointwise fixed. Let \(D\) be the deck group of \(R_Q\to T_0\). A fixed point of the descended involution at \(T_0\) comes from an \(R_Q\)-point fixed by some \(\iota g\) for \(g\in D\). For \(g\ne1\), the induced projective transformation is nontrivial and has at most four points above its fixed abscissae. There are thus at most \(4(d-1)\) points of \(R_Q\) with fixed image that are outside the Weierstrass locus. The fibre in \(R_Q\) has length \(dN=20a/e\) and at most \(Q+1+4(d-1)\) points. Because it is unramified, these are equal to the scheme-theoretic length, so \(e\ge10\) for large \(Q\).

## The intermediate target absorbs the factor of five

If \(5\mid e\), the degree \(20a/e\) from \(R_Q\) to the coarse curve of \(\mathcal S_0\) is prime to five. By the stack canonical degree \(e/10<18\), the coarse genus is at most nine. Its \(5\)-torsion splits by norm and pullback, so the [Roquette period](../../../Theorems/cartier_and_spin/roquette_p_torsion_periods_separate_tame_common_quotients.md) forces genus zero when \(2^{v_2(n)}>9\).

If \(5\nmid e\), an order-five subgroup of inertia has a fixed sheet in the degree-\(e\) map to \(\mathcal D\), by its orbits of size one or five. Hence \(\mathcal S_0\) has wild inertia. Its stack contribution is at least \(21/10\), because the wild stabilizer is \(C_5\) or \(D_{10}\) and the subgroup lower filtration is the restriction of the original one. A positive coarse genus then forces \(e\ge21\). At \(e=21\) the degree \(e\) would divide \(20a\), but \(3\nmid a\) since \(n\) is even. This proves rationality in the stated range.

Whenever the coarse curve is rational, the [large-step classification](../../../Theorems/quotient_geometry/local_actions/large_roquette_steps_have_projective_or_natural_monodromy.md) gives the stated monodromy possibilities. Their simple socles have minimal faithful permutation degree \(N\) once \(N\) is large. [Minimal-degree table](https://arxiv.org/pdf/1301.5166#page=16)

If \(e<10\), the involution gives a nonidentity permutation on the selected fibre. Its fixed fraction exceeds one tenth. The projective point and hyperplane bounds of the [fixed-fibre theorem](../../../Theorems/quotient_geometry/local_actions/equivariant_fibres_exclude_projective_roquette_monodromy.md) bound the field size. This contradicts the growth of the group field in the large-step classification, leaving natural monodromy.

For the further restriction on \(e\), above the one mark let \(u,v,w\) count stabilizers of orders ten, five and two, respectively. Their stack contributions to the canonical degree are \(21/10,\ 16/5,\ 1/2\). The coarse curve is rational under the period hypothesis, giving
\[
 e+20=21u+32v+5w.
\]
Also \(2v+5w+u\le e\), by their coarse local degrees over the wild point. Consequently \(20u+30v\ge20\) and \(21u+32v\le e+20\). When \(5\mid e\), the first equality gives \(u+2v\equiv0\pmod5\). The minimum of \(21u+32v\) is \(85\), attained at \(u=1,v=2\) for \(u+2v=5\). For \(u+2v\ge10\) it is at least \(160\). It follows that \(e\ge65\).

In the coprime span, \(N\ge Q/(18d)>20B\). For each component \(Y_0\) of \(R_{5^m}\times_{\mathcal D}\mathcal S_0\), apply the group and component arguments of the [small orbit quotient proof](component_norms_factor_through_small_tame_atlases.md#independence-over-the-large-step). That factorization uses only the minimal faithful degree \(N>\deg(Y_0/\mathcal S_0)\), and also holds for wild orbifolds. It gives an intermediate orbifold \(\mathcal A_0\) of degree \(b\mid d\) over \(\mathcal S_0\). Each component is a connected fibre product of \(R_Q\) and a component of \(\mathcal A_0\times_{\mathcal S_0}Y_0\) over \(\mathcal A_0\). Its mixed norm factors through \(J|\mathcal A_0|\). All projections used to obtain the two legs are representable finite étale.

The canonical degree of \(\mathcal A_0\) is \(eb/10<18b\), so its coarse genus is less than \(1+9b\le37\). If \(5\mid e\), the degree of \(R_Q\to |\mathcal A_0|\) is prime to five. With \(2^{v_2(n)}\ge37\) the same period argument gives \(J|\mathcal A_0|=0\). Each component norm then vanishes individually, and the norm on the original compatible source is a component norm multiplied by its degree over that component.

[Statement](../../../Theorems/quotient_geometry/local_actions/one_mark_wild_symmetry_controls_every_large_step.md)
