# Proof of the eight-point reduction

Put one mark at infinity and translate the finite branch polynomial to remove its degree-six coefficient. This gives
\[
G=x^7+a x^5+b x^4+c x^3+d x^2+e x+f .
\]
Its genus-three Hasse–Witt matrix has rows indexed by powers \(5i-j\) in \(G^2\), for \(1\le i,j\le3\). The last row is \((1,0,2a)\), so the small factor has \(a\)-number at most two.

Use the [old-plane and rank-one criterion](../../../Theorems/quotient_geometry/tame_covers/small_branch_splits_on_roquette_double_covers.md) with \(s=7\). It applies if the trace to the small factor is zero, or if its image is spanned by one nonzero differential \(r(x)\,dx/v\) and the associated \(K\) is squarefree with small discriminant. The rank-one proof uses only the one-dimensional trace of the proposed plane. Here \(\deg r\le2\). If \(K\) were nonsquarefree, Gauss's lemma as in that proof would write \(r G^2=U^2V_0\) with \(U,V_0\) supported in residues zero and one modulo five. At a root of \(G\) the left order is two, three or four, which forces \(U\) to vanish. But \(\deg U\le8\), and no degree seven or eight occurs in its two allowed residue classes. Thus \(K\) is squarefree. The degree of \(rG^2\) is at most sixteen, so each \(c_i\) has degree at most three and the cubic or quadratic discriminant has degree at most twelve. Hence the rank-one criterion excludes every such proposed map.

The remaining matrix rank is one. Equating the first two rows to multiples of the last yields
\[
\begin{gathered}
 e=-ac-b^2/2,\qquad f=ad+2a^2b-bc,\\
 b(2a^2c-c^2-bd/2)=0,\qquad
 b(-2cd+2abc+2a^3b-b^3)=0 .
\end{gathered}
\]
The replay enumerates these equations over \(\mathbf F_{125}\) and checks splitting by evaluations at the field elements. In the case \(b=0\) one needs \(ac\ne0\) by squarefreeness, and for fixed \(a,c\) each possible root determines \(d\) as long as \(x^2+a\ne0\). There is no root with \(x^2+a=0\), since the equation then reduces to \(-2acx=0\). For \(b\ne0\) the first factored equation determines \(d\). There are exactly \(496\) split centered septimals with distinct roots, all with \(b=0\). The branch set of the displayed representative has stabilizer of order two by a three-point test. Its \(\operatorname{PGL}_2(\mathbf F_{125})\)-orbit thus has \(496\) centered representatives with infinity in the branch set, accounting for the whole census. The rank-one argument leaves only rank-two trace on this orbit.

## The last orbit

For the displayed \(Y\), direct quadratic-character counts over \(\mathbf F_5,\mathbf F_{25},\mathbf F_{125}\) give \(6,26,156\) points, respectively. Newton identities and reciprocal symmetry give \(T^6+10T^3+125\). Its \(5\)-adic Newton polygon has slopes \(1/3\) and \(2/3\), each with multiplicity three. The counts and polynomial are checked by the external replay.

On the same biquadratic source write \(\pi:V\to Y\) for the quadratic projection, and suppose \(h:V\to B\) is finite étale. The homomorphism \(h_*\pi^*:JY\to JB\) induces pullback of differentials \(\operatorname{Tr}_{V/Y} h^*\). Bolza's Jacobian has only slope \(1/2\), as follows from its scalar Frobenius over \(\mathbf F_{25}\). Thus the homomorphism is zero by separation of slopes, which is preserved under finite extension of the field of definition. Since the trace is twice the projection to the invariant differential sector, this is trace rank zero, excluded by the old-plane argument. The map \(V\to R_{125}\) used throughout is the original étale quadratic leg.
