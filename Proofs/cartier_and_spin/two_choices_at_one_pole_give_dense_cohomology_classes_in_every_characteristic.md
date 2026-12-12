# Proof by testing a polynomial relation on extensions of ordinary characters

[Statement](../../Theorems/cartier_and_spin/two_choices_at_one_pole_give_dense_cohomology_classes_in_every_characteristic.md). Let \(A\subset H^t\) denote the attainable set. By [affine distribution](finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) we may use all of \(\mathbf F_p\) for the sheet coefficients. Common refinements give addition, and \(A\) contains all stable tuples by Artin–Schreier.

## A relation on the base curve

If \(A\) is not dense, take a nonzero polynomial of least degree vanishing on it. The translation difference by any \(a'\in A\) vanishes on \(A\) and has smaller degree, hence vanishes identically. Then \(f(x+y)-f(x)-f(y)\) vanishes for all \(x\) and \(y\in A\), so vanishes identically by the same minimality in \(y\). Restriction to coordinate axes and the binomial theorem give an additive relation
\[
             \sum_{i=0}^n \left(\sum_{\nu=1}^t
                        \langle v_\nu,\eta_{i\nu}\rangle\right)^{p^i}=0
                    \qquad(v\in A).
\]
Use Serre duality, with \(\eta_{i\nu}\) regular differentials, not all zero. Since arbitrary scalar multiples of stable tuples lie in \(A\), each form annihilates the stable part, hence is Cartier-nilpotent.

Choose \(s\ge1\) large enough that \(C^s\) kills all forms and \(p^s\) bounds all pole orders. Set \(m_i=s+n-i\). With absolute Frobenius use the bundle
\[
            B=\bigoplus_{i,\nu} B_{m_i},\qquad
            B_m=F_*^m\mathcal O_X/\mathcal O_X .
\]
In each summand prescribe the **simple** principal part given by \(a_\nu\) modulo \(p^{m_i}\)-th powers. This makes sense since \(B_m(P)\) allows function poles up to \(p^m\). Call the joint part \(b\). Define a bundle map
\[
          \lambda:B\longrightarrow K_X,\qquad
          (h_{i\nu})\longmapsto\sum_{i,\nu}C^{m_i}(h_{i\nu}\eta_{i\nu}).
\]
The Cartier equations make this well-defined and \(\mathcal O_X\)-linear for the indicated twisted scalar structures.

## Testing with finite local systems

Take a locally constant étale \(\mathbf F_p\)-sheaf \(L\) from the [ordinary extension theorem](../jacobians/ordinary_local_systems_dominate_all_extensions_of_suitable_torsion_lines.md), write \(E=\mathcal O_X\otimes L\), and take \(w\in L_P\). Every \(B_m\otimes E\) is acyclic. Indeed
\[
        0\to E\to F_*^m E\to B_m\otimes E\to0
\]
uses the constant frames and induces bijective Frobenius on cohomology. Use [the local-coefficient pairing](a_cartier_pairing_for_sheetwise_choices_after_an_artin_schreier_step.md#with-local-coefficients) with the parts \(a_\nu w\) and any \(F\)-fixed \(\chi\in H^1(E^\vee(-P))\). The boundaries are stable by ordinariness. The resulting tuple \(v\) belongs to \(A\) because each contraction of \(w\) supplies just one prime-field scalar in all coordinates.

Let \(h_\nu\) be the local meromorphic lifts with locally constant differences. In the constant frames, reduction of \(h_\nu\) modulo \(p^{m_i}\)-th powers defines a section of \(B_{m_i}(P)\otimes E\). Together they give the unique lift \(u\) of \(b\otimes w\). Taking the \(p^{s+n}\)-th root of the relation above and applying the pairing gives
\[
                      \langle\chi,(\lambda\otimes1)u\rangle=0 .
\]
The fixed vectors span \(H^1(E^\vee(-P))\), since \(L^\vee\) is ordinary and the extra kernel from the mark is a quotient of the fibre with bijective Frobenius by the space of global sections, also with bijective Frobenius. Hence \((\lambda\otimes1)u=0\). By linearity this holds for all \(w\in E_P\). Simplicity of the bundle principal part is important here.

## Detecting the entire bundle

For a dense set of tuples of degree-zero lines, every successive extension \(E'\) of those lines is a quotient of such an \(E\). The twists \(B\otimes E'\) are acyclic by the ordinary character condition and the filtration of \(B_m\). Thus the same vanishing holds on \(E'\) by mapping the unique lift down and using surjectivity on fibres.

The [successive extension test](../jacobians/detecting_equal_slope_subbundles_by_successive_extensions_of_general_lines.md) now puts \(b\) in an equal-slope subbundle of \(B\) killed by \(\lambda\). In each group of copies of \(B_{m_i}\) the principal parts project to independent vectors in the last stable quotient. Indeed reduction there is modulo \(p\)-th powers, and the common scalar twist preserves independence. The [stable quotient theorem](../jacobians/the_unique_stable_quotient_of_the_bundle_of_functions_modulo_frobenius_powers.md) forces this subbundle to be \(B\). Thus \(\lambda=0\). A nonzero \(\eta_{i\nu}\) would give a nonzero map on its summand since locally one can multiply it by a rational function to obtain a differential with nonzero iterated Cartier. This is the contradiction.

A finite space of polynomials is tested by a finite sample of the dense set. Take a connected common refinement of the corresponding covers. Finally, for \((a,a^p)\) the claimed relation follows by Frobenius compatibility on the witnessing cover and the [stable kernel criterion](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets).
