# Sublines of Frobenius pencils and the number of exact classes with fixed remainder

Let \(C\) be smooth projective connected of genus \(g=b+1\ge2\) over an algebraically closed field of characteristic \(p>0\). Use the [line-map scheme \(I_t\), its Picard image \(W_t\) and maximal data \(T,\epsilon,\nu\)](dimensions_and_maximal_lines_for_vector_bundles_on_curves.md).

## Frobenius pencils

Let \(F:C\to C^{(q)}\) be relative Frobenius of degree \(q\), a positive power of \(p\). Suppose a rank-two bundle \(G\) of degree \(d\) embeds in \(F_*L\) for a line of degree \(\ell\). Put \(m=\ell-qt\). Taking the adjoint zero divisor is finite from \(I_t(G)\) to \(\operatorname{Sym}^m C\) when \(m\ge0\), and \(I_t(G)\) is empty otherwise. Thus
\[
  T\le\lfloor\ell/q\rfloor,\qquad
  T+\epsilon\le\lceil\ell/q\rceil,\qquad
  \dim I_t(G)\le\max\{\lceil m/q\rceil,d-b-2t\}\quad(t\le T).
\]
For \(t\le d-b-T-\epsilon\), \(I_t(G)\) is a nonempty local complete intersection purely of dimension \(e_t=d-b-2t\), and \(\dim W_t(G)=\min(g,e_t)\).

If the entries of \(F^*G\to L\) in frames pulled back from \(G\) are independent on first jets everywhere, then \(2\ell=qd-2b\) and all the zero multiplicities are zero or one modulo \(q\). The expected dimension range then includes \(t\le d/2-(1-1/q)b\). If \(q\mid\ell\), the maps at \(t=\ell/q\) satisfy
\[
           \sum_{M\in I_t(G)(k)} 2^{h^0((\det G) M^{-2})}
                  \le 2^{2b/q+1}.
\]
This includes [affine Frobenius coordinates](../cartier_and_spin/affine_frobenius_coordinates_of_arbitrary_level_from_a_tango_structure.md) with \(L=\mathcal O_C\).

## Exact classes in characteristic three

For \(G=B_{1,C}\), the [plane of locally exact forms](../../Definitions/theta_cartier.md) on the first twist, use \(q=3,\ L=K_C,\ d=2b\). In particular the expected dimension holds through degree \(b/3\) on every curve.

For **any** reduced effective \(R\) take the [exact classes \(\mathcal T_R\)](../cartier_and_spin/tango_pairs_and_five_term_relations_in_characteristic_three.md) of divisor \(3D+R\) modulo multiplication by cubes. Set \(t=(2b-\deg R)/3\). A nonintegral \(t\) gives no classes, and a negative \(t\) gives at most one. For nonnegative integral \(t\),
\[
 \boxed{\displaystyle\sum_{[\alpha]\in\mathcal T_R}
                     2^{h^0(\mathcal O_C(D))}\le 2^{t+1}.}
\]
Different classes give different divisor classes of \(D\). At most \(2^t\) have a regular representative.

In particular, on a curve of three-rank \(f>0\), the fraction of nonzero regular Cartier-fixed forms with **all** zero orders divisible by three is at most
\[
          \frac{2^{2b/3+1}(2^{2b/3+1}-1)}{3^f-1}.
\]
It is exponentially small as \(b\to\infty\) along ordinary curves.

[Proof](../../Proofs/jacobians/sublines_of_the_plane_of_exact_forms_and_frobenius_pencils.md) · [Complete families of divisors](complete_families_of_divisors_with_multiplicities_zero_or_one_modulo_q.md)
