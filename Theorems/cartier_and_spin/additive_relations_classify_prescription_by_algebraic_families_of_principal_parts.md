# Additive relations classify prescription by algebraic families of principal parts

Let \(X\) be smooth projective connected of genus \(g\ge2\) over an algebraically closed field \(k\) of characteristic \(p>0\). Write \(H=H^1(X,\mathcal O_X)\), \(F\) for Frobenius and \(H_{\rm st}=\bigcap_i F^iH\).

At each point \(P\) of a finite set give a nonempty variety \(S_P\) and a regular family \(a_P(s)\) of \(t\)-tuples of principal parts of bounded order there. On a connected finite étale cover \(u:Y\to X\), choose **one parameter on each sheet** over each point. We seek
\[
                     u^*v=\sum_P\sum_{Q\mid P}[a_P(s_Q)]
                  \qquad(v\in H^t),
\]
where the brackets denote the boundary class on \(Y\) in the pulled-back parameter.

## Connected parameter spaces

Choose any reference values \(a_P^0\). Use additive polynomial rows
\[
             L(x)=\sum_{i,j} c_{ij}x_i^{p^j},\qquad c_{ij}\in k,
\]
acting on cohomology by the same coefficients and \(F^j\). Consider those \(L\) for which \(L(a_P(s))\) is constant in \(s\) at **each** mark.

If all \(S_P\) are connected, the exact criterion is
\[
                    L\left(v-\sum_P[a_P^0]\right)\in H_{\rm st}
                           \qquad\text{for all such }L.
\]
At most \(t\) rows suffice, computable by elimination in \(k[F]\) with \(Fc=c^pF\). **One cover works for all passing tuples.**

For a scalar, any one nonconstant connected family suffices to attain every class. Pure \(p\)-th powers are allowed. For the pair \((s/z,s^p/z^p)\) the only condition is \(v_2-Fv_1\in H_{\rm st}\).

If there is just one irreducible family at one pole and no nonzero linear combination of the entries is constant modulo \(p\)-th powers of parts, all tuples are attainable with at most \(2gt+1\) distinct parameter values per tuple. This includes \(s/z^p+s^p/z\), even after deleting finitely many parameter values.

## Disconnected parameter spaces

Use rows \(L\) that are constant **on each connected component** of each family. At each \(P\) retain just one reference value for each component. It is necessary and sufficient that on some connected finite étale level one can pick these finite labels on the sheets so that the residual tuple, the pulled-back target minus the sum of the chosen boundary classes, passes the same row tests on that level. All rows use the same labels.

Thus the remaining finite-label problem only involves the images under the selected rows. The [prime-field affine span](finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) can be used there. [Density for two choices](two_choices_at_one_pole_give_dense_cohomology_classes_in_every_characteristic.md) alone gives no exact prescription for finite lists.

[Proof](../../Proofs/cartier_and_spin/additive_relations_classify_prescription_by_algebraic_families_of_principal_parts.md)
