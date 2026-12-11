# Proof using bounded arithmetic descent and Frobenius eigenvalues

Write \(Q=5^n,\ X=R_Q\), and \(\pi:W\to X,\ h:W\to Y\). Assume \(A\) is coprime to \(b\), which holds for prime \(A>b\). The two embedded endpoint fields generate \(k(W)\), since the index of their compositum divides both degrees. For a generic \(y\in Y\), the effective divisor \(D_y=\pi_*h^*[y]\) has degree \(A=g(X)-1\), with distinct hyperelliptic abscissae. Indeed adjoining the \(X\)-abscissa to \(k(Y)\) leaves at most a quadratic extension to \(k(W)\), and \(A=[k(W):k(Y)]\) is odd. Evaluation on the hyperelliptic canonical system and Riemann–Roch now give \(h^0(\mathcal O_X(D_y))=1\). Consequently the generic fibre and the whole joint curve are recovered from the map \(y\mapsto[D_y]\).

## A field bound uniform in \(n\)

Let \(M\) be the prime-to-five part of \(2b\). Choose \(u\) so \(Y\) has a model and a rational base point \(y_0\) over \(\mathbf F_{5^{2u}}\), with \(5^u\equiv1\bmod M\). Enlarge \(u\) so Frobenius on the supersingular isotypic subvariety of \(JY\) over that field is \([5^u]\). This is possible since its Frobenius eigenvalues over any square field are the positive square root of the field size times roots of unity and Frobenius is semisimple. The supersingular isotypic subvariety has a complementary abelian subvariety over the same field up to isogeny, for instance using the polarization.

Use the common model field \(K_n=\mathbf F_{5^{2un}}\). Frobenius on \(JX\) and the supersingular isotypic subvariety of \(JY\) is \([Q^u]\). Every homomorphism \(JY\to JX\) factors through this isotypic part up to isogeny. Hence the mixed norm \(\beta=\pi_*h^*\) is defined over \(K_n\). Let \(w\) be a Weierstrass origin on \(X\), and set \(z=[D_{y_0}-A w]\). The class map is
\[
[D_y-Aw]=\beta([y-y_0])+z.
\]
Taking the norm of the pulled-back canonical divisor on \(Y\), using étaleness of both legs, gives
\[
2b z+\beta([K_Y-2b\,y_0])=0,
\]
since \(\pi_*h^*[K_Y]=b[K_X]=2bA[w]\). Thus \((Q^u-1)2b z=0\). There is no nonzero geometric five-primary torsion on the supersingular \(JX\), so \((Q^u-1)M z=0\). Because \(Q^u\equiv1\bmod M\), its \(M\)-th power is one modulo \(M(Q^u-1)\) by the geometric series formula. This proves that \(z\) and the class map descend to \(\mathbf F_{5^{2uMn}}\). Uniqueness of the generic fibre divisor gives descent of the joint curve and its normalization, which retains both maps. Take \(c=uM\).

## Bounding a hypothetical solvable complement

For prime \(A>b\), a solvable geometric monodromy of \(h\) would be \(C_A\rtimes H\) in the affine group on \(A\) letters. Arithmetic monodromy normalizes the characteristic subgroup \(C_A\), so acts inside the affine group. Its conjugation on the quotient \(H\) is trivial. Thus the prime-to-five part of the cyclic quotient \(H\) is a quotient of the Frobenius coinvariants of the prime-to-five geometric abelian fundamental group of \(Y\) over \(\mathbf F_{5^{2cn}}\). Its order divides \(\#JY(\mathbf F_{5^{2cn}})\) by the Jacobian Tate module description. Also \(|H|\mid A-1=5(5^{n-1}-1)/2\), so
\[
|H|\ \le\ 5\gcd\!\big(5^{n-1}-1,\ \#JY(\mathbf F_{5^{2cn}})\big).
\]

Put \(L_n=5^{n-1}-1\), and let \(\alpha_i\) be the Frobenius eigenvalues of \(Y\) over \(\mathbf F_{5^{2u}}\) in a fixed number field \(K\). The rational integer \(\#JY(\mathbf F_{5^{2cn}})\) is \(\prod_i(1-\alpha_i^{Mn})\). For an eigenvalue multiplicatively dependent with five, the Weil absolute value gives \(\alpha_i/5^u\) a root of unity, so it comes from the supersingular part and \(\alpha_i=5^u\) by our field choice. Its gcd with \(L_n\) is bounded by \(5^{uM}-1\), since \(\gcd(n-1,uMn)=\gcd(n-1,uM)\).

For each other eigenvalue, the logarithmic norm of the ideal \((L_n,1-\alpha_i^{Mn})\) in \(\mathcal O_K\) is \(o(n)\). Indeed \((5^n,\alpha_i^{Mn})\) is a sequence of \(S\)-unit pairs, and the shifted gcd estimate of Corvaja and Zannier applies with shifts \(5,1\), using \(5^n-5=5L_n\). The finite union of exceptional translates meets the sequence only finitely often. On each translate the points satisfy a fixed nontrivial monomial equation, and multiplicative independence makes its value on the sequence injective. The height bound is \(O(n)\), so the arbitrary epsilon in the estimate gives \(o(n)\). [Corvaja and Zannier, Proposition 3](https://arxiv.org/abs/math/0311030)

At every prime of \(\mathcal O_K\), the minimum of the valuation of \(L_n\) and that of the product is at most the sum of the corresponding minima for its factors. Taking ideal norms therefore gives
\[
\gcd\!\big(L_n,\#JY(\mathbf F_{5^{2cn}})\big)=\exp(o(n)).
\]
The geometric Galois closure of \(h\) is an actual finite étale level over \(X\) of degree \(b|H|\). Since \(A\nmid b\), the general-target case of the [large-endpoint field bound](../../Theorems/quotient_geometry/low_degree_etale_levels_bound_the_number_of_roquette_fields.md) requires \(4(b|H|)^2>Q\). This contradicts \(|H|=\exp(o(n))\) for sufficiently large \(n\).

For a fixed finite family take a common multiple of the field constants and the maximum of the thresholds. For the intermediate-step application, the set of connected finite étale covers of bounded degree of each fixed target is finite up to isomorphism, by finite generation of its geometric étale fundamental group. Apply the result to the given two legs with that intermediate cover as \(Y\).
