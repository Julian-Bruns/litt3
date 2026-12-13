# Recognizing common covers by one character

Let \(X,Y\) be smooth projective connected curves of genus at least two over an algebraically closed field. Write \(\Pi_X=\pi_1(X)\), and let \(\ell\) be invertible in the field. Consider diagrams
\[
           D=(X\xleftarrow{f} C\xrightarrow{g}Y)
\]
with \(C\) connected, \(f\) finite étale and \(g\) nonconstant. They include every common étale cover.

One character \(\chi\) of the target separates all these diagrams after [normalization of the joint image](../../Definitions/correspondences.md). There are two choices of setting.

* **Projective curves.** Use \(\Pi_X,\Pi_Y\) and a character \(\chi:\Pi_Y\twoheadrightarrow T_\ell J_Y\hookrightarrow E^\times\) on the maximal abelian pro-\(\ell\) quotient, for some finite extension \(E/\mathbf Q_\ell\).
* **One puncture, in characteristic \(p>0\).** Fix \(y\in Y\) and require \(g\) étale above \(y\). Use the absolute Galois groups of the function fields and the [character of order \(p^2\) at \(y\)](one_wild_character_recovers_maps_and_tests_the_ramification_of_a_joint_image.md), viewed in a field containing a primitive \(p^2\)-th root of unity. Even finite coefficients of characteristic \(\ell\) work.

In either setting put \(V_D=f_*g^*\chi\), the representation induced from \(C\).

1. \(V_D\) has dimension \(\deg f\). It is absolutely irreducible exactly when \(C\) **is** the normalization of the joint image. For these minimal diagrams its isomorphism class determines both maps up to isomorphism over \(X,Y\).
2. On any connected finite étale \(X'\to X\), such an irreducible representation splits without multiplicities into the representations of the connected pullback components.
3. For any two diagrams, \(\dim\operatorname{Hom}(V_{D_1},V_{D_2})\) counts the connected components of \(C_1\times_X C_2\) on which the maps to \(Y\) agree. Their incidence operators give a basis. For a minimal diagram the functor \(W\mapsto f_*(g^*\chi\otimes W)\) is fully faithful on finite-image representations of **the projective group** \(\Pi_C\). Distinct minimal diagrams have zero intertwiners even with these twists.

## Recognizing the second map

In the punctured setting the lines on which the kernel of \(\operatorname{Gal}(k(X)^{\rm sep}/k(X))\to\Pi_X\) acts by a character recover the sheets of a minimal diagram. A line stabilizer gives \(C\to X\). Inertia on that line determines \(g\) by the linked local test.

In the projective setting a proposed character on \(C\) must come on Tate modules from a homomorphism \(u:J_C\to J_Y\), necessarily unique. For a proposed \(u\) the [height and one-fibre test](../jacobians/a_fixed_fibre_test_for_etale_maps_into_an_abel_jacobi_curve.md) recognizes whether it comes from an étale map.

Thus the least degree over \(X\) is the least dimension arising from a minimal diagram with \(g\) étale. This gives no upper bound for the first solution. A finite-order **unramified** character can handle any fixed finite list for conclusions 1 and 3 without twists, but loses separation on further covers.

[Proof](../../Proofs/quotient_geometry/one_character_separates_all_etale_correspondences_and_their_refinements.md)
