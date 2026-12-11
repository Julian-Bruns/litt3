# Abel images factor degree-two spans

Let \(X\xleftarrow{\pi}W\xrightarrow{h}C\) be a connected finite étale span over an algebraically closed field, with \(\deg\pi=2\), \(g(C)=2\), and deck involution \(\sigma\) over \(X\). Write \(d=\deg h\) and \(\beta=h_*\pi^*:JX\to JC\).

If \(h\sigma=h\), then \(h\) descends to an étale map \(X\to C\) of degree \(d/2\). If \(\beta=0\), then \(h\sigma=\iota_C h\). In the remaining case let \(T\) normalize the image of the Abel sum \(x\mapsto[h_*\pi^*x-2c_0]\) in \(JC\), using a Weierstrass origin \(c_0\) on \(C\). Put \(e=\deg(X\to T)\). There is a commutative square of double covers
\[
\begin{array}{ccc}
W &\longrightarrow&D\\
\downarrow\pi&&\downarrow\\
X&\longrightarrow&T ,
\end{array}
\qquad D\xrightarrow{\,d/e\,} C
\]
with \(h\) the displayed composite through \(D\). The map \(W\to D\) is finite étale of degree \(e\), and \(D\to C\) is finite étale. In particular \(e\mid d\) and \(1\le g(T)\le 1+d/(2e)\). When \(\dim\operatorname{im}\beta=1\), the curve \(T\) is elliptic.

Now work in characteristic five with \(X=R_Q\), \(Q=5^j\), \(4\mid j\). The descended case and the rank-one mixed norm are impossible. If \(JC\) is nonsupersingular, the norm is zero and the [branch-subset obstruction](../jacobians/odd_prym_degree_forces_two_surface_quotients.md) applies. In the nonzero case \(JC\) is supersingular and \(g(T)\ge 2^{v_2(j)}\). If additionally \((Q-3)/2\) is prime, the only possible \(e\) are one and two. For \(e=2\), both \(X\to T\) and \(D\to T\) are double covers with the same two branch values.

[Proof by ordering the moving degree-two divisor](../../Proofs/quotient_geometry/abel_images_factor_degree_two_spans.md)
