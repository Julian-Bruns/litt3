# Sharpness and zero-vector controls on the Bolza tower

## Independent towers

Let \(D_1,D_2\to X\) be connected finite étale covers of a smooth connected curve over an algebraically closed field. Suppose their geometric Galois closures are linearly disjoint, with perfect groups. Then \(D=D_1\times_X D_2\) is connected and in \(H^1_{\mathrm{\acute et}}(D,\mathbf F_2)\)
\[
 \operatorname{im}H^1(D_1,\mathbf F_2)\ \cap\
 \operatorname{im}H^1(D_2,\mathbf F_2)=
 \operatorname{im}H^1(X,\mathbf F_2).
\]
All indicated pullbacks to \(D\) are injective. In particular two connected étale double covers of \(D_1,D_2\) give a connected product over \(X\) unless both arise by pulling back the same double cover of \(X\). The same intersection statement holds for any constant finite abelian coefficients.

[Proof](../../../Proofs/quotient_geometry/local_actions/exact_joint_degrees_of_switched_bolza_returns.md#independent-towers)

## Quadratic characters

Let \(q=p^a\), \(p\ge5\), with \(a\ge2\) or \(q=5\). Form a nonempty [switched chain](switching_branch_points_gives_full_wreath_monodromy.md#switched-chains)
\[
 R_0\leftarrow C\to R_m
\]
of \(m\) returns on \(R_q\), with solvable leg to \(R_0\).

* The only étale double of \(R_0\) contained in \(C\) is the double of the first branch pair. Every other connected étale double stays connected on \(C\), and its class there does not descend to \(R_m\).
* Take two such chains ending at \(R_m\) with distinct last right infinities, allowing different lengths. Their geometric closures over \(R_m\) are disjoint. The product over \(R_m\) remains connected after adjoining any one of the indicated other doubles on each outer left endpoint.

This includes the [degree-two change to the Bolza source](../etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md) at \(q=25\), whose six-point branch set is neither a pair nor the complement of a pair.

[Proof](../../../Proofs/quotient_geometry/local_actions/exact_joint_degrees_of_switched_bolza_returns.md#quadratic-characters)

## Zero vector

Let \(q=p^a\), \(p\ge5,\ a\ge2,\ n=2q,\ T=A_n\). Use the [signed composition vector](composition_factors_give_an_etale_commensurability_invariant.md), the [Roquette class](alternating_reverse_monodromy_of_roquette_self_covers.md#independent-coordinates) \(v_q\) and the [wreath section heights](iterated_wreath_sections_bound_directional_tower_growth.md#directional-growth) \(b_T\).

For every \(i,j\ge1\) there is a jointly minimal finite étale self-span of \(R_q\) on a smooth connected projective source with
\[
  \delta=(i-j)v_q,\qquad
  b_T(P_L)=j,\qquad b_T(P_R)=i,\qquad
  n^{\max(i,j)}\le \deg\le n^{i+j}.
\]
It has no nonempty finite matched set. In particular it is coreless.

On any curve \(Y\) with an actual common cover of degrees \(d,e\) over \(Y,R_q\), transporting the span preserves its vector and changes either height by at most \(\lfloor\log_n d\rfloor+\lfloor\log_n e\rfloor\). For Bolza and \(q=25\) the heights are **exactly** \(j,i\), the degree is between \(50^{\max(i,j)}\) and \(44\cdot50^{i+j}\), and the transported examples are also clumpless.

In particular Bolza admits clumpless returns with zero signed vector and arbitrarily large wreath sections on both legs. The two-leg diagrams of these examples cannot lift even to the [second Witt vectors](../../deformations/witt_two_liftable_coreless_spans_have_one_clump_and_no_tangent.md).

[Proof](../../../Proofs/quotient_geometry/local_actions/exact_joint_degrees_of_switched_bolza_returns.md#zero-vector)

## Non descent at degree fifty

In characteristic five use the [positive span](../etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md) \(B\leftarrow Z\to R_{25}\) of degrees \(22,2\), with \(b^2=2\). Use \(x,y,z\) on \(Z\), where \(y^2=x^5-x,\ z^2=1+y^8\), giving the coordinates \((x,w)=(x,yz)\) on \(R_{25}\).

Take the right leg \(C\to R_{25}\) of the [standard degree-fifty return](alternating_reverse_monodromy_of_roquette_self_covers.md#alternating-monodromy) in these target coordinates, with no change of the marked infinity and any nontrivial phase. The connected cover \(C\times_{R_{25}} Z\to Z\) is **not** pulled back from a degree-fifty finite étale cover of \(B\), even geometrically. The monodromy of its composite to \(B\) is \(A_{50}^{22}\rtimes A_{22}\) on \(22\) blocks of size \(50\).

The non-descent proof uses two exact finite-field factorizations.

[Proof](../../../Proofs/quotient_geometry/local_actions/exact_joint_degrees_of_switched_bolza_returns.md#non-descent-at-degree-fifty)

## Exact joint degree

Take the [degree-\((22,2)\) comparison](#non-descent-at-degree-fifty) \(B\leftarrow Z\to R_{25}\) in characteristic five, with \(b^2=2\). Compose \(m\ge1\) [switched Roquette returns](switching_branch_points_gives_full_wreath_monodromy.md#switched-chains) from left to right with the last right leg in the indicated standard coordinates. Insert the comparison on the left and its reverse on the right, with middle curves \(R_0,\ldots,R_m\) all copies of \(R_{25}\).

The **entire** product is connected and already jointly minimal over the two copies of \(B\). Both degrees and the genus are therefore
\[
 d=44\cdot 50^m,\qquad g=1+d .
\]
The right monodromy has quotient \(W_m(A_{50})^{22}\rtimes A_{22}\). Its exact multiplicity of \(A_{50}\) is \(22(50^m-1)/49\). The left monodromy has no \(A_{50}\) section. The [signed vector](composition_factors_give_an_etale_commensurability_invariant.md) is \(m v_{25}\). There is no nonempty finite matched set.

These are degrees of the specified joint images. The minimum degree among all representatives of \(m v_{25}\) may be smaller.

[Proof](../../../Proofs/quotient_geometry/local_actions/exact_joint_degrees_of_switched_bolza_returns.md#exact-joint-degree)
