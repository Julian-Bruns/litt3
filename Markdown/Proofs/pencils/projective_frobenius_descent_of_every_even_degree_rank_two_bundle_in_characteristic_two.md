# Proof by descending the endomorphism algebra

[Statement](../../Theorems/pencils/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md). In local determinant-one frames write \(g=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)\) for a change of coordinates on \(E\). We want local connection matrices of trace zero which agree up to scalar matrices and have scalar two-curvature. It suffices to use matrices with zero diagonal and locally exact one-forms off the diagonal.

## The obstruction vanishes

The pair of off-diagonal entries transforms by
\[
 u\longmapsto g^{[2]}u+
 \binom{\mathrm d(ab)}{\mathrm d(cd)} .
\]
Indeed conjugating a trace-zero matrix transforms its off-diagonal pair by the entrywise square, and the inhomogeneous term comes from \((\mathrm dg)g^{-1}\). This rule preserves locally exact entries. Since the latter form \(\theta\) with scalar action by squares, we have a torsor under \(E\otimes\theta\) on the Frobenius twist.

Its class in \(H^1(E\otimes\theta)\) pairs to zero with **every** section \(s\) of \(E\otimes\theta\). To see this for \(s\ne0\), choose frames anew, adapted to the saturated line \(A\subset E\) defined by \(s\). All transition matrices are upper triangular. Now the displayed cocycle has lower entry zero, hence takes values in \(A\otimes\theta\). The section lies in that same line. The Serre pairing uses the determinant on \(E\) and \(\theta^2=\omega_C\), so it vanishes. Changing frames has not changed the torsor class. Perfect duality proves the assertion.

## From projective to linear descent

Choose a section of the torsor. All choices differ by \(H^0(E\otimes\theta)\). The local connections induce one global connection on \(\operatorname{End}(E)\) by commutator. In a local étale parameter with derivative \(\partial\), the square of \(\partial+M\) is scalar. Indeed \(\partial^2=0\), the entries of \(M\) are derivatives and hence killed by \(\partial\), and \(M^2\) is scalar. The induced connection on the endomorphism algebra therefore has zero two-curvature.

The horizontal algebra \(\mathcal B\) pulls back to \(\operatorname{End}(E)\) by Cartier descent. Locally, for the induced operator \(D\) and parameter \(t\), every section \(v\) is \((v-tDv)+tDv\) with both coefficients horizontal, proving descent directly. Multiplication is horizontal, so \(\mathcal B\) is Azumaya by faithful flatness. It splits on this curve. For example its conic of minimal right ideals has a rational point by Tsen's theorem, extending by properness, and the resulting minimal ideal or its dual gives a splitting. Write \(\mathcal B=\operatorname{End}(V)\).

Conversely the canonical connection of a normalized Frobenius descent is trace zero in determinant-one frames after twisting locally by a frame of the determinant. Changing that frame adds a scalar. With the diagonal removed, scalar two-curvature forces the off-diagonal coefficients to have zero derivative, hence to be squares in a local parameter frame, exactly the locally exact one-forms. This proves the torsor assertion.

The algebra isomorphism identifies \(F^*V\) with \(E\otimes N\) for a line \(N\), by taking the line of module homomorphisms from \(E\). The determinant identification \(F^*\det V\simeq N^2\) is horizontal for the canonical connections on both sides. In fact the transported connection, in a local frame of \(N\), differs from the chosen trace-zero matrix by a scalar matrix, because both induce the same endomorphism connection. Scalars have trace zero in rank two. Hence in the squared frame of \(N\) the determinant connection is trivial. Descending this isomorphism gives \(\det V\simeq N\) under the absolute Frobenius convention.

This proves the bundle formula. The [alternating boundary calculation](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md#an-alternating-boundary-map) gives the parity for any such \(V\). For prescribed \(N\) apply this to \(E=D\otimes N^{-1}\). If \(\deg V\equiv\deg N\bmod2\), twist \(V\) by a square root of \(N(\det V)^{-1}\), which exists by divisibility of the Jacobian. This leaves the normalized formula unchanged and makes the determinant \(N\). Necessity follows from the same parity identity. For projective descent any even-degree bundle can first be normalized to trivial determinant. The stability statements follow by pulling back any offending subline.

## Exact generic degrees

Use the [framed fibre description](../recognition/separable_and_total_degrees_of_frobenius_pullback_at_split_bundles.md) for one relative Frobenius. The open \(h^0(E\theta)=0\) is nonempty by specializing to \(L\oplus L^{-1}\) for a general degree-zero line \(L\). There is a trivial-determinant root by parity. Fix its Cartier connection. Over any local Artin \(k\)-algebra two solutions on the fixed target induce the same projective connection. Indeed the off-diagonal difference in the calculation above is a section of the fixed twisted bundle on the Frobenius target, with coefficients extended to the Artin ring, hence zero. Here the local fact is that the kernel of the relative parameter derivative consists of series in \(z^2\) with arbitrary base coefficients.

The difference is therefore a scalar one-form \(\alpha\). Adding it preserves determinant since \(2=0\), and preserves vanishing two-curvature exactly when \(d+\alpha\) on the trivial line has zero two-curvature, by the tensor product rule. Cartier descent identifies these choices with the framed line roots of \(\mathcal O\), the Verschiebung kernel. This gives the entire fibre, including infinitesimal lengths. On the stable locus these are the moduli degrees. They multiply on iteration since all twists have the same genus and two-rank.

## Iterating

Begin with \(E_1=F_*(\theta^{-1})\), of trivial determinant since \(\det F_*L=\theta L\). The evaluation quotient of \(F^*E_1\) has projective parameter \(t\) in the local basis \(1,t\) times a frame of \(\theta^{-1}\). A projective descent keeps the same line quotient up to twist after pulling back, so gives the next level. Moreover
\[
 h^0(E_1\theta)=h^0(\theta)=a(C).
\]
We obtain level two always and level three when \(a(C)\) is even. Conversely a level-three bundle pulls back to one of even degree at level two. The [local frame calculation](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md#the-lattice-attached-to-a-tame-function) forces its degree to have the parity of \(a(C)\). Those frames come directly from evaluating local bases at the quotient, so no initial choice of tame function is needed. The [pencil construction](triple_ramification_by_elementary_modifications_in_characteristic_two.md) gives the assertion about index seven in both directions.

For arbitrary \(C\), arrange positive two-rank as in [the ordinary Prym construction](../sections/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). A connected cyclic \(\mathbf Z_2\)-tower exists because a nonzero degree 2 cover character lifts successively to every two-power order by \(H^2_{\rm et}(C,\mathbf F_2)=0\), from Artin–Schreier and surjectivity of \(F-1\) on \(H^1(\mathcal O_C)\). Whenever the current bundle has odd degree, pull the data back one step of the chosen tower before continuing. This doubles the degree and keeps all previous identifications. The first possible odd degree is at level two, or at level three when \(a(C)\) is even.

## Avoiding further covers on an ordinary curve

Here \(h^0(\theta)=0\). For any semistable rank-two \(D\) of degree zero, choose \(N^2=\det D\) and write \(V_0=D N^{-1}\). It suffices to find geometric two-torsion \(\eta\) with \(h^0(V_0\theta\eta)=0\). The prescribed-determinant criterion then gives a linear root with determinant \(N\eta\), again semistable of degree zero. Iterate.

On \(J=\operatorname{Pic}^0 C\), let \(\Theta\) be the divisor of \(L\) with a section of \(\theta L\). The locus with \(h^0(V_0\theta L)>0\) is cut out by a nonzero section of \(2\Theta\). Indeed the [rank-two dimension bound and determinant construction](../sections/generation_of_stable_rank_two_bundles_by_cyclic_etale_covers.md#the-dimension-estimates) apply to the stable \(V_0\theta\) of canonical determinant when stable. In the strictly semistable case a filtration by two lines of degree zero on \(V_0\) gives the product of two translated theta sections. The divisor is linearly equivalent to \(2\Theta\) since \([V_0]=2[\mathcal O]\) in \(K_0(C)\) by rank and determinant.

Finally the \(2^g\) translates of \(2\Theta\) by the geometric two-torsion have defining sections in this same linear system. Their evaluations on the two-torsion form a diagonal matrix with nonzero diagonal. Indeed \(h^0(\theta)=0\) while \(h^0(\theta\eta)>0\) for \(\eta\ne1\) of order two, by tensoring the defining sequence of \(\theta\) with \(\eta\) and using \(F^*\eta=\mathcal O\). Since \(h^0(2\Theta)=2^g\) by abelian variety Riemann–Roch, evaluation is injective. This proves the desired avoidance.

Finally the defining bundle of any positive-level structure is stable. On its Frobenius pullback the quotient \(L\) has kernel \(L\omega_C\) by the derivative isomorphism. A subline of the defining bundle of slope at least the mean would pull back into this kernel by degree, and equal it by saturation. That contradicts its nonzero projective derivative, since a pulled-back subline is horizontal. An even-degree defining bundle can therefore be normalized to degree zero and iterated as above. Odd degree precludes even one projective Frobenius root by the determinant degree.
