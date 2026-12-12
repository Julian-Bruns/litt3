# Proof by multiplying local lifts by sheet numbers

[Statement](../../Theorems/cartier_and_spin/a_cartier_pairing_for_sheetwise_choices_after_an_artin_schreier_step.md). Use the Čech convention \((\delta h)_{ij}=h_j-h_i\). The image of cohomology of the constant étale sheaf \(k\) in \(H^1(\mathcal O_X)\) is the stable part, by Artin–Schreier and semilinear descent. Also \(H^2_{\mathrm{et}}(X,k)=0\). Indeed for \(\mathbf F_p\) use surjectivity of \(F-1\) on \(H^1(\mathcal O_X)\) and vanishing in degree two for \(\mathcal O_X\). Extend scalars by filtered unions of finite-dimensional spaces. Only finitely many constant coefficients are needed at a time.

Choose étale local lifts \(h_i\) of \(a\). Their differences may be made locally constant \(b_{ij}\) by subtracting regular local functions, since \(\partial a\) is stable. This also proves the gluing of \(C^m(h_i\eta)\), because constants to the power \(1/p^m\) multiply the zero \(C^m\eta\). Two choices differ by regular local functions with constant differences. To see uniqueness, their constant transition class maps to zero in \(H^1(\mathcal O_X)\). The map on constant cohomology is injective, again by Artin–Schreier and linear independence over \(k\) of a prime-field basis of fixed vectors. Hence the functions differ from a single global regular function by constants and are locally constant.

## The relative character

Write \(j:X-D\hookrightarrow X\). The map \(F-1\) on \(\mathcal O_X(-D)\) is surjective for the étale topology, with kernel \(j_!\mathbf F_p\). At a mark take the local Artin–Schreier root specializing to zero. Thus \(\chi\) is represented by a locally constant cocycle \(c_{ij}\) over the prime field vanishing on \(D\). The absolute class defines a cyclic étale cover of degree at most \(p\). On it take locally constant \(\ell_i\) over the prime field with \(\ell_j-\ell_i=c_{ij}\). They agree over the marked points, yielding the permitted sheet numbers.

## The class downstairs

The cochain \(h_i c_{ij}\) is regular since \(c_{ij}\) vanishes near the marked points. Its coboundary is the constant cocycle \(b_{ij}c_{jk}\). Add a locally constant \(k\)-valued cochain \(d_{ij}\) to make it closed, using degree-two vanishing. One may refine the cover here. Equivalently use the central extension of the two additive constant groups with multiplication
\[
 (b,c,d)(b',c',d')=(b+b',c+c',d+d'+b c').
\]
The obstruction to lifting the torsor of \((b,c)\) lies in \(H^2_{\rm et}(X,k)\), and a lift has the required transitions.

Let \(\beta\) be the class of \(h_i c_{ij}+d_{ij}\). On the cyclic cover it differs from the boundary of the principal parts of \(h_i\ell_i\) only by a constant cocycle, since
\[
             h_j\ell_j-h_i\ell_i=h_i c_{ij}+b_{ij}\ell_j .
\]
One elementary abelian étale step kills that stable error.

Multiplying the representative of \(\beta\) by \(\eta\) and applying \(C^m\) gives exactly \(C^m(h_i\eta)c_{ij}\), since \(c_{ij}\) is prime-field valued. On \(H^1(K_X)\) Cartier takes the trace to its \(p\)-th root by the residue formula. This proves the pairing, and hence uniqueness modulo the stable part by duality between \(C\) and \(F\).

## Local coefficients

Use the same proof with \(L\) and \(L^\vee\), contracting the two factors in every product. Here are the details of descent. The image of \(H^1_{\rm et}(X,k\otimes_{\mathbf F_p}L)\) in \(H^1(E)\) is exactly the stable part, and the map is injective. Indeed Artin–Schreier identifies \(H^1_{\rm et}(X,L)\) with the fixed vectors, since \(F-1\) is onto on \(H^0(E)\). This surjectivity holds on any finite-dimensional semilinear space over \(k\), by stable and nilpotent decomposition. Fixed vectors give a basis of the stable space after scalar extension. Therefore the \(h_i\) exist. Two choices differ by locally constant sections since a global section of \(E\) becomes constant on a connected projective trivializing cover.

Use \(F-1\) on \(E^\vee(-D)\) with kernel \(j_!(L^\vee|_{X-D})\) to obtain \(c_{ij}\). Contracting \(b_{ij}\) with \(c_{jk}\) again gives an obstruction in \(H^2_{\rm et}(X,k)=0\). Equivalently use the displayed central extension of sheaves with the contraction in the last coordinate. The class represented by \(h_i c_{ij}+d_{ij}\) is thus defined on \(X\). On a cover trivializing \(L\), kill the absolute class of \(c\) by an elementary abelian cover and take primitives \(\ell_i\) over the prime field. Their values give the asserted contractions at the marks. The final stable error is killed as before. These choices depend on \(c\), so work for any finite tuple of \(h\)'s after a common refinement.

For the pairing, all transition matrices of \(L\) have prime-field entries. Applying Cartier in these frames therefore commutes with contraction with \(c_{ij}\). Poles of order at most \(p^m\) on a differential become at most simple under \(C^m\) by the local formula. This proves the assertion with local coefficients.
