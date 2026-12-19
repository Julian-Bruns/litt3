# One étale span tests all fibres against a finite space of jet functions

Work over \(\overline{\mathbf F}_5\). Suppose each of \(X,Y\) admits a common finite étale source with \(B:y^2=x^5-x\). Fix any \(n\ge1\) and finite-dimensional spaces
\[
 V_X\subset H^0(P_n(X),\mathcal O),\qquad
 V_Y\subset H^0(P_n(Y),\mathcal O)
\]
on the [spaces of parametrized jets](jet_density_for_clumpless_etale_correspondences.md).

There is **one** smooth projective connected source with two finite étale maps
\[
 X\xleftarrow{f}C\xrightarrow{g}Y
\]
having the following property in both directions. For **every** jet \(u\) at **every** point \(x\) of \(X\), lift \(u\) at each point \(c\in f^{-1}(x)\) and project the resulting jets \(v_c\) to \(Y\). Then the evaluation
\[
 V_Y\longrightarrow k^{f^{-1}(x)},\qquad h\longmapsto (h(v_c))_c
\]
is injective. The source may be taken jointly minimal. For \(X=Y=B\) one can use only words of Hecke correspondences at distinct primes outside any prescribed finite set, interspersed with Bolza automorphisms.

More precisely, take any list of distinct primes \(\ell\ge7\) congruent to two or three modulo five. For one direction on Bolza, enlarge the nonzero output space to a finite-dimensional space stable under right changes of parameter. If its dimension is \(r\) and its determinant character on \(z\mapsto az+\cdots\) is \(a^w\), then **\(r-1+2w\) steps suffice**, using the primes in order with suitable endpoint automorphisms. Add the bounds for the two directions.

On any curve of genus \(g\ge2\) a generically injective test on such a stable space has at most \((2g-2)w\) exceptional input points, with \(g\) the input genus. This holds for arbitrary finite étale spans.

For instance, for any \(m\) we can arrange that every fibre projects to at least \(m\) distinct opposite points. We can also ensure that **no** nonzero \(m\)-canonical form on an endpoint vanishes on all the outputs from any single opposite point. In fact the frame spaces are quasi-affine, so every proper closed condition on an output jet can be escaped. One may even let the forbidden condition depend algebraically on the input jet, provided it is proper on each output space. For any fixed finite list of tests there is a single span handling all of them.

This is a necessary condition for any curve to share an étale cover with Bolza. It makes use of an initial common source and does not supply that source for curves outside the known class.

[Proof](../../Proofs/actions/one_etale_span_tests_all_fibres_against_a_finite_space_of_jet_functions.md)
