# Proof by taking two traces of a quadratic differential and adjunction on \(T\times T\)

[Statement](../../Theorems/recognition/separating_two_etale_maps_by_deforming_the_target.md). By Riemann–Hurwitz both maps have the same degree \(d\) and \(g_W-1=d(g-1)\). A tangent class \(\xi\in H^1(T,T_T)\) lifts as required exactly when \(u^*\xi=v^*\xi\) in \(H^1(W,T_W)\), by [marked deformation theory](../../Definitions/marked_curve_deformations.md). By Serre duality, the codimension of this subspace in \(H^1(T,T_T)\) equals the rank of
\[
  \operatorname{Tr}_u-\operatorname{Tr}_v:H^0(W,\omega_W^{\otimes2})\longrightarrow H^0(T,\omega_T^{\otimes2}).
\]

## Ruling out \(u^*+v^*=0\) on the Jacobian

Assume \(u\ne v\), and if \(T\) is hyperelliptic with hyperelliptic involution \(\iota\), assume also \(v\ne\iota\circ u\). We claim that the homomorphism \(u^*+v^*:J(T)\to J(W)\) is **nonzero**.

Suppose for contradiction that \(u^*+v^*=0\) on \(J(T)\). Let \(\Gamma_0=(u,v)(W)\subset T\times T\) be the reduced irreducible image curve, let \(\nu:\widetilde\Gamma_0\to\Gamma_0\) be its normalization, and factor \((u,v)\) as \(W\xrightarrow{\psi}\widetilde\Gamma_0\xrightarrow{(u_0,v_0)}T\times T\). Since \(u=u_0\circ\psi\) and \(v=v_0\circ\psi\) are finite étale between smooth curves, the transitivity of differents forces \(\psi,u_0,v_0\) to be finite étale as well; set \(d_0=\deg u_0=\deg v_0\ge1\). Because \(\psi^*\circ(u_0^*+v_0^*)=u^*+v^*=0\) on the connected group \(J(T)\) and \(\ker(\psi^*:J(\widetilde\Gamma_0)\to J(W))\) is finite, we have \(u_0^*+v_0^*=0\) on \(J(T)\).

Fix a basepoint \(x_0\in T\). For every \(x\in T\), applying \(v_{0*}:J(\widetilde\Gamma_0)\to J(T)\) to \(u_0^*([x-x_0])+v_0^*([x-x_0])=0\) gives \(v_{0*}u_0^*([x-x_0])+d_0[x-x_0]=0\) in \(J(T)\). Put \(D_2=v_{0*}u_0^*(x_0)+d_0x_0\) and \(D_1=u_{0*}v_0^*(x_0)+d_0x_0\), both effective divisors of degree \(2d_0\) on \(T\), and consider the divisor
\[
  D = \Gamma_0 + d_0\Delta - (T\times D_2) - (D_1\times T)
\]
on \(T\times T\). For any \(x\in T\) with uniformizer \(t_x\), the projection \(\mathrm{pr}_1|_{\Gamma_0}:\Gamma_0\to T\) is finite flat, and at every point \((x,y)\in\Gamma_0\) the integral closure \(A\hookrightarrow\widetilde A\) of \(\mathcal O_{\Gamma_0,(x,y)}\) has finite-length cokernel \(\widetilde A/A\); applying the snake lemma to multiplication by \(t_x\) gives \(\operatorname{len}(A/t_x A)=\operatorname{len}(\widetilde A/t_x\widetilde A)\), so the Cartier pullback of \(\Gamma_0\) to \(\{x\}\times T\) is identically \(v_{0*}u_0^*(x)\). Hence \(\mathcal O_{T\times T}(D)|_{\{x\}\times T}\cong\mathcal O_T(v_{0*}u_0^*(x)+d_0x-D_2)\cong\mathcal O_T\) for every \(x\in T\), and symmetrically \(\mathcal O_{T\times T}(D)|_{T\times\{x_0\}}\cong\mathcal O_T\). By the seesaw theorem, \(\mathcal O_{T\times T}(D)\cong\mathcal O_{T\times T}\), so
\[
  \Gamma_0 \ \sim\ -d_0\Delta + (T\times D_2) + (D_1\times T)
\]
on \(T\times T\). Computing intersection numbers directly from this linear equivalence (using \(\Delta^2=2-2g\), \(\Delta\cdot(T\times D_2)=\Delta\cdot(D_1\times T)=2d_0\), and \((T\times D_2)\cdot(D_1\times T)=4d_0^2\)) gives
\[
  \Gamma_0\cdot\Gamma_0 = d_0^2(2-2g)-8d_0^2+8d_0^2 = -2(g-1)d_0^2.
\]
Since \(K_{T\times T}=\mathrm{pr}_1^*K_T+\mathrm{pr}_2^*K_T\) satisfies \(K_{T\times T}\cdot\Gamma_0=2d_0(2g-2)\), the adjunction formula on \(T\times T\) yields
\[
  2p_a(\Gamma_0)-2 = \Gamma_0\cdot(\Gamma_0+K_{T\times T}) = 2(g-1)d_0(2-d_0).
\]
On the other hand, \(\widetilde\Gamma_0\) is the normalization of \(\Gamma_0\) and \(u_0:\widetilde\Gamma_0\to T\) is finite étale of degree \(d_0\), so \(2(g-1)d_0=2g(\widetilde\Gamma_0)-2\le 2p_a(\Gamma_0)-2=2(g-1)d_0(2-d_0)\). Dividing by \(2(g-1)d_0>0\) forces \(d_0=1\).

Thus \(u_0,v_0\) are isomorphisms and \(\Gamma_0=\Gamma_\sigma\) is the graph of the automorphism \(\sigma=v_0\circ u_0^{-1}\in\operatorname{Aut}(T)\), with \(v=\sigma\circ u\) and \(\sigma\ne\mathrm{id}_T\) (as \(v\ne u\)). Restricting \(\Gamma_\sigma+\Delta\sim(T\times D_2)+(D_1\times T)\) to \(\{x\}\times T\) gives \(x+\sigma(x)\sim x_0+\sigma(x_0)\) for every \(x\in T\). The degree-two line bundle \(L=\mathcal O_T(x_0+\sigma(x_0))\) therefore admits infinitely many distinct effective divisors \(x+\sigma(x)\in|L|\), so \(h^0(T,L)\ge2\). Since \(g\ge2\), \(|L|\) is basepoint-free and defines a degree-two morphism \(\phi:T\to\mathbf P^1\), which is necessarily separable (otherwise \(g(T)=0\)) and satisfies \(\phi\circ\sigma=\phi\). Hence \(T\) is hyperelliptic and \(\sigma=\iota\), contradicting \(v\ne\iota\circ u\).

## Sharp rank bound of \(\operatorname{Tr}_u-\operatorname{Tr}_v\)

Because \(u^*+v^*:J(T)\to J(W)\) is nonzero and the Abel–Jacobi image of \(T\) generates \(J(T)\), the morphism
\[
  \Phi:T^{g-1}\longrightarrow\operatorname{Pic}^0(W),\qquad
  (x_1,\dots,x_{g-1})\longmapsto\left[\sum_{j=1}^{g-1}\bigl(u^*(x_j)+v^*(x_j)\bigr)-K_W\right],
\]
is nonconstant (holding \(x_2,\dots,x_{g-1}\) fixed varies the value by a translate of \((u^*+v^*)\circ\mathrm{aj}_{x_0}\)) and hence nonzero on a nonempty Zariski open subset of \(T^{g-1}\). Likewise, the condition that the \(2(g-1)\) fibres \(u^{-1}(x_j),v^{-1}(x_j)\) (\(1\le j\le g-1\)) be pairwise disjoint defines a Zariski open subset \(U_0\subset T^{g-1}\), which is nonempty by choosing \(x_1,\dots,x_{g-1}\) successively away from the finite coincidence image \(u(\{u=v\})\) and the finitely many \(u\)- and \(v\)-images of the previously selected fibres.

Pick \((x_1,\dots,x_{g-1})\in U_0\) with \(\Phi(x_1,\dots,x_{g-1})\ne0\), and set \(E=\sum_{j=1}^{g-1}(u^*(x_j)+v^*(x_j))\) on \(W\). Then \(T_W(E)\) has degree \(-(2g_W-2)+2d(g-1)=0\) and nontrivial class \(\Phi(x_1,\dots,x_{g-1})\ne0\) in \(\operatorname{Pic}^0(W)\), whence \(H^0(W,T_W(E))=0\). By Serre duality, \(H^1(W,\omega_W^{\otimes2}(-E))=0\), so evaluation
\[
  H^0(W,\omega_W^{\otimes2})\longrightarrow\bigoplus_{w\in E}\omega_W^{\otimes2}|_w
\]
is surjective. For each \(1\le j\le g-1\), pick one point \(w_j\in u^{-1}(x_j)\) and choose \(q_j\in H^0(W,\omega_W^{\otimes2})\) nonzero at \(w_j\) and vanishing on \(E\setminus\{w_j\}\). Because the \(2(g-1)\) fibres are pairwise disjoint, the quadratic differential \(\eta_j=(\operatorname{Tr}_u-\operatorname{Tr}_v)(q_j)\in H^0(T,\omega_T^{\otimes2})\) vanishes at \(x_i\) for all \(i\ne j\) and is nonzero at \(x_j\). Therefore \(\eta_1,\dots,\eta_{g-1}\) are linearly independent in \(\operatorname{im}(\operatorname{Tr}_u-\operatorname{Tr}_v)\), proving that the deformation subspace has codimension at least \(g-1\) (dimension at most \(2g-2\)). For \(g\ge3\) and arbitrary \(u\ne v\), omitting the last point already gives \(\deg T_W(E)=-2d<0\) and hence codimension at least \(g-2\).

## Passing to curves over the ground field

Fix \(g\ge2\), \(d\le D\), and an integer \(n\ge3\) not divisible by \(p\). Over the smooth fine moduli scheme \(\mathcal M_g[n]\) (of dimension \(3g-3\)), the relative scheme \(\mathcal S_d\) parametrizing connected finite étale covers \(u:W\to T\) of degree \(d\) together with a second finite étale map \(v:W\to T\) is of finite type: the genera are fixed, maps are parametrized by graphs of fixed Hilbert polynomial using tricanonical embeddings, and étaleness and \(u\ne v\) are open conditions. The hyperelliptic locus \(\mathcal H_g[n]\subset\mathcal M_g[n]\) is closed, and over it the universal curve carries its canonical hyperelliptic involution \(\iota\) (the deck involution of the degree-two relative canonical map), so the condition \(v=\iota\circ u\) cuts out a closed subscheme over \(\mathcal H_g[n]\). Removing it leaves a locally closed finite-type subscheme \(\mathcal S_d^\circ\subset\mathcal S_d\) whose geometric points are precisely the triples \((T,W,u,v)\) with \(u\ne v\) and (when \(T\) is hyperelliptic) \(v\ne\iota\circ u\).

At every geometric point \(x=(T,W,u,v)\) of \(\mathcal S_d^\circ\), the forgetful morphism \(\mathcal S_d^\circ\to\mathcal M_g[n]\) has trivial relative Zariski tangent space: finite étale covers lift uniquely across nilpotent thickenings, \(H^0(W,T_W)=0\), and \(H^0(W,v^*T_T)=0\). Thus the differential injects \(T_{\mathcal S_d^\circ,x}\) into the subspace of \(H^1(T,T_T)\) where \(u^*\xi=v^*\xi\), which has dimension at most \(2g-2\). Therefore \(\dim\mathcal S_d^\circ\le2g-2\). Taking the closure of the finite union of the images of \(\mathcal S_d^\circ\) in \(\mathcal M_g\) for \(1\le d\le D\) gives a closed subset of dimension at most \(2g-2\), strictly smaller than both \(\dim\mathcal M_g=3g-3\) (for \(g\ge2\)) and \(\dim\mathcal H_g=2g-1\) (for \(g\ge2\)). For \(g\ge3\), adjoining \(\mathcal H_g\) excludes a closed subset of dimension at most \(2g-1\) outside which every degree-\(\le D\) cover has a unique étale map to \(T\). Over a geometric generic point of \(\mathcal M_g\), \(\mathcal H_g\), or any non-hyperelliptic locus of dimension at least \(2g-1\), the generic point misses every one of these closed loci simultaneously across all \(D\ge1\).

## Ensuring the group action

Start with a rational nodal stable curve obtained by identifying \(g\) disjoint pairs of points (\(g\ge3\)). Take a copy of the normalization for each element of \(G\). For the \(i\)-th node glue from copy \(s\) to copy \(s h_i\), with the \(h_i\) generating \(G\). This gives a connected étale cover with left \(G\)-action, including at the nodes. Every subgroup quotient has rational components. For all these curves Frobenius on \(H^1(\mathcal O)\) in positive characteristic is bijective by the normalization sequence, which computes it on the cohomology of the dual graph.

Smooth the base nodes in the given characteristic, using the [deformation space of stable curves](https://stacks.math.columbia.edu/tag/0E99) with a smoothing parameter for each node. The cover and group action extend over a complete local trait by [invariance of finite étale covers for a proper family over a henselian local ring](https://stacks.math.columbia.edu/tag/0BQC). The lifted map is a torsor by the same equivalence. Geometric connectedness follows from upper semicontinuity of \(h^0(\mathcal O)\). Invertibility of Frobenius on \(H^1(\mathcal O)\) persists on the smooth generic fibres by cohomology and base change and openness of nonvanishing of the determinant.

The stack of such connected étale \(G\)-covers is étale over the smooth target moduli stack in the sense of étale local charts, by finite type and unique infinitesimal lifting including the action. Its nonempty ordinary locus (or the full stack in characteristic zero) therefore has open image. Intersect with the dense open above and take a point over the algebraically closed ground field.

## All spans at the chosen bound

The two composites from the source to \(T\) agree by uniqueness. The source therefore maps to one component of the fibre product over \(T\), and the map to that component is étale. The components correspond to the diagonal \(G\)-orbits on \(G/A\times G/B\), with stabilizers as displayed. Conversely both projections from any component are étale by base change.
