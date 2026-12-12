# Clumpless jet orbits and compatible Frobenius roots of the canonical line

Let \(X\leftarrow C\to Y\) be a [clumpless finite étale span](../../Definitions/correspondences.md) of smooth projective connected curves of genus at least two over an algebraically closed field of characteristic \(p>0\). Use [parametrized jets](jet_density_for_clumpless_etale_correspondences.md) with transport in both directions.

* Start with one formal parameter frame. At each order \(n\) its orbit closure \(Z_n\) is a smooth reduction of the two frame spaces to one closed subgroup \(H_n\) of the centred substitutions \(G_n\). All other orbit closures are right translates. After one formal change of the starting parameter all \(H_n\) contain the scalars. The projection \(H_n\to H_{n-1}\) is either an isomorphism or has the full additive kernel. In the latter case call degree \(n\) **free**. Over either curve each \(Z_n\) is locally a product with \(\mathbf G_m\) and one affine coordinate per free degree above one.
* At order \(q-1\), \(q=p^a>1\), the same \(Z_{q-1}\) over the \(a\)-th twists is a reduction of the algebra frame torsor of \(F_*^a\mathcal O\). The group now includes **all** translations by constants of \(q\)-th power zero, in addition to \(H_{q-1}\).
* In the scalar normalization let \(D\) be the first **positive** exponent occurring in \(f'(z)\) for \(f\) in the inverse limit of the \(H_n\). This exponent exists. It is \(p^h\), where \(h\) is the greatest integer for which the span has a compatible root
\[
 F^{h*}L\simeq\omega.
\]
Here the lines are on the twists, with a specified identification on the twisted source compatible with the displayed isomorphisms. Such a root at each allowable level is unique up to unique isomorphism. In particular \(D\) divides both canonical degrees. All derivatives belong to \(k[[z^D]]\).

In odd characteristic \(h>0\) precisely when there is a compatible rational affine connection. In characteristic two \(h\ge1\) always. These results also hold for a finite connected diagram without finite point orbits.

[Proof](../../Proofs/quotient_geometry/clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md)
