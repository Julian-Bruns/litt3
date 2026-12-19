# Detecting a superspecial summand on the Hasse–Witt kernel

Write \(C=V|_L\). The pairing \(b\) is inverse-Frobenius semilinear in the first variable. Its left radical is \(\Psi(\ker\Phi\cap\operatorname{im}\Phi)\) because \(A=\ker C\) and \(C\) is adjoint to \(\Phi\). This radical is \(A\cap\operatorname{im}F^2\) by the definition of \(\Psi\). The right radical is \(A\cap\operatorname{im} C\) because \(\Psi^{-1}A=\ker\Phi\). As \(L=\operatorname{im}V\), this is \(A\cap\operatorname{im}V^2\).

## All superspecial Hodge images

Use the polarization convention \(\langle F x,y\rangle=\langle x,Vy\rangle^p\). The pairs in \(\mathcal R\) are exactly \((F x,V x)\) with both entries in \(A\). Indeed, given \(a\in A\), a lift \(x\) of \(\Psi^{-1}a\) has \(Fx=a\). For \(c\in A\), choose a lift \(v\) of \(\Psi^{-1}c\) so \(Fv=c\). Then \(\langle v,Vx\rangle^p=\langle c,x\rangle=-b(a,c)\). The annihilator in \(Q\) of \(V(L)\) is \(\ker\Phi\): by adjointness it consists exactly of the classes for which \(Fv\in L^\perp=L\). Thus the equalities in \(\mathcal R\) mean that \(Vx-e\in V(L)\). Adjust \(x\) by an element of \(L=\ker F\) to achieve \(Vx=e\).

Both projections are linear subspaces since they are the \(F,V\) images of \(\{x:Fx,Vx\in U\}\). The relation can be solved linearly by taking \(p^2\)-th powers of the coordinates of \(e\) and taking roots of the coefficients as needed. Any superspecial source has the same image under \(F\) and \(V\); its Hodge image belongs to every iterate. At stabilization put \(M=\{x:Fx,Vx\in U\}\). Both images of \(M\) are \(U\). The subspace \(U\) is killed by both operators, so \(F,V\) induce two surjections \(M/U\to U\) with semilinearities \(p,p^{-1}\). In \(M/U\) choose a \(\dim U\)-dimensional common complement to the two kernels. Such a complement exists since each transversality condition is a nonempty open subset of the same Grassmannian over an algebraically closed field. The preimage of this complement in \(M\) is stable with images and kernels both equal to \(U\). It is a superspecial submodule and has Hodge space \(U\). Functoriality and the pullback assertion follow because pullback on Jacobian Dieudonné modules commutes with \(F,V\).

## A single nondegenerate quotient

On the superspecial submodule just constructed, \(F,V\) induce bijections from its quotient by \(U\) to \(U\). Thus \(\tau=VF^{-1}\) on \(U\) is \(p^{-2}\)-semilinear, and the relation gives
\[
                         b(a,c)=-b(c,\tau a)^p\qquad (a,c\in U).
\]
Its fixed vectors form an \(\mathbf F_{p^2}\)-space whose scalar extension is \(U\). Indeed in dimension \(m\) the equations for fixed vectors have the form \(z^{[p^2]}=Mz\) with \(M\) invertible. They have \(p^{2m}\) simple solutions by Bézout, with none at infinity. Vectors independent over the fixed field remain independent over \(k\), by applying \(\tau\) to a shortest normalized dependence and subtracting. On this basis the pairing is skew-Hermitian over \(\mathbf F_{p^2}\). Multiplication by a nonzero trace-zero scalar makes it Hermitian. In particular it has a common radical \(J\), and \(\tau\) on \(U/J\) is uniquely prescribed by the pairing.

Choose a nondegenerate complement to \(J\) over that finite field, or any nondegenerate subspace \(S\) of the complement, extended to \(k\). Lift a basis of \(S\) under \(F\) in the submodule. These lifts and \(S\) are stable together under \(F,V\), since \(\tau S=S\). Their perfect cross pairing makes this a polarized superspecial summand with stable orthogonal complement. Conversely an orthogonal superspecial summand gives an orthogonal nondegenerate summand of \(A\). Given such a summand of \(A\), the displayed relation uniquely solves for the second entry in it given the first, and conversely. Hence it survives every iteration defining \(U\). This proves the equivalence and the rank formula.

For maps \(f,g\) from superspecial modules, adjunction gives
\[
                 b(fa,gc)=b(a,f^\dagger g c)
\]
with the appropriate source pairing on the right, by lifting \(a\) under \(F\). That pairing is perfect, so the cross rank is the composite rank. Every outgoing morphism is such an adjoint. Since maps to superspecial modules kill \(I_F+I_V\) by \(F^2=V^2=0\) there, the adjoint identities in both variables also give the two orthogonality tests. A vector of weight \(\chi\) lifts under \(F\) in weight \(\chi^{1/p}\), proving the weight rule. For Jacobians the adjoint of pullback is trace. In equal dimensions full Hodge rank gives a separable isogeny, of degree prime to \(p\) since the source has \(p\)-rank zero.

## Independence of radical reductions

Let \(R\) be the left radical and \(H=\{a:b(a,R)=0\}\). The relation forces its first entry into \(H\), so \(U\subset H\). Project to \(H/R\). Every chain of successive related pairs projects if its entries lie in \(H\). Conversely any such chain downstairs lifts from any chosen first lift in \(H\). At each step choose a lift of the next entry. The relation already holds against \(H\). The error against \(A/H\) can be cancelled by adding an element of \(R\) to this next entry, because \(b\) pairs \(A/H\) with \(R\) nondegenerately on the left. For the right radical lift the chain backwards.

The \(j\)-th iterate defining \(U\) consists exactly of centres of chains extending \(j\) steps in each direction, by induction. Indeed the two adjacent entries must themselves admit \(j-1\) steps and their outer halves can be joined at the centre. Taking \(j\) past stabilization on both spaces proves that \(U\) surjects onto the new stabilized space. This projection preserves the pairing and hence identifies their nondegenerate quotients. At a nondegenerate final step the entire space is stable. This proves canonicity, also under automorphisms.

## Counting projected planes

For a map of degree \(d\) prime to \(p\), trace after pullback gives multiplication by \(d\). The target's superspecial module is consequently an orthogonal summand with its pairing scaled by \(d\) modulo \(p\). Its Hodge space projects injectively to the nondegenerate quotient. The defining relation for \(\tau\) respects that orthogonal splitting and the scaling in \(\mathbf F_p^\times\), giving the claimed projected plane. Automorphisms preserve the reduction and commute with \(\tau\).

The finite unitary group is transitive on nondegenerate \(s\)-planes, with stabilizer the product of the two unitary factors by orthogonal decomposition. Its order is \(p^{r(r-1)/2}\prod_{j=1}^r(p^j-(-1)^j)\). For instance the number \(N_j\) of norm-one vectors in dimension \(j\) obeys \(N_1=p+1\) and \(N_{j+1}=(p+1)p^{2j}-pN_j\), by separating whether the first \(j\) coordinates already have norm one. Counting orthonormal bases gives the order formula.
