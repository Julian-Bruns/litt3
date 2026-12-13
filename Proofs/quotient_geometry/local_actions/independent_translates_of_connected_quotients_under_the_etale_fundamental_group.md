# Proof by prescribing jets on distinct sheets

[Statement](../../../Theorems/quotient_geometry/local_actions/independent_translates_of_connected_quotients_under_the_etale_fundamental_group.md)

By the [description of the connected kernel](lifting_finite_torsors_on_the_etale_tower.md), all pointed étale levels have the same \(\Lambda\). For connected targets the representation on \(\Lambda\) determines the torsor on a given level since the reduced part maps trivially. Pullbacks along maps from a common Galois refinement correspond to conjugates of the representation. A map to \(Z'\) over \(X\) is indexed by a coset of \(\Pi_{Z'}\) in \(\Pi\). Its restriction to \(Z\) is indexed by the image in \(D\). This gives the equivalence in the statement.

We first treat simultaneous products of the two kinds
\[
                        G_0\times L[a],
\]
where \(G_0\) occurs on affine space, \(L\) is connected reductive and \(q=p^a\) kills \(G_0\). One may take products of affine examples on a product of the spaces, since restriction to each axis gives full monodromy in that factor alone. Lower Frobenius kernels are quotients of higher ones on the appropriate inverse scalar twists. We allow either factor to be trivial.

## Matrices that extend across poles

A rational point \(M\in L^{(q)}(K)\) gives the right \(L[a]\)-torsor \(F^a(g)=M^{-1}\) over a function field \(K\). At a point it extends if \(M M_0^{-1}\) is integral in the group for some \(M_0\in F^a(L(K))\). Indeed left multiplication of \(g\) by a preimage of \(M_0\) changes the equation to the one for \(M M_0^{-1}\). These local extensions glue using the given generic identifications.

Use a [polynomial graph](finite_jets_generate_local_monodromy_and_preserve_it_on_an_affine_line.md) to realize \(G_0\) on the affine line. Embed it in \(\mathrm{GL}_m[a]\) by a faithful representation. The extended torsor has the above description by a polynomial matrix \(M(w)\) with polynomial inverse, since its extension to \(\mathrm{GL}_m\) is a vector bundle on the affine line and hence trivial. Substitute \(w=f\) with poles bounded by \(qR\). If at every pole
\[
                         f\equiv h^q\bmod\mathfrak m^{q l\,\mathrm{mult}(R)}
\]
for a sufficiently large fixed \(l\), take \(M_0=M(h^q)\). The product and its inverse are integral. Indeed the difference from the identity is a sum of terms with one factor \(f-h^q\) and a bounded number of other factors of pole order at most \(q\,\mathrm{mult}(R)\). The reduction to \(G_0\) then extends too. Its section of the finite quotient of the extended torsor extends by normality.

For \(L\), choose a maximal torus \(S\) of rank \(r\) in \(L^{(q)}\), and let \(U(\mathbf f)\) be the ordered product of its root group parameters. Use
\[
                          M=t\,U(\mathbf f),\qquad t=(t_1,\ldots,t_r)\in S(K).
\]
Require \(\operatorname{div}(t_i)=q(A_i-A)\) for effective divisors \(A_i,A\). Use poles bounded by \(qR\) for the functions \(\mathbf f\), and the same approximation by \(q\)-th powers, now with divisor
\[
                         l\big(R+\textstyle\sum_i(A_i+A)\big).
\]
Locally write \(t=t_{\rm unit}t_0\) with \(t_0\) a tuple of parameter powers divisible by \(q\). Take \(M_0=t_0 U(\mathbf h^q)\). In a faithful representation diagonal on \(S\), conjugation by \(t_0\) increases pole orders by at most a fixed multiple of \(q\sum_i\mathrm{mult}(A_i+A)\). As \(U\) and its inverse have polynomial entries, the same computation gives integrality in the closed subgroup for all sufficiently large fixed \(l\). Local power approximations can be taken in the function field by truncation.

## Independent torus coordinates

For a large prime \(\ell\nmid p|D|\) choose an étale cyclic \(\ell\)-cover of \(Z\) with ordinary Prym whose translates by \(D\) are pairwise distinct. Indeed no \(d\ne 1\) acts by a scalar on \(H^1(Z,\mathbf F_\ell)\), since its invariants are the cohomology of \(Z/\langle d\rangle\), of strictly intermediate dimension. Its eigenlines therefore account for \(O_D(\ell^{2g_Z-1})\) vectors. The same bound excludes characters with a nonzero multiple on [Raynaud theta](../../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md). This divisor meets \(\ell\)-torsion in \(O_Z(\ell^{2g_Z-2})\) points by cutting with \(g_Z-1\) general hyperplanes through zero pulled back by \([\ell]\). Avoiding it gives bijective Frobenius on the nontrivial character spaces, hence ordinariness of the Prym. A [permitted change of base](../../jacobians/changing_the_base_while_preserving_a_finite_etale_action.md#dominating-a-cover-of-an-intermediate-curve) makes \(Z'\) dominate this cyclic cover.

On the cyclic cover choose \(r\) lines of order \(q\) from the Prym, independent after raising to \(q/p\). This is possible since the ordinary Prym has dimension \((\ell-1)(g_Z-1)\). Pull them back and call them \(L_i\).

The regular logarithmic differentials \(dt_i/t_i\) for representatives \(\mathcal O(A_i-A)=L_i\) depend only on these lines. They are \(k\)-linearly independent even after taking any one translate per \(d\in D\) on a common Galois refinement. Indeed the map on \(p\)-torsion lines \(\mathcal O(B)\mapsto dz/z\), with \(\operatorname{div}z=pB\), is injective since \(dz=0\) means \(z\) is a \(p\)-th power. Independence over \(\mathbf F_p\) of Cartier-fixed forms implies independence over \(k\), by applying Cartier to a shortest normalized relation. The norm on the Prym is zero, so these forms lie in the sum of the nontrivial character spaces of the cyclic step. Distinct translates use disjoint sets of nontrivial characters on the joint elementary abelian cover because their cyclic character lines are distinct. Additional lifts preserve the spaces, and pullback of forms by separable maps is injective.

Make the genus as large as needed by a further permitted base change. Take \(A\) to be one point and obtain \(A_i\) by generating \(L_i(A)\) after [base change](../../jacobians/changing_the_base_while_preserving_a_finite_etale_action.md). Their degrees equal that of \(A\) with pullback understood.

## Making every choice of translates work

Here and below a permitted change means that \(Z\) stays connected over the new base. We use the [approximation and jet theorem](../../../Theorems/cartier_and_spin/pure_power_poles_for_primitives_on_an_etale_tower.md#approximation-by-powers) on the successive pullbacks of \(Z\). Place the poles of all the functions in \(qR\). They may be chosen in the vector space of functions satisfying the indicated power approximations. On one permitted level this space allows arbitrary \(q\)-jets over any \(N\) distinct points of the preceding curve, with the same prescriptions on their lifts. Points used for jets avoid the supports in the approximation.

Here \(N\) is fixed in advance. For example take
\[
           N=|D|^2(\dim L+1+\lceil\log_2 |G_0|\rceil).
\]
Choose \(R\) of degree \(N+1\) at the stage where \(A\) is chosen. At that stage take \(b=g-1\) on the intermediate curve so large that
\[
               q\big(l(N+1+2r)+N\big)<p b/(p-1).
\]
All divisorial costs other than the \(N\) marks scale with later degrees. Thus the hypotheses hold, and we may use the same permitted level for all choices of marks.

Take a Galois refinement of this last level over \(X\). Fix \(|D|\) maps from the refinement to the last intermediate curve inducing distinct maps to \(Z\). Above any one point of the refinement the images even on the preceding curve are distinct. We show full monodromy is possible for the product pulled back by this list.

Use the [jet generators](finite_jets_generate_local_monodromy_and_preserve_it_on_an_affine_line.md). For our matrix equation the jet at a regular point is \(M(0)M(t)^{-1}\), with first derivative \(-dM\,M^{-1}\) evaluated on the chosen tangent. Choose finitely many points on the refinement where the joint logarithmic differentials span the torus tangent space by evaluation. This takes at most \(r|D|\) points by the independence just proved. Prescribe zero jets for all \(\mathbf f\) and a constant jet for the affine-line parameter there. The joint subgroup contains these torus directions with trivial affine factor. At additional points set all root parameters to zero in value and vary one first derivative in one sheet at a time, keeping the affine parameter constant to order \(q-1\). This adds each root direction, scaled by a nonzero torus weight, to a torus vector. The resulting jets in the \(L[a]\) factors have derivatives spanning the full Lie algebra.

These full-length jets generate the whole product of the twisted \(L[a]\), with trivial \(G_0\) components. Indeed take jets with a basis of derivatives and multiply them in independent variables. This gives a morphism from the product of truncated discs to the Frobenius kernel of the smooth product group. It is an isomorphism on tangent spaces, hence a closed immersion by Nakayama and nilpotence. Both schemes have length \(q^{|D|\dim L}\), proving equality.

Finally, at further points put the finitely many witnessing affine-line jets in each sheet separately and constant jets in the other sheets. This gives full projection to the \(G_0\) factors, which suffices since the whole other product is already present. At each step choose points over distinct points of \(X\), so the prescriptions never overlap. The total number of marked images is at most \(N\).

For this list of maps the condition that these finitely many jets generate is open in the vector space of choices of functions. Indeed the jets depend algebraically on the choices, and containment in a proper subgroup is closed. For the latter, parameterize proper Hopf quotients of the coordinate algebra on the finite union of Grassmannians of possible ranks. The Hopf conditions and factorization of the jets through the subgroup are closed, and projection from this projective parameter space is closed. We have proved nonemptiness separately for each list. There are finitely many lists, so their nonempty opens meet. This proves the simultaneous assertion.

## Passing to extensions

The sheet assertion passes to quotient groups. Suppose \(G'\twoheadrightarrow G\) has solvable kernel and the construction is available for \(G\) together with arbitrary additional \(\alpha_p,\mu_p\) factors. Extend the map to a surjection
\[
                   G'\twoheadrightarrow Q=G\times\alpha_p^i\times\mu_p^j
\]
through which every simple quotient of \(G'\) factors. Indeed every nonabelian simple quotient kills the solvable kernel. For the abelian ones, add maps to \(\alpha_p\) or \(\mu_p\) not factoring through the current quotient until none remain. These are the simple finite connected abelian groups. Each added map is onto on the previous kernel by simplicity, so gives the claimed product, and orders are bounded.

Apply the construction to \(Q\), then the [solvable lifting theorem on intermediate curves](lifting_finite_torsors_on_the_etale_tower.md) to obtain the lift to \(G'\) on a permitted level. Every translate is still surjective. A subdirect subgroup of \((G')^n\) projecting onto \(Q^n\) must be the full product. Otherwise use induction and Goursat's lemma between the first \(n-1\) coordinates and the last one. They have a common nontrivial quotient, hence a common simple quotient. The two maps to the simple quotient factor through the corresponding powers of \(Q\). For the product map this follows by restricting to each coordinate, whose image is normal. This contradicts fullness on \(Q^n\). The argument is valid for group schemes, by taking fppf quotients by the two axis kernels.

For any smooth connected algebraic group first divide by the smooth connected commutative kernel of [affinization, Brion §§3.2–3.3](https://arxiv.org/pdf/1509.03059#page=29), then by the unipotent radical. Both maps have smooth solvable kernel, hence are surjective on Frobenius kernels with solvable kernel by the Frobenius exact sequences. This reduces to the reductive case. These arguments apply to finite products at each stage. Formally one may build expressions by products, quotients and solvable extensions, and induct on the number of quotient and extension operations, keeping any number of extra affine and torus factors. An operation on one factor is the same operation on the product with the remaining factors unchanged.

## Independence and the étale action

Since \(\rho\) is fixed by \(\Pi_{Z'}\), the conjugates by representatives from \(\Pi_{X'}\) give a \(D\)-equivariant map to \(G^D\). Using the reduced splitting gives the asserted semidirect product. To retain \(H\), perform this construction with \(G^m\) for \(2^m>|H^\circ|\). The image of \(\ker(\Lambda\to H^\circ)\) in \((G^D)^m\) has index at most \(|H^\circ|\). If it were proper on every block, its index would be at least \(2^m\), by the order formula. One block gives the full fibre product. The connected image in \(H\) is all of \(H^\circ\), and the component group was preserved.

For a prescribed finite \(\Gamma\), choose \(D\) separating its elements and use the same block argument for \(B\), keeping just the indicated representatives. Finally take \(\Gamma=\{1,u\}\). Surjectivity onto \(G^2\) makes the image of the commutators under \(\rho\) all of \(G\), by taking the second entry arbitrary and the first trivial in the fppf sense. The subgroup they generate is normal by the commutator identity. This proves independence from the full quotient with trivial \(u\)-action. Functoriality of the reduced splitting gives the assertion for ramified maps.

For the special linear assertion, the standard representation is irreducible already on the first kernel by the matrix units. On any further étale level a degree-zero subbundle of the associated bundle pulls back under \(F^a\) to a degree-zero subbundle of a trivial bundle, hence is trivial after this pullback. It is therefore a finite bundle and would give a subrepresentation. Positive degrees are likewise impossible. Full monodromy also shows that no smaller Frobenius power trivializes the bundle.
