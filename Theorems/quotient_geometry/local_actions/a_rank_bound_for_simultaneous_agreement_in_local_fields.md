# A rank bound for simultaneous agreement in local fields

Let \(K=k((t))\), \(k\) algebraically closed, and let \(F_i\subset K\) be a nonempty finite list of complete subfields containing \(k\), with \(K/F_i\) finite separable. Write \(H=\bigcap_i F_i\). Take a finite-dimensional \(K\)-space \(V\) of dimension \(r\) with lattice \(\Lambda\) over \(k[[t]]\). For each \(i\) take an \(F_i\)-space \(W_i\subset V\) with \(K\otimes_{F_i}W_i\to V\) injective. For \(N\ge1\) set
\[
  U_N=\bigcap_i\operatorname{image}
            \big(W_i\cap\Lambda\longrightarrow\Lambda/t^N\Lambda\big).
\]
Then
\[
   \lim_{N\to\infty}\frac{\dim_k U_N}{N}
       =\begin{cases}
           \dim_H(\bigcap_i W_i)/[K:H] & H\ne k,\\
           0 & H=k .
         \end{cases}
\]
In the first case the error in dimension is bounded. In particular for scalar functions the limiting fraction is the reciprocal of the degree of the largest common local subfield, with \(1/\infty=0\).

## A finite bound from substitutions

Suppose a space \(U\subset(k[[t]]/t^N)^r\) has \(m\) transport rules to one common extension disc. More precisely, for distinct isometric embeddings \(\sigma_i:K\to L\) over \(k\) into a finite extension containing \(K\), suppose
\[
                    \sigma_i(v)=M_i v\pmod{\operatorname{ord}\ge N-c}
                        \qquad(v\in U)
\]
where \(M_i\in\mathrm{GL}_r(L)\), using any fixed lifts of the vectors. Measure order with \(t\) of order one. Take \(c\ge0\) bounding also the pole orders of \(M_i,M_i^{-1}\). Put
\[
                  B=\max_i\sum_{j\ne i}
                    \operatorname{ord}(\sigma_i(t)-\sigma_j(t)).
\]
Then \(\dim_k U\le rN/m+r\lceil B+2c\rceil\).

The same estimate applies when the left sides use a second vector of jets depending linearly on \(v\), in the sense detailed in the [proof](../../../Proofs/quotient_geometry/local_actions/a_rank_bound_for_simultaneous_agreement_in_local_fields.md). This gives a [uniform test for global cores](../the_core_degree_from_ranks_of_compatible_jets_at_any_point.md) including correspondences with finite point orbits.
