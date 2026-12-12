# Residues of Cartier-fixed forms modulo a line

## Residue pairing

Let \(D\) be a smooth projective connected curve over an algebraically closed field of characteristic \(p>0\), \(V=V(D)\) its [Cartier-fixed space](../../Definitions/cartier_quadrics.md), \(0\ne h\in V\), and \(\Gamma=\pi_1(D)\). Let \(V_\infty\) be the union of the fixed spaces over its finite étale levels. Put
\[
 A(D,h)=(V_\infty/\mathbf F_p h)^\Gamma,\qquad W=V/\mathbf F_p h .
\]
A class in \(A(D,h)\) is represented by a fixed differential \(w\) on a level such that every deck translate differs by an \(\mathbf F_p\)-multiple of \(h\). Use \(H^1_{\rm et}(D,\mathbf F_p)=V^\vee\) by Artin–Schreier theory and Serre duality. There is a natural exact sequence
\[
 0\longrightarrow W\longrightarrow A(D,h)\xrightarrow{\chi}h^\perp\longrightarrow0,\qquad
 \gamma w-w=\chi_w(\gamma)h.
\]
Each class already occurs on the base or a connected cyclic degree-\(p\) cover.

The formula
\[
 B_h(w,v)=\sum_{P\in Z(h)}\operatorname{Res}_P(wv/h)
\]
defines a perfect symmetric \(\mathbf F_p\)-valued pairing on \(A(D,h)\), alternating for \(p=2\). At each \(P\) take any lift to the common level of the two forms and identify completed rings. The subspace \(W\) is its own orthogonal complement. In particular the dimension of \(A(D,h)\) is twice the \(p\)-rank minus two. Pullback along a finite étale map is injective and scales the pairing by its degree.

Equivalently the classes are encoded by the principal parts of \(w/h\) at the zeros of \(h\). These principal parts uniquely determine a class, including when its representatives occur on higher covers.

[Proof](../../Proofs/cartier_and_spin/residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md#residue-pairing)

## Double zeros in characteristic two

Let \(D\) be a smooth projective connected curve in characteristic two over an algebraically closed field. Take independent regular Cartier-fixed \(h,g\) without common zeros, with \(\operatorname{div}h=2A\) for reduced \(A\). Put
\[
 t=g/h,\quad F=t^2+t,\quad
 B=(\operatorname{div}g+\operatorname{div}(g+h))/2,\quad
 a_P=A_P(h,g)\quad(P\in A)
\]
using the [leading coefficients](two_cartier_fixed_differentials_recognize_ordinary_genus_two_partners.md). Fix local parameters \(z_P\) with \(dz_P(P)=g(P)\).

For \(T\in H^0(D,\mathcal O(B))\) write \(v_P=T(P),\ r_P=(dT/dz_P)(P)\). The equations
\[
 r_P^2=v_P^4+(1+a_P)v_P^2+a_P v_P\qquad (P\in A)
\]
describe exactly the [space of fixed forms modulo \(h\) with translation by deck transformations](#residue-pairing). A solution gives a representative \(w=u h\) by taking one component of \(u^2+u=FT^2\). The vector \(v=(w(P)/g(P))_P\) determines the solution uniquely. The alternating residue pairing on these vectors is
\[
 \sum_{P\in A}(v_P^2 v'_P+v_P(v'_P)^2)/a_P.
\]
The equations have exactly \(2^{2(\gamma_D-1)}\) solutions, where \(\gamma_D\) is the 2-rank.

For ordinary \(D\) the values \(v\) freely parametrize the ambient \(H^0(\mathcal O(B))\) before imposing the equations. The resulting linear operator \(v\mapsto r\) kills constants and is self-adjoint for the diagonal weights \(1/a_P\).

[Proof](../../Proofs/cartier_and_spin/residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md#double-zeros-in-characteristic-two)
