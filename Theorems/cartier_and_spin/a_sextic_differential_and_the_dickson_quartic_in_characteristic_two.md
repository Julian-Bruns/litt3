# A sextic differential and the Dickson quartic in characteristic two

Work over an algebraically closed field of characteristic two. Write \(K\) for the canonical line on a smooth projective connected hyperbolic curve \(X\). For \(U\in H^0(K^6)\) put
\[
                 P_U(S)=S^8+U S^2+(dU)S ,
\]
where \(dU\) differentiates coefficients in sixth-power frames and \(S\) is in the canonical line. Assume \(dU\ne0\) and no common zero of \(U,dU\).

The following are equivalent.

1. The splitting field of \(P_U\) is étale over \(X\).
2. At **every** zero of \(dU\), in a parameter \(z\),
   \[
             U=(A+C z^3+O(z^4))(dz)^6,\qquad
                      C^2=A^3,\quad A\ne0 .
   \]
3. The map \(R=U^7/(dU)^6\) has the two completed fields of the [Klein quotient](../quotient_geometry/tame_covers/a_common_wild_quotient_for_the_klein_quartic_fermat_seven_and_an_ordinary_genus_two_curve.md) at all points over zero and infinity, and is étale elsewhere.

On a connected splitting cover of degree dividing 168 the roots are a generating three-dimensional space over \(\mathbf F_2\) of regular Cartier-fixed forms. In a basis \(X_1,X_2,X_3\) they satisfy the **Dickson quartic**
\[
  (X_1^2+X_2^2+X_3^2+X_1X_2+X_2X_3+X_3X_1)^2
                     + X_1 X_2 X_3(X_1+X_2+X_3)=0.
\]
Any such generating triple gives an étale map to the Klein quartic on its own curve. Conversely any such map gives the triple and a sextic passing the test. Existence of a solution on some étale level is therefore equivalent to sharing a cover with \(y^2+y=t+1/t+1/(t+1)\), or with Fermat seven.

For \(Q=2^n>8\) there is **no** analogous étale splitting of \(S^Q+U S^2+(dU)S\) for \(U\) of weight \(Q-2\) under the same nonvanishing assumptions.

## How much can always be prescribed

On every étale tower one can find \(U\) as above with all zeros of \(dU\) double and the quadratic term zero at all of them. Then \(R\) has uniform indices seven and twelve, with only one scalar class at each pole left to match. One can achieve \(C^2=A^3\) on all sheets over any subset of **less than three sevenths** of the critical points of \(U\) by a further étale step, preserving \(dU\).

At fixed \(s=\sqrt{dU}\) in \(\theta^7\), where \(\theta\) is the canonical theta characteristic, the full test is the [single residue identity](a_single_residue_identity_for_uniform_two_point_maps.md) with
\[
                   (S,M,q,e)=(\theta^7,\theta^3,4,3).
\]

[Proof](../../Proofs/cartier_and_spin/a_sextic_differential_and_the_dickson_quartic_in_characteristic_two.md)
