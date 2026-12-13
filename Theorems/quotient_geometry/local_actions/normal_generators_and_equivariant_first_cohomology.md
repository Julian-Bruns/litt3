# Normal generators and equivariant first cohomology

Let \(K\ne1\) be closed normal in a profinite group \(P\), with quotient \(H\). Write \(\nu_P(K)\) for the least size of a finite set generating \(K\) as a closed normal subgroup of \(P\), or \(\infty\) if none exists. Put \(\nu_P(1)=0\).

For every prime \(r\) take the simple continuous finite-dimensional discrete \(H\)-modules \(V\) over \(\overline{\mathbf F}_r\), inflated to \(P\). Then
\[
 \nu_P(K)=\max\left(1,\left\lceil
            \sup_{r,V}
            \frac{\dim(H^1(K,\overline{\mathbf F}_r)\otimes V)^H}
                 {\dim V}
            \right\rceil\right).
\]
The same formula uses the prime fields alone. If \(P\) is finitely generated the numerator equals
\[
 h^1(P,V)-h^1(H,V)
       +\dim\ker[H^2(H,V)\longrightarrow H^2(P,V)] .
\]
Thus nonabelian minimal normal factors require no additional generators once at least one is being used. For a free profinite group mapping onto \(H\), the formula counts the relators needed for that generating set.

[Proof](../../../Proofs/quotient_geometry/local_actions/normal_generators_and_equivariant_first_cohomology.md)
