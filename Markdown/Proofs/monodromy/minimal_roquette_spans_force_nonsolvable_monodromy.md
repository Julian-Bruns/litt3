# Proof bounding the affine complement by the field of definition

Let \(G\) be the geometric monodromy of the leg to \(R_q\). The [field-of-definition theorem](../../Theorems/monodromy/frobenius_orders_control_minimal_roquette_spans.md) supplies a model over \(\mathbf F_{Q^{2s}}\), where \(s=1\) or \(s=\operatorname{ord}_A(3)\) by primality of the larger defect. In either case \(s\mid(A-1)/2\), since \(3\equiv5^n\bmod A\) is a square modulo \(A\).

Suppose \(G\) is solvable. A solvable transitive group of prime degree \(A\) is affine, so write \(G=C_A\rtimes H\) with \(H\subset\mathbf F_A^\times\). The subgroup \(C_A\) is characteristic in \(G\) as its unique Sylow \(A\)-subgroup. The arithmetic monodromy normalizes \(G\) and hence \(C_A\), so it too lies in the affine group. Modulo \(C_A\) the arithmetic group is abelian. Therefore arithmetic Frobenius acts trivially on the geometric quotient \(H\).

The quotient \(H\) is prime to five since \(R_q\) has \(5\)-rank zero and \(H\) is cyclic. It is a quotient of the prime-to-five geometric abelian fundamental group of \(R_q\). On that group Frobenius over \(\mathbf F_{Q^{2s}}\) acts by \(Q^s\), as on the Tate modules of the Jacobian. Thus \(|H|\) divides \(Q^s-1\). It also divides \(A-1=5(5^{n-1}-1)/2\). Putting \(b=\gcd(n-1,s)\) gives
\[
|H|\ \mid\ (5^b-1)/2,
\]
since \(b=\gcd(n-1,ns)\) and the odd exponents \(n-1\) and \(b\) each give \(2\)-adic valuation two for \(5^{n-1}-1\) and \(5^b-1\).

Let \(r\) be the smallest prime factor of the odd integer \(n-1>1\). If \(r\ne5\), then \(r\nmid 5^{n-1}-1\): otherwise the order of \(5\bmod r\) would divide both \(n-1\) and \(r-1\), whose greatest common divisor is one by minimality of \(r\), impossible since \(r>2\). Hence \(r\nmid(A-1)/2\), so \(r\nmid s\) and \(b\le(n-1)/r\le(n-1)/3\). If \(25\mid n-1\), then \(v_5((A-1)/2)=1<v_5(n-1)\) gives \(b\le(n-1)/5<(n-1)/3\). (For \(n=2^v\), \(5\mid 2^v-1\) implies \(4\mid v\) and hence \(3\mid 2^v-1\), so \(r\ne5\) automatically.)

The geometric Galois closure of the leg to \(R_q\) has degree \(B|H|\) over \(R_Q\). The [large-endpoint field bound](../../Theorems/monodromy/low_degree_etale_levels_bound_the_number_of_roquette_fields.md) requires \(10B|H|\ge Q\). Instead
\[
10B|H| < 5^{m+b+1}/2 < 5^n,
\]
since \(m\le n/2,\ b\le(n-1)/3\), and \(n\ge4\) give \(m+b+1\le n\). This excludes solvable \(G\).

## Prime \(n-1\)

The classification of transitive groups of prime degree leaves \(G=A_A,S_A\), or a group of projective type, since \(A\ge311\) excludes the exceptional degrees \(11,23\). In the projective case
\[
A=1+r+\cdots+r^{d-1}
\]
for a prime power \(r\) and a prime \(d\). Since \(n\) is even, \(5^n\equiv1\bmod24\) and \(A\equiv11\bmod12\). For \(d=2\), \(r=A-1\) is even and divisible by five, impossible; for odd \(d\), reducing modulo \(3\) and \(4\) forces \(r\equiv1\bmod12\), \(r\ge13\), and \(d\equiv11\bmod12\), so \(d\ge11\). The order of \(r\bmod A\) is \(d\), so \(d\mid A-1=5(5^{n-1}-1)/2\). Since \(d\ge11\) and \(n-1\) is prime, the order of \(5\bmod d\) is \(n-1\). Hence \(d\ge n\). This gives \(A>r^{d-1}\ge13^{n-1}>5^n/2\), impossible.

Thus \(G\) is alternating or symmetric.
