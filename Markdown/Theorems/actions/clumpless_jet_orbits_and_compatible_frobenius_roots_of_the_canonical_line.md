# Canonical jet quotients and Frobenius roots

Let \(B\) be a nonempty smooth curve of finite type over an algebraically closed field \(k\) of characteristic \(p>0\). Here \(B\) may be disconnected or nonproper. Let \(\mathcal R\) be any family of pairs of étale maps \(s,t:U\rightrightarrows B\). Transport in both directions, lifting through a chosen point of one leg and projecting along the other. Assume

**Every orbit of nonzero tangent vectors is Zariski dense in \(T_B^\times\).**

Equivalently, every point orbit is dense in \(B\) and \(\omega=\Omega^1_{B/k}\) has infinite order in \(\operatorname{Pic}_{\mathcal R}(B)\). This is the group of isomorphism classes of line bundles with specified identifications \(s^*L\simeq t^*L\) along every pair. For \(\omega\) use the identifications from étaleness.

Write \(P_n\) for the space of parametrizations \(e:\operatorname{Spec}k[z]/(z^{n+1})\to B\) with invertible linear term, based at \(e(0)\), also in families. Precomposition gives a right action of the centred substitutions \(G_n\). Use reduced orbit closures.

## Canonical quotient

For each \(n\ge1\) there is a **unique orbit closure \(Z_n\) stable under all scalars**. These form a compatible tower of Zariski locally trivial reductions of \(P_n\) to smooth closed subgroups \(H_n\subset G_n\) containing the scalars. We have \(Z_1=P_1\). Each projection \(H_n\to H_{n-1}\), \(n>1\), is an isomorphism or has full additive kernel. In the second case call \(n\) **free**. Then \(H_n\) and \(Z_n\) are the full inverse images of \(H_{n-1}\) and \(Z_{n-1}\). Write \(\mathcal F\) for the set of free degrees.

Put \(\mathcal J_n=\{2,\ldots,n\}\setminus\mathcal F\). The multiplier and the free coefficients give \(H_n\simeq\mathbf G_m\times\mathbf A^{|\mathcal F\cap[2,n]|}\) as varieties. There is a global isomorphism over \(B\)
\[
 Z_n\times\mathbf A^{\mathcal J_n}\longrightarrow P_n,\qquad
 (e,r)\longmapsto e\circ\left(z+\sum_{j\in \mathcal J_n}r_jz^j\right).
\]
Transport fixes \(r\). The fibres at fixed \(r\) are exactly the orbit closures, all right translates of \(Z_n\). The coordinates \(R_j(e,r)=r_j\) are compatible with truncation and
\[
 \Gamma(P_n,\mathcal O)^{\mathcal R}=k[R_j:j\in \mathcal J_n],
 \qquad \operatorname{wt}(R_j)=j-1
\]
under right scaling. Every transport-invariant rational map from \(P_n\) to a separated variety factors rationally through \(r\). One formal change of any starting parameter puts all its truncations in this tower.

For a closed subgroup \(J\subset G_n\) containing the scalars, a compatible reduction to \(J\) exists precisely when \(H_n\subset J\). It is then unique, obtained by extension from \(Z_n\).

## Moving centres

Over any test ring, if \(b\) is nilpotent and \((z+b)^{\ell+1}=0\bmod z^{i+1}\), then \(e\in Z_\ell\) gives \(e(z+b)\in Z_i\).

Let \(q=p^a>1\) and \(F^a:B\to B^{(a)}\) be relative Frobenius. The same \(Z_{q-1}\) over the twist reduces the algebra frame torsor of \(F^a_*\mathcal O_B\) to the group scheme
\[
 K_q=\{b+f(z): b^q=0,\ f\in H_{q-1}\}.
\]
For either reduction, compatible subbundles and morphisms of associated bundles correspond exactly to subspaces and linear maps invariant under the **whole group scheme**.

All these orbit closures commute with finite étale surjective changes of the vertices when one keeps **all components** of every pulled-back pair. The canonical reductions pull back and the groups, free degrees and height are unchanged.

## Frobenius height

Put \(h=\sup\{a\ge0:[\omega]\in p^a\operatorname{Pic}_{\mathcal R}(B)\}\) and \(H_\infty=\varprojlim H_n(k)\). With \(\min\varnothing=p^\infty=\infty\),
\[
 D:=\min\{m>0:[z^m]f'\ne0\text{ for some }f\in H_\infty\}=p^h.
\]
If \(h<\infty\), every derivative lies in \(k[[z^D]]\). Otherwise all derivatives are constant. For every integer \(d\) and \(a\ge0\), there is a compatible line \(L\) on \(B^{(a)}\) with a compatible isomorphism
\[
 (F^a)^*L\simeq\omega^{\otimes d}
 \qquad\text{if and only if}\qquad a\le h+v_p(d),
\]
where \(v_p(0)=\infty\). Such a root with its isomorphism is unique up to unique isomorphism. In particular \(\operatorname{Pic}_{\mathcal R}(B)\) has no \(p\)-primary torsion. A compatible rational affine connection exists exactly when \(h>0\), and is then regular and unique. In characteristic two \(h\ge1\).

## Free degrees and ranks

If \(n\) is free and \(2\le i<n\) with \(\binom ni\ne0\bmod p\), then \(i\) is free. If \(i,j\) are free and \(p\nmid i-j\), then \(i+j-1\) is free.

In odd characteristic the following formula recovers the height from the dimension jumps.
\[
 p^h=\min\{n-1:n\ge2,\ p\nmid n,\ \dim Z_n>\dim Z_{n-1}\}.
\]
More generally, for \(1<D<\infty\), degree \(D\) is free. Except when \(p=D=2\) and \(H_3\) consists of the fractional linear third jets fixing zero, degree \(D+1\) and every positive multiple of \(D\) are free as well. In every case the smallest nonzero compatible subbundle of \(F^a_*(\omega^{\otimes d})\), \(a>0\), is given in the algebra frames by the monomial space spanned by \(f'(z)^d\bmod z^{p^a}\) for \(f\in H_{p^a-1}(k)\). When \(1<D<\infty\) and \(D+1\) is free, the smallest nonzero compatible subbundle of \(F^a_*(\omega^{\otimes d})\) has rank
\[
 p^{\max(0,a-h-v_p(d))}.
\]

## Projective spans

The hypothesis holds for any [clumpless finite étale span](../../Definitions/correspondences.md) \(X\leftarrow C\to Y\) of smooth projective connected curves. Take \(B=X\sqcup Y\) and the given pair from \(C\). In particular the root comparison is on \(C^{(a)}\). More generally it holds for a finite connected diagram of finite étale spans with no finite point orbit and at least one projective vertex of genus different from one. In these cases \(h<\infty\) and \(D\mid 2g(V)-2\) at every projective vertex \(V\).

[Proof](../../Proofs/actions/clumpless_jet_orbits_and_compatible_frobenius_roots_of_the_canonical_line.md)
