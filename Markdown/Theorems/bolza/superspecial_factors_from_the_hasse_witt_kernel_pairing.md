# The Hasse–Witt kernel pairing detects polarized superspecial summands

Version 5.

Let \(D\) be a polarized level-one Dieudonné module over an algebraically closed field of characteristic \(p\). Put \(L=\operatorname{im}V\), \(Q=D/L\), and \(A=\ker(V|_L)\). Let \(\Phi\) be the Frobenius on \(Q\) and \(\Psi:\ker\Phi\to A\) the isomorphism induced by \(F\). Form the pairing
\[
 b(a,c)=\langle\Psi^{-1}a,c\rangle\qquad (a,c\in A)
\]
using the perfect duality between \(Q\) and \(L\).

A polarized superspecial summand of dimension \(2r\) in \(D\) exists exactly when \(A\) has an orthogonal direct summand of dimension \(r\) on which \(b\) is nondegenerate. The left and right radicals of \(b\) are \(I_F=A\cap\operatorname{im}F^2\) and \(I_V=A\cap\operatorname{im}V^2\), respectively.

In particular put \(K=I_F+I_V\). If the common left and right orthogonal of \(K\) is contained in \(K\), then the composite of **any** morphisms from a superspecial module through \(D\) to another superspecial module is zero on their Hodge subspaces. The same conclusion holds when the left orthogonal alone is contained in \(K\). For a tame group acting on \(D\), containment can be checked weight by weight, pairing a character \(\chi\) with \(\chi^{-1/p}\).

For an exact computation, take the left radical \(R\) of the pairing, restrict to \(\{a:b(a,R)=0\}\), then quotient that subspace by \(R\). One may use the right radical and the opposite orthogonal instead. Repeat until a nondegenerate pairing or the zero space remains. The final dimension is the **maximum superspecial Hodge dimension** of a polarized direct summand, and bounds the Hodge rank of every composite through \(D\) between superspecial modules. Each step decreases the dimension as long as the pairing has nonzero radical.

[Proof](../../Proofs/bolza/superspecial_factors_from_the_hasse_witt_kernel_pairing.md).

## All superspecial Hodge images

To bound pullbacks, one may need all superspecial submodules, including ones with degenerate induced pairing. Define a relation on \(A\) by
\[
(a,e)\in\mathcal R \quad\Longleftrightarrow\quad b(a,c)+b(c,e)^p=0\quad\text{for every }c\in A .
\]
Starting with \(U=A\), replace \(U\) by the intersection of the two projections of \(\mathcal R\cap(U\times U)\) until it stabilizes. The stabilized space is the largest Hodge space of a superspecial submodule of \(D\), and contains the Hodge image of every morphism from a superspecial module. It is functorial for automorphisms of the polarized module. Each step is linear algebra with Frobenius twists using the same kernel pairing. In particular every separating map to a curve with superspecial Jacobian pulls its canonical pencil into this space. The pairing on the stabilized space \(U\) may be degenerate, but its left and right radicals coincide. **Its rank is the maximum polarized superspecial Hodge dimension.** All orders of radical reduction give the same canonical space
\[
                        A_{\mathrm{red}}\simeq U/\operatorname{rad}(b|_U).
\]
In particular a single computation of \(U\) suffices for both tests.

## Finite Hermitian space of projected polarized images

Use the left-radical reduction above to define the nondegenerate subquotient \(A_{\mathrm{red}}\), of dimension \(r\). It has a canonical \(\mathbf F_{p^2}\)-form cut out by \(\tau(a)=a\), where
\[
b_{\mathrm{red}}(a,c)=-b_{\mathrm{red}}(c,\tau(a))^p .
\]
On that form the pairing is skew-Hermitian. Polarization-preserving automorphisms act by its unitary group. A separating map of degree prime to \(p\) to a curve with superspecial Jacobian of dimension \(s\) gives a projected nondegenerate \(s\)-plane over \(\mathbf F_{p^2}\). There are at most \(|\mathrm U_r(p)|/(|\mathrm U_s(p)|\,|\mathrm U_{r-s}(p)|)\) such projected planes. For Bolza this is \(525\) at \(r=3\). Different canonical pencils may have the same projection. For two maps to superspecial targets the Hodge rank of pullback along one followed by trace along the other is exactly the rank of the cross pairing of their projected images. In particular equal nondegenerate projected planes of full target dimension give a prime-to-\(p\) isogeny between the target Jacobians.
