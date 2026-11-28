# Differential filtration for varying translation inertia

Version 13.

Let \(q\) be an odd prime power of characteristic \(p\), let \(R_q:y^2=x^q-x\), and let \(G\subset\mathbf F_q\) be an additive subgroup of order \(m>1\). Suppose \(D\to R_q\) is a connected finite étale cover with a lift of \(G\). Put \(C=D/G\), \(S\) the image in \(C\) of the fibre over Roquette infinity, and \(h_P\) the inertia order of \(D/C\) over \(P\in S\).

The filtration of \(\pi_*\omega_D\), for \(\pi:D\to C\), by degree \(j\) in \(x\) over \(k(C)\) has graded piece
\[
 \omega_C\left(\sum_{P\in S}\left\lfloor
 \frac{3(h_P-1)-2(j\bmod h_P)}{h_P}
 \right\rfloor P\right),\qquad 0\le j<m,
\]
under the leading coefficient map. It has an explicit triangular integral frame at every fibre, including split fibres at partially ramified points. If a commuting involution lifts the Roquette hyperelliptic involution and fixes the points of \(S\) on \(C\), the odd filtration on global sections has graded piece \(H^0(C,\omega_C(2S_j))^-\), where
\[
 S_j=\{P\in S:j\bmod h_P\le (h_P-3)/2\}.
\]
Every allowed leading coefficient lifts to an odd regular section.

For an exact regular form, its leading coefficient must itself be exact as a differential on \(C\). Thus the dimension of each graded odd exact space is at most \(a^-(C)+|S_j|\), where \(a^-(C)=\dim(\ker\mathrm{Car}_C)^-\). For trace-zero forms over \(R_q\) the upper bound improves to
\[
 a^-(C)_0+|S_j|-\mathbf1_{\{P\in S_j:h_P=m\}\ne\varnothing},
\]
where \(a^-(C)_0\) is the trace-zero odd Cartier-kernel dimension over \(R_q/G\). These bounds use every partial inertia order separately. The proof also gives the simultaneous Cartier equations in the polynomial basis on \(C\), without assuming any inertia is full.

For the affine level of degree \(5q-4\) at \(q=5^a\), \(a\ge3\) odd, take \(G=\ker\operatorname{Tr}_{\mathbf F_q/\mathbf F_5}\). Then \(C\to R_5\) has \(21\) unramified points and \(q-5\) points of index five over infinity, and its genus and five-rank are \(11q-33\) and \(9q-25\). Its odd relative Prym over \(R_5\) is nonordinary. At \(q=125\), for leading indices \(j\equiv2,3,4\bmod5\), the partial points allow no poles. The double-pole contribution to the trace-zero bound at those indices is \(20\) when \(j\le11\), and zero thereafter.

On this affine model the partial fibres of the full translation quotient \(D\to U=D/\mathbf F_q\) admit one common polynomial frame. In the coordinates \(s,x,Y\) of the model choose \(\gamma^4=1/2\) and write
\[
 w=\gamma s x/Y^2,\qquad v=\sum_{i=0}^{a-1}w^{5^i}-\gamma^{1/5}s .
\]
Above every point of \(U\) over \(s=\infty\), \(w\) has pole order two and \(v\) has five distinct integral residues on the five local branches. The powers \(w^i v^b\), \(0\le i<q/5,\ 0\le b<5\), therefore give a single basis with the same independent pole bounds as the adapted local frames above. Both coordinates are fixed by the tame scalar group.

Put \(h=q/5\). Write an odd regular exact differential as \(\sum_{j=0}^{q-1}\phi_jx^j\), with meromorphic differential coefficients on the ordinary \(U\). In the largest nonzero block \(bh\le j<(b+1)h\), all coefficients with \(j\equiv2,3,4\bmod5\) vanish. The remaining block is determined by its double polar parts. A partial point over \(s=\infty\) allows a pole at \(j=bh+i\) only for \(i\le(h-3)/2\). The full point over \(s=0\) allows a pole only for \(j\le(q-3)/2\). Thus the odd exact space has dimension at most \(q(q/5)+5q-4\); at \(q=125\) this gives \(3746\). In particular no coefficient \(j\ge 4h+(h-1)/2\) occurs. The restriction applies to the top nonzero block at each step of the filtration by these five blocks.

For a trace-zero form over \(R_q\), order zero at the affine fixed point forces \(x\)-degree exactly \(4h+(h-3)/2\). Order two forces degree at least \(4h+(h-5)/2\). Thus on a hypothetical étale Bolza leg of zero mixed Jacobian norm on degree \(621\), the nonvanishing canonical form has \(x\)-degree \(111\), and the canonical form vanishing at the affine point has degree \(110\) or \(111\).

For a tame scalar character \(0\le\chi<2(q-1)\), the affine source's \(H^1(\mathcal O)\) has dimension \(q-5\) if \(\chi\) is even and \((3q-5)/2+\mathbf1_{\chi\ge q}\) if \(\chi\) is odd. Each space is an explicit quotient of a space of dimension \(7q\), obtained from the two integral frames at finite \(s\) and at infinity. All relations use just twelve Laurent coefficients per frame vector. Frobenius and its kernel lifts are computed by rational polynomial reduction in the two defining equations, with no point counting or enumeration of covers.

If the explicit affine level of degree \(5q-4\) has an étale Bolza map, at least one of its six Weierstrass fibres can be shared on that source by at most \((20q^2-32q+16)/(44q-32)\) étale Bolza maps up to target automorphisms. At \(q=125\) integer distance counting gives upper bound \(55\). Among the five fibres missing the affine fixed point at least one can be shared by at most \(135\) maps at \(q=125\).

On each explicit affine level, the first fifteen even coefficients of the canonical forms at the \(q(q-1)\) central fixed points over \(s=1\) suffice to verify the global Bolza Wronskian equation. The jets come from a quadratic Hensel equation in the finite product algebra of these points. The test retains the separate requirement that the forms have no common zero on the entire source.

[Proof](../../../Proofs/quotient_geometry/local_actions/differential_filtration_for_partial_translation_inertia.md).
