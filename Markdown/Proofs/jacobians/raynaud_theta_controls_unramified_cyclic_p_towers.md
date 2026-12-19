# The formal character and its cohomology

[Statement](../../Theorems/jacobians/raynaud_theta_controls_unramified_cyclic_p_towers.md)

Put \(D_n=X_n^{(q)}\), \(N=p^n\) and
\[
 R=k[[T_1,\ldots,T_h]],\qquad R_n=R/(T_1^N,\ldots,T_h^N).
\]
The pushforward of \(\mathcal O_{D_n}\) is a line over \(\mathcal O_D\otimes R_n\). Indeed trivialize the étale torsor and identify its regular permutation module with the group algebra by sending the \(j\)-th generator to \(1+T_j\). With a compatible deck convention the transition functions are the characters in the statement. They are compatible under truncation and multiplicative for the formal group law \(T+U+TU\) in each variable. This gives \(i_\psi\).

The tangent vectors are the images of the components of \(\psi\bmod p\) in \(H^1(D,\mathcal O_D)\). They are independent over \(k\) by Artin–Schreier. Indeed they are independent over \(\mathbf F_p\) and fixed by Frobenius, so a shortest normalized relation has coefficients in \(\mathbf F_p\). The Zariski closure of the formal image is integral since \(R\) is a domain. A product of two copies of the formal map is dense in the product of the closures, by the injection \(R\otimes_k R\to k[[T_1,\ldots,T_h,U_1,\ldots,U_h]]\) obtained by comparing coefficients. The group law and inversion now make the closure an abelian subvariety, of dimension at least \(h\) by the tangent calculation.

## A bound from one minor

Take a bundle \(V\) on \(D\). Represent its cohomology with the universal line twist near \(L\) by a matrix in degrees zero and one. Twisting by a large divisor and restricting to it gives such a complex compatible with base change. Pull it back along \(L+i_\psi\) to a matrix \(M\) over \(R\). By the projection formula the sections at level \(n\) are the kernel of \(M\bmod (T_j^N)_j\). For Euler characteristic zero the matrix is square and the dimensions of kernel and cokernel agree. The generic kernel dimension \(c\) over \(R\) is precisely the generic number of sections on \(L+A_\psi\), by density.

For \(V=\mathcal B_e\) the matrix determinant cuts out \(\Theta_e\), a proper divisor by the [Frobenius rank bound](../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md), which also gives \(c\le(b-d)_+\). At \(L=0\) the relative Frobenius square of an étale map is Cartesian. Thus the sections are the kernel of Frobenius pullback on \(H^1(D_n,\mathcal O)\). The kernel of Cartier on the dual side, iterated \(e\) times, is dual to the cokernel of that pullback, hence has the same dimension. For cyclic deck groups its block lengths agree as well. Indeed this cokernel is \(H^1(D_n,\mathcal B_e|_{D_n})\) by the defining exact sequence, and thus the cokernel of the same matrix. Dualizing a cyclic block preserves its length.

Use the same argument for levels of unequal lengths, writing \(R_{\mathbf n}=R/(T_j^{N_j})_j\). The normalized dimension decreases with each exponent. Indeed the pushforward of the structure sheaf at a successive cyclic step has a filtration with trivial line factors by the augmentation filtration, so the number of sections increases by at most the step degree.

For the lower bound substitute \(T_j+S_j\) for \(T_j\) in \(M\), with independent formal variables \(S_j\), and reduce in the \(T\)'s as above. Over the fraction field of \(k[[S]]\) a maximal nonzero minor becomes a unit since its constant term in \(T\) is nonzero. All larger minors vanish identically. Thus the kernel is free of rank \(c\) over the truncated ring there. At \(S=0\) the vector-space kernel can only grow, giving \(c_{\mathbf n}\ge cP\).

Conversely choose a nonzero \(r\)-minor \(f\) of order \(t\). If its initial monomial in a degree order is \(T^\nu\), multiplication by \(f\) has rank at least \(\prod_j(N_j-\nu_j)_+\) by distinct initial monomials. The adjugate identity shows that the image of the corresponding block contains \(r\) copies of the ideal \((f)\) in \(R_{\mathbf n}\). Thus the error above \(cP\) is at most
\[
      r\Big(P-\prod_j(N_j-\nu_j)_+\Big)
               \le rP\sum_j\nu_j/N_j .
\]
The same upper estimate with \(c\) replaced by \(c_0\ge c\) uses a minor of size the number of columns minus \(c_0\).

To obtain uniformity, bound the least order of a minor of this last size on the indicated family, the assertion being immediate for nonpositive size. For fixed directions, vanishing of every such minor to a given order is closed in \(L\) by the finite jet of formal translation. These jets depend only on \(\psi\) modulo a sufficiently large power of \(p\). The loci are therefore closed on the product of \(J\) and the compact space of surjections, the inverse limit of finite sets of primitive tuples. A decreasing sequence of these closed loci with empty intersection on a closed family is eventually empty there. Use finitely many local presentations on \(J\). This proves the claimed uniformity, also for the determinant when \(c_0=0\).

## Cyclic blocks and descent

In one variable each Smith diagonal gives a kernel and cokernel of length \(\min(e_i,N)\), each cyclic as a module. A zero diagonal contributes a full block at every level. Otherwise the determinant has order \(\sum e_i\). All finite surjective cyclic characters extend to \(\mathbf Z_p\) since \(H^2_{\rm et}(X,\mathbf F_p)=0\) by Artin–Schreier. Thus the finite-level test in the statement detects bounded contact for every extension of a given character.

By the length formula equality between successive dimensions means all Smith orders are at most \(p^m\). At level \(m\), trace followed by pullback acts as \(\sum_{j=0}^{p^m-1}\sigma^j=(\sigma-1)^{p^m-1}\) for a deck generator \(\sigma\). Hence zero trace detects that all orders are strictly below \(p^m\), automatic if \(c_m(0)<p^m\). Whenever they are all \(\le p^m\), the subgroup generated by \(\sigma^{p^m}\) acts trivially on the Cartier kernel of order \(e\) since \((1+T)^{p^m}=1+T^{p^m}\). Pullback of regular differentials along an étale map commutes with Cartier. Thus this subgroup fixes the image of \(K\), using separability to pull back the differential quotients. The orbit of the target embedding has at most \([k(Y):K]_{\rm sep}\) elements. Its size is a power of \(p\). The stabilizer therefore gives exactly the asserted descent bound. Étaleness descends through the intermediate étale quotient.

For the whole canonical system the ratio field is \(k(Y)\) unless \(Y\) is hyperelliptic, when it has index two. In odd characteristic the hyperelliptic involution negates the forms, so the differential quotients recover the missing generator. On Bolza the Cartier kernel contains \(dx/y,x\,dx/y\) by the Cartier formula, and they recover \(x,y\).
