# Proof by taking differences before passing to the tame cover

[Statement](../../Theorems/quotient_geometry/quadratic_traces_and_character_orders_over_a_marked_roquette_point.md). The differential is formally exact by étaleness. A local primitive with leading order \(q-2\) gives the parameter by extracting a \((q-2)\)-nd root. Indeed at each lift one can take \(x=w^{-2}\) with \(y=w^{-q}-w^{q-2}/2+O(w^{3q-4})\). After removing \(w^{-q}\) the primitive differs from \(-t^{q-2}/2\) by a \(p\)-th power of order at least \(q\). Thus \(w=\zeta t(1+O(t^2))\) with \(\zeta^{q-2}=1\), giving the [phase expansions](the_full_fibre_of_roquette_phases_and_a_linear_descent_test.md). Summing them and their squares proves Part 1 since \(z^q=z^2\) on phases.

## Eigenfunctions

The augmentation ideal of \(k[U]\) is nilpotent. For instance, for a central element \(\sigma\) of order \(p\), reduce modulo \(\sigma-1\) and use induction and \((\sigma-1)^p=0\). Choose a product \(\Delta\) of \(r_\chi\) differences nonzero on \(v_\chi\). Then \(\Delta v_\chi\) is \(U\)-invariant and nowhere zero by transitivity. On a nontrivial character the term with coefficient \(d_0\) in \(H\) disappears, and the differential vanishes. Thus \(\Delta H_\chi\) is a \(p\)-th power with leading term \(\Delta v_\chi u^q\) and error \(O(u^{-q})\). Differences under \(U\) are regular and vanish at the marks. Taking the root gives the asserted \(H_{\chi/p}\).

When \(r_\chi\ge r_{\chi/q}\), the two polar coefficients of \(\Delta F_\chi\) are \(-(\Delta v_{\chi/q})^q\) and \(\Delta v_\chi\). Both are \(U\)-invariant. Every difference under \(U\) is then constant, hence zero since \(U\) commutes with \(A\) and the eigencharacter is nontrivial. Under strict inequality the larger pole has disappeared. In the equal case with \(\chi=\psi_1+\psi_2\) subtract a multiple of \(H_{\psi_1/p}^p H_{\psi_2/p}^p\). This product has just the order-\(2q\) polar term. Two such leading coefficients in character \(\chi\) differ by a scalar factor on the entire marked fibre. This proves Part 2.

The trivial projection of \(S\) is constant. Otherwise taking a nonzero product of differences of maximal positive length gives an invariant vector in the [augmentation space](one_marked_roquette_fibre_and_the_monodromy_of_the_ordinate.md), impossible. For the same reason a nonzero \(\Delta v_\chi\) cannot have character order dividing \(q-2\). These arguments apply on the original closure by pulling back all functions. If \(S\) is constant and \(p\mid d_0\), it too belongs to the augmentation space, so is zero. When \(Y_0=Y'\), constancy says all conjugates have identical phases on the full fibre and hence coincide.

## Testing an order

The entries of \(S\) belong to \(\mathbf F_{p^f}\), so multiplication by \(p^f\) preserves the depths. Suppose some character of order \(n\) occurs. Choose one of maximum depth among those of that order. On its orbit under \(J\), one of two things happens.

* At some maximum the predecessor under \(q\) has strictly smaller depth.
* The entire orbit has maximum depth, by closure of the maxima under \(q^{-1}\) and \(p^f\). Then \(1\in J+J\) writes each character there as a sum of two in \(T\).

In either case there is a maximum \(\chi\) for which all of \(O\chi\) yield both pole orders. Take the product given by the sumset condition. It descends to \(Y\) with only one pole, of exact order \(q-2\). This contradicts the residue theorem after multiplication by \(\alpha\).

For \(q=125\), \(f=20\), \(J=\langle5\rangle\). Use \(i=24,j=3\). In the table \(a,1-a\in J\), \(x\in O\) and \(123+(5b+c)(x-1)=0\bmod n\). This takes \(b\) copies of \(x\) in the first sumset and \(c\) in the second, the remaining entries being ones before the factor \(1/5\).

| \(n\) | \(a\) | \(x\) | \(b\) | \(c\) | order \(h\) of 5 | \(5^h\bmod n^2\) |
|---|---|---|---|---|---|---|
|3|2|1|0|0|2|7|
|7|2|2|0|3|6|43|
|17|2|4|2|0|16|205|
|19|4|4|3|1|9|115|
|21|5|4|0|1|6|190|
|23|2|2|3|0|22|323|
|29|5|7|4|3|14|175|
|37|2|7|7|0|36|1000|
|41|2|1|0|0|20|288|
|43|2|4|0|2|42|1807|
|47|2|2|3|3|46|2163|

For each prime row, \(5^h\) generates the kernel of reduction modulo \(n\) at every power of \(n\). This follows by binomial expansion from the last column. Raising to the twentieth power preserves that kernel since \(n\nmid20\). Hence \(O,J\) both contain all lifts of their elements. One can adjust a single entry in each sum to make the congruence exact at the new modulus.

## Distinct phases only

At \(d_0=10\) use the [ten-term test](zero_sums_with_multiplicities_and_disjoint_blocks_of_roquette_phases.md). At \(d_0=5\), the action of the Galois closure group on the sheets of \(Y_0/Y\) is faithful. A sheet stabilizer therefore intersects the central subgroup \(A\) trivially. Thus the \(A\)-translates of any one block are distinct. The annihilator of \(T\) in \(A\) has order at most two, since the sums would otherwise agree on at least three blocks. No element takes value \(-1\) on every character of \(T\), since that would pair opposite sums on each \(A\)-orbit. This excludes \(B\times C_2\) by taking the generator of the second factor.

In the four exponent-dividing-four cases \(H\) supplies pole order 25 at all indices in \(T\). The depths at \(\chi\) and \(\chi/q\) coincide. Write \(\Phi=T\cap(T+T)\). If \(\Phi\) contains a character \(w\) of order two, \(\Phi_w^2,\Phi_w H_w\) give pole orders 4 and 27. This is impossible since \(123=24\cdot4+27\).

For \(C_2^r\) with \(r\le3\), failure of a simultaneous value \(-1\) gives a minimal odd linear dependence of at most \(r+1\) terms, necessarily a triangle. For \(C_4\), \(T\) must contain 2 and a generator. Both cases therefore give such \(w\). For \(C_4\times C_2\) loop over the 127 nonempty subsets of nonzero characters. Reject those with annihilator larger than two or a simultaneous value \(-1\). Of the 88 remaining, 84 have an order-two character in \(\Phi\). The other four are equivalent to \(T=\{u=(0,1),v=(1,0),w=(1,1)\}\), with \(\Phi=\{v,w\}\). Then \(\Phi_v^4,\Phi_v^3 H_v,\Phi_v^3\Phi_w H_u\) give \(8,31,33\). This contradicts \(123=3\cdot 33+3\cdot8\).
