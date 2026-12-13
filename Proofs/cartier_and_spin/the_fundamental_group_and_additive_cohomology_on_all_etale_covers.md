# Proof by removing one point

[Statement](../../Theorems/cartier_and_spin/the_fundamental_group_and_additive_cohomology_on_all_etale_covers.md). For related finite-group descriptions see [Borne](https://arxiv.org/abs/math/0204088) and [Stalder](https://arxiv.org/abs/math/0402340). Here one point gives a presentation compatible with all levels at once.

## An injective object

Fix \(x\in X(k)\) and write \(D_Y\) for its full preimage on a finite étale cover \(Y\). Set
\[
 W_Y=H^1(Y,\mathcal O_Y(-D_Y)),\qquad W=\varinjlim W_Y.
\]
If \(T\to Y\) is Galois of group \(G\), descent gives
\[
 W_Y=W_T^G,\qquad H^i(G,W_T)=0\quad(i>0).
\]
Indeed the descent spectral sequence has just the row in degree one, since the negatively twisted sheaf has no sections. It can be obtained by taking group cochains of the Čech complex over an affine cover of \(Y\). Over each affine intersection the positive group cohomology of sections vanishes, as one sees after faithfully flat base change splitting the torsor. The same argument with a constant factor \(V\) on a trivializing level gives
\[
 (W\otimes V)^\Pi=H^1(X,E_V(-x)).
\]
In particular pullbacks on the \(W_Y\) are injective and \(W^H=W_Y\).

The module \(W_T\) is injective over \(k[G]\). Indeed the vanishing also holds for a Sylow \(p\)-subgroup by applying descent over its quotient. For that subgroup the only simple module is trivial, so the vanishing in degree one proves injectivity by dévissage. Average an extension of a module map over the cosets to get injectivity over \(G\). For finite groups injectives are projective, by the perfect pairing taking the coefficient of the identity in a product in the group algebra.

Consequently \(W\) is injective. For a finite-dimensional inclusion extend a map by passing to invariants under a common open normal kernel and using the finite assertion. This suffices for arbitrary inclusions by the maximal extension argument, since each vector generates a finite-dimensional submodule. The module \(R\) is injective by evaluation at the identity, which identifies maps into it with linear forms. For each simple \(S\),
\[
 \dim\operatorname{Hom}_\Pi(S,W)=h^1(E_{S^\vee}(-x))=g\dim S
 =\dim\operatorname{Hom}_\Pi(S,R^g)
\]
by Riemann–Roch. Every nonzero submodule contains a simple one. Thus an isomorphism of socles extends to an injection, which splits with zero complement. This proves \(W\simeq R^g\).

## Stable and nilpotent parts

Frobenius on functions preserves the ideal of \(D_Y\). The stable and nilpotent summands for a semilinear endomorphism over a perfect field are exact on finite-dimensional spaces. Apply this to
\[
 0\longrightarrow k\longrightarrow k^{D_Y}\longrightarrow W_Y
 \longrightarrow H^1(Y,\mathcal O_Y)\longrightarrow0 .
\]
The two left terms are stable. On the right the stable part is \(k\otimes_{\mathbf F_p} H^1_{\rm et}(Y,\mathbf F_p)\) by Artin–Schreier and semilinear descent. Each such class dies after finite étale pullback, by trivializing finitely many torsors. The pullback limit of the spaces \(k^{D_Y}\) is \(R\) after identifying the fibre functor at \(x\) with the chosen one. Thus
\[
 W_{\rm st}=R/k,\qquad W_{\rm nil}=N=\varinjlim H^1(Y,\mathcal O_Y).
\]
Here the summands in the limit are unions of the corresponding finite-level summands. Taking fixed parts of \(W\) proves the assertion about \(N^H\), including projectivity. The complement \(N\) is determined by subtracting socle multiplicities, which are finite, and using injectivity. Restriction follows from cofinality. The genus itself is half the dimension of \(H^1(\Pi,\mathbf F_\ell)\) for any prime \(\ell\ne p\), by the Jacobian and Kummer theory.

## Coefficients and maps

Descent of constant sections gives \(H^0(E_V)=V^\Pi\). The exact sequence at \(x\) presents \(H^1(E_V)\) as the cokernel
\[
 V=(R\otimes V)^\Pi\longrightarrow (W\otimes V)^\Pi .
\]
The arrow comes from the boundary on the tower and factors through the stable summand. Its cokernel there is \(H^1(\Pi,V)\) by the sequence of constants in \(R\), since \(R\otimes V\) with diagonal action is a sum of copies of \(R\). This proves the claimed formula, naturally in \(V\). On permutation modules the maps on functions of finite sets given by pullback and summing along fibres are exactly pullback and trace. The stable identification respects Frobenius by construction. Serre duality applied to \(V^\vee\) gives the assertion for differentials, interchanging pullback and trace.

Riemann–Roch now gives the defect formula. Injectivity of \(N\) gives additivity, and induction gives the same fixed space by the tensor identity and Frobenius reciprocity. To see minimality of \(g\), take a cyclic étale cover with ordinary Prym as in [Raynaud's theorem](../jacobians/finite_etale_covers_kill_first_cohomology_of_positive_line_bundles.md#trivializing-infinitesimal-prym-classes). Some nontrivial one-dimensional character \(V\) has zero defect, since the permutation defect is already accounted for by the trivial character. Then \(((R/k)\otimes V)^\Pi\) has dimension \(1+b=g\), which forces \(m\ge g\).

## Dual support

Use absolute Frobenius to identify twists of the underlying scheme, so \(F^*E_V=E_{V^{(p)}}\) with matrix entries raised to \(p\). Write \(B=F_*\mathcal O_X/\mathcal O_X\) in this convention. Since the maps on constant invariant sections are bijective, the kernel of Frobenius from \(H^1(E_V)\) to \(H^1(E_{V^{(p)}})\) has dimension
\[
 a(V)=h^0(B\otimes E_V)=a(V^\vee).
\]
Indeed \(\chi(B\otimes E_V)=0\), and the pairing \((f,g)\mapsto C(f\,dg)\) identifies \(B\) with \(B^\vee\otimes\omega_X\). In the basis \(t,\ldots,t^{p-1}\) its matrix is antidiagonal with nonzero entries. Apply Serre duality.

The presentation above intertwines Frobenius with the simultaneous Frobenius on functions and on coefficients \(V\to V^{(p)}\). On the group summand this is bijective, on \(N\) it is locally nilpotent. Thus \(d_\Pi(V)>0\) holds exactly when \(a(V^{(p^j)})>0\) for some \(j\ge0\), since the defect is unchanged by twisting. Duality commutes with these twists, proving the last equivalence.
