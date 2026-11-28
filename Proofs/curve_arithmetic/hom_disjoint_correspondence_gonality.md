# The moving fibre divisors

## The degree-e trace family

Finite maps between smooth curves are flat. Their fibre divisors,
including ramified multiplicities, therefore give an algebraic family
$r^*[m]$ of effective degree-e divisors on C. The finite map h induces
a morphism of symmetric powers, so $D_m=h_*r^*[m]$ is an algebraic
family of effective degree-e divisors on X.

For a fixed $m_0\in M(k)$ the Picard class of $D_m-D_{m_0}$ is
the value at $[m-m_0]$ of the homomorphism
\[
h_*r^*:J_M\longrightarrow J_X.
\]
This homomorphism vanishes by hypothesis. Hence all
$D_m$ have one line-bundle class $L\in\operatorname{Pic}^e(X)$.
They lie in the COMPLETE linear system $|L|$; equality of classes,
not merely equality of divisor degree, is the essential input.

This family is nonconstant. If all $D_m$ were one fixed divisor,
its finite support would contain h(C), because every point of C is
in one r-fibre. That contradicts nonconstancy of h.

More strongly, the family has no common basepoint. For any $P\in X(k)$,
the set $h^{-1}(P)$ is finite, as is its image under r. Choose m outside
that image. Then $D_m$ does not contain P. Let V be the linear span
of the sections of L representing the family, each defined up to scalar.
The preceding argument makes V basepoint free and of dimension at least
two. Choose one nonzero section $s_0\in V$. It has finitely many zeros.
An infinite field permits choosing $s_1\in V$ nonzero at all those
zeros, since basepoint freeness makes each forbidden condition a proper
hyperplane. Thus $s_0,s_1$ have no common zero. They define an actual
degree-e morphism $X\to\mathbf P^1$.

If \(|L|\) is itself a pencil, the divisor-valued morphism defines \(f:M\to|L|\). Every \(h(P)\) lies in the divisor indexed by \(r(P)\), hence \(xh=fr\). Comparing degrees gives the formula. For the two low-degree cases, Riemann–Roch in the nonspecial case and Clifford's inequality in the special case give \(h^0(L)\le2\); basepoint freeness and variation give equality.
