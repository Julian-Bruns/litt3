# Four critical values classify genus-two curves in characteristic three

Use a squarefree binary sextic \(f\) with affine equation \(y^2=f(x)=\sum f_i x^i\). Regard \(f'\) as a binary quartic, including zeros at infinity. Put \(M=f_2 f_4-f_1 f_5\).

## The ordinary locus

This is exactly \(M\ne0\). At the four distinct zeros of \(f'\) take the multiset
\[
           \mathcal V=\left\{\frac{M f(x)}{(-f''(x))^3}\right\},
\]
using the reversed sextic in the reciprocal chart at infinity. The four values are nonzero and have sum one. They classify ordinary genus-two curves up to geometric isomorphism, with **every** such multiset allowed. The reduced automorphism group acts as the full group of permutations preserving the values.

Equivalently store \((u,v,w)\) from
\[
        \prod_{c\in\mathcal V}(z-c)=z^4-z^3+u z^2+v z+w .
\]
No roots or field extensions are needed. In a Cartier-fixed basis the values are \(1+Q(P)^3\) for \(P\in\mathbf P^1(\mathbf F_3)\) and the [intrinsic quadratic](../cartier_and_spin/one_quadratic_differential_of_a_cartier_fixed_plane_in_characteristic_three.md) \(J=Q\).

## Degenerate critical sets

* **Three-rank one.** A triple root and a simple root. Move them respectively to infinity and zero. Write \(f=A x^6+B x^3+C x^2+D\). Use \((AD^2/C^3,B^2D/C^3)\). The reduced automorphism group has order two if \(B=0\) and is trivial otherwise.
* **Three-rank zero.** A quadruple root. Move it to infinity and write \(f=A x^6+B x^3+C x+D\). Use \(A(D-B^2/A+C(B/A)^{1/3})^5/C^6\). The reduced automorphism group has order five at zero and is trivial otherwise.

For \(k=\mathbf F_q\), the three lists of \(k\)-rational geometric classes have sizes \(q^2(q-1),q(q-1),q\), respectively. These counts are known, see [Zobernig](https://arxiv.org/abs/2111.07270). More generally for a uniform reduced \(k\)-rational divisor of any degree \(n\ge3\) on the line, **each Frobenius-stable geometric projective orbit has probability \(q^{3-n}\)**. For the sextics one may sample from the union of squarefree monic quintics and sextics, with each polynomial given equal weight.

**Inverse construction.** Over a finite field, fix five critical quartics, one per Frobenius cycle type on four points. They suffice to recover a model over the field of every ordinary key, including repeated values. Only three linear interpolation conditions are needed after matching the two sets of four. For the other ranks the normalized models above give immediate formulas. The implementation enumerates exact fields of moduli modulo absolute Frobenius and reconstructs and checks the keys.

[Proof](../../Proofs/quotient_geometry/four_critical_values_classify_genus_two_curves_in_characteristic_three.md) · [SageMath implementation](../../Proofs/quotient_geometry/genus_two_branch_sets.py)
