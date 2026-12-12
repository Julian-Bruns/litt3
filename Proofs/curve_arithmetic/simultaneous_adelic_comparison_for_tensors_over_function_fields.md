# From the joint degree inequality to an additive order

[Statement](../../Theorems/curve_arithmetic/simultaneous_adelic_comparison_for_tensors_over_function_fields.md). We adapt the mixed product argument of [Adelic comparison for tensors and Hodge filtrations, §§A7–A8](https://raw.githubusercontent.com/openai/math/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf). Here the [joint degree inequality](local_orders_for_tensor_spectral_points_on_curves.md#putting-all-marked-series-in-the-same-disc) puts every place of every function field on the same formal disc. The nonarchimedean direct sum rule follows from disjoint blocks.

## Local measurements

Fix \(h>0\) and write \(N=N_h\) for the sum of exponentially weighted coefficient values and \(g=g_A(h)\) for the limit under powers. These are defined for Laurent tensors as well. They are submultiplicative. We show that
\[
                      g_A(h)=\max_P P(A)
\]
over functions satisfying the local rules in the statement, with no global condition yet.

For a finite list \(A_1,\ldots,A_r\) of nonzero tensors put
\[
        b(x)=\log N\left(\bigotimes_i A_i^{\otimes x_i}\right)
              \quad (x\in\mathbf Z_{\ge0}^r).
\]
Extract a scalar entry \(c\) of least order in \(A_i\) by constant coordinate projections. An increment in coordinate \(i\) changes \(b\) by an amount between \(-\log N(c^{-1})\) and \(\log N(A_i)\), by submultiplicativity and monotonicity of \(N\) under the projections.

Hence \(b(x_n)/n\) for \(x_n/n\to x\) converges to a Lipschitz sublinear function \(p(x)\) on the positive orthant including its boundary. Indeed use subadditivity on rational rays, then the increment bounds to approximate by those rays. On integral vectors \(p\) is the logarithm of \(g\) for the corresponding product. A scalar \(c\) has \(g_c=e^{-hv(c)}\), by the least coefficient and the geometric tail bound. Thus projection gives the sharper lower increment \(-hv(A_i)\) for \(p\). Products, scalar multiples and local integral operations on a listed factor obey the claimed equalities or inequalities for increments of \(p\), since they hold for \(g\) in the presence of arbitrary extra factors.

If \(A,B,C=A\oplus B\) are listed, using brackets for unit coordinate vectors gives
\[
 p(x+u[C])=\max_{0\le t\le1}\{p(x+ut[A]+u(1-t)[B])+u\,H(t)\},
 \qquad H(t)=-t\log t-(1-t)\log(1-t).
\]
In each power the words in the two blocks give a direct sum, and \(N\) adds on direct sums coefficient by coefficient. Group the words by their counts, use the binomial coefficient estimate with logarithmic error \(O(\log(n+1))\), and pass to the limit. The increment bounds give uniform convergence on compact sets. Multiplicities count separate blocks, including in positive characteristic.

At any interior differentiability point of \(p\), differentiate this identity at \(u=0+\). The error is uniform over the displayed directions. The maximum of \(ta+(1-t)b+H(t)\) is \(\log(e^a+e^b)\). Thus the exponentiated gradient satisfies the direct sum rule, as well as the product and operation rules on the list. Its coordinate at \(A_i\) is at most \(g_{A_i}(h)\) by sublinearity and at least \(e^{-hv(A_i)}\) by projection. On constant tensors these bounds sharpen to equality with \(F\) by multiplicativity of \(N\) with a constant factor.

Approach the ray of a chosen tensor by such points, possible by almost everywhere differentiability of a Lipschitz function. Homogeneity gives \(p(x)=\nabla p(x)\cdot x\), so its coordinate attains the upper bound in the limit. The bounds are independent of the finite list. Compactness in the product of the coordinate intervals now gives simultaneous satisfaction of all local rules with this one equality. Set \(P(0)=0\). Ordinary subadditivity follows by mapping a direct sum to a sum. Together with the tail estimate for \(g\) this gives continuity, uniformly in \(P\) for fixed format.

## One law for all curves

The space of local functions just constructed is compact in pointwise convergence. For a finite list of global tests, take the convex hull of the vectors with coordinates
\[
               \sum_{Q\in S_j}\big(\log M_j-\log P(T_{j,Q})\big)-hD_j .
\]
This compact convex hull meets the nonpositive orthant. Otherwise strict separation gives a nonnegative linear combination strictly positive for every \(P\). By approximation and rescaling use nonnegative integral weights. Repeat the tests that many times and take the grouped product of all their marked series. For \(P\) maximizing this product the combined inequality follows from the joint degree bound. This is a contradiction.

Thus a probability measure suffices for each finite list. Weak compactness of probability measures on the compact space gives one law for all tests. Clearing poles by a line gives the rational assertion by the scalar rule. Subtracting the entry orders gives the height formula since the height is \(-\sum_Q v(T_Q)\) in rational frames.

Every formal parameter change carries an admissible law to another since \(g\) is intrinsic. We can make the law invariant. For each \(N\) the group of invertible \(N\)-jets is solvable by the successive coefficient filtration. Average the translated laws over this group using an invariant mean and arbitrary lifts to full series. Such a mean exists on an abelian group by averaging products of powers \(0,\ldots,n-1\) of any finite list of translations and taking a cluster point as the list and \(n\) increase. For a group extension first average within cosets of the normal subgroup, then average on the quotient. The resulting positive functional on continuous functions gives a probability measure. For a continuous test depending on finitely many coordinates the choice of lifts affects its value by \(o(1)\) as \(N\) grows, uniformly by the tail estimate. Such tests are uniformly dense by Stone–Weierstrass. Any cluster law as \(N\to\infty\) is therefore invariant and still satisfies the inequalities.

## Passing to first order

Any finite collection of algebraic Laurent series is rational on one smooth projective curve with the given parameter at a point. Use the compositum inside \(k((z))\), whose induced valuation has uniformizer \(z\). Thus \(M(A)\) exists and is the generic value on such a curve. It adds and multiplies by the cofinite estimate in the joint bound.

For each \(h\) take the invariant law just proved, and on all nonzero algebraic tensors consider the random variables
\[
                     D_h(A)=\frac{\log M(A)-\log P(A)}h .
\]
They are bounded below by \(v(A)\). Their expectations are bounded above independently of \(h\) for each fixed \(A\), by putting the other poles on a realizing curve in the same rational test and using the lower bounds there. Take a cluster law as \(h\downarrow0\) on the product of the compact intervals \([v(A),+\infty]\). Each coordinate has finite expectation by truncation, and every finite global inequality passes to the limit by the same argument. The limiting coordinate is at least \(\nu(A)\) almost surely since \(P\le g\) and the difference quotient for \(g\) increases to \(\nu\).

For each finite identity all coordinates involved are finite almost surely. The product formula for \(D_h\) is additive, and the direct sum formula is
\[
 D_h(A\oplus B)=-h^{-1}\log
       \frac{M(A)e^{-h D_h(A)}+M(B)e^{-h D_h(B)}}{M(A)+M(B)} .
\]
On bounded coordinates this converges uniformly to the weighted mean in the statement. Thus the limits obey both linear identities almost surely for each test, by restriction to bounded coordinate sets and then exhaustion. Taking expectations gives an additive order \(d_0\) with the asserted global bounds and invariances. This step avoids differentiating an expectation without control of its tails.

## Scaling

Every \(d_m(A)=d_0(A(z^m))/m\) has the same properties. It is invariant under algebraic parameter changes since \(\phi(z^m)\) has an algebraic \(m\)-th root of order one. For the characteristic part take roots of the coefficients and divide exponents first. For the global bound choose a function with simple zeros at the prescribed points and adjoin its \(m\)-th root. The extension has degree \(m\) by the valuation, with a unique point of index \(m\) over each mark. The global bound upstairs is at most \(mD\) by the same Frobenius embeddings as in the joint bound. The parameter at each mark can be replaced by the chosen function by invariance. Dividing by \(m\) proves the bound for \(d_m\). The lower bound by \(\nu\) uses its full scaling law.

Average \(d_m\) over integers supported on the first \(n\) primes with each exponent in \(0,\ldots,n-1\). Multiplication by any fixed integer changes an asymptotically zero fraction of this set. Coordinatewise bounds independent of \(m\) follow again from the global tests. Any pointwise cluster value of these averages is the required \(d\). For matrix rank use Smith form, additivity on scalars and the direct sum rule, with zero padding removed by projections.
