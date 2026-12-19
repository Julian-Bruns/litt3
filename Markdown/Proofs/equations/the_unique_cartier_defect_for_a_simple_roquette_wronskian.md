# Proof by differentiating a supported Frobenius class

[Statement](../../Theorems/equations/the_unique_cartier_defect_for_a_simple_roquette_wronskian.md). Put \(J=w^2\in H^0(L^{q+1})\). Use the [two reciprocal principal parts](prescribed_projective_line_fibres_by_two_reciprocal_principal_parts.md). In a line frame the jet is a section of \(L^{1-q}\) on \(2D\). Indeed \(J\,dh-h\,dJ\) is intrinsic modulo \(J^2\), and the equation prescribes its terms through order two to agree with \(w\) in the identified lines. For \(r\) of order one the two diagonal coefficients of \(r h'-2r'h\) are \(-2,-1\) times a unit, giving existence, uniqueness and a unit constant term.

## At most one defect

By Serre duality the codimension in question is the dimension of
\[
       \operatorname{im}(F^{e*}:H^1(L^{-2})\to H^1(L^{-2q}))
       \ \cap\ \ker\big(J:H^1(L^{-2q})\to H^1(L^{1-q})\big).
\]
Every class in the kernel has a unique representative by principal parts \(u/J\) along \(2D\) with \(u\) a jet of \(L^{1-q}\), since \(H^0(L^{1-q})=0\).

If the class comes from Frobenius, these principal parts differ from a list of \(q\)-th powers by the principal parts of a global rational section of \(L^{-2q}\). Differentiate in the pulled-back frames. The result is a global differential in
\[
                         K L^{-2q}(3D)=\mathcal O_X
\]
whose principal parts are \(d(u/J)\). Thus it is a scalar times \(1/w^3\), as \(K L^{-2q}=(KL^2)^{-3}\). Matching the terms of orders minus three and minus two forces \(u\) to be the same multiple of \(h\), by the jet equation. This proves the bound and identifies the only possible line with the span of \(A_w=[h/J]\).

Consequently the stated test says precisely that \(F^{e*}B_w\) is a nonzero multiple of \(A_w\). The reciprocal test now gives the asserted étale maps with \(m=2\), using \(\mathcal O(D)=L^{(q+1)/2}\). In the converse take \(L\) from the abscissa pencil on \(R_q\), pulled back to the source. Its Wronskian has the specified simple divisor. The Wronskian jet formula of the reciprocal test recovers \(h\) up to scalar. Preservation and reflection follow from the same test.

## The first Frobenius

Take \(q=p\). Frobenius on \(H^1(L^{-2})\) is injective. Its kernel comes from sections of \(B_1 L^{-2}\), with \(B_1\) the locally exact forms inside \(F_*K\). But a nonzero map \(L^2\to F_*K\) would give \(L^{2p}\to K\), impossible by degree. This proves the assertion about \(\mathcal V\).

The preceding derivative must be exact in the pulled-back frames. This requires \(C(1/w^3)=0\), equivalently \(C(w^{p-3})=0\) by multiplication by \(w^p\). Conversely suppose this holds. In a rational frame take a rational primitive of \(1/w^3\). In local frames its polar terms of orders prime to \(p\) are exactly \(h/J\) along \(D\), and zero elsewhere, by differentiating. The remaining polar terms are \(p\)-th powers. This proves \(A_w\in\operatorname{im} F^*\), hence defect one since \(A_w\ne0\).

## The plane at defect one

With \(q=p\), take the subsheaf \(E_w\subset F_* L\) defined in the indicated frames by
\[
                 r c'-2r'c=a^p .
\]
The left side transforms as a coefficient of \(L^p\), by the [cubic calculation](strict_growth_and_finite_length_for_cubic_roquette_systems.md). The map to \(a\) gives an exact sequence
\[
                      0\to L^{-1}\to E_w\to L\to0 .
\]
Indeed \((c/r^2)'=a^p/r^3\). The kernel consists of \(c=r^2 b^p\), with \(b\) regular even at \(D\) because \(2<p\). For \(a=1\) take a local primitive of \(1/r^3\), dropping \(p\)-power polar terms, and multiply by \(r^2\). Such a lift is a unit at \(D\). The two generators are independent even in the fibres of \(F_*L\), by their orders zero and two at \(D\) and by the nonzero derivative of the primitive elsewhere.

In \(F^*E_w\) the quotient onto \(L^p\) has a rational splitting given by forcing the evaluation in \(L\) to be zero. On the regular lift just constructed evaluation is \(h\) modulo the squared ideal at \(D\), and on the kernel it is \(J\). Thus the class of this pulled-back sequence is \(A_w\), up to sign, by the splitting differences. This proves the annihilator assertion. The other sequence, for the evaluation \(F^*E_w\to L\), has class \(-B_w\) up to constant by the reciprocal calculation.

For \(p=5\), in a parameter frame write \(v'=1/r^3\). The generators are exact since \(r^2=r^5v'\) and \(r^2 v=r^5(v^2/2)'\). If \(B_w=0\), the evaluation splits. Its section line \(K\subset F^*E_w\) is horizontal for the canonical connection, since its second fundamental form lies in \(H^0(\operatorname{Hom}(K,K^{-1}\otimes K))=H^0(K^{-1})=0\). Hence it descends to a line \(N\subset E_w\). Equivalently in a pulled-back basis the ratio of its coordinates has zero differential and is a fifth power, and the descended rational line extends by saturation. Now \(N^5=K\), and its frames give locally exact differentials by evaluation. This is a [Tango structure](../primitives/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md).
