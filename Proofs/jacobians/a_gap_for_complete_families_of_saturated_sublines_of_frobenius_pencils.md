# Proof by the two projections of the zero curve

[Statement](../../Theorems/jacobians/a_gap_for_complete_families_of_saturated_sublines_of_frobenius_pencils.md)

## The degrees

Let \(C'\) denote the Frobenius twist on which \(G\) lives, and \(\mathcal M\subset G\) the universal subline pulled back to \(C'\times Z\). The degree of each evaluation morphism is \(-\deg\mathcal M|_{\{x\}\times Z}\), constant in \(x\). It is positive since otherwise all saturated sublines coincide. On \(C\times Z\) the adjoint map has a simple zero wherever it vanishes on a fibre over \(Z\), by the first-jet condition and saturation. Hence its zero divisor \(R\) is étale over \(Z\), of degree \(r\), and proper. Over any point of \(C\) it cuts out a fibre of the evaluation map, of length \(h\). This proves \(r>0\) and finiteness of both projections.

For a component of degree \(r_i\) over \(Z\) and separable degree \(d_i\) over \(C\), Riemann–Hurwitz after removing the purely inseparable part gives
\[
                        r_i(g_Z-1)\ge d_i b_C.
\]
Thus \(g_Z\ge2\) and \(c\ge\sum d_i\). If the sum is one, \(R\to C\) is purely inseparable of degree \(p^a=h\). It identifies \(R^{(a)}\) with \(C\), since the index-\(p^a\) purely inseparable subfield of a one-variable function field over the perfect ground field is its field of \(p^a\)-th powers. This gives the étale map and equality. Moreover the family of remainders is exactly the family of fibres over the points \(F_Z^a(z)\).

## Small evaluation degree

The lines \(\mathcal M|_{\{x\}\times Z}\) vary in the Picard variety. Otherwise \(\mathcal M\) would be an external product by see-saw. The nowhere zero section of \(G\otimes\mathcal M^{-1}\) would then give
\[
           0=\int_{C'\times Z}c_2(G\otimes\mathcal M^{-1})
             =h(\deg G-2t)=2h(b_C+r)/q>0
\]
by the [Wronskian degree formula](sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md). Thus \(Z\) has varying basepoint-free pencils of degree \(h\), excluding degrees one and two by the genus and uniqueness of a hyperelliptic pencil.

## Descent of the exact classes

Take \(c=1\) and \(G=B_{1,C}\). Write \(V=Z^{(a)}\), \(u:C\to V\) for the étale map and \(\alpha_z\) for the exact classes. Fix \(z_0\in Z\) and take the logarithmic difference
\[
                        h_z=d\log(\alpha_z/\alpha_{z_0}).
\]
Its residues are the pullback of \(F_Z^a(z)-F_Z^a(z_0)\), and it has no other poles. On the Galois closure of \(u\), for each deck transformation \(\sigma\), the difference \(\sigma h_z-h_z\) is regular Cartier-fixed. It is constant in \(z\) since there are finitely many such forms and the construction is rational in the parameter. More explicitly, on the generic point of the covering curve a local frame of the varying subline gives a nonvanishing rational differential near each parameter, with changes of frame by cubes in the curve variable. Hence taking the logarithmic derivative is regular there as a function of the parameter, also at \(z_0\). The constant is zero.

Thus \(h_z\) descends to \(V\). For \(z\ne z_0\) it is nonzero and the [unique ordered pair giving it](../cartier_and_spin/tango_pairs_and_five_term_relations_in_characteristic_three.md) on \(V\) pulls back to the original pair. Remainders pull back unchanged under étale maps, proving the assertion for every point of \(V\).

Conversely, on a curve \(V\) satisfying the [single-remainder condition](../cartier_and_spin/a_moving_single_remainder_and_the_last_nonzero_cartier_power.md), take the normalization of a component of the degree-\((2g_V-3)/3\) line-map scheme dominating \(V\) by its adjoint divisor. This is purely inseparable over \(V\) by the single-remainder proof. Its genus is \(g_V\) and pulling back the saturated sublines to \(C\) gives \(r=\deg u\), hence \(c=1\).

## Invariance

Finally under finite étale pullback of the curve carrying the sublines, \(h\) is unchanged and \(r,b_C\) multiply by the same degree. A component of a fibre product thus transports any value of \(c\) to every tower with a common étale cover. The gap and attainment now follow from the two projections.
