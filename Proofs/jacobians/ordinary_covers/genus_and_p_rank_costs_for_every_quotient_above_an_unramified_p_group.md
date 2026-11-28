# An equivariant defect calculation

## The two character identities

Use the ordinary characteristic-zero characters of finite-group actions, choosing compatible identifications of algebraic roots of unity when comparing coefficient fields. For a curve \(X\) with a finite group action, put
\[
 \Delta_X=[H^1_{\mathrm{et}}(X,\mathbf Q_\ell)]
     -[T_p(JX)\otimes\mathbf Q_p]-[(T_p(JX)\otimes\mathbf Q_p)^\vee],
 \qquad \ell\ne p .
\]
Here \(T_p\) is the geometric étale Tate module of rank \(f_p\). Only virtual characters are needed. For every subgroup \(K\) its invariant dimension is \(2\delta(X/K)\); the rational norm projector identifies the invariants in each realization with those of the quotient Jacobian. The genus representation is self-dual, so either homology convention gives the same character.

We claim \(\Delta_U=\operatorname{Ind}_H^G\Delta_D\). First,
\[
 [H^1_{\mathrm{et}}(U,\mathbf Q_\ell)]-2{\bf1}
 =\operatorname{Ind}_H^G\bigl([H^1_{\mathrm{et}}(D,\mathbf Q_\ell)]-2{\bf1}\bigr).
\]
At the identity this is étale Hurwitz. Write a nonidentity element \(g=uh\), \(u\in P,h\in H\). The number of fixed cosets of \(g\) on \(G/H=P\) is the number of \(x\in P\) with \(x^{-1}uh(x)=1\). If it is zero, \(g\) is not conjugate into \(H\), hence has order divisible by \(p\) by Schur–Zassenhaus on the inverse image of \(\langle h\rangle\). It has no fixed point on \(U\) since stabilizers inject into \(H\) under the projection. The Lefschetz intersection with the diagonal is then zero. Otherwise \(g\) is conjugate to \(h\ne1\), the fixed coset count is \(|C_P(h)|\), and each \(h\)-fixed point on \(D\) has precisely this many fixed lifts on \(U\). Indeed the action on its \(P\)-torsor fibre is a twist by a cyclic cocycle with trivial cohomology by the same coprime conjugacy theorem. Finite tame nonidentity stabilizers act faithfully on the tangent line, so fixed points have multiplicity one. The Lefschetz traces minus two on both sides therefore agree.

Next, writing \(V_X=T_p(JX)\otimes\mathbf Q_p\), one has
\[
 [V_U]-{\bf1}=\operatorname{Ind}_H^G([V_D]-{\bf1}).
\]
Here are details for the actual characteristic-zero representation, retaining \(p\)-singular elements. The maximal pro-\(p\) étale group \(F\) of \(D\) is free of rank \(f_p(D)\). Its abelianization is the geometric \(T_p(JD)\), by the abelianized curve fundamental group or Abel–Jacobi. The entire pro-\(p\) tower is stable under the lifted actions. Schur–Zassenhaus, also by inverse limit over characteristic finite quotients, lifts the chosen complement \(H\) to the tower: the inverse image of this complement has normal pro-\(p\) kernel. Thus \(F\to P\) is \(H\)-equivariant. Its kernel \(F_0\) is the maximal pro-\(p\) group of \(U\): the normal closure over \(D\) of any finite Galois \(p\)-cover over \(U\) is still a \(p\)-extension, by adjoining its finitely many \(P\)-conjugates. [Crew on geometric étale p-covers](https://archive.numdam.org/item/CM_1984__52_1_31_0.pdf).

Over the completed group algebra \(\Lambda=\mathbf Z_p[[F]]\), the augmentation ideal \(I\) is free as a left module on \(x_i-1\) for a free basis of \(F\). This follows also from the Magnus expansion by grouping noncommutative monomials according to their last variable. One has \(I/I^2=F^{\rm ab}\). Choose a continuous \(\mathbf Z_p\)-linear section of \(I\to I/I^2\) on its finite free quotient and average over \(H\). Multiplication gives an \(H\)-equivariant left-module isomorphism \(\Lambda\widehat\otimes_{\mathbf Z_p}F^{\rm ab}\to I\): the chosen images give a basis modulo the maximal ideal and the square change-of-basis matrix over this complete local ring is invertible. Taking continuous \(F_0\)-coinvariants of \(0\to I\to\Lambda\to\mathbf Z_p\to0\) therefore gives an exact sequence
\[
 0\longrightarrow F_0^{\rm ab}\longrightarrow
 \mathbf Z_p[P]\otimes F^{\rm ab}\longrightarrow
 \mathbf Z_p[P]\longrightarrow\mathbf Z_p\longrightarrow0.
\]
The regular module \(\Lambda\) is free over \(\mathbf Z_p[[F_0]]\) since the index is finite. All maps respect \(P\rtimes H\), with \(P\) translating its group ring and \(H\) acting diagonally. This proves the second character identity. This use of equivariant \(p\)-rank representations is related to Nakajima's equivariant Deuring–Shafarevich formula and Borne's treatment of automorphism actions. [Free pro-p Magnus algebra](https://www.sciencedirect.com/science/article/pii/S0021869323003095). [On p-rank representations](https://arxiv.org/abs/math/0402340).

Dualize the second identity and subtract it and its dual from the first. The constants cancel, proving induction for \(\Delta\). Mackey's double-coset formula followed by taking \(J\)-invariants gives the result, using \(\dim\Delta_D^K=2\delta(D/K)\).

## Computing the answer with cyclic quotients alone

Let \(P\) act freely and normally on \(U\). For a prime-to-\(p\) element \(g\) the subgroup \(P\langle g\rangle\) splits with complement \(\langle g\rangle\), regardless of the rest of \(G\). Its restriction in the induction identity gives \(\Delta_U(g)=|C_P(g)|\Delta_D(\bar g)\). For an element \(g\in J\) of order divisible by \(p\), the Sylow \(p\)-subgroup of \(\langle g\rangle\) acts freely because \(J\) acts tamely. Apply induction to this cyclic group with that Sylow subgroup and its prime-to-\(p\) complement. No coset of the complement is fixed by \(g\); hence \(\Delta_U(g)=0\). These arguments include \(g=1\) in the first identity.

In the average over \(J\) group the remaining terms by the cyclic subgroup \(C\) they generate. Its generators all have the same centralizer in \(P\), and \(C\to\bar C\) is an isomorphism. For each \(T\le C\), the sum of \(\Delta_D\) over \(\bar T\) is \(2|T|\delta(D/\bar T)\) by the rational norm projector. Ordinary divisor Möbius inversion now gives the stated formula. This removes all choices of characteristic-zero character lifts from its inputs. Tameness and freeness cannot simply be dropped. On the Artin–Schreier curve \(y^p-y=x^m\), with \(m>1\) prime to \(p\), the quotient by translations is rational, the \(p\)-rank is zero by Deuring–Shafarevich, and the genus is \((m-1)(p-1)/2\) by the single jump \(m\). Taking \(P=1,J=\mathbf F_p\) violates the formula if wild \(J\) is allowed. Taking \(J=1,P=\mathbf F_p\) violates it if \(P\) can ramify.

## The exact cost of noncentral inertia

Take \(H=\langle\tau\rangle\) of order two. Schur–Zassenhaus makes the involution above each branch point \(P\)-conjugate to \(\tau\). Among the \(d\) points over any one of the \(b\) ramification points of \(D/C\), exactly \(c\) are fixed by \(\tau\), by the torsor argument. These give unramified sheets in \(V/C\); the other pairs give simple ramification. Hurwitz yields its stated genus. The double cosets for \(J=H\) are its orbits on \(P\): \(c\) singleton orbits contribute \(\delta(C)\), and \((d-c)/2\) two-element orbits contribute \(\delta(D)\).

For a characteristic elementary \(p\)-central filtration of \(P\), fixed points under the involution lift from each quotient to the preceding group by coprime conjugacy on the invariant kernel. The number of fixed points is the product of the sizes of the plus eigenspaces. Consequently \(d/c\), which counts the conjugates of \(\langle\tau\rangle\), is the product of the minus sizes, and is at least \(p\) whenever inertia is noncentral.

## Inertia visible in the Frattini quotient

Let \(K\) be the kernel of the complement's action on \(P/\Phi(P)\). It centralizes \(P\): the kernel of \(\operatorname{Aut}(P)\to\operatorname{Aut}(P/\Phi(P))\) is a \(p\)-group by the Burnside basis theorem. If some \(1\ne t\in K\) fixes a point of \(D\), restrict to \(P\times\langle t\rangle\). A lift of the fixed point is fixed by \(t\) since every coprime twist on the \(P\)-torsor fibre is trivial when the action on \(P\) is trivial. The curve \(V=U/\langle t\rangle\) is étale of degree \(|P|\) over \(D/\langle t\rangle\), by the same direct-product inertia calculation (all inertia lies in the complement). The quotient \(U\to V\) ramifies.

When \(\delta(D)=\delta(D/H)\), the rational Jacobian complement of \(J(D/H)\) in \(JD\) is ordinary by additivity of dimension and \(p\)-rank. The complement of each intermediate \(J(D/\langle t\rangle)\) is ordinary too. Étale Hurwitz and Deuring–Shafarevich give \(\delta(U)=|P|\delta(D)=|P|\delta(D/\langle t\rangle)=\delta(V)\). Thus the complementary abelian variety to \(JV\) in \(JU\) is ordinary. Every homomorphism from this complement to a Jacobian having no ordinary simple factor is zero. An actual map \(h:U\to Y\) to such a hyperbolic curve then satisfies \(h_*t_*=h_*\) rationally and integrally, since the Hom group is torsion-free. On the Abel image of \(Y\), \(h\circ t\) and \(h\) differ by a translation. A translation stabilizing a hyperbolic Abel curve is trivial: the cyclic group it generates is finite and free, and acts trivially on the Jacobian, forcing unchanged quotient genus by the rational norm projector in violation of étale Hurwitz. Hence \(h\) descends to \(V\) and cannot be étale. The argument needs only \(\delta(D)=\delta(D/\langle t\rangle)\) for the element tested.

Finally a cyclic tame inertia subgroup acts semisimply on \(P/\Phi(P)\). If its order is divisible by \(\ell^b\), faithfulness on inertia gives an eigenvalue with order divisible by \(\ell^b\); its degree over \(\mathbf F_p\) is at least the multiplicative order of \(p\) modulo \(\ell^b\). For \(H=C_\ell\) and nontrivial inertia, a nontrivial irreducible summand gives the asserted semidirect quotient. The Galois closure of an étale \(p\)-group-monodromy refinement over \(D/H\) still has \(p\)-kernel over \(D\), by composing the conjugate étale \(p\)-extensions; any actual étale map on the refinement pulls back étale to that closure.

[Statement](../../../Theorems/jacobians/ordinary_covers/genus_and_p_rank_costs_for_every_quotient_above_an_unramified_p_group.md).
