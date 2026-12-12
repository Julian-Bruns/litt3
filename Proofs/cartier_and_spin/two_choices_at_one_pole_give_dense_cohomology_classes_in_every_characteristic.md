# Proof by testing an additive relation with ordinary local systems

[Statement](../../Theorems/cartier_and_spin/two_choices_at_one_pole_give_dense_cohomology_classes_in_every_characteristic.md). With unrestricted covers, [affine distribution](finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) allows all prime-field coefficients. Common refinements give addition. Every stable tuple dies on an elementary abelian cover. For \((a,a^p)\) the stated relation follows by Frobenius compatibility and the [stable kernel criterion](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#other-degrees-and-jets).

## Choosing the first level

Use a cyclic étale cover \(X_0\to X\) of sufficiently large prime degree with ordinary Prym so that the [polar divisor bound](../jacobians/a_polar_divisor_bound_for_families_of_lifts_through_frobenius_direct_images.md) separates lifts through \(q\)-Frobenius direct images from lifts of rank below \(q\) for all \(q=p,\ldots,p^j\) that are powers of \(p\). Choose one point above \(P\). The nilpotent factor of \(H^1(\mathcal O)\) is unchanged because the trace kernel is stable. Thus \(s\) still works. Density upstairs at just the chosen point suffices. Indeed normalized trace sends the upstairs space onto \(H\), also modulo Frobenius. Each upstairs class differs from pullback of its normalized trace by a stable class, killed at the last step. Use zero labels over the other points. For the short characteristic-three assertion work directly on \(X\).

For the rest of the proof write \(X,P,H\) for the current curve, point and space. Let \(D\) denote a positive integer bounding the lengths of filtrations tested. We will take \(D=d\), or \(D=1\) for the short assertions.

## An additive group on bounded towers

Use a [single dense sequence of characters](../jacobians/torsion/a_dense_locally_cyclic_subgroup_avoiding_a_proper_closed_set.md) of distinct allowed primes, with all nonzero combinations off Raynaud theta. For any tuple of distinct members of length at most \(D\), use the [ordinary local systems](../jacobians/ordinary_local_systems_dominate_all_extensions_of_suitable_torsion_lines.md) dominating successive extensions of the tuple. Write \(L\) for one such prime-field local system and \(E=\mathcal O_X\otimes L\). Both \(L,L^\vee\) are ordinary.

For \(w\in L_P\) use the [local-coefficient pairing](a_cartier_pairing_for_sheetwise_choices_after_an_artin_schreier_step.md#with-local-coefficients) on the parts \(a_\nu w\) with any \(F\)-fixed \(\chi\in H^1(E^\vee(-P))\). The boundaries are stable by ordinariness. Let \(A\subset H^t\) be generated additively by the resulting tuples and the whole stable part.

Every finite sample in \(A\) works on the last three steps. To see this take a common cyclic étale cover \(U\to X\) for the finitely many characters used. Over \(U\) the systems have filtrations of length at most \(D\) with constant quotients. The absolute torsor for each \(\chi\) is trivialized along with its coefficients by trivializing the extension of \(\mathbf F_p\) by \(L^\vee\) it defines. Do this jointly over \(U\) on a connected Galois cover \(Z\). Its group embeds into a product of block unitriangular groups with at most \(D+1\) blocks. The strictly upper triangular ideals have \((D+1)\)-st power zero, giving the class and exponent bounds. On \(Z\) all the simultaneous tuples and their sums have prime-field labels modulo stable classes by the pairing proof.

For binary labels take one additional large prime cyclic cover from \(X\), of new order, keeping the combined cover of \(X\) cyclic with ordinary Prym by the same sequence. Over \(Z\) this new step still has ordinary Prym. Indeed on \(U\) the exact-forms bundle twisted by each new nontrivial character is acyclic by decomposition over \(X\). This persists on \(Z\) by the projection formula since the regular representation of a \(p\)-group in characteristic \(p\) is filtered by trivial representations. Thus [affine distribution](finite_choices_of_principal_parts_and_their_prime_field_affine_span.md) recovers the binary labels modulo stable classes. Place the new prime step together with \(U\to X\) before the \(p\)-group step, using the same compositum. The orders are coprime over \(U\). Finally kill all stable errors by one elementary abelian cover.

## A relation on the base curve

If \(A\) is not dense, a nonzero polynomial of least degree vanishing on it is additive. Its difference under translation by any element of \(A\) vanishes by minimality. Then \(f(x+y)-f(x)-f(y)\) vanishes for all \(x\) when \(y\in A\), hence identically by minimality in \(y\). By restriction to axes and the binomial theorem this gives
\[
             \sum_{i=0}^n \left(\sum_{\nu=1}^t
                      \langle v_\nu,\eta_{i\nu}\rangle\right)^{p^i}=0
                       \qquad(v\in A).
\]
Use Serre duality, with the \(\eta_{i\nu}\) regular differentials and the first and last rows nonzero, extracting roots if needed. Since \(A\) contains all stable tuples each \(\eta_{i\nu}\) is killed by \(C^s\), for \(C\) Cartier. For density modulo \(FH\) we instead obtain such a relation with every form killed by \(C\), taking \(s=1\).

Write \(s_i\) for the least power of \(C\) killing row \(i\), omitting zero rows throughout. Set
\[
 N=\max\{n+j,\ \max_i(i+s_i)\},\qquad m_i=N-i,\qquad
 e=\min_i(m_i-s_i).
\]
Then \(m_i\ge j\) and \(0\le e\le j-1\), using the nonzero last row if \(N=n+j\). With absolute Frobenius put
\[
     B_m=F_*^m\mathcal O_X/\mathcal O_X,\qquad B=\bigoplus_{i,\nu} B_{m_i},
 \qquad \lambda:B\longrightarrow K_X,\quad
          h\longmapsto\sum_{i,\nu} C^{m_i}(h_{i\nu}\eta_{i\nu}).
\]
The Cartier equations make this map well-defined and linear for the twisted scalar structures. In each summand take the simple bundle principal part given by \(a_\nu\) modulo \(p^{m_i}\)-th powers. Call the joint part \(b\).

## The lift vanishes under the map

Each \(B_m\otimes E\) is acyclic by the exact sequence from \(E\to F_*^m E\) in constant frames and ordinariness. Reduce the meromorphic functions of the pairing proof with parts \(a_\nu w\) and locally constant differences modulo \(p^{m_i}\)-th powers. These give the unique lift \(u\) of \(b\otimes w\) to \(B(P)\otimes E\). Taking the \(p^N\)-th root of the relation and applying the pairing gives
\[
                       \langle\chi,(\lambda\otimes1)u\rangle=0 .
\]
The fixed classes span \(H^1(E^\vee(-P))\) by ordinariness of \(L^\vee\), since the extra kernel from marking is a quotient of the fibre by global sections, both with bijective Frobenius. Thus \((\lambda\otimes1)u=0\) for all \(w\in E_P\) by linearity.

This vanishing passes down to each iterated extension of the chosen tuple by the quotient map, since the twists of \(B\) by the characters are acyclic. The tuples are dense in every length through \(D\). Therefore the vanishing holds for successive lifts along **all acyclic twists** up to this length, passing values from point to point as in the [successive extension test](../jacobians/detecting_equal_slope_subbundles_by_successive_extensions_of_general_lines.md).

## Separating the first nonzero restriction

Take \(D=d\). Let \(B'\) be the sum of the terms with \(m_i-s_i=e\), of rank \(r\le d-1\) since the distinct \(m_i\) here lie between \(j\) and \(s+j-1\). Under projection to \(B'\) the lifts in at most \(r\) steps span its generic fibre. Indeed each group of copies for one \(m_i\) has independent polar vectors in the last stable quotient by the independence modulo \(p\)-th powers. The [stable quotient theorem](../jacobians/the_unique_stable_quotient_of_the_bundle_of_functions_modulo_frobenius_powers.md) excludes any proper equal-slope subbundle carrying the projected part. The [spanning argument](../jacobians/detecting_equal_slope_subbundles_by_successive_extensions_of_general_lines.md#the-space-generated-by-the-lifts) gives the claim, using twists acyclic for all the summands, a dense open.

Put \(q=p^{e+1}\). In some summand of \(B'\) the restriction of \(\lambda\) to \(B_{e+1}\subset B_{m_i}\) is nonzero. The inclusion raises to the \(p^{m_i-e-1}\)-st power, so the restriction is
\[
             h\longmapsto C^{e+1}\big(h\, C^{s_i-1}\eta_{i\nu}\big)
\]
with a nonzero inner differential for suitable \(\nu\). This map is generically nonzero by the local Cartier formula.

At a general new point take a linear combination of the spanned values giving a simple polar vector whose \(B'\)-component is in this \(B_{e+1}\) and has nonzero image under the restriction. Use that combination for one last lift with variable twist \(T\). The \(B'\)-contribution after applying \(\lambda\) is a nonzero family from a bundle of rank \(q-1\), since we may lift inside \(B_{e+1}\) and its principal part survives. For every remaining summand \(\lambda\) kills \(B_{e+1}\), since \(m_i-e-1\ge s_i\). It therefore factors through
\[
                B_{m_i}/B_{e+1}=F_*^{e+1}B_{m_i-e-1}.
\]
All these quotients are acyclic for general twist by the exact sequences. Lifting commutes with projection by uniqueness. Thus cancellation would express the nonzero family by a \(q\)-Frobenius direct image, excluded by the [polar divisor bound](../jacobians/a_polar_divisor_bound_for_families_of_lifts_through_frobenius_direct_images.md). This contradiction proves density.

## Short towers modulo Frobenius

Here \(D=j=s=t=1\). Use just the first lift with variable \(T\). The term \(i=n\) in \(B_1\) gives a nonzero family by the [full polar divisor in ranks one and two](../jacobians/a_polar_divisor_bound_for_families_of_lifts_through_frobenius_direct_images.md#full-poles-in-ranks-one-and-two), since \(B_1\) is stable, the input is nonzero modulo \(p\)-th powers and \(\eta_n\ne0\). All other terms factor through \(p\)-Frobenius direct images as above. This suffices in characteristic two on the chosen first level.

In characteristic three we give the argument on the original curve. Let \(b_i(T)\in H^0(K_X(P)\otimes T)\) be the family from \(B_1\) with simple bundle polar vector \(a\) modulo cubes and pairing \(h\mapsto C(h\eta_i)\). The vanishing would give
\[
                     \sum_{l=0}^n C^l b_{n-l}(T^{3^l})=0.
\]
Indeed the projection to \(F_*^l B_1\) uses the same part in \(B_1\), which is already simple there. Apply the projection formula and use the normalization of all twists at \(P\).

Let \(V\) on \(J=\operatorname{Pic}^0 X\) have fibres \(H^0(K_X(P)\otimes T)\). This bundle has rank \(g\) and determinant class \(-\Theta\) by determinant of cohomology. For \(r=3^l\) the regular map
\[
                  \Phi_l:[r]^*V\longrightarrow F_J^{l*}V
\]
is \(C^l\) followed by coordinatewise \(r\)-th power. Dually use Frobenius on first cohomology of the inverse Poincaré line twisted by \(-P\), including \(\mathcal O(-rP)\) into \(\mathcal O(-P)\). It is generically invertible since it is invertible on the chosen ordinary character orbits, also with the mark. Its determinant divisor has class \(r(r-1)\Theta\).

Take \(q=3^n\) and raise the identity to the \(q\)-th power, so term \(l\) becomes \(F_J^{(n-l)*}(\Phi_l([r]^*b_{n-l}))\). Measure degree against \(\Theta^{g-1}/\Theta^g\). The poles of \(b_0\) have degree two including multiplicities. Pullback by \([q]\) multiplies by \(q^2\), and application of \(\Phi_n\) loses at most \(q(q-1)\) by the adjugate formula. The last term therefore has poles of degree at least \(q(q+1)\), whereas all earlier terms together have degree at most
\[
                      \sum_{l<n}2(q/r)r^2=q(q-1).
\]
Cancellation is impossible.

Finally, when \(FH=F^2H\), the subgroup contains \(FH\) in each coordinate, so density modulo this space gives density everywhere. Testing finitely many polynomials in a finite-dimensional space requires only a finite sample from the dense subgroup, by decreasing the kernel of evaluation one dimension or more at a time.
