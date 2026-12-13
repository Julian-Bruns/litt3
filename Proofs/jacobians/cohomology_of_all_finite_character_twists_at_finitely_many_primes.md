# Generic Frobenius rank and finite character supports

[Statement](../../Theorems/jacobians/cohomology_of_all_finite_character_twists_at_finitely_many_primes.md)

The image of \(\Pi\) is finite. We may start with a representation defined over \(\mathbf F_{p^s}\). In general, all simple factors have such models since the finite group algebra over \(\overline{\mathbf F}_p\) has split semisimple quotient and its radical stays nilpotent after scalar extension. The function \(e_V\) is [additive](../../Theorems/cartier_and_spin/the_fundamental_group_and_additive_cohomology_on_all_etale_covers.md) by \(p\)-cohomological dimension one. Also \(h^0_V\) is supported on the finite list of characters whose inverses are constituents of \(V\). We explain the passage through extensions below.

## A bounded number of generic steps

Put \(Q=p^s\), \(E=E_V\). The matrices defining the descent are fixed by the \(Q\)-power map. There are functorial semilinear maps
\[
 P_L:H^1(X,E\otimes L)\longrightarrow H^1(X,E\otimes L^Q).
\]
Write \(P_{j,L}\) for the composite of \(j\) consecutive steps starting at \(L\). At a character \(\chi\) of order dividing \(Q^a-1\), the rank of \(P_{j,\chi}\) for sufficiently large multiples of \(a\) is \(h_V^1(\chi)\). Indeed the Artin–Schreier sequence for \(F^{sa}-1\) on the descended bundle has kernel the \(\mathbf F_{Q^a}\)-local system for \(V\otimes\chi\). In degree zero the difference map is surjective. In degree one its fixed vectors span the stable image of \(F^{sa}\) and have precisely its dimension over \(\mathbf F_{Q^a}\). These assertions follow by splitting into nilpotent and bijective parts. On the latter \(x\mapsto Mx^{Q^a}-x\) is finite étale of degree \((Q^a)^{\dim}\) for invertible \(M\), by the leading pure powers, and fixed vectors independent over \(\mathbf F_{Q^a}\) remain independent over \(k\). Degree-one étale cohomology of a finite local system is continuous group cohomology. The same descent gives \(h_V^0(\chi)=h^0(X,E\otimes\chi)\).

On \(T+B\) enlarge \(s\) so \([Q]T=T\). The map \([Q]\) of this translate to itself is dominant. Generically \(H^0=0\) and \(\dim H^1=bn\), since a section would give a stable degree-zero factor of \(E\). Let \(r_j\) be the generic rank at step \(j\), with \(r_0=bn\). These ranks decrease weakly. Once \(r_j=r_{j+1}\), the image after \(j+1\) steps from \(L\) equals that after \(j\) steps from \(L^Q\) for general \(L\), by containment and equality of dimensions. Applying one more step proves \(r_{j+2}=r_{j+1}\), and so on. Hence the stable generic rank is \(r=r_{bn}\). The [abelian translate bound](../../Theorems/jacobians/frobenius_rank_on_abelian_translates_and_the_components_of_raynaud_theta.md) gives \(r\ge\min(d,bn)\). Passing between absolute and relative Frobenius here just transports the source by a field automorphism.

## Specializing and following the orbit

One must account for jumps of \(H^0\). For any fixed \(j\), the function
\[
 R_j(L)=\operatorname{rank}P_{j,L}-h^0(X,E\otimes L^{Q^j})
\]
is lower semicontinuous. Indeed use relative Frobenius, transporting the input by the corresponding field automorphism, and two local free complexes in degrees \(0,1\) for the source and target. The family map is induced by the adjunction unit followed by the periodicity isomorphism. Locally it is represented by a chain map since the complexes are free over an affine open. For target differential \(D':C'^0\to C'^1\) and degree-one component \(P^1\), the expression is
\[
 \operatorname{rank}[D'\ \ P^1]-\operatorname{rank}C'^0.
\]
At a torsion point take \(j\ge bn\) a sufficiently large multiple of its period. Thus \(e_V(\chi)\le r\) on every prime-to-\(p\) torsion point of the translate.

On a dense open the ranks for \(j=bn,bn+1\) are both \(r\) and \(H^0\) vanishes. An orbit staying in this open has \(h^1_V=e_V=r\), by the same equality of successive images at every step. Assume \(T\in\Gamma\), enlarging \(S\) if needed. By the [finite-prime torsion-coset theorem](../../Theorems/jacobians/torsion/uniform_torsion_cosets_on_bounded_degree_subvarieties.md), the \(\Gamma\)-points in the complement are covered by finitely many proper abelian translates in that complement based at \(\Gamma\)-points. Include their entire \([Q]\)-orbits. There are still only finitely many since each translating point is periodic and \([Q]\) carries each abelian subvariety onto itself. On \(\Gamma\) this also covers every backward iterate. The remaining \(\Gamma\)-points are dense by density of prime-power torsion in \(B\) for any prime in \(S\). This proves the claimed maximum and its generic formula.

## Decomposition and effectivity

For general \(V\), sum the upper bounds for the simple factors. Their simultaneous generic equality follows by removing the union of their finite exceptional lists on a common support. Thus \(r_V\) is additive. On each exceptional translate repeat the argument in smaller dimension, evaluating at points in dimension zero. Intersections of the resulting cosets split into finitely many cosets, keeping those meeting \(\Gamma\). Inclusion-exclusion gives the indicator formula.

On every positive-dimensional translate where \(r_V<t\), the upper bound applies to **all** its prime-to-\(p\) points. If \(r_V\ge t\), only the exceptional translates can contribute. Recursion gives the asserted union for \(e_V<t\). Each positive-dimensional member has dimension \(<t\) by the lower bound on \(r_V\). A translate of dimension \(j\) contains at most \(N^{2j}\) points killed by \(N\) when \(p\nmid N\). For the maximal subvarieties through zero take just one auxiliary prime different from \(p\). Any abelian subvariety with \(r_V<t\) has a dense set of torsion points of order a power of that prime, so lies in one returned coset through zero. The reverse implication follows from the maximum formula. For \(t>bn\) just use \(J\).

Over a finite field closure, descent, the Poincaré line and cohomology of the bundles can be handled by finite algebraic operations. The two consecutive generic ranks and their exceptional sets use matrices on finite affine charts, obtained for instance by twisting by a large divisor and restricting to it. The torsion-coset theorem computes the next finite list. At a single torsion point the period is finite and stable rank is computed by iterating the return map until ranks stop dropping. No bound on orders is needed before starting this procedure.
