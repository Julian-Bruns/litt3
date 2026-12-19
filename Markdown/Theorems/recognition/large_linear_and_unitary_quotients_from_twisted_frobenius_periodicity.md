# Large linear and unitary quotients from twisted Frobenius periodicity

Let \(X/\overline{\mathbf F}_p\) be a smooth projective connected curve of genus at least two with model over \(\mathbf F_q\). Write \(\Pi=\pi_1(X)\). Fix **any** \(n\ge2\). On bundles write \(V\) for pullback by the relative \(q\)-Frobenius using the model, \(\sigma\) for the action of the \(q\)-power field automorphism, and \(\Phi_{p^a}\) for absolute Frobenius pullback of exponent \(a\). Thus \(\Phi_q=\sigma V\).

For every \(L\in\operatorname{Pic}^0(X)[n]\), every nonempty open in the stable rank \(n\) moduli of trivial determinant and every sufficiently large \(r\), there is an \(E\) in the open satisfying
\[
                         V(E)\simeq \sigma^r E\otimes L.
\]
It comes from an étale representation \(\rho:\Pi\to\mathrm{SL}_n(\overline{\mathbf F}_p)\). After conjugation its image contains \(C=\mathrm{SL}_n(\mathbf F_t)\) or \(\mathrm{SU}_n(t)\) for a power \(t\) of \(p\), and is contained in the normalizer of \(C\). One may require \(t\) larger than any prescribed bound. The projective image lies between the corresponding simple group \(S\) and \(\mathrm{PGL}_n(\mathbf F_t)\) or \(\mathrm{PGU}_n(t)\).

* More generally, on one dense open, failure of stability of \(E\) on **any** finite étale cover forces the monodromy of its Galois closure to have one of the indicated large simple groups \(S\) as a composition factor. In particular on this open \(E\) stays stable on all covers with solvable Galois closure, simultaneously. Here the open depends on the lower bound on \(t\).
* If \(\gcd(n,q-1)=1\), one obtains **surjections onto \(C\)** by taking \(L=1\) and \(r+1\) divisible by the order of \(\sigma\) on the geometric \(n\)-torsion. Thus every such curve has these quotients in arbitrarily high ranks, and in each allowed rank over arbitrarily large fields. This choice alone does not distinguish the two types.
* If \(\sigma\) fixes all \(n\)-torsion and \(q\equiv1\bmod n\), any \(\mathbf F_q\)-automorphism \(d\) of the curve preserving the kernel of \(\mathbf P\rho\) satisfies \(d^*L=L^{\pm p^a}\) for some \(a\ge0\). This distinguishes conjugate kernels in [wreath extensions](wreath_quotients_detect_normal_subgroups_of_geometric_deck_groups.md).

## Choosing the linear type

Let \(\epsilon=1\) for the linear group and \(-1\) for the unitary group. In the finite group
\[
             D_r=\operatorname{Pic}^0(X)[n]/(V-\sigma^r)\operatorname{Pic}^0(X)[n]
\]
of geometric points, the class of \(L\) has order dividing \(t-\epsilon\). The automorphism restriction above always holds for the **class** of \(L\) in \(D_r\).

In particular, enlarge the field of definition to trivialize the \(n\)-torsion action and arrange \(q\equiv1\bmod n\) for \(n\) prime to \(p\). Choosing \(L\) of order \(n\) forces \(t\equiv\epsilon\bmod n\). If \(n>2\) and \(-1\) is not a power of \(p\) modulo \(n\), this forces the **linear** group. Such prime ranks are unbounded. Here containment of \(C\) is asserted, with equality on the image of the closed commutator subgroup.

[Proof](../../Proofs/recognition/large_linear_and_unitary_quotients_from_twisted_frobenius_periodicity.md)
