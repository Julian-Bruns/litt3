# Factoring a common cover through the Abel image of a fibre

Let \(X\xleftarrow{\pi}W\xrightarrow{h}C\) be a common cover of smooth projective curves over an algebraically closed field, of degrees \(r,d\), with \(g(C)\ge2\). Set \(B_x=h_*\pi^*[x]\) and \(\beta=h_*\pi^*:JX\to JC\).

## The incidence construction

Suppose the generic \(B_x\) is reduced and \(h^0(C,\mathcal O(B_x))=1\) generically. Let \(T\) normalize the image of \(x\mapsto[B_x]\) in \(\operatorname{Pic}^r(C)\). Put \(e=\deg(X\to T)\). Then
\[
\begin{array}{ccc}
 W &\xrightarrow{\ e\ }& D\\
 \downarrow r&&\downarrow r\\
 X&\xrightarrow{\ e\ }&T
\end{array}
\qquad D\xrightarrow{\,d/e\,} C
\]
is a normalized fibre square, with \(h\) the displayed composite through \(D\). Both \(W\to D\) and \(D\to C\) are finite étale. The maps \(X,D\to T\) are separating, and are coarse maps of étale atlases of one effective orbifold over \(T\). In particular all their completed extensions over each point are **Galois and identical over the base**. Every local degree divides \(\gcd(e,r)\), so for coprime \(d,r\) they too are étale. Moreover
\[
             1\le g(T)\le 1+\frac{d(g(C)-1)}{re}.
\]
The lower equality holds precisely when \(\dim\operatorname{im}\beta=1\).

## Degree two

For \(r=2\), write \(\sigma\) for the deck involution. If \(h\sigma=h\), then \(h\) descends to an étale map \(X\to C\) of degree \(d/2\). If \(\beta=0\), then \(C\) is hyperelliptic and \(h\sigma=\iota_C h\). If \(X\) is also hyperelliptic this forces \(g(C)=2\). In all remaining cases the incidence construction applies.

Now take \(r=g(C)=2\) in characteristic five with \(X=R_Q\), \(Q=5^j\), \(4\mid j\). The descended case and the rank-one mixed norm are impossible. If \(JC\) is nonsupersingular, the norm is zero and the [branch-subset obstruction](odd_prym_degree_forces_two_surface_quotients.md) applies. In the nonzero case \(JC\) is supersingular and \(g(T)\) is a positive multiple of \(2^{v_2(j)}\). In particular \(e=1,2\) or \(e>\sqrt Q/2\). If additionally \((Q-3)/2\) is prime, the only possible \(e\) are one and two. For \(e=2\), both \(X\to T\) and \(D\to T\) are degree 2 approximate covers (not unramified) with the same two branch values. In that case \(W\to X\) is pulled back from a degree 2 cover of \(T\).

[Proof by marking one point of the generic divisor](../../Proofs/monodromy/abel_images_factor_degree_two_spans.md)
