# Proof by Euler-product congruence and cyclotomic degree

An arithmetic Frobenius period \(r\) of a geometric character allows extension to a rank-one finite-order local system over \(\mathbf F_{q^r}\). One can split the arithmetic fundamental group over the procyclic constant-field group and send its generator to one. Changing this choice multiplies its Frobenius eigenvalues by a root of unity and preserves geometric supersingularity. For a character of order \(\ell^n m\), with \((m,\ell)=1\), extend the prime-to-\(\ell\) part using the same splitting.

For \(K=\mathbf Q(\zeta_{\ell^n m})\), the Euler product of the full character has coefficients in \(\mathcal O_K\) as a formal power series. As the geometric character is nontrivial, the cohomology in degrees zero and two vanishes. The trace formula identifies the Euler product with the reciprocal Frobenius polynomial of its \(H^1\), of degree \(d=2g-2\). Reduction at a prime above \(\ell\) kills the \(\ell\)-primary roots of unity and preserves the prime-to-\(\ell\) character. Thus the Euler product reduces coefficient by coefficient to the one for the residual character. When \(m>1\), the latter is the reduction of the corresponding \(H^1\)-polynomial of the prime-to-\(\ell\) part. When \(m=1\), it is the zeta function of \(X/\mathbf F_{q^r}\), with reciprocal denominator \((1-T)(1-q^r T)\). This proves the claimed residual quotient formula, without dividing trace identities by integers that might vanish modulo \(\ell\).

Suppose \(\alpha\) is a supersingular eigenvalue on the character space. Then \(\alpha^2/q^r\) is a root of unity, of order \(c\), by the geometric supersingular isogeny classification. It belongs to \(K(\alpha)\), an extension of \(K\) of degree at most \(d\). If \(u\) is the prime-to-\(\ell\) part of \(c\), the cyclotomic degree formula gives
\[
\frac{\varphi(\operatorname{lcm}(m,u))}{\varphi(m)}
\le
\frac{\varphi(\operatorname{lcm}(\ell^n m,c))}{\varphi(\ell^n m)}
\le d .
\]
In the residue field \(\alpha^2/q^r\) has order exactly \(u\). Every such eigenvalue therefore reduces to a root meeting the displayed order condition. The reductions are counted with multiplicity since the original and residual polynomials are monic with unit determinants at \(\ell\).

## Removing the dependence on the \(\ell\)-exponent

For \(m=1\), the geometric character group of \(\ell\)-power order is the torsion of the dual étale Tate module of \(JX\) with constant coefficients \(\mathbf Q_\ell/\mathbf Z_\ell\). The arithmetic action is dual to the action of the \(q\)-power Frobenius on \(T_\ell JX\). Taking an inverse on the eigenvalues, if required by the convention for the dual action, preserves both their orders and the associated primary summands. Coprime factorization of \(P_X\bmod\ell\) gives the primary decomposition of the Tate lattice by Hensel lifting the distinct factors, including their multiplicities.

On the summand of a factor with root order \(L_i\), the action of Frobenius to the power \(L_i\) is unipotent modulo \(\ell\). Its reduction on any finite \(\ell\)-level then has \(\ell\)-power order. Conversely each nonzero character on that summand has a nonzero multiple of order \(\ell\), and its Frobenius period is divisible by \(L_i\) because the semisimple part acts through multiplication by a root of order \(L_i\). It follows that the least arithmetic Frobenius period of \(\chi\) is \(r=r_0\ell^j\) for some \(j\ge0\). Raising the roots of \(P_{X/\mathbf F_{q^{r_0}}}\bmod\ell\) to \(\ell^j\) permutes them with multiplicities. Also \(q^{r}\equiv q^{r_0}\bmod\ell\). Thus the residual quotient and the order test already use \(r_0\).

## Cyclic covers with Frobenius-stable first leg

If a geometric cyclic cover is preserved as a cover by Frobenius, its geometric character subgroup is Frobenius-stable. Frobenius acts on a generator of a cyclic group of order \(\ell^n\) by some scalar in \((\mathbf Z/\ell^n)^\times\). Its nonzero order-\(\ell\) multiple therefore occupies a linear factor of the residual Frobenius polynomial. Every other primary summand has invertible difference from this scalar modulo \(\ell\), and hence at all \(\ell\)-levels. Thus all nontrivial characters are supported in the same linear primary summand.

For the given \(X\), the [point counts](frobenius_orbits_rule_out_tame_theta_torsion.md) give \(P_X=T^4-T^3+3T^2-5T+25\) and ordinarity. Its reduction modulo \(13\) is
\[
(T+7)(T+10)(T^2+8T+5),
\]
with irreducible quadratic factor. The orders of the linear roots \(6,3\) are \(12,3\). For either associated \(r_0\), the two linear roots supply \(1\) and \(5^{r_0}\) after powering, since their product is \(5\bmod13\). The remaining roots are \(a^{r_0}\) for the two roots \(a\) of the quadratic. The normalized quotient \(a^2/5=a-1\) has order \(14\). In fact \(a-1\) satisfies \(u+u^{-1}=3\) and \(u^7=-1\), by the recurrence for \(u^i+u^{-i}\). It is neither \(1\) nor \(-1\). Hence the normalized roots of \(Q_I\) have orders \(7,7\) or \(14,14\), and their totients exceed \(2g-2=2\). The sieve excludes all supersingular eigenvalues in every nontrivial character. Together with ordinarity of \(JX\), the source Jacobian has no geometric supersingular factor. A separating map to \(B\) would make its supersingular Jacobian a quotient, which is impossible.
