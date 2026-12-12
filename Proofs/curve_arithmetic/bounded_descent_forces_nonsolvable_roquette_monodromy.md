# Proof using an arithmetic block chain and Frobenius gcd bounds

Write \(D\le D_0\) for the degree over \(R_Q\) and \(a_Y=g(Y)-1\). The degree over \(Y\) is \(Db\ell/a_Y\), so for sufficiently large \(n\) the prime \(\ell\) occurs just once and the cofactor is bounded by \(D_0B_0\). Suppose the geometric monodromy is solvable. The arithmetic monodromy is a cyclic extension of it and hence solvable. A maximal subgroup chain for the arithmetic action produces intermediate degrees that are prime powers. Thus over the model field the leg factors as
\[
W\longrightarrow E_0\xrightarrow{\,\ell\,}Y'\longrightarrow Y
\]
with the first and last degrees at most \(D_0B_0\). All intermediate maps are finite étale. The arithmetic construction of the chain gives models of the intermediate curves and maps over the same field.

The possible geometric \(Y'\to Y\) lie in a fixed finite list by finite generation of the geometric fundamental group. Choose models and geometric automorphisms of its members over a fixed square field \(\mathbf F_{5^{2u}}\). Geometric twists over a common field become trivial after extending by the order of the associated automorphism, which is bounded on this list. Thus after replacing \(c\) by a fixed multiple \(c'\) divisible by \(u\), the \(Y'\) in the factorization has its chosen model over \(\mathbf F_{5^{2c'n}}\). Increase \(u,c'\) so that Frobenius on the supersingular part of each chosen Jacobian over \(\mathbf F_{5^{2u}}\) is \([5^u]\).

On the prime step the geometric group is \(C_\ell\rtimes H\) in the affine action. The arithmetic monodromy of this step normalizes its translation subgroup and acts trivially on the quotient \(H\). As in the [minimum-degree arithmetic argument](fixed_targets_exclude_solvable_minimum_roquette_spans.md), the prime-to-five part of \(|H|\) divides the rational point count of \(JY'\) over \(\mathbf F_{5^{2c'n}}\). Also \(|H|\mid\ell-1=(Q-2b-3)/(2b)\), so its five-part is bounded by a constant depending on \(B_0\).

Put \(\lambda=2b+3\), from a finite set. For the Frobenius eigenvalues \(\alpha_i\) of \(Y'\) over \(\mathbf F_{5^{2u}}\), write \(m=c'/u\), so the point count is \(\prod_i(1-\alpha_i^{mn})\). The gcd with \(Q-\lambda\) is \(\exp(o(n))\). For any supersingular eigenvalue \(\alpha_i=5^u\) its contribution divides \(\lambda^{c'}-1\), a nonzero constant. Each remaining eigenvalue is multiplicatively independent of five. Apply the shifted \(S\)-unit gcd estimate to \((5^n,\alpha_i^{mn})\) and shifts \((\lambda,1)\). Each exceptional monomial equation meets that cyclic sequence only finitely often. Taking ideal norms and using the upper bound by the sum of the factorwise gcd valuations gives the asserted integer gcd, uniformly over the finite lists. [Corvaja and Zannier, Proposition 3](https://arxiv.org/abs/math/0311030)

It follows that \(|H|=\exp(o(n))\). The geometric Galois closure of \(E_0\to Y'\) has degree \(|H|\) over \(E_0\), and its group has prime divisor \(\ell\), prime to \(|H|D\,|\operatorname{Aut}(R_Q)|\) because \(\ell\mid a_Q\) and \(\ell>D\). The [pairwise-compositum bound](../quotient_geometry/local_actions/pairwise_composita_bound_intermediate_monodromy.md) on the two actual legs \(R_Q\leftarrow W\to Y'\) requires
\[
Q\le18|H|D\deg(W/E_0).
\]
This contradicts the subexponential bound for sufficiently large \(n\).
