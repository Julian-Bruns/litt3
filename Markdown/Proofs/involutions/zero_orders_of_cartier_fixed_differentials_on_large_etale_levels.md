# Proof by counting prime-field solutions along a curve

[Statement](../../Theorems/involutions/zero_orders_of_cartier_fixed_differentials_on_large_etale_levels.md). Let \(V\) be the prime-field space of regular Cartier-fixed forms and put \(n=\dim_{\mathbf F_p} V\). In a parameter \(z\) at a point use the linear functionals
\[
                   v_a(\eta)=[z^{a-1}](\eta/dz),\qquad a\ge1 .
\]
For \(\eta\in V\), Cartier fixedness gives \(v_{pa}=v_a^p\). Thus at a given point, order at least \(m\) is equivalent to the \(R\) equations \(v_a=0\) for \(a\in I\). On \(k\otimes V\) these equations are linearly independent at every point by the jet hypothesis.

## The determinant

In prime-field basis coordinates the rows \((v_a)_{a\in I}\) have a well-defined wedge with values in \(K_Y^{\sum a}\). Indeed the ordinary change of parameter for \(v_i\) uses \(v_l\) with \(l\le i\) and diagonal of weight \(i\). For \(a=i p^j\) apply the \(p^j\)-th power to this formula evaluated on each basis member. It uses rows \(v_{l p^j}\) all still in \(I\), with diagonal of weight \(a\). The resulting triangular change holds on the scalar extension by linearity. These jet rows vary regularly in an étale coordinate, by expansion along the diagonal.

Choose \(R\) columns giving a nonzero minor. Its divisor has degree \(L\). Fix all the other \(n-R\) prime-field coordinates. Off this divisor the remaining \(R\) coordinates are uniquely determined as rational functions, with poles bounded by the divisor by Cramer's rule. If one is nonconstant, it lies in \(\mathbf F_p\) at at most \(pL\) points there. If all are constant, the resulting form vanishes identically by the row \(v_1\), so gives no nonzero choice. At each point of the divisor the full rank still bounds the number of prime-field solutions by \(p^{n-R}\), by choosing different columns.

Thus at most \((p+1)Lp^{n-R}\) pairs of a point and a nonzero form contribute. Division by \(p^n-1\) gives the stated bound.
## Simultaneous tests

Write a test as a nonzero row of prime-field coefficients applied to a tuple, followed by an order condition at \(\sigma P\). Use one block of jet rows per test, pulled back by \(\sigma\), so the determinant degrees add. Joint jet surjectivity separates the different translates. At each translate, independence of the coefficient rows separates its tests. The full matrix therefore has the sum of the row ranks. Constant solutions force every tested combination to vanish identically, hence the whole tuple if the rows span. The preceding count now applies with \(n\) replaced by the number of tuple coordinates over the prime field.

For a random independent tuple, first take a basis of the tested combinations. Its values are a uniform independent tuple of that smaller size, by change of basis. Conditioning on independence for boundedly many entries costs a factor tending to one as \(n\) grows.

## Prime cyclic levels

Use the [uniform first nongap bound](../sections/a_uniform_first_nongap_bound_on_prime_cyclic_covers.md) to take \(N\) of order \(\sqrt\ell\) simultaneously at any bounded number of distinct translates, all above one base point, on a cover with genus \(1+\ell(g_X-1)\). Each of the \(t\) geometric progressions in \(I\) contributes at most \(pN/(p-1)\) to \(\sum a\), while \(p^R\ge(N/m)^t\). This gives the expectation bound on one sequence of covers for every fixed set of orders.

A first nonzero coefficient \(v_i\) has \(p\nmid i\). The first four possible positive orders \(i-1\) correspond to \(t=1,2,3,4\). The fourth has expected count tending to zero, the third bounded, and the second \(O_X(\sqrt\ell)\). Apply the bounds to all nonzero combinations of a random independent tuple of fixed length, each of which is uniform by symmetry. The union bound and Markov's inequality give the table simultaneously, and the tuple estimate gives the common zero assertion.

Finally, at each translate take a basis of the space adapted to the nested vanishing subspaces. The double sum in the statement counts the weights of these basis forms at their respective translates. If it reaches four, select at most four of the tests, truncating their weights to total exactly four. This is possible since the successive thresholds prime to \(p\) raise the weight one at a time. Relative to the original random basis there are \(O((|A|p^d)^4)\) such choices of translates, coefficient rows and thresholds. Each has probability \(O_X(\ell^{-1/2})\) of occurring anywhere, by the simultaneous count. Their sum tends to zero.
