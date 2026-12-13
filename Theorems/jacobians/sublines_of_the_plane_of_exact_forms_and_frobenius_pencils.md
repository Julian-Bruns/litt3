# Sublines of the plane of exact forms and Frobenius pencils

For a bundle \(G\) on a smooth projective connected curve of genus \(g=b+1\ge2\) over an algebraically closed field, write \(I_t(G)\) for the projective scheme of nonzero maps \(M\to G\) from a line bundle of degree \(t\), up to isomorphism of the source. Include nonsaturated images. Its image in the Picard variety is \(W_t(G)\).

In characteristic three let \(B_1\) be the rank-two [bundle of locally exact differentials](../../Definitions/theta_cartier.md). On **every** curve
\[
  \dim W_t(B_1)\le\dim I_t(B_1)
       \le \max\{\lceil 2b/3\rceil-t,\ b-2t\}.
\]
In particular for \(t\le b/3\), \(I_t(B_1)\) is nonempty and purely of the expected dimension \(b-2t\), a local complete intersection, and \(\dim W_t(B_1)=\min(g,b-2t)\). For \(3t>2b\) it is empty.

## General form

Let \(q\ge3\) be a power of the characteristic and \(F:C\to C^{(q)}\) relative Frobenius of degree \(q\). Let \(G\) have rank two and degree \(d\) on \(C^{(q)}\). Suppose
\[
                        F^*G\longrightarrow L
\]
is a map to a line bundle whose two local entries in frames of \(G\) are independent on the first infinitesimal neighbourhood of every point. Equivalently they give a local map to the line without base points or ramification. Then \(2\deg L=qd-2b\). Put \(m=\deg L-qt\).

For \(m<0\), \(I_t(G)\) is empty. Otherwise
\[
                 \dim I_t(G)\le
              \max\{\lceil m/q\rceil,\ d-b-2t\}.
\]
Whenever \(t\le d/2-(1-1/q)b\), the scheme is nonempty and a local complete intersection purely of dimension \(e=d-b-2t\), with \(\dim W_t(G)=\min(g,e)\).

[Proof](../../Proofs/jacobians/sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) · [Divisor bound](complete_families_of_divisors_with_multiplicities_zero_or_one_modulo_q.md)
