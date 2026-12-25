# Proof of alternating monodromy and independent Roquette coordinates

## Alternating monodromy

Normalize the distinguished pair to \(0,\infty\). The intermediate double \(T\to R\) is \(z^2=x\), with \(w=y/z\) satisfying \(w^2=z^{2q-2}-1\). Put
\[
 u=y+\lambda z^q,\qquad
 \lambda=\frac{\zeta-1}{\zeta+1},\qquad 1\ne\zeta\in\mu_{q-2}.
\]
The second ordinate is \(Y=cu\) for the nonzero scalar of the [construction](one_weierstrass_fibre_on_abelian_roquette_covers.md). The source \(C\) is the connected normalized base change of \(T\to\mathbf P^1_u\) by \(R'\to\mathbf P^1_u\), \(X^q-X=c^2u^2\). The first leg has the asserted Galois group. Its translations act by the whole translation group on \(R'\), whose quotient is rational. Averaging over them kills the second Jacobian pullback, proving the norm assertion.

### Double transitivity before base change

The poles of \(u\) on \(T\) are the two infinities of order \(q\), since \(\lambda\ne\pm1\). The map is étale at finite points by \(du=-dz/w\). Its generic sheets have distinct nonzero coordinates \(z\), with
\[
 z^{2q}-z^2=(u-\lambda z^q)^2.
\]
For a second distinct sheet put \(r=z'/z,\ U=u/z^q,\ Z=z^{2-2q}\). The pair equations become
\[
 Z=1-(U-\lambda)^2,\qquad
 (r^2-1)U^2+2\lambda(r^q-r^2)U+(1-\lambda^2)(r^{2q}-r^2)=0.
\]
The ratio cannot be constant. Indeed \(U\) varies and all three coefficients could vanish only at \(r=1\).

The discriminant divided by \(4r^2\) is
\[
 H=\lambda^2(r-1)^{2q}-(r^2-1)(r^{2q-2}-1).
\]
Its derivative is \(-2r(r^{2q-4}-1)\) with simple roots. Zero is not a root of \(H\). At \(r^{q-2}=1\) the value is \((\lambda^2-1)(r^2-1)^2\), vanishing only at \(1\). At \(r^{q-2}=-1\) it is \(\lambda^2(r^2+1)^2-(r^2-1)^2\), vanishing exactly at the two points with \(r^2=\zeta^{\pm1}\) and the specified sign. Each square has one root of each sign since \(q-2\) is odd. Hence \(H\) has three double roots and \(2q-6>0\) simple roots. The quadratic is irreducible.

At the double root with \(r^2=\zeta,\ r^q=-r^2\), its repeated \(U\)-value is \(1+\lambda\). The leading coefficient is a unit. The two branches on the normalization have \(U\)-values differing to order exactly one, by the discriminant. On at least one branch \(U-(1+\lambda)\) has order one. There \(Z\) has a simple zero. Thus adjoining \(1/z\) with \((1/z)^{2q-2}=Z\) gives the full degree by Eisenstein. These equations recover \(u,z,z'\) and both \(w\)'s. They give a single off-diagonal component, proving double transitivity.

### Identifying the group

The local Galois closure at infinity has group \(\mathbf F_q^+\). Indeed \(R'\) has the unique point at infinity, totally ramified of degree \(q\) over \(u\), and \(C\to R'\) is étale. Each completion of \(T\) embeds into that same local extension and has degree \(q\), so equals it. Inertia normally generates over the line. In particular the group is contained in \(A_{2q}\) since \(p\) is odd.

Now let \(a\ge2\). Apply the [classification of doubly transitive groups, §2.2, Table 2](https://www.degruyterbrill.com/document/doi/10.1515/jgth-2023-0062/html). Degree \(2p^a\ge50\) excludes affine groups, the exceptional list, odd Suzuki degrees and symplectic degrees \(2^{h-1}(2^h\pm1)\). Unitary and Ree degrees \(t^3+1\) have a factorization \((t+1)(t^2-t+1)\) into factors greater than two with gcd dividing three, impossible here. For a projective degree \(1+t+\cdots+t^{d-1}\) we need \(t\) odd and \(d=2m\) even. At \(m>1\) the factors \(t^m+1\) and \(1+\cdots+t^{m-1}\) are greater than two with gcd dividing two, again impossible.

The remaining projective possibility is a subgroup of \(\operatorname{P\Gamma L}_2(t)\) with \(t=2q-1\). Its intersection with \(\operatorname{PGL}_2(t)\) has cyclic Sylow \(p\)-subgroups, since the nonsplit torus contains the full \(p\)-part. The field group is cyclic. Thus elementary abelian inertia of rank \(a\) forces \(a=2\) and \(p\) dividing the field degree. But \(t=2p^2-1<3^p\), so the odd prime power \(t\) has field degree less than \(p\). This leaves only \(A_{2q}\).

Finally the Galois base change by \(R'\) has abelian group. It is linearly disjoint from the Galois closure just obtained because the latter has perfect group, so the second leg still has monodromy \(A_{2q}\).

[Statement](../../Theorems/bolza/alternating_reverse_monodromy_of_roquette_self_covers.md#alternating-monodromy)

## Independent coordinates

On \(R_q\) take the [asymmetric return](#alternating-monodromy). The left action is regular of order \(2q\), solvable with factors \(C_2\) and \(a\) copies of \(C_p\). The right action is natural alternating, with point stabilizer \(A_{2q-1}\). Thus the [signed vector](composition_factors_give_an_etale_commensurability_invariant.md) is \(v_q\). For any actual \(X\leftarrow Z\to R_q\), compose this common cover, the return, and the reverse of the first span. Every choice of connected components gives the required vector on \(X\), also after joint normalization. Its indicated projection is a unit coordinate because all \(2p^a\) are even, distinct and at least fifty. Sending each basis vector back to \(v_q\) is a section.

In degree \(d<2q\), all four groups used to calculate the vector have order at most \(d!<|A_{2q}|\). At equality of degrees with \(2q\), both stabilizers still have order less than \(|A_{2q}|\). A positive coordinate therefore requires a factor \(A_{2q}\) in the right monodromy itself. Its order is at least \((2q)!/2\), giving the claim by uniqueness of the index-two subgroup of the symmetric group. Componentwise additivity gives the assertion about compositions.

Finally the [positive common cover](etale_bolza_maps_on_quadratic_fibre_products_of_roquette_curves.md) supplies the necessary two actual legs for \(q=25\).

[Statement](../../Theorems/bolza/alternating_reverse_monodromy_of_roquette_self_covers.md#independent-coordinates)

## Degree ten

Use the [ratio-of-sheets calculation](#alternating-monodromy) at \(q=5\). It gives double transitivity for the auxiliary map to \(u\), with inertia \(C_5\) of break two at infinity and no other branch. By the [doubly transitive list, Table 2](https://www.degruyterbrill.com/document/doi/10.1515/jgth-2023-0062/html) the geometric group is \(A_{10}\) or \(\operatorname{PSL}_2(9)\) in degree ten. Indeed it is generated by elements of order five, so lies in the alternating group and maps trivially to the outer group of \(\operatorname{PSL}_2(9)\).

### Embedding into a degree-six splitting field

For either nontrivial cube root \(\zeta\), the phase \(\lambda=(\zeta-1)/(\zeta+1)\) satisfies \(\lambda^2=2\). Put \(t=u/\lambda\), so \(T\to\mathbf P^1_t\) has function-field equation
\[
 2(t-z^5)^2=z^{10}-z^2,
\]
and \(y=\lambda(t-z^5),\ x=z^2\) show \(k(T)=k(t,z)\). Let \(L/k(t)\) be the splitting field of the separable degree-six polynomial
\[
 Q(X)=X^6+3X^2-t^2 X+1\in\mathbf F_5(t)[X].
\]
Factor \(Q(X)=(X^3+aX^2+bX+c)(X^3-aX^2+dX+e)\) in \(L[X]\) by splitting its six roots into two triples. Put \(v=a^2,\ p=b-d,\ q=e-c\), and \(s=t^2\). Equating coefficients in characteristic five yields \(b+d=v\), \(bd=p^2-v^2\), \(c+e=ap\), \(ce=1\), hence \(q^2=vp^2+1\), and \(aq=v^2-p^2+3\). Squaring \(aq\) gives
\[
 p^4+(2v^2-1)p^2+(v^4+v^2-v-1)=0.
\]
From \(-2s=2(be+cd)=p(av+q)\), squaring and substituting \(aq,q^2\) gives \(s^2=vp^4-(3v^3+v+1)p^2\). Eliminating \(p^4\) cancels the \(v^3,v\) terms in \(p^2\) modulo five and leaves
\[
 p^2=-s^2-v^5-v^3+v^2+v.
\]
Necessarily \(v\ne0\) (otherwise \(p^2=3\) and \(s^2=2\), impossible for transcendental \(t\)). Completing the square in the \(p^2\)-quadratic gives \(y_0^2=3v(v+2)\) for \(y_0=p^2+v^2+2\in L\). Setting \(u=3y_0/v\in L\) gives \(u^2=2+4/v\), hence \(v=4/(u^2-2)\) (so \(u^2\ne2\)) and \(p^2=2uv-v^2-2\). Substituting into \(s^2\) yields
\[
 t^4=s^2=2\,\frac{(u+1)^4(u+2)^4(u^2-u+2)}{(u^2-2)^5},
\]
so \(u\ne-1,-2\). Put \(f=(u^2-2)/((u+1)(u+2))\in L\) and \(g=2(u^2-u+2)/(u^2-2)\in L\), so \(t^4 f^4=g\). Then \(z=-tf\in L\) satisfies \(z^4=g\) and
\[
 2(t-z^5)^2-(z^{10}-z^2)=t^2\bigl(f^2(g^2+1)-fg+2\bigr)=0,
\]
as expanding \((u+1)^2(u+2)^2\bigl(f^2(g^2+1)-fg+2\bigr)\) vanishes identically modulo five.

Since \(2(t-z^5)^2=z^{10}-z^2\) is irreducible of degree ten over \(k(t)\), this embeds \(k(T)\) into \(L\) over \(k(t)\). The geometric monodromy of \(T\to\mathbf P^1_t\) therefore has order dividing \(6!=720\), ruling out \(A_{10}\).

This leaves the simple group \(\operatorname{PSL}_2(9)\simeq A_6\) of order \(360\), unchanged by the cyclic five base change to the second Bolza curve. Its point stabilizer is a Borel group \(C_3^2\rtimes C_4\). Subtracting these and the regular dihedral factors gives the stated vector. Projecting to \(A_6\) and \(A_{50}\) gives the two independent unit coordinates.

[Statement](../../Theorems/bolza/alternating_reverse_monodromy_of_roquette_self_covers.md#degree-ten)

## Iteration

Identify all fields using a chosen compatible sequence of components. Write \(U_i\) for the deck group of \(X_i\) in the common maximal étale field, and \(P_{j,m}=\bigcap_{i=j}^m U_i\). All groups compared by index are compact open. The field of \(P_{j,m}\) is the compositum on that interval by joint minimality of each edge.

### Connectedness and the intermediate actions

Build from the right. The part already built over \(X_i\) has solvable monodromy, since a tower of solvable covers has solvable Galois closure. Its closure is disjoint from the \(T\)-closure of \(C_i\to X_i\), as a nonabelian simple group has no nontrivial solvable quotient. Thus the product stays connected and the new projection still has monodromy \(T\). Over \(X_{i-1}\) it again has solvable monodromy by base change and composition. This proves both full degree counts. In groups, every inclusion \(P_{j-1,m}\subset P_{j,m}\) has index \(n\) and the prescribed \(T\)-action.

### Recovering the intermediate fields

Set \(V=P_{m-1,m}\), \(P=P_{0,m}\) and \(H=U_0\cap U_m\). In the last action \(\pi:U_m\to T\), the subgroup \(V\) is the inverse image of a point stabilizer \(T_1\). In fact \(\pi(P)=T_1\). Descend the chain from \(V\) to \(P\). At each step the smaller subgroup is maximal by primitivity and its core has index \(|T|\) in the preceding subgroup. A map into \(T_1\) cannot have its kernel inside that smaller subgroup, by normality and the order bound. Its image therefore does not shrink.

If \(H\) is not contained in \(V\), then \(\pi(H)=T\), since \(P\subset H\). But the action of \(H\) on \(H/(H\cap V)\) is a quotient of its coset action on \(H/P\). The latter is solvable by restriction from \(U_0/P\), where this notation denotes the coset set. This contradicts the nonsolvable \(T\)-action. Thus \(H\subset V\), so the join of the outer fields contains \(k(X_{m-1})\). Induction recovers the full chain, proving joint minimality. Mixed norms compose over connected products by finite étale base change.

### Counting degree losses

For any three compact open subgroups \(A,B,C\) one has
\[
 [A:A\cap C]\le [A:A\cap B\cap C]\le [A:A\cap B][B:B\cap C].
\]
The ratio of the middle term to the first is an integer. In the step \(A=U_Y,\ B=U_i,\ C=U_{i+1}\) the second factor \([U_Y\cap U_i:U_Y\cap U_i\cap U_{i+1}]\) is an orbit size of a subgroup on \(n\) sheets. It need not divide \(n\) for a general solvable action.

A proper orbit has size at most \(n-1\), or at most \(n/2\) for a regular left action. Thus every strict inequality \(d_{i+1}<n d_i\) costs a factor of at least \(b\). Applying the index inequality through \(U_Y\) between \(U_0,U_m\) gives \(n^m\le e_0d_m\). Consequently the product of all loss factors is at most \(e_0d_0\). Equality at a step in both index inequalities says exactly that the fibre product is connected and no field is lost on passing to the outer join. The mixed norm assertion follows again by base change.

### Constant alternating monodromy on the additive-polynomial families

For the \(d\)-parameter [additive-polynomial family](../partners/higher_dimensional_families_of_coreless_spans_from_additive_polynomials.md) \(\mathcal X_1\xleftarrow{f}\mathcal Z\xrightarrow{h}\mathcal X_2\) over \(\mathbf A^d_k\) (\(p\ge5\), \(a=c+db\ge3\)), substituting \(V=2V_0\) at \(\alpha=0\) uses \(2^q=2\) in \(\mathbf F_p\) to identify \(Z_0\) with the degree-\(2q\) Roquette common cover of [maps with one common Weierstrass fibre](one_weierstrass_fibre_on_abelian_roquette_covers.md) at \(b=0\) and nontrivial phase \(r=(1+\lambda)/(1-\lambda)\in\mu_{q-2}\setminus\{1\}\). By the [alternating monodromy](#alternating-monodromy) theorem above, \(h_0:Z_0\to X_{2,0}=R_q\) has geometric monodromy group \(G_0=A_{2q}\).

Since \(h:\mathcal Z\to\mathcal X_2\) is finite étale of degree \(2q\) over all of \(\mathbf A^d_k\), the \(S_{2q}\)-torsor \(\mathcal P=\mathcal Z^{\times_{\mathcal X_2}2q}\setminus\Delta\) of fibre orderings is finite étale over \(\mathcal X_2\) and hence smooth and proper over \(\mathbf A^d_k\). Its Stein factorization \(\mathcal P\to S'\to\mathbf A^d_k\) therefore has \(S'\to\mathbf A^d_k\) finite étale with \(S_{2q}\)-action whose geometric fibres are the sets of geometric connected components of \(\mathcal P_{\bar s}\), acted on transitively by \(S_{2q}\) with point stabilizer equal to the geometric monodromy group \(G_{\bar s}\) of \(h_{\bar s}\). Because \(\mathbf A^d_k\) is connected, the stabilizer subgroup \(G_{\bar s}\le S_{2q}\) is locally constant up to conjugacy in \(S_{2q}\) and therefore equals \(A_{2q}\) at every closed point \(\alpha\in\mathbf A^d(k)\) and at the geometric generic point over \(K_0=\overline{k(\alpha_1,\dots,\alpha_d)}\).

Since \(c_0\in\overline{\mathbf F}_p^\times\) is a root of unity, the diagonal map \(T(\alpha_j)=c_0^{1-p^{jb}}\alpha_j\) has finite order \(N\ge1\), so the \(N\)-step chain \(X_{1,\alpha}\leftarrow Z_\alpha\to X_{1,T(\alpha)}\leftarrow\cdots\to X_{1,T^N(\alpha)}=X_{1,\alpha}\) returns to \(X_{1,\alpha}\). Each edge is coreless (hence jointly minimal), has solvable Galois left leg of group \(\mathbf F_p^a\rtimes\{\pm1\}\), and has right monodromy \(A_{2q}\). By the iteration result above, the \(N\)-fold fibre product is smooth, connected, and jointly minimal of degree \((2q)^N\) on both sides, and additivity of the [composition-factor invariant](composition_factors_give_an_etale_commensurability_invariant.md) yields \(Nv_q\in\Lambda(X_{1,\alpha})\).

For any prime-to-\(p\) integer \(m\ge1\), choose for each \(0\le i<N\) a solvable Galois approximate cover (not unramified) \(u_i:X_{1,T^i(\alpha),m}\to X_{1,T^i(\alpha)}\) (an abelian cover of degree at least two followed by a cyclic Kummer approximate cover (not unramified) of degree \(m\), as in [tame clump branching](../towers/tame_branching_along_a_clump_preserves_noncompactness.md)) ramified of exact order \(m\) over \(\{\infty_1\}\) and unramified elsewhere, setting \(u_N=u_0\). Let \(Z_{i,m}\) be any connected component of the normalized fibre product of \(X_{1,T^i(\alpha),m}\times_{X_{1,T^i(\alpha)}}Z_{T^i(\alpha)}\times_{X_{1,T^{i+1}(\alpha)}}X_{1,T^{i+1}(\alpha),m}\), which is a common cover of \(X_{1,T^i(\alpha),m}\) and \(X_{1,T^{i+1}(\alpha),m}\). Because \(Z_{i,m}\to Z_{T^i(\alpha)}\) is a pullback of two solvable approximate covers (not unramified) and \(Z_{T^i(\alpha)}\to X_{1,T^i(\alpha)}\) is solvable, \(Z_{i,m}\to X_{1,T^i(\alpha),m}\) has solvable monodromy, hence zero \([A_{2q}]\)-coordinate. Meanwhile, for separable extensions \(c(F_2/F_0)=j(\operatorname{Gal}(L/F_0))-j(\operatorname{Gal}(L/F_2))\) is additive in towers (whether ramified or étale), so
\[
  c\bigl(Z_{i,m}\to X_{1,T^{i+1}(\alpha),m}\bigr) + c(u_{i+1})
  = c\bigl(Z_{i,m}\to Z_{T^i(\alpha)}\bigr) + c\bigl(Z_{T^i(\alpha)}\to X_{1,T^{i+1}(\alpha)}\bigr).
\]
Since \(u_{i+1}\) and \(Z_{i,m}\to Z_{T^i(\alpha)}\) are solvable and \(c(Z_{T^i(\alpha)}\to X_{1,T^{i+1}(\alpha)})=[A_{2q}]-[A_{2q-1}]\), the \([A_{2q}]\)-coordinate of \(\delta(Z_{i,m})\) is \(1\). Composing the \(N\) spans \(Z_{0,m},\dots,Z_{N-1,m}\) and taking any connected component gives an element of \(\Lambda((X_{1,\alpha},m[\infty_1]))\) with \([A_{2q}]\)-coordinate \(N\), so projection to \([A_{2q}]\) surjects onto \(\mathbf Z\).

[Statement](../../Theorems/bolza/alternating_reverse_monodromy_of_roquette_self_covers.md#iteration)
