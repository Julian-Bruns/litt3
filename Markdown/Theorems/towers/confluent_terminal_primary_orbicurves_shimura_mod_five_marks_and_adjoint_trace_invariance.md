# A terminal orbifold for each prime

Fix a prime \(\ell\). Starting from a smooth projective connected curve \(X\) of genus \(g\ge2\) over an algebraically closed field, repeatedly quotient by cyclic automorphism groups of order \(\ell\), retaining the stabilizers at fixed points. Every maximal chain ends at the same [orbifold](../../Definitions/orbifolds.md) \(M_\ell(X)\) up to isomorphism.

Two such curves have a common finite étale cover with both monodromy groups \(\ell\)-groups **if and only if** their terminal orbifolds agree. Merely requiring both degrees to be powers of \(\ell\) is a different condition.

The degree from \(X\) to any stage is at most \(84(g-1)\) if \(\ell\) differs from the characteristic. If \(\ell\) is the characteristic and \(\gamma\) the \(\ell\)-rank of \(X\), bounds for \(\gamma=0,1,\ge2\) are respectively
\[
        |\operatorname{Aut}X|,\qquad
        \begin{cases}2g-2&\ell=2,\\ g-1&\ell>2,\end{cases}\qquad
        \begin{cases}
           4(\gamma-1)&\ell=2,\\
           \ell(\gamma-1)/(\ell-2)&\ell>2 .
        \end{cases}
\]

[Proof](../../Proofs/towers/confluent_terminal_primary_orbicurves_shimura_mod_five_marks_and_adjoint_trace_invariance.md)
