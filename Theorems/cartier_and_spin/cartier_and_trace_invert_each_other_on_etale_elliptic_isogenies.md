# Cartier and trace on an étale elliptic isogeny

Work over an algebraically closed field of odd characteristic \(p\). Let \(\pi:E'\to E\) be an étale isogeny of degree \(q=p^a>1\). In double-line coordinates with origins over infinity write
\[
        E': y'^2=H'(w),\qquad t=U(w)/V(w)
\]
where \(H'\) denotes a cubic, \(U,V\) are coprime of degrees \(q,q-1\), and \(V\) is monic. For \(\omega=dw/y'\) and binary forms \(G\) of degree \(d\ge1\) set
\[
  \mathcal L_d(G)=
  \frac{\mathcal C^a\big(G(U,V)\omega\big)}{\mathcal C^a\omega}.
\]
This is a binary form of degree \(d\) in \(w\), allowing a zero at infinity. Equivalently extract the coefficients at \(qj+q-1\) of \((H')^{(q-1)/2}G(U,V)\), take their \(q\)-th roots and divide by the nonzero normalizing coefficient from the same rule with \(G=1\).

* If \(p\nmid d\), the map is a **semilinear isomorphism** for inverse \(q\)-power Frobenius, with
  \[
       \mathcal L_d^{-1}(P)(t)=
       \operatorname{Tr}_{E'/E}\!\left(\frac{P(w)^q}{V(w)^d}\right).
  \]
* In general put \(e=\gcd(d,q)\). Write \(s=U_e/V_e\) for the double-line coordinate of the intermediate quotient of \(E'\) by the subgroup of order \(e\), with the same conventions. The image consists exactly of
  \[
                     V_e(w)^{d/e} J(s),\qquad \deg J\le d/e .
  \]
  Thus the rank is \(d/e+1\). A right inverse on the image uses the same formula with the trace from the intermediate quotient to \(E\).

## The binary test on a prime step

Let \(q=p\) and \(E:y_E^2=H(t)\). Add \(2b\) further branch points, \(b\ge1,\ p\nmid b\), specified by the squarefree binary form \(G\) coprime to the four elliptic marks. This gives the étale step
\[
 Y:\ y^2=H'(w)G(U,V)\quad\longrightarrow\quad
 X:\ x^2=H(t)G(t,1)
\]
of genera \(pb+1,\ b+1\). With \(m=(p-1)/2\), the [binary test](a_cartier_divisor_for_fixed_forms_on_etale_levels_and_all_hyperelliptic_sources.md#binary-test-for-zero-remainder) on \(Y\) uses precisely
\(\mathcal L_{2bm}(G^m)\) up to a nonzero constant. Thus the invariant root on \(Y\) is never exact. A nonzero regular Cartier-fixed form with all orders divisible by \(p\) exists on \(Y\) itself exactly when \(\mathcal L_{2bm}(G^m)\) is a \((p-1)\)-st power.

## Hyperelliptic cubics in characteristic three

Fix \(p=q=3\), \(b\ge1\) prime to three, \(c\ne0\), and take
\[
 \begin{split}
 H(t)&=t^3+t^2+c,\qquad H'(w)=w^3+w^2+cw+c^2,\\
 U&=w^3-cw+c^2,\qquad V=w^2.
 \end{split}
\]
These steps give [all étale cubics between hyperelliptic curves](../quotient_geometry/solvable_etale_maps_between_hyperelliptic_curves_by_prime_quartic_nine_and_sixteen_steps.md) in these genera up to coordinates and the choice of four branch points.

The following are equivalent. For a double before this step see the [conic test](a_conic_explains_the_extra_triple_zeros_after_a_genus_two_double.md).

1. \(Y\) has a [Tango class](tango_triples_in_characteristic_three_give_artin_schreier_coordinates.md).
2. \(Y\) has two such classes, equivalently a nonzero regular Cartier-fixed form with all orders divisible by three.
3. For a nonzero binary form \(Q\) of degree \(b\),
   \[
     G(t,1)=\operatorname{Tr}_{E'/E}\!\left(\frac{Q(w)^6}{w^{4b}}\right).
   \]
4. For a nonzero binary form \(W\) of degree \(b\), using ordinary derivatives in \(t\),
   \[
     \boxed{G(t,1)=(1+bt)W^2+t WW'+H(t)\big(WW''-(W')^2\big).}
   \]
   Here \(Q=\mathcal L_b(W)\) and the trace of the fixed form down to \(X\) is \(W\,dt/x\).

The form is \(h=Q(w)^3\,dw/y\), up to sign. On the Galois closure the three conjugates satisfy \(\sum_i h_i^2=\omega^2\). The [distinct maximum](multiple_zeros_of_cartier_fixed_differentials_escaping_finite_sets.md) holds on \(Y\) exactly when \(Q\) has simple roots disjoint from the branch set above, including infinity.

For every fixed \(c\) the locus in projective \(G\)-space is an open subset of a linear image of \(\{[Q^2]\}\), irreducible of codimension \(b\). Its distinct maximum locus is dense and nonempty. Over a finite field of size \(N\) containing \(c\), the proportion among admissible projective \(G\)'s with this maximum on \(Y\) is \(N^{-b}(1+O_b(N^{-1}))\). Each such \(X\) has unrestricted distinct score \(2/3\). A pair of classes supplies no second étale map to a fixed target by itself.

## Testing a branch root without lifting it

Still in the cubic case, put \(F=HG\). At each finite root \(t_0\) of \(F\) compute \(R=F''(t_0)/F'(t_0)\). The Cartier polynomial \(\mathcal L_{2b}(G)\) vanishes at an upper branch point over \(t_0\) exactly when
\[
                        H(t_0)R^3-R=b .
\]
There is then exactly one such point on the upper branch line. In particular, if \(b=2\) and the Cartier quartic has four simple finite roots, **one of the four marks from \(G\)** must pass this equation for a fixed descendant to exist. This is the fast rejection in the [genus-two search](../../Proofs/cartier_and_spin/genus_two_score_search.py).

[Proof](../../Proofs/cartier_and_spin/cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md)
