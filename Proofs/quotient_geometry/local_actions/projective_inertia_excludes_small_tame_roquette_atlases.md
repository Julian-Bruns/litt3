# Proof using fixed sheets, the five-rank, and quadratic reciprocity

Write \(k=2\) or \(3\) for the normalized coefficient and for the order of every nontrivial inertia in the indicated signature. Take the Galois closure \(Z\) of the actual orbifold atlas \(R_Q\to\mathcal S\), with group \(G\) and sheet stabilizer \(H\). The curve \(Z\) is finite étale over \(R_Q=Z/H\). Thus every nontrivial inertia generator acts without fixed sheets. By duality we can take the sheets to be projective points whenever the socle \(T\) has the claimed natural action. Then \(T\le G\le\operatorname{P\Gamma L}_h(s)\). Indeed, a linear graph automorphism interchanges the nonconjugate point and hyperplane stabilizers in \(T\) for \(h\ge3\). This uses the standard automorphism description and also follows from the semilinear normalizer of the natural point action. [Automorphism structure](https://doi.org/10.1112/jlms.12935)

An element of prime order in \(\operatorname{P\Gamma L}_h(s)\) with nontrivial field projection always fixes a point. A semilinear lift \(M\) of such an element, of order \(\ell\) projectively, satisfies \(M^\ell=a\operatorname{id}\) with \(a\) in the fixed field of the order-\(\ell\) field automorphism. Surjectivity of the finite-field norm allows a scalar rescaling to \(M^\ell=1\). Galois descent gives a fixed basis over the smaller field and hence fixed points. Every inertia generator is therefore linear. Since inertia normally generates \(G\) over the rational coarse curve, \(G\le\operatorname{PGL}_h(s)\).

If \(s\equiv1\pmod 5\), the projective point stabilizer has a character to \(\mathbf F_s^\times\) given by
\[
 \begin{pmatrix}a&*\\0&B\end{pmatrix}\longmapsto a^{h-1}/\det(B).
\]
It is independent of scalar lifts, and on the point stabilizer in \(T\) it contains all \(h\)-th powers, by using determinant-one diagonal matrices. The degree equation gives \(h\equiv [h]_s=kA\equiv k\pmod 5\), where \([h]_s=1+s+\cdots+s^{h-1}\), so \(5\nmid h\). Restricting this character to \(H\) and projecting to the cyclic quotient of order five gives a quotient of \(H\). That would give a connected degree-five étale cover of \(R_Q\) through the already étale map \(Z\to R_Q\). The Roquette curve has five-rank zero, so this is impossible. Thus \(s\not\equiv1\pmod5\).

## The six involutions

Here \([h]_s=Q-3\equiv2\pmod5\) and \(Q-3\) is even. Reduction at two gives \(s\) odd and \(h\) even. At five, \(s\equiv0\) gives \([h]_s\equiv1\), and \(s\equiv-1\) gives \([h]_s\equiv0\). For \(s\equiv2\), the two even residues of \(h\) modulo four give \([h]_s\equiv0,3\). For \(s\equiv3\) they give \(0,4\). It follows that \(s\equiv1\pmod5\), already excluded.

## The four order-three marks

Here \([h]_s=3A\equiv3\pmod5\) is odd and has three-adic valuation one. For \(s\equiv0,-1\pmod5\) the sum is zero or one. For \(s\equiv3\) its successive residues cycle through \(1,4,3,0\), and for \(s\equiv2\) they cycle through \(1,3,2,0\). The possibilities left are \(s\equiv2,\ h\equiv2\pmod4\) and \(s\equiv3,\ h\equiv3\pmod4\). Every prime divisor \(r\) of \(A\) admits three as a quadratic residue, since \(5^n\equiv3\pmod r\) and \(n\) is even. By quadratic reciprocity such primes are \(\pm1\pmod {12}\).

Since \(4\mid n\), one has \(5^n\equiv1\pmod {16}\) and \(3A\equiv5\pmod8\). If \(s=2^f\), then \([h]_s-1=s[h-1]_s\) gives \(f=v_2([h]_s-1)=2\). The resulting \(s=4\) is incompatible with the residues modulo five. Thus \(s\) is odd, and oddness of the degree forces \(h\) odd. Only \(s\equiv3\pmod5\) and \(h\equiv3\pmod4\) remain.

Because \([h]_s\equiv1\pmod4\) and \(h\equiv3\pmod4\), reduction modulo four gives \(s\equiv-1\pmod4\). Reduction modulo three gives \(s\equiv1\pmod3\) and \(3\mid h\), since \(h\) is odd and \([h]_s\) vanishes modulo three. Then \(s^2+s+1\mid[h]_s\) and has three-adic valuation one. All its other prime divisors are \(1\pmod3\), by the order of \(s\) in their residue fields, and hence \(1\pmod {12}\) by reciprocity. Therefore \(s^2+s+1\equiv3\pmod4\). But \(s\equiv-1\pmod4\) gives \(s^2+s+1\equiv1\pmod4\). This is a contradiction.

Once the projective cases are excluded, the [natural or projective classification](../../../Theorems/quotient_geometry/local_actions/large_roquette_steps_have_projective_or_natural_monodromy.md) forces natural monodromy. In the six-mark case each fixed-point-free involution on \(2A\) sheets is odd since \(A\) is odd. In the four-mark case every order-three element is even, and these normally generate the group. This gives the stated signs. The primitivity family is the [rough defect theorem](../../../Theorems/quotient_geometry/local_actions/rough_roquette_defects_force_almost_simple_small_atlases.md). The [double transitivity criterion](../../../Theorems/quotient_geometry/local_actions/double_transitivity_forces_connected_roquette_products.md) then gives the assertions about both actual endpoint legs.

[Statement](../../../Theorems/quotient_geometry/local_actions/projective_inertia_excludes_small_tame_roquette_atlases.md)
