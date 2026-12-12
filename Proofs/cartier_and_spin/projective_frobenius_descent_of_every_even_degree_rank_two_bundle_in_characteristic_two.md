# Proof by descending the endomorphism algebra

[Statement](../../Theorems/cartier_and_spin/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md). In local determinant-one frames write \(g=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)\) for a change of coordinates on \(E\). We want local connection matrices of trace zero which agree up to scalar matrices and have scalar two-curvature. It suffices to use matrices with zero diagonal and locally exact one-forms off the diagonal.

## The obstruction vanishes

The pair of off-diagonal entries transforms by
\[
 u\longmapsto g^{[2]}u+
 \binom{\mathrm d(ab)}{\mathrm d(cd)} .
\]
Indeed conjugating a trace-zero matrix transforms its off-diagonal pair by the entrywise square, and the inhomogeneous term comes from \((\mathrm dg)g^{-1}\). This rule preserves locally exact entries. Since the latter form \(\theta\) with scalar action by squares, we have a torsor under \(E\otimes\theta\) on the Frobenius twist.

Its class in \(H^1(E\otimes\theta)\) pairs to zero with **every** section \(s\) of \(E\otimes\theta\). To see this for \(s\ne0\), choose frames anew, adapted to the saturated line \(A\subset E\) defined by \(s\). All transition matrices are upper triangular. Now the displayed cocycle has lower entry zero, hence takes values in \(A\otimes\theta\). The section lies in that same line. The Serre pairing uses the determinant on \(E\) and \(\theta^2=\omega_C\), so it vanishes. Changing frames has not changed the torsor class. Perfect duality proves the assertion.

## From projective to linear descent

Choose a section of the torsor. The local connections induce one global connection on \(\operatorname{End}(E)\) by commutator. In a local étale parameter with derivative \(\partial\), the square of \(\partial+M\) is scalar. Indeed \(\partial^2=0\), the entries of \(M\) are derivatives and hence killed by \(\partial\), and \(M^2\) is scalar. The induced connection on the endomorphism algebra therefore has zero two-curvature.

The horizontal algebra \(\mathcal B\) pulls back to \(\operatorname{End}(E)\) by Cartier descent. Locally, for the induced operator \(D\) and parameter \(t\), every section \(v\) is \((v-tDv)+tDv\) with both coefficients horizontal, proving descent directly. Multiplication is horizontal, so \(\mathcal B\) is Azumaya by faithful flatness. It splits on this curve. For example its conic of minimal right ideals has a rational point by Tsen's theorem, extending by properness, and the resulting minimal ideal or its dual gives a splitting. Write \(\mathcal B=\operatorname{End}(V)\).

The algebra isomorphism identifies \(F^*V\) with \(E\otimes N\) for a line \(N\), by taking the line of module homomorphisms from \(E\). The determinant identification \(F^*\det V\simeq N^2\) is horizontal for the canonical connections on both sides. In fact the transported connection, in a local frame of \(N\), differs from the chosen trace-zero matrix by a scalar matrix, because both induce the same endomorphism connection. Scalars have trace zero in rank two. Hence in the squared frame of \(N\) the determinant connection is trivial. Descending this isomorphism gives \(\det V\simeq N\) under the absolute Frobenius convention.

This proves the bundle formula. The [alternating boundary calculation](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md#an-alternating-boundary-map) gives the parity for any such \(V\). When the degree is even, twist \(V\) by an inverse square root of its determinant, which leaves \(F^*V\otimes(\det V)^{-1}\) unchanged. Conversely a trivial-determinant lift forces even parity. An even-degree starting bundle can also be normalized to trivial determinant. The stability statements follow by pulling back any offending subline.

## Iterating

Begin with \(E_1=F_*(\theta^{-1})\), of trivial determinant since \(\det F_*L=\theta L\). The evaluation quotient of \(F^*E_1\) has projective parameter \(t\) in the local basis \(1,t\) times a frame of \(\theta^{-1}\). A projective descent keeps the same line quotient up to twist after pulling back, so gives the next level. Moreover
\[
 h^0(E_1\theta)=h^0(\theta)=a(C).
\]
We obtain level two always and level three when \(a(C)\) is even. Conversely a level-three bundle pulls back to one of even degree at level two. The [local frame calculation](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md#the-lattice-attached-to-a-tame-function) forces its degree to have the parity of \(a(C)\). Those frames come directly from evaluating local bases at the quotient, so no initial choice of tame function is needed. The [pencil construction](../quotient_geometry/tame_covers/triple_ramification_by_elementary_modifications_in_characteristic_two.md) gives the assertion about index seven in both directions.

For arbitrary \(C\), arrange positive two-rank as in [the cyclic cover argument](../quotient_geometry/common_sources_with_equal_differents_and_first_frobenius_matching_in_characteristic_three.md#putting-the-primitives-poles-at-the-zeros). Whenever the current bundle has odd degree, pull the data back to a connected étale double before continuing. Such a double still has positive two-rank since the defining surjection to \(\mathbf Z/2\) lifts to \(\mathbf Z/4\) by Artin–Schreier–Witt theory (equivalently \(H^2_{\rm et}(C,\mathbf F_2)=0\) by Artin–Schreier and surjectivity of \(F-1\) on \(H^1(\mathcal O_C)\)). This gives the degree bound.

## Avoiding further covers on an ordinary curve

Here \(h^0(\theta)=0\). Given a stable trivial-determinant lift \(V_0\) as above, some twist by a two-torsion line \(\eta\) satisfies
\[
 h^0(V_0\theta\eta)=0.
\]
Such twists preserve its determinant and Frobenius pullback. All bundles encountered are stable since \(E_1\) is stable by adjunction. It thus suffices to justify the assertion about twists.

On \(J=\operatorname{Pic}^0 C\), let \(\Theta\) be the divisor of \(L\) with a section of \(\theta L\). The locus with \(h^0(V_0\theta L)>0\) is cut out by a nonzero section of \(2\Theta\). Here are the details. The determinant of cohomology gives the equation by twisting by a fixed large divisor and taking the determinant of restriction to it, between bundles of equal rank. Its line is twice the theta class even up to linear equivalence because \([V_0]=2[\mathcal O]\) in \(K_0(C)\) by rank and determinant. To see that the determinant is not identically zero, apply the [rank-two dimension calculation](../quotient_geometry/common_sources_with_equal_differents_and_first_frobenius_matching_in_characteristic_three.md#simple-zeros-in-characteristic-three) to \(B=V_0\theta\), which has determinant \(\omega_C\). That calculation of subline families is characteristic independent. For a saturated line \(A\) of positive degree \(d\) now add \(d\) parameters for zeros of the section, giving dimension at most \(g-1\) for the possible twists. For \(d=0\) the tangent bound is \(g-1\) unless \(A^2\) is trivial, which leaves only finitely many twists.

Finally the \(2^g\) translates of \(2\Theta\) by the geometric two-torsion have defining sections in this same linear system. Their evaluations on the two-torsion form a diagonal matrix with nonzero diagonal. Indeed \(h^0(\theta)=0\) while \(h^0(\theta\eta)>0\) for \(\eta\ne1\) of order two, by tensoring the defining sequence of \(\theta\) with \(\eta\) and using \(F^*\eta=\mathcal O\). Since \(h^0(2\Theta)=2^g\) by abelian variety Riemann–Roch, evaluation is injective. This proves the desired avoidance and allows iteration indefinitely.
