# Proof of the Cartier kernel formula and descent

Write \(D_n=X_n^{(1)}\). The relative Frobenius square of the finite étale cover \(D_n\to D\) is Cartesian. Thus the pullback of \(\mathcal B\) is the corresponding bundle of locally exact differentials on \(D_n\). Its global sections identify with the Cartier kernel on \(X_n\), with the deck action preserved.

## The formal character and its cohomology

Write \(R_n=k[T]/(T^{p^n})\). Identify \(k[C_{p^n}]\) with \(R_n\) by sending the chosen generator to \(1+T\). The pushforward of \(\mathcal O_{D_n}\), with its regular deck action, is a line bundle over \(\mathcal O_D\otimes_k R_n\). This follows by trivializing the torsor étale locally and identifying the regular permutation module with the regular group algebra module. Its transition functions are the character \((1+T)^\psi\bmod T^{p^n}\), up to a common inversion convention for deck and monodromy. One may choose the convention giving \(i_\psi\) as in the statement. Inversion preserves all the asserted orders and block lengths. The line bundles are compatible under \(R_{n+1}\to R_n\). The identity
\[
 (1+T_1)^\psi(1+T_2)^\psi=(1+T_1+T_2+T_1T_2)^\psi
\]
at all finite orders gives the formal group property of the map to the completed Picard variety.

The projection formula identifies the Cartier kernel with \(H^0(D,\mathcal B\otimes (D_n\to D)_*\mathcal O_{D_n})\) as an \(R_n\)-module. On a neighborhood of the origin of \(J\), the cohomology of \(\mathcal B\) tensored with the universal line bundle is represented by a two-term complex of locally free modules in degrees zero and one. For example, twist by a sufficiently large effective divisor to kill \(H^1\), and use the exact sequence restricting the twist to the divisor. This construction commutes with base change. The two modules have equal rank since the original Euler characteristic is zero. Its determinant gives \(\Theta\), which is a proper divisor by Raynaud's theta theorem. [Raynaud, *Sections des fibrés vectoriels sur une courbe*, Théorème 4.1.1](https://www.numdam.org/articles/10.24033/bsmf.1955/).

Pull the complex back to \(k[[T]]\), diagonalize there, and reduce modulo \(T^{p^n}\). Each diagonal with order \(e\) has kernel isomorphic to \(R_n/(T^{\min(e,p^n)})\). The projection-formula identification proves the block lengths and the dimension formula. If the determinant is nonzero, its order is the sum of the \(e_i\). A zero diagonal instead contributes an entire regular block at every level.

## Uniformity of the order

The first-order class of \(i_\psi\) is the image of \(\psi\bmod p\) under \(H^1_{\mathrm{et}}(D,\mathbf F_p)\to H^1(D,\mathcal O_D)\). This map is injective by Artin–Schreier and surjectivity of \(F-1\) on \(k\). The class is nonzero by surjectivity of \(\psi\).

The formal image has an integral Zariski closure \(A\). Indeed, within an affine neighborhood of the origin it is defined by the kernel of the coordinate ring map to \(k[[T]]\). The two-variable formal map \((T,S)\mapsto (i_\psi(T),i_\psi(S))\) is Zariski dense in \(A\times A\). To see this, tensor the two injections of the affine coordinate rings and use the injection \(k[[T]]\otimes_k k[[S]]\to k[[T,S]]\), which follows by comparing coefficients of finitely many linearly independent series. The formal group identity now gives \(A+A\subseteq A\) by density, and inversion gives \(-A=A\). The nonzero tangent class guarantees \(A\ne0\). Hence \(A\) is an abelian subvariety. If it is outside \(\Theta\), the determinant pulls back to a nonzero series. This applies to every direction when \(J\) is simple.

The space of primitive \(\psi\) is compact. It is the inverse limit of the finite sets of surjections to \(\mathbf Z/p^n\), whose finiteness follows from finiteness of étale \(H^1(D,\mathbf F_p)\) and the successive extensions of the coefficient groups. The order of a nonzero determinant is determined by a finite jet, and \(i_\psi\bmod T^{p^n}\) depends only on \(\psi\bmod p^n\). If the order is finite on every primitive direction, compactness yields a uniform bound. Every finite cyclic \(p\)-power cover extends to such a direction, since the obstruction to lifting its class one more step lies in \(H^2_{\mathrm{et}}(X,\mathbf F_p)=0\), by Artin–Schreier and surjectivity of \(F-1\) on coherent \(H^1\). A lift of a surjective class remains surjective.

For a fixed direction and an integer \(a\ge1\), the locus of \(L\in J\) for which \(L+i_\psi\) lies on \(\Theta\) modulo \(T^a\) is closed. In a trivialization of the divisor bundle this is the simultaneous vanishing of the first \(a\) coefficients after formal translation. These closed loci decrease with \(a\). Their intersection is empty if no translate of the Zariski closure of \(i_\psi\) is contained in \(\Theta\). Noetherianity then makes one of the loci empty, giving a uniform bound for all \(L\) in this direction. The empty-locus condition depends only on the finite jet of \(i_\psi\) modulo \(T^a\). Compactness of the primitive directions makes the bound uniform in \(\psi\) as well.

## Keeping both étale legs

On \(X_n\) the subgroup generated by \(\sigma^{p^m}\) acts by \(1+T^{p^m}\). It fixes the entire Cartier kernel if \(p^m\) is at least every block length. For a map to \(B\), the pulled-back differentials \(\alpha=dx/y\) and \(\beta=x\,dx/y\) lie in this kernel. They recover the coordinate functions as \(x=\beta/\alpha\) and \(y=dx/\alpha\). Both functions belong to \(k(X_m)\) if the subgroup fixes the differentials. The map to \(B\) therefore factors through \(X_m\), and the factor is finite étale by descent along \(X_n\to X_m\).

If \(a(X_m)<p^m\), the block formula forces all the \(e_i\) to be finite and their sum to be \(a(X_m)\) in every extension of this direction. The finite-level certificate thus gives the subgroup invariance for every higher extension. Uniform boundedness ensures that a level passing the certificate exists.
