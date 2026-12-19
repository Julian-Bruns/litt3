# Lagrangian planes of exact forms and Cartier-killed squares in characteristic five

Let \(X\) be a smooth projective connected curve of genus \(b+1\ge2\) over an algebraically closed field of characteristic five. Use absolute Frobenius \(F\), the canonical line \(K\), and \(B=\ker(C:F_*K\to K)\) with the alternating [Raynaud pairing](pairing_of_regular_exact_differentials.md). Write \(\bigwedge^2_0 B\) for the kernel of the pairing.

The Wronskian induces an isomorphism
\[
          \bigwedge^2_0 B \xrightarrow{\ \sim\ } F_*K^3 .
\]
The equation of the Lagrangian Grassmannian on the right is \(C(w^2)=0\), in \(K^2\). Thus saturated Lagrangian planes \(E\subset B\) of determinant \(D\) correspond to sections
\[
             0\ne w\in H^0(K^3 D^{-5}),\qquad C(w^2)=0
\]
up to scalar, with all orders below five. Use Cartier in the pulled-back frames, with target \(K^2 D^{-2}\). The local data are as follows. Orders of generators are taken in a basis adapted to the filtration by order on the fibre of \(B\).

| Order of \(w\) | Orders in \(E\) | Order of the exact form generating the line \(A\) below |
|---|---|---|
| 0 | 0, 1 | 0 |
| 1 | 0, 2 | 2 |
| 3 | 1, 3 | 1 |
| 4 | 2, 3 | 3 |

Put \(T=\lfloor 2\operatorname{div}(w)/5\rfloor\). There is a canonical exact sequence
\[
  0\to A=D^2K^{-1}(T)\ \longrightarrow E
       \longrightarrow K D^{-1}(-T)\to0 .
\]
The subline is the saturation of \(w^2\) in \(B\). In particular simple zeros of \(w\) are equivalent to surjectivity of evaluation \(F^*E\to K\). At \(D=\mathcal O\) with simple zeros this recovers the plane of the [Cartier hyperplane test](the_unique_cartier_defect_for_a_simple_roquette_wronskian.md).

## The determinant spectrum

Write \(d=\deg D\). The maximum of \(d\) on \(X\) belongs to \([b,6b/5]\). Given any such plane with \(d\ge b\), take **any** line \(P\) with \(\deg P<d-b\) and any theta characteristic \(\theta\). On some connected finite étale level there is a section
\[
            s\in H^0(\theta P^{-5}),\qquad C(s^2)=0
\]
with only simple zeros, avoiding any prescribed finite set pulled up from \(X\). In fact \(s\) comes from a globally generated totally isotropic plane in \((F_*\theta)P^{-1}\). The space of sections may separate any fixed number of distinct points of the final level. The resulting Lagrangian in \(B\) has determinant \(\theta P\).

Thus the ratios \(d/b\) on a tower form a common-cover invariant containing every rational number strictly below its supremum. The supremum is in \([1,6/5]\). Attainment of \(6/5\) is exactly existence of a [Tango structure](../primitives/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md) on the tower.

* **Strict case.** If \(d>b\), take \(P=\mathcal O\). The differential \(s^2\) is exact with only double zeros. On a further connected finite étale level this gives a [one-branch map](../primitives/one_branch_maps_of_break_four_or_two_from_exact_powers.md) of pole index five, cyclic of break two at every pole. Matching the completed fields with Bolza remains open.
* **Always.** For any nonempty effective divisor \(H\), take \(P=\mathcal O(-H)\). One obtains an exact meromorphic differential with polar divisor \(10H\) and only double zeros. At \(d=b\) the original determinant can differ from \(\theta\) by a degree-zero twist. The construction of simple zeros with prescribed determinant requires a strict drop.

[Proof](../../Proofs/equations/lagrangian_planes_of_exact_forms_and_cartier_killed_squares_in_characteristic_five.md)
