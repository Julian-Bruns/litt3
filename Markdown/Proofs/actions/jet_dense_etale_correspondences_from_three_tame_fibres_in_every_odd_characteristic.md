# Proof by lifting two different tame rotations to one connected span

[Statement](../../Theorems/actions/jet_dense_etale_correspondences_from_three_tame_fibres_in_every_odd_characteristic.md). We use two of the [three-fibre hyperelliptic curves](../partners/hyperelliptic_curves_with_three_totally_ramified_fibres_at_the_minimal_degree.md). Write their equations as
\[
              ab=t^d/r,\qquad (1-a)(1-b)=(1-t)^d/(1-r)
\]
where \(b\) is the hyperelliptic conjugate of \(a\). Fix \(u\in\mathbf F_q\setminus\{0,1,1/2\}\). In the first copy choose \(r_0=u/(u-1)\) and in the second \(r_1=1/u\). In the fibre \(a=u\) there are now respective points
\[
              t_0=b_0=0,\qquad t_1=b_1=1 .
\]
For \(q\equiv1\bmod3\) take \(u\) a primitive sixth root, so \(u^2-u+1=0\) and \(r_0=r_1\). The chosen pair then lies off the diagonal.

Take the component \(W\) of the normalized product over \(a\) through this pair. Both projections are étale by tame uniqueness, since the maps have the same three totally ramified fibres.

## Connectedness over the Fermat field

We show that \(W\) stays connected after adjoining \(a^{1/d},(1-a)^{1/d}\). The argument works for any component of a product over the line of two primitive noncyclic maps of this three-fibre type.

For either map the monodromy is primitive as proved in the cited classification, and its derived group is doubly transitive. Indeed the inertia generators are full cycles and their conjugates generate, since the line has no nontrivial étale covers. In the [classification of primitive groups containing a full cycle, Jones, Theorem 1.2(1)](https://arxiv.org/pdf/1209.5169#page=1), the prime affine case would force a cyclic map since every full cycle there is a translation. In the other cases the derived group contains the alternating group, the doubly transitive projective special linear group, or one of the doubly transitive simple groups in (1c). The small exceptional projective degrees below five do not arise.

Let \(G\) be the joint monodromy on the two sheet sets. On their product \(G'\) has at most two orbits. Indeed its two permutation characters are each the trivial character plus one irreducible, so their inner product is at most two. Each simultaneous inertia generator has odd order, so cannot permute two orbits. Hence \(G'\) is transitive on every \(G\)-orbit. The stabilizer of a pair therefore surjects onto \(G/G'\), so the corresponding field has no nontrivial abelian intermediate field over \(k(a)\). This proves disjointness from the abelian Fermat field.

## The two projections

Let \(\widehat Z\) be this connected normalization after adjoining the roots. It is étale over \(W\) since the divisors under the roots are divisible by \(d\). Its deck group acts by independent scalings of the two roots. On \(\widehat Z\) all four \(d\)-th roots of \(b_i,1-b_i\) are available by the equations, with inverse scalings. Use the maps
\[
           f:\ c_L^d=b_0(1-b_0),\qquad
           g:\ c_R^d=b_1/(1-b_1)^2 .
\]
For the right copy of \(C_d\) the line coordinate is \(b_1/(b_1-1)\), absorbing a constant in \(c_R\). Under the deck group \(\mu_d^2\) the two coordinates have characters \((1,1),(1,-2)\) up to simultaneous inversion. Let \(Z\) be the quotient of \(\widehat Z\) by the common kernel, of order \(\gcd(d,3)\). Both maps descend. They are étale since each \(b_i\) on \(\widehat Z\) has only the three branch values with every index \(d\), and the quotient step is étale. The common degree is
\[
               [k(W):k(a)]\,d/\gcd(d,3).
\]
The first factor is at most \(d^2\), or \(d(d-1)\) off the diagonal for the repeated map.

## The two parameters

Working on \(\widehat Z\) above the chosen pair use \(x=a-u\). Up to nonzero constants, parameters pulled back from the two endpoints are
\[
     z_0=b_0^{1/d}\sim t_0 a^{-1/d},\qquad
     z_1=(1-b_1)^{1/d}\sim (1-t_1)(1-a)^{-1/d}.
\]
These are parameters on the endpoint discs because the respective maps to the line have tame index \(d\). All deck translates project to the very same two endpoint points. By the two characters above, the deck group can fix either endpoint coordinate while rotating the other by order \(d/\gcd(d,3)>2\). This also holds on the parameters, since the respective inertia actions are faithful. Going out along the edge and back using such a translate realizes each rotation in its own parameter on the initial disc. These paths project to \(Z\) with the same germs by étaleness.

Write \(v=1-u\). Since \(q\ge5\),
\[
       x=2v t_0-v t_0^2+O(t_0^q).
\]
Inverting and using \(a^{-1/d}\) proportional to \(a^{-1/2}\) through degree three, the normalized \(z_0\) has expansion \(x+A_0 x^2+B_0 x^3+\cdots\) with
\[
 A_0=\frac1{4v}-\frac1{2u},\qquad
 B_0-A_0^2=\frac1{16v^2}+\frac1{8uv}+\frac1{8u^2}.
\]
For \(z_1\) exchange \(u,v\) and replace \(x\) by \(-x\) before normalization. The differences of the two coefficients \(A\) and \(B-A^2\) are respectively \(-1/(4uv)\) and \((u^{-2}-v^{-2})/16\), both nonzero. These coefficients add under composition of normalized jets. The [two-rotation criterion](two_tame_rotations_force_dense_orbits_of_all_jets.md) proves the claim.
