# Cohomology of all finite character twists at finitely many primes

Let \(X/k\) be a smooth projective connected curve of genus \(g\ge2\) over an algebraically closed field of characteristic \(p>0\). Put \(\Pi=\pi_1(X)\), \(b=g-1\), \(J=\operatorname{Pic}^0(X)\). Identify continuous \(k^\times\)-characters of \(\Pi\) with the prime-to-\(p\) torsion in \(J\) by their descended lines. Let \(V\ne0\) be a continuous representation on a discrete \(k\)-space of finite dimension \(n\). Write
\[
 h_V^i(\chi)=\dim_k H^i_{\rm cont}(\Pi,V\otimes\chi),\qquad
 e_V(\chi)=h_V^1(\chi)-h_V^0(\chi).
\]

**Finite description.** Fix a nonempty finite set \(S\) of primes away from \(p\). On \(\Gamma=J[S^\infty]\) the functions \(h_V^0,h_V^1,e_V\) are integer linear combinations of indicators of finitely many translates of abelian subvarieties by points of \(\Gamma\), allowing points. The description is effective over \(\overline{\mathbf F}_p\) from equations for the curve and finite descent data for the representation.

**Size of the exceptional sets.** For \(1\le t\le bn\) the points of \(\Gamma\) with \(e_V<t\) form the intersection with \(\Gamma\) of a finite union of such translates, each of dimension at most \(t-1\). In particular \(H^1(\Pi,V\otimes\chi)\ne0\) except possibly at finitely many points of \(\Gamma\). For \(N\) supported on \(S\) there are at most \(C_{X,V,S,t}N^{2(t-1)}\) exceptional points of order dividing \(N\).

**An integer attached to every direction.** On any translate \(T+B\) by a prime-to-\(p\) point of an abelian subvariety of dimension \(d>0\), set
\[
 r_V(T+B)=\max_{\chi\in(T+B)[p']}\ e_V(\chi),
\]
where the maximum ranges over the prime-to-\(p\) torsion points of the translate. Then
\[
 \min\{d,bn\}\le r_V(T+B)\le bn.
\]
If \(T\in\Gamma\), then \(h_V^1=e_V=r_V(T+B)\) on its \(\Gamma\)-points off finitely many proper subtranslates. The integer is additive in short exact sequences of representations. For each integer \(t\) there is a finite list of abelian subvarieties, independent of \(S\), such that \(r_V(B)<t\) exactly when \(B\) lies in one on the list.

For coefficients defined over \(\mathbf F_{p^s}\), enlarge \(s\) to fix \(T\) under multiplication by \(p^s\). Then \(r_V(T+B)\) is the generic rank of just **one** pullback
\[
 F^{sbn*}:H^1(X,E_V\otimes L)\longrightarrow
 H^1(X,E_V\otimes L^{p^{sbn}})
\]
for general \(L\in T+B\), using the absolute Frobenius and its given periodicity on the descended bundle \(E_V\).

[Proof](../../Proofs/jacobians/cohomology_of_all_finite_character_twists_at_finitely_many_primes.md) · [Growth on abelian towers](p_rank_growth_in_every_abelian_tower_away_from_the_characteristic.md)
