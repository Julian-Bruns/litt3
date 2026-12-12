# Finite choices of principal parts and their prime-field affine span

Let \(X\) be a smooth projective connected curve of genus at least two over an algebraically closed field \(k\) of characteristic \(p>0\). At each point \(P\) of a finite set give a nonempty finite list \(S_P\) of allowed principal parts, possibly vectors of principal parts. Write brackets for their boundary classes in \(H^1(\mathcal O)^m\), with \(m\) the number of coordinates. Fix a target class \(v\) in that space.

On some connected finite étale level, can one choose one member of \(S_P\) **on each sheet over \(P\)** so that the sum of their classes equals the pullback of \(v\)?

The answer is unchanged on replacing each list by its **affine span over \(\mathbf F_p\)**. In particular it suffices to attain the nilpotent projection of \(v\) on the original curve by these enlarged choices. This sufficient test is also necessary if the only preliminary change allowed is a prime-to-\(p\) cover with ordinary Prym, with the final cover used only to kill a Frobenius-stable error.

More precisely, if the enlarged choices work modulo the stable part, then on a cyclic étale cover of any sufficiently large prime degree with ordinary Prym the original choices work modulo the stable part. A final elementary abelian étale \(p\)-cover suffices for equality. The same assertion applies to any fixed tuple of additive expressions in the principal parts by taking the list of their **joint** values.

## Root choices for a primitive

Let \(\omega\) be a regular exact differential and use the [primitive class](pure_power_poles_for_primitives_on_an_etale_tower.md) \(\xi_\omega\). At each marked \(P\) prescribe a principal part \(T_P\). For \(n>1\) prime to \(p\), write \(k_n=\mathbf F_p(\mu_n)\).

On some connected finite étale level one can achieve
\[
        df=\omega,\qquad
        \operatorname{pp}_Q(f)=(a_Q T_P)^{p^e},
        \qquad a_Q\in\mu_n,\quad Q\mid P,
\]
with no other poles, **if and only if** on some level one can solve
\[
 F^{e-1}\left(\sum_{Q\mid P,\ P\ {\rm marked}}
                      [a_Q T_P]\right)_{\rm nil}=\xi_\omega,
 \qquad a_Q\in k_n .
\]
Here \(e\ge1\). In the second test one may use zero coefficients, even on entire fibres. The passage back to nonzero roots can change the level. This argument concerns ordinary function principal parts. It does not remove the root restrictions for classes in negative lines.

[Proof](../../Proofs/cartier_and_spin/finite_choices_of_principal_parts_and_their_prime_field_affine_span.md)
