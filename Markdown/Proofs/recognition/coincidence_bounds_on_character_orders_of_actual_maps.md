# Intersecting the two maps with the diagonal

Fix \(g\in G\) and put \(v=u\circ g\). The degree of the diagonal class on the pair \((u,v):C\to Y^2\) is
\[
 \deg (u,v)^*[\Delta_Y]=\deg u+\deg v-
             \operatorname{Tr}(u_*v^*\mid H^1(Y)) .
\]
Indeed the class of the diagonal pairs the degree-zero and degree-two cohomology classes, contributing the two degrees. Its degree-one Künneth term is the negative of the contraction with the inverse of the alternating Poincaré pairing, giving the displayed trace by adjunction. Equivalently \((u,v)_*[C]\) is a correspondence on \(Y\) whose action has alternating trace equal to its intersection with the diagonal. This calculation takes place in any prime-to-characteristic rational étale cohomology. The degree-one trace is the rational trace of the corresponding Jacobian endomorphism and therefore agrees with the Rosati trace used below. For \(v=u\) the right hand side is \((2-2h)d\), the degree of the pulled-back tangent bundle of \(Y\).

If \(v\ne u\), the pullback of the diagonal is an effective divisor, so the trace is at most \(2d\). For \(g\in H\) it is \(2hd\). The action \(U\mapsto g^*U\) is isometric for the positive trace form because curve automorphisms preserve the principal polarization. Averaging over \(T\) gives an orthogonal projection. In particular \(\|e_T U\|^2=\langle U,e_TU\rangle\); the termwise trace bounds give the first assertion. Either inverse convention for the deck action gives the same averages.

The cyclic group \(S\) acts on the span of its translates of \(U\) through the quotient by \(S\cap H\), of order \(M\). Regard the squared norms \(\|e_\chi U\|^2/\|U\|^2\) as probabilities on its complex characters. They sum to one by orthogonality. For the subgroup of order \(\ell^j\) in this quotient, lift it to the subgroup of \(S\) containing \(S\cap H\). The probability that a character is trivial on it is the squared norm of the averaging projector with that normalization, hence at most \(1/h+(1-1/h)\ell^{-j}\).

For \(\ell^a\parallel M\), a character whose order has \(\ell\)-exponent \(b\) is nontrivial on exactly \(b\) of these \(a\) nested subgroups. Therefore the expected \(\ell\)-exponent is at least \((1-1/h)(a-\sum_{j=1}^a\ell^{-j})\). Sum with weights \(\log\ell\) and take a character attaining at least the expectation. Each \(\ell^{-j}\le1/2\), giving the simpler power bound. For abelian \(G\) acting effectively, choose a cyclic subgroup of order \(\exp G\). An active weight for the cyclic subgroup is the restriction of at least one active \(G\)-character by simultaneous diagonalization; its order divides the order of that extension. This proves the last assertion.

[Statement](../../Theorems/recognition/coincidence_bounds_on_character_orders_of_actual_maps.md).
