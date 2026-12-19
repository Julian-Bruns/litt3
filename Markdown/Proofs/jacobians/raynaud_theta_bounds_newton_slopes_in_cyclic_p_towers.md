# Proof of the Newton slope bound and descent

## The Iwasawa module and the theta order

Put \(R=W(k)[[T]]\) with Frobenius on the Witt coefficients and \(T\) fixed. Use Cais's local–local Dieudonné module \(M\), finite free over \(R\), with semilinear operators \(F,V\) satisfying \(FV=VF=p\). At level \(n\), base change by \((1+T)^{p^n}-1\) gives the local–local Dieudonné module of \(JX_n\). After inverting \(p\) and adjoining the \(p^n\)-th roots of unity, the part new at that level is the sum of the specializations \(T=\zeta-1\) for primitive \(p^n\)-th roots \(\zeta\). Indeed the old part is the invariant subspace for the kernel of \(C_{p^n}\to C_{p^{n-1}}\), by pullback and norm. See [Cais, Theorem B(i)](https://arxiv.org/abs/2207.02283) and [Cais–Lewis, Corollary 2.4](https://arxiv.org/abs/2609.17975).

The module \(M/(FM+VM)\) is killed by \(p\). Its quotient by \(T^{p^n}\) has \(k\)-dimension \(a(X_n)\) by the level comparison and the Dieudonné description of the \(a\)-number. The [theta formula](../../Theorems/jacobians/raynaud_theta_controls_unramified_cyclic_p_towers.md) shows that the dimension is eventually \(e\). Hence \(M/(FM+VM)\) has length \(e\) over \(k[[T]]\).

## A bound after specializing \(T\)

In \(\bar M=M/pM\) put \(U=\operatorname{im}\bar F\) and \(W=\operatorname{im}\bar V\). Their sum has colength \(e\). Over \(k((T))\) this sum is direct, since each image lies in the other's kernel and their dimensions sum to at least \(\dim\bar M\). In particular \(U\oplus W\subset\bar M\) has colength \(e\), and \(\bar F\) and \(\bar V\) are invertible over \(k((T))\) on their respective images. The map \(\bar F\) sends \(\bar M/(U+W)\) onto \(U/\bar F U\), so the latter length \(e_F\) is at most \(e\). The corresponding length \(e_V\) is also at most \(e\).

Choose bases of \(U,W\) over \(k[[T]]\), and lift the combined basis matrix \(L\) to \(R\). Its determinant has order \(e\) modulo \(p\). In these bases mod \(p\), the matrices for \(F\) and \(V\) are block diagonal with one nonzero block each, with determinant orders \(e_F\) and \(e_V\) on those blocks. Choose integral power-series lifts of those two blocks. The identities expressing these block matrices in the basis \(L\) hold modulo \(p\), with Frobenius or inverse Frobenius on \(L\) as appropriate.

At \(T=t=\zeta-1\), normalize valuation by \(v(p)=1\) and set \(s=e/\varphi(p^n)\). If \(s<1/2\), the three lifted determinants have valuations \(s,e_F/\varphi(p^n),e_V/\varphi(p^n)\). Indeed their first coefficients nonzero mod \(p\) contribute the unique term of least valuation, since \(v(t)=1/\varphi(p^n)\). The entries of \(L^{-1}\) have valuations at least \(-s\). The specialized matrix of \(F\) in the basis \(L\) is therefore
\[
 F=\begin{pmatrix}A&B\\ C&D\end{pmatrix}\sigma
\]
where \(B,C,D\) have entries of valuation at least \(1-s\). The same estimate applies to the error in \(A\) relative to the lift of the nonzero block. The entries of \(A\) are integral, its inverse has entries of valuation at least \(-s\), and its determinant retains valuation \(e_F/\varphi(p^n)\). The corresponding description holds with the two blocks exchanged for \(V\).

The graph of a matrix \(H\) from the first block to the second is \(F\)-stable if
\[
 H=(C+D\sigma(H))(A+B\sigma(H))^{-1}.
\]
For matrices with entries of valuation at least \(1-2s>0\), the right hand side preserves that bound and increases the valuation of differences by at least \(1-2s\). This follows from the estimates on \(B,C,D\), the inverse bound \(-s\), and the difference-of-inverses identity. Completeness gives a fixed graph. On it \(F\) has integral matrix \(A+B\sigma(H)\), with inverse entries of valuation at least \(-s\). Consequently its slopes are at least zero, and multiplying its inverse by \(t^e\) makes that matrix integral, giving the upper slope bound \(s\). Applying the argument to \(V\) on the other block gives a complementary \(V\)-stable graph since both graphs reduce to the respective coordinate spaces. This graph is stable under \(F=pV^{-1}\), whose slopes there are at least \(1-s\). This proves the claimed bound on each primitive specialization. Slopes zero and one from the ordinary part already satisfy it.

## A single bound for the target genus

Every nonordinary simple factor of a Jacobian of genus at most \(h\) has a slope in \([1/h,1-1/h]\) for \(h\ge2\). Indeed an interior slope less than one half occurs with multiplicity at least its reduced denominator, as does its dual. Their total is at most \(2h\). The slope one half already lies in the interval.

After stage \(m\) the slope estimate excludes this entire interval from each new Prym. Give weight one to each simple class with a slope in this interval and zero to the others. For \(n>m\) the [mixed target bound](../../Theorems/jacobians/bounded_isogeny_multiplicities_force_curve_quotients_to_descend.md#targets-with-some-positive-weight-factors) gives orbit size at most \(4(h-1)\) under the cyclic group over \(X_m\), or one when all factors have positive weight. A power of \(p\) up to that size costs at most the stated number of further stages.

## Uniformity after prime-to-\(p\) twists

Let \(W\to X\) be a connected abelian étale cover of degree prime to \(p\). Pull the tower for a primitive direction on \(X\) back to \(W\), giving a connected \(\mathbf Z_p\)-tower. The prime-to-\(p\) group acts on its Iwasawa module \(M\), commuting with \(F,V\) as semilinear maps. Split \(M=\bigoplus_\chi M_\chi\) by its character idempotents over \(W(k)\). These summands are free, and \(F,V\) permute the characters by \(p\)-th powering and its inverse.

At level \(n\), the Cartier kernel on each \(\chi\)-space is computed on \(X^{(1)}\) using \(\mathcal B\) tensored with the prime-to-\(p\) character line from \(W^{(1)}\) and the formal character modulo \(T^{p^n}\). This uses the projection formula and the commutativity of the étale fibre product with the Frobenius twist. The theta calculation therefore bounds the eventual dimension of each such kernel by \(E\). The module \(M/(FM+VM)\) modulo \(T^{p^n}\) is dual to this Cartier kernel, using the Dieudonné pairing between \(F\) and \(V\); duality only inverts the deck characters. It follows that its \(\chi\)-part over \(k[[T]]\) has finite length \(e_\chi\le E\).

Use the preceding graph argument with the bases of \(U=\operatorname{im}\bar F\) and \(W'=\operatorname{im}\bar V\) chosen character by character. The basis change \(L\) has determinant order \(e_\chi\) on each block. Also \(\bar F\) maps \(\bar M_\chi/(U_\chi+W'_\chi)\) onto \(U_{\chi^p}/\bar F U_\chi\), bounding the determinant order of the nonzero \(F\)-block by \(e_\chi\). The corresponding estimate holds for \(V\). In the combined graph argument, put \(s=E/\varphi(p^n)\). Each inverse bound is still \(-s\), since the invertible parts are block permutations with inverse estimates on each block. Thus the same slope intervals hold independently of the size of the character set.

## Passing from cyclic characters to abelian covers

Let \(Z\to X\) have finite abelian group \(G\). For any character \(\chi\), its exact eigenspace is part of the Jacobian of the quotient by \(\ker\chi\), by pullback and the averaging projector for that kernel. This quotient is cyclic over \(X\), hence the fibre product of a cyclic prime-to-\(p\) cover and a cyclic \(p\)-power cover. If the \(p\)-part of \(\chi\) has order \(p^n\), its eigenspace lies in the new part at that \(p\)-step of the pulled-back tower. Indeed it is nontrivial on the order-\(p\) subgroup cutting out the preceding stage. This argument can be made using rational character projectors, or on \(\ell\)-adic cohomology after extending coefficients.

Choose \(m\) with \(\varphi(p^{m+1})>hE\). By the uniform slope estimate, the Prym of \(Z\to Z/(p^mG_p)\) has weight zero for the same interval. The orbit of the second map under \(p^mG_p\) has order at most \(4(h-1)\). Its stabilizer contains \(p^NG_p\) since the group is abelian. The generator rank of \(G_p\) is at most \(\gamma_X\) by pullback of \(\mathbf F_p\)-characters, proving the degree estimate. For Bolza the whole Jacobian is supersingular and \(m\) alone suffices at \(h=2\).

Finally let \(W=T/P\) in the normal-Sylow case. The map \(H^1_{\mathrm{et}}(X,\mathbf Z/p^n)\to H^1_{\mathrm{et}}(W,\mathbf Z/p^n)\) is injective by trace and the prime-to-\(p\) degree. Both groups have order \(p^{n\gamma_X}\) by the equal \(p\)-ranks, the vanishing of \(H^2_{\mathrm{et}}(-,\mathbf F_p)\), and the coefficient exact sequences. Hence all \(p\)-power characters on \(W\) come from \(X\). The single-character argument applied to \(P\) and the uniform twist bounds over \(X\) give descent of the pulled-back map \(T\to Y\) to \(T/(p^N P)\). The latter quotient carries the action of \(H\), since \(p^N P\) is characteristic in the normal subgroup \(P\). The descended map is \(H\)-invariant by its pullback to \(T\), giving an étale map from \(T/(H\,p^N P)\) to \(Y\). Its map to \(X\) is still étale and has the claimed degree bound.
