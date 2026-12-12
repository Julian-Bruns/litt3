# Proof via the two leading principal-part coefficients

[Statement](../../Theorems/cartier_and_spin/orthogonal_subspaces_over_four_elements_for_a_marked_cartier_fixed_form.md). The fixed-form equation gives \(h=(z^2+O(z^4))\,dz\). For a form \(w\) in the translation space with value \(v\) the principal part of \(t=w/h\) is
\[
 v z^{-2}+v^2 z^{-1}.
\]
Thus evaluation identifies the translation space with \(V_h(D)\), by [injectivity on principal parts](residues_pair_cartier_fixed_forms_modulo_a_line_with_their_etale_lifts.md#residue-pairing). In particular \(V_h(D)\) has prime-field dimension \(2(\gamma-1)\). For vectors \(v_j\) in this space we have the rank identity
\[
 \dim_{\mathbf F_2}\langle v_j\rangle=\operatorname{rank}_k\{(v_j,v_j^{[2]})\}.
\]
Indeed the perfect prime-field residue pairing is induced on these pairs by the \(k\)-bilinear alternating form pairing the two coordinate blocks. Consequently every prime-field basis stays independent in the paired coordinates. Also for all \(v,w\in V_h(D)\),
\[
 \sum_P(v_P^2 w_P+v_P w_P^2)\in\mathbf F_2 .
\]

## One coefficient determines a plane

Assume \(v=\alpha u\in V_h(D)\) with \(u\in\mathbf F_4^A\) and \(\alpha^3=1/a\). Take \(d^2+d=a\). Then \(W_\lambda=\alpha\langle1,d\rangle_{\mathbf F_2}\) by substitution. To obtain \(dv\), the function \(F=t^2+t\) descends to \(D\), is regular off \(A\) and satisfies \(d_{\rm DR}F=F h\) by the fixed-form identity. At a marked point its polar part is
\[
 v_P^2 z^{-4}+(v_P^4+v_P)z^{-2}+v_P^2 z^{-1}.
\]
Multiplication by \(d^2\) gives this same formula with \(v_P\) replaced by \(d v_P\), since \(a v_P^4=v_P\). Thus \(t_1^2+t_1=d^2 F\) splits locally everywhere and a component is an étale cover. There \(t_1 h\) is regular, has the required values and is Cartier-fixed by differentiation. This proves the test. At a nonzero entry the marked coefficient is \(1/v_P^3\), as claimed.

For \(\epsilon\in\mathbf F_4^\times\) one has \(W_{\epsilon\lambda}=\epsilon^2 W_\lambda\), so \(S_{\epsilon\lambda}=\epsilon S_\lambda\). Changing a normalized parameter scales the evaluations at that coordinate by a cube root of unity, preserving the conclusions. The three nonzero elements of \(W_\lambda\) give precisely the possible coefficients \(a,a/d^3,a/(d+1)^3\) at the same index. Indeed one can rescale any root with the same index by a cube root of unity to put it in this plane.

## Independence and orthogonality

Take \(u\in S_\lambda,\ w\in S_\nu\). Write \(c=\sum u_P^2 w_P\in\mathbf F_4\). For \(x\in W_\lambda,\ y\in W_\nu\) the residue sum for \(xu,yw\) is \(x^2 y c+x y^2 c^2\). Adding its square gives
\[
 0=x^2 y^2(\lambda c^2+\nu c).
\]
Thus \(c=0\) at different indices, and \(c\in\mathbf F_2\) for equal nonzero parameters. This proves the orthogonality.

Choose one parameter per index. Select prime-field bases for \(S_\lambda\) at nonzero parameters and an \(\mathbf F_4\)-basis for \(S_0\). Suppose there is a minimal dependence over \(\mathbf F_4\) among the selected vectors, with terms \(u_i\) for \(1\le i\le r\) and coefficients \(c_i\ne0\). Give each \(u_i\) its plane \(W_i\). The prime-field kernel of
\[
 \bigoplus_i W_i\longrightarrow V_h(D),\qquad (x_i)\longmapsto\sum x_i u_i
\]
has dimension at least two. Indeed the paired coordinates used in the rank identity lie in the direct sum of the spans of the \(u_i\) and of their squares, of total dimension \(2r-2\). But by minimality every kernel vector has the form \(x_i=t c_i\) for a single \(t\in k\). Thus all the planes \(c_i^{-1} W_i\) coincide. This forces a single index, hence the same chosen parameter throughout. For a nonzero parameter no nonidentity cube root of unity stabilizes the plane, so all \(c_i\) coincide. For parameter zero the chosen vectors are already independent over four elements. Both are contradictions.

This proves independence. For any finite independent selection, multiplying each vector by a basis of its plane now gives twice as many independent vectors in \(V_h(D)\), which proves the dimension bound.

## Descent and the marked-fibre comparison

Invariant evaluations descend by injectivity of principal parts and the definition of the translation space as invariants modulo \(h\). This gives descent for \(S_\lambda\) and hence for \(C_s\), using the basis statement for nonzero parameters. Directed unions preserve direct sums. The Hermitian form itself scales by the étale degree.

For two genus-two legs take the pulled-back marked differential \(h\), the same on both sides by the [shared-fibre argument](ordinary_genus_two_prime_moves_have_components_of_size_at_most_nine.md#a-shared-fibre). The other fixed forms on the two sides give full-support vectors \(u,w\). With distinct indices we have \(\sum w_P/u_P=0\) by orthogonality, since \(u_P^3=1\). The three elements of \(\mathbf F_4^\times\) have exactly one nonzero prime-field relation, their sum. This gives the stated parity and is unchanged by scaling all ratios by one constant.
