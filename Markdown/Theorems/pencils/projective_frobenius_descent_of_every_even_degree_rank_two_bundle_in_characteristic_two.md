# Projective Frobenius descent of every even-degree rank-two bundle in characteristic two

Let \(C\) be a smooth projective connected curve over an algebraically closed field of characteristic two. Use absolute Frobenius \(F\) to identify twists and write \(\theta=F_*\mathcal O_C/\mathcal O_C\), so \(\theta^2=\omega_C\).

For **every** rank-two bundle \(E\) of trivial determinant there is a rank-two bundle \(V\) with
\[
 E\simeq F^*V\otimes(\det V)^{-1},\qquad
 \deg V\equiv h^0(E\otimes\theta)\pmod2 .
\]
Thus every even-degree rank-two bundle descends projectively. The projective connections giving the displayed normalized descent in determinant-one frames form a torsor under \(H^0(E\otimes\theta)\).

More precisely, for a rank-two bundle \(D\) and a prescribed line \(N\) with \(N^2=\det D\), there exists a bundle \(V\) with
\[
           F^*V\simeq D,\qquad \det V\simeq N
 \quad\Longleftrightarrow\quad
 h^0(D\otimes\theta\otimes N^{-1})\equiv\deg N\pmod2 .
\]
In particular a trivial-determinant bundle has a trivial-determinant root exactly at even parity. Stability and semistability pass to the roots.

On an **ordinary** curve of genus at least two, every semistable rank-two bundle of degree zero admits a compatible sequence of linear Frobenius roots of all orders, without changing the curve. The determinants along this sequence may vary.

## Exact generic degrees

For \(g\ge2\), in rank two with trivial determinant the separable and total degrees of relative Frobenius pullback of exponent \(a\) are **exactly**
\[
                         2^{a\gamma},\qquad 2^{ag},
\]
where \(\gamma\) is the two-rank. For one step over a stable \(E\) with \(h^0(E\theta)=0\), the entire fibre with pullback identification is a torsor under the kernel of Verschiebung on the Jacobian. In particular all these roots have the same projectivization.

## Projective structures on curves

Take \(g(C)\ge2\). A level-\(e\) Frobenius-projective structure here means a rank-two bundle on the \(e\)-th twist with a line quotient of its Frobenius pullback whose local projective coordinate has nowhere vanishing derivative. We allow twisting by a line bundle. Equivalently use [orbits containing a local parameter at each point](triple_ramification_by_elementary_modifications_in_characteristic_two.md#the-construction-at-higher-frobenius-levels), with \(q=2^e\).

* A level-two structure exists on every \(C\). A level-three structure exists **exactly when** the [a-number](parity_of_the_a_number_under_tame_maps_in_characteristic_two.md) is even. This is also an existence criterion for a pencil with all nontrivial indices seven.
* On an ordinary curve a given structure extends compatibly through every further level exactly when its defining bundle has even degree. In particular one can start at level one.
* In general, after one fixed finite étale change giving positive two-rank, take **any** connected cyclic \(\mathbf Z_2\)-tower there. One can choose compatible structures along that tower, reaching level \(e\) by covering degree at most \(2^{\max(0,e-2)}\). If the new base has even \(a\)-number, replace \(e-2\) by \(e-3\). A trivial-determinant defining bundle costs at most one further doubling.

[Matching two such structures by ramified maps](cubic_degree_bound_for_frobenius_matching_via_projective_structures.md) leaves the étale common-cover problem open.

[Proof](../../Proofs/pencils/projective_frobenius_descent_of_every_even_degree_rank_two_bundle_in_characteristic_two.md)
