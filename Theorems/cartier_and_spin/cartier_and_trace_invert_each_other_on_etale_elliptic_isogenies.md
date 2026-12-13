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

[Proof](../../Proofs/cartier_and_spin/cartier_and_trace_invert_each_other_on_etale_elliptic_isogenies.md)
