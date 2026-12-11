# Proof bounding the affine complement by the field of definition

Let \(G\) be the geometric monodromy of the leg to \(R_q\). The [field-of-definition theorem](../../../Theorems/curve_arithmetic/frobenius_orders_control_minimal_roquette_spans.md) supplies a model over \(\mathbf F_{Q^{2s}}\), where \(s=1\) or \(s=\operatorname{ord}_A(3)\) by primality of the larger defect. In either case \(s\mid(A-1)/2\), since \(3\equiv5^n\bmod A\) is a square modulo \(A\).

Suppose \(G\) is solvable. A solvable transitive group of prime degree \(A\) is affine, so write \(G=C_A\rtimes H\) with \(H\subset\mathbf F_A^\times\). The subgroup \(C_A\) is characteristic in \(G\) as its unique Sylow \(A\)-subgroup. The arithmetic monodromy normalizes \(G\) and hence \(C_A\), so it too lies in the affine group. Modulo \(C_A\) the arithmetic group is abelian. Therefore arithmetic Frobenius acts trivially on the geometric quotient \(H\).

The quotient \(H\) is prime to five since \(R_q\) has \(5\)-rank zero and \(H\) is cyclic. It is a quotient of the prime-to-five geometric abelian fundamental group of \(R_q\). On that group Frobenius over \(\mathbf F_{Q^{2s}}\) acts by \(Q^s\), as on the Tate modules of the Jacobian. Thus \(|H|\) divides \(Q^s-1\). It also divides \(A-1=5(5^{n-1}-1)/2\). Putting \(b=\gcd(n-1,s)\) gives
\[
|H|\ \mid\ (5^b-1)/2,
\]
since \(b=\gcd(n-1,ns)\) and \(5^{n-1}-1\) and \(5^b-1\) each have \(2\)-adic valuation two.

The smallest prime \(r\) of \(n-1=2^v-1\) is different from five. Indeed \(5\mid 2^v-1\) implies \(4\mid v\) and \(3\mid 2^v-1\). If \(r\mid 5^{n-1}-1\), the order of \(5\bmod r\) would divide both \(n-1\) and \(r-1\), whose greatest common divisor is one by minimality of \(r\). As \(r>2\), this is impossible. Hence \(r\nmid(A-1)/2\), so \(n-1\nmid s\). In particular \(b\le(n-1)/3\) because it is a proper divisor of the odd number \(n-1\).

The geometric Galois closure of the leg to \(R_q\) has degree \(B|H|\) over \(R_Q\). The [large-endpoint field bound](../../../Theorems/quotient_geometry/low_degree_etale_levels_bound_the_number_of_roquette_fields.md) requires that degree to be at least \(Q/20\). Instead
\[
20B|H| < 5^{m+b+1}\le5^n,
\]
where \(m\le n/2,\ b\le(n-1)/3\), and \(n\ge4\). This excludes solvable \(G\).

## Prime \(n-1\)

The classification of transitive groups of prime degree leaves \(G=A_A,S_A\), or a group of projective type, since \(A\ge311\) excludes the exceptional degrees. In the projective case
\[
A=1+r+\cdots+r^{d-1}
\]
for a prime power \(r\) and a prime \(d\). The congruence \(A\equiv11\bmod12\) forces \(r\equiv1\bmod12\), \(r\ge13\), and \(d\ge11\), as in the [prime-step argument](../../../Theorems/quotient_geometry/local_actions/prime_roquette_genus_defects_force_alternating_prime_steps.md). The order of \(r\bmod A\) is \(d\), so \(d\mid A-1=5(5^{n-1}-1)/2\). Since \(d\ge11\) and \(n-1\) is prime, the order of \(5\bmod d\) is \(n-1\). Hence \(d\ge n\). This gives \(A>r^{d-1}\ge13^{n-1}>5^n/2\), impossible.

Thus \(G\) is alternating or symmetric.
