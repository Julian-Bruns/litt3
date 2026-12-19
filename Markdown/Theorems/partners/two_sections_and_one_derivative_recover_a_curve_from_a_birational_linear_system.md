# Two sections and one derivative recover a curve

Version 3. On a smooth projective connected curve \(D\) over an algebraically closed field of any characteristic, fix \(L^m\simeq\omega_D^n\) with \(m,n\ge1\). In any basepoint-free subspace of \(H^0(D,L)\) mapping birationally to its image, two sections \(a,b\) from that subspace can be chosen without common zero so that
\[
 x=b/a,\qquad z=(dx)^n/a^m,\qquad k(D)=k(x,z).
\]
One reduced fibre suffices to choose the pair. Put \(e=\deg L,\ c=m+2n\). The pencil \(x\) is separating of degree \(e\). Its equation \(H(x,z)=0\) can be chosen monic in \(z\) of degree \(e\), with every monomial \(x^iz^j\) satisfying \(i+cj\le ce\).

On \(C\) with \(L_C^m\simeq\omega_C^n\), any sections \(A,B\) with \(d(B/A)\ne0\) solving
\[
 H\big(B/A,\,d(B/A)^n/A^m\big)=0
\]
give an actual separating map \(u:C\to D\) with \(n\,\operatorname{Diff}(u)=m\,\gcd(\operatorname{div}A,\operatorname{div}B)\). More precisely, the pairs above a given \(u\) are the isomorphisms
\[
         u^*L\otimes\mathcal O_C(Z)\simeq L_C,
         \qquad Z=(n/m)\operatorname{Diff}(u),
\]
compatible on \(m\)-th powers with the differential of \(u\). A nonintegral \(Z\) gives no pair. Basepoint-free solutions give precisely compatible étale maps. Every étale map supplies a solution on its pulled-back root. For \(m=1\), \(L=\omega_D^n\), every separating map supplies its pullback pair, including maps with ramification.

For a hyperbolic \(D\), the number of geometric separating solutions in an affine linear space of pairs of dimension \(v\) is at most \((ce)^v\). For pluricanonical sections one can take \(m=1\). With \(L=\omega^3\) this gives a single equation in two regular cubic differentials testing maps to **any** hyperbolic target in any characteristic. The bicanonical line suffices in genus at least three. One may use \(L=\omega\) already for nonhyperelliptic targets, and the sharper binary equation below for odd-characteristic hyperelliptic targets. In that binary test the count is at most \((2g+2)^v\).

For a hyperelliptic target \(D:y^2=f(x)\) of genus \(g\ge2\) in characteristic different from two there is also a direct formula, with no birational linear system required. Let \(F\) be the binary branch form of degree \(2g+2\) with \(F(x,1)=f(x)\), and put \(W(A,B)=A^2d(B/A)\). The separating maps to this model correspond exactly to the linearly independent regular differentials satisfying
\[
 A^{2g-4}W(A,B)^2=F(B,A).
\]
They give \(x=B/A,\ y=d(B/A)/A\). The map is étale exactly when the common zero divisor of \(A,B\) is \((g-2)u^*x_D^*(\infty)\), or equivalently when \(A,xA,\dots,x^{g-1}A\) have no common zero.

[Proof by separating the points of one fibre](../../Proofs/partners/two_sections_and_one_derivative_recover_a_curve_from_a_birational_linear_system.md).
