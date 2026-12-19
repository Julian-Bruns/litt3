# Cohomology of symmetric products with vector bundle coefficients

Let \(X\) be a smooth projective curve over an algebraically closed field of any characteristic, \(S\) a smooth variety and \(B\) a rank-\(m\) bundle on \(X\times S\). On \(X^{(c)}\times S\) put
\[
 B^{(c)}=\left(\pi_* B^{\boxtimes_S c}\right)^{\mathfrak S_c},
 \qquad \pi:X^c\times S\longrightarrow X^{(c)}\times S .
\]
This is a bundle of rank \(m^c\). Write \(q,q_c\) for the projections to \(S\).

If \(Rq_*B\) has a vector bundle presentation \(D\to C\) in degrees zero and one, the corresponding presentation of \(Rq_{c*}B^{(c)}\) is
\[
  \Gamma^c D\longrightarrow\Gamma^{c-1}D\otimes C\longrightarrow\cdots
                            \longrightarrow\bigwedge^c C
\]
in degrees zero through \(c\). The differential takes one divided-power factor through \(D\to C\) and wedges it into \(C\). In particular over a point
\[
 H^i(X^{(c)},B^{(c)})\simeq
   \Gamma^{c-i}H^0(X,B)\otimes\bigwedge^i H^1(X,B).
\]
Here \(\Gamma^a V=(V^{\otimes a})^{\mathfrak S_a}\). The formulas include degrees divisible by the characteristic.

## The transform for a family of twists

Let \(f:X\to\widehat P\) for an abelian variety \(P\) of dimension \(h\) and let \(B\) now be a bundle on \(X\). Write \(\sigma_c:X^{(c)}\to\widehat P\) for the sum of the \(f\)-values and \(E=\Phi_{\widehat P}(Rf_*B)[1]\) for the shifted normalized Fourier–Mukai transform. Then
\[
 \Phi_P\bigl(\mathbf L\!\bigwedge^c E\bigr)
             \simeq (-1)^* R\sigma_{c*} B^{(c)}[c-h].
\]
Here the derived exterior power means the displayed divided-power complex shifted by \([c]\), using a presentation of \(E[-1]\). Take the origin as the sum at \(c=0\).

In particular, under a general degree-zero twist the exterior power has **no positive hypercohomology**. If the sum map is not dominant, all degrees vanish off the negative of its image. This always applies when \(c<h\). This computes the [exceptional locus on abelian covers](the_exact_exceptional_locus_for_sections_on_an_abelian_cover.md).

[Proof](../../Proofs/sections/cohomology_of_symmetric_products_with_vector_bundle_coefficients.md)
